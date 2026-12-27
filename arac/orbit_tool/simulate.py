"""Sayısal ve analitik simülasyon / Simulation engine.

Yöntemler / Methods:
- "dop853": SciPy solve_ivp DOP853 (adaptif, yüksek mertebe)
- "rk4": sabit adımlı klasik RK4 (karşılaştırma için)
- "kepler": analitik iki-cisim (pertürbasyon yoksa)
- "all": DOP853 + RK4 + (mümkünse) analitik Kepler karşılaştırması

Desteklenen özellikler: küresel/oblate gezegen, J2, üstel atmosfer sürüklemesi,
impuls veya sürekli itki, opsiyonel sekme, enerji eşiği ve SOI çıkışı olayları.
"""
from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from scipy.integrate import solve_ivp

from . import constants as C
from .elements import (
    OrbitElements,
    angular_momentum,
    mean_motion,
    orbit_elements,
    orbit_clears_surface,
)
from .forces import (
    ObjectSpec,
    ThrustSpec,
    current_mass,
    direction_vector,
    total_acceleration,
)
from .kepler import propagate_kepler, propagate_kepler_times
from .launch import LaunchConfig, launch_state
from .planet import Planet

_CLEARANCE_EPS = 1e-6


@dataclass
class SimulationConfig:
    planet: Planet
    launch: LaunchConfig = field(default_factory=LaunchConfig)
    obj: ObjectSpec = field(default_factory=ObjectSpec)
    thrust: Optional[ThrustSpec] = None
    bounce: bool = False
    restitution: float = 0.5
    friction: float = 0.0
    atmosphere_enabled: Optional[bool] = None  # None -> planet.atmosphere.enabled
    use_j2: Optional[bool] = None  # None -> planet.is_oblate
    soi_radius: Optional[float] = None  # None -> planet.soi_radius
    duration_s: Optional[float] = None
    revolutions: float = 3.0  # otomatik süre (eliptik yörünge): tur sayısı
    stop_radius: Optional[float] = None
    max_bounces: int = 50
    rest_tolerance: float = 0.05  # m/s; sekme sonrası normal hız eşiği
    method: str = "dop853"
    rtol: float = 1e-11
    atol_pos: float = 1e-5
    atol_vel: float = 1e-8
    max_step: Optional[float] = None  # DOP853 azami adım [s]; None → sınırsız (grazing için küçültün)
    rk4_dt: Optional[float] = None
    n_samples: int = 2500

    def __post_init__(self) -> None:
        if self.method not in ("dop853", "rk4", "kepler", "all"):
            raise ValueError("method: dop853 | rk4 | kepler | all")
        if not (0.0 <= self.restitution <= 1.0):
            raise ValueError("restitution [0, 1] aralığında olmalı")
        if self.friction < 0:
            raise ValueError("friction negatif olamaz")
        if self.revolutions <= 0:
            raise ValueError("revolutions pozitif olmalı")


@dataclass
class SimulationResult:
    method: str
    status: str
    initial_state: Dict[str, Any]
    planet_summary: Dict[str, Any]
    config_summary: Dict[str, Any]
    initial_elements: Dict[str, Any]
    final_elements: Dict[str, Any]
    escape_definitions: Dict[str, Any]
    events: Dict[str, Any]
    diagnostics: Dict[str, Any]
    multi_revolution: Dict[str, Any]
    samples: Dict[str, np.ndarray]
    comparisons: Optional[Dict[str, Any]] = None
    messages: List[str] = field(default_factory=list)

    def to_dict(self, include_samples: bool = False) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "method": self.method,
            "status": self.status,
            "initial_state": self.initial_state,
            "planet_summary": self.planet_summary,
            "config_summary": self.config_summary,
            "initial_elements": self.initial_elements,
            "final_elements": self.final_elements,
            "escape_definitions": self.escape_definitions,
            "events": self.events,
            "diagnostics": self.diagnostics,
            "multi_revolution": self.multi_revolution,
            "comparisons": self.comparisons,
            "messages": self.messages,
        }
        if include_samples:
            d["samples"] = {
                k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in self.samples.items()
            }
        return d

    def save_json(self, path: str, include_samples: bool = False) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(include_samples=include_samples), f, ensure_ascii=False, indent=2, default=_json_default)

    def save_csv(self, path: str) -> None:
        """Örnekleme tablosunu CSV olarak yaz (t, r, v, irtifa, enerji...)."""
        s = self.samples
        n = len(s["t"])
        cols = ["t", "rx", "ry", "rz", "vx", "vy", "vz", "r", "speed", "altitude", "clearance", "energy", "h", "hz"]
        with open(path, "w", encoding="utf-8") as f:
            f.write(",".join(cols) + "\n")
            for i in range(n):
                row = [
                    s["t"][i],
                    *s["r"][i],
                    *s["v"][i],
                    s["r_norm"][i],
                    s["speed"][i],
                    s["altitude"][i],
                    s["clearance"][i],
                    s["energy"][i],
                    s["h"][i],
                    s["hz"][i],
                ]
                f.write(",".join(f"{float(x):.12g}" for x in row) + "\n")


def _json_default(o: Any) -> Any:
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, float) and (math.isnan(o) or math.isinf(o)):
        return None
    return str(o)


# --------------------------------------------------------------------------
# Yardımcılar / helpers
# --------------------------------------------------------------------------
def _atmo_on(cfg: SimulationConfig) -> bool:
    flag = cfg.planet.atmosphere.enabled if cfg.atmosphere_enabled is None else cfg.atmosphere_enabled
    return bool(flag and cfg.planet.atmosphere.enabled)


def _j2_on(cfg: SimulationConfig) -> bool:
    flag = cfg.planet.is_oblate if cfg.use_j2 is None else bool(cfg.use_j2)
    return bool(flag and cfg.planet.is_oblate and cfg.planet.j2_value != 0.0)


def _thrust_continuous(cfg: SimulationConfig) -> bool:
    t = cfg.thrust
    return bool(t is not None and t.mode == "constant" and t.thrust_N > 0 and t.propellant_mass_kg > 0)


def _is_pure_kepler(cfg: SimulationConfig) -> bool:
    return not _j2_on(cfg) and not _atmo_on(cfg) and not _thrust_continuous(cfg)


def _soi_radius(cfg: SimulationConfig) -> Optional[float]:
    return cfg.soi_radius if cfg.soi_radius is not None else cfg.planet.soi_radius


def _energy(cfg: SimulationConfig, r: np.ndarray, v: np.ndarray) -> float:
    rn = float(np.linalg.norm(r))
    phi = -cfg.planet.mu / rn
    if _j2_on(cfg):
        phi = cfg.planet.potential(r)
    return 0.5 * float(np.dot(v, v)) + phi


def _clearance(cfg: SimulationConfig, r: np.ndarray) -> float:
    return cfg.planet.altitude(r) - cfg.obj.radius


def _prepare_initial(cfg: SimulationConfig):
    r0, v0, meta = launch_state(cfg.planet, cfg.launch, ball_radius=cfg.obj.radius)
    thr = cfg.thrust
    if thr is not None and thr.mode == "impulse" and thr.delta_v != 0.0:
        u = direction_vector(thr.direction, r0, v0, thr.fixed_vector)
        v0 = v0 + thr.delta_v * u
        meta["impulse_delta_v"] = thr.delta_v
        meta["impulse_direction"] = thr.direction
        meta["impulse_unit_vector"] = u.tolist()
        meta["v0_m_s"] = float(np.linalg.norm(v0))
    meta["initial_mass_kg"] = current_mass(cfg.obj, thr, 0.0)
    meta["dry_mass_kg"] = cfg.obj.mass
    if _thrust_continuous(cfg) and thr is not None:
        meta["burn_duration_s"] = thr.burn_duration()
        meta["mass_flow_kg_s"] = thr.mass_flow
        meta["ideal_delta_v_rocket_eq_m_s"] = thr.exhaust_velocity * math.log(
            (cfg.obj.mass + thr.propellant_mass_kg) / cfg.obj.mass
        )
    return r0, v0, meta


def _radial_time_to_radius(r0: float, vr0: float, mu: float, target: float) -> Optional[float]:
    """Radyal (h=0) yörünge için hedef yarıçapa ulaşma süresi (sayısal integral)."""
    if target <= r0:
        return 0.0
    energy = 0.5 * vr0 * vr0 - mu / r0
    if energy < 0:
        return None  # bağlı radyal hareket (düşer)
    # dr/dt = sqrt(2E + 2mu/r)
    from scipy.integrate import quad

    def dt_dr(r: float) -> float:
        return 1.0 / math.sqrt(max(2.0 * energy + 2.0 * mu / r, 1e-300))

    val, _ = quad(dt_dr, r0, target, limit=200)
    return float(val)


def _time_to_radius(r0_vec, v0_vec, mu: float, target: float) -> Optional[float]:
    """Analitik Kepler ile hedef yarıçapa ulaşma süresi (ulaşılamıyorsa None)."""
    r0 = np.asarray(r0_vec, dtype=float)
    v0 = np.asarray(v0_vec, dtype=float)
    rn0 = float(np.linalg.norm(r0))
    if target <= rn0:
        return 0.0
    els = orbit_elements(r0, v0, mu=mu)
    if els.bound:
        # eliptik: ra hedefi geçmiyorsa ulaşılamaz
        if els.ra is None or els.ra < target:
            return None
    if els.radial:
        vr0 = float(np.dot(v0, r0 / rn0))
        return _radial_time_to_radius(rn0, vr0, mu, target)
    t_scale = 2.0 * math.pi * math.sqrt(rn0**3 / mu)

    def reached(t: float) -> bool:
        try:
            r_t, _, _ = propagate_kepler(r0, v0, mu, t)
            return float(np.linalg.norm(r_t)) >= target
        except Exception:
            return False

    hi = max(t_scale, 10.0 * rn0 / max(float(np.linalg.norm(v0)), 1e-9))
    hi = max(hi, 1e-6)
    for _ in range(80):
        if reached(hi):
            break
        hi *= 2.0
    else:
        return None
    lo = 0.0
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if reached(mid):
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def _auto_stop_and_duration(cfg: SimulationConfig, r0, v0) -> Tuple[Optional[float], bool, float, str]:
    """(stop_radius, stop_active, t_end, note) döndür."""
    mu = cfg.planet.mu
    els = orbit_elements(r0, v0, mu=mu)
    note = ""
    stop_active = False
    stop_r: Optional[float] = None
    if cfg.stop_radius is not None:
        stop_r = float(cfg.stop_radius)
        stop_active = True
    if not els.bound:
        if stop_r is None:
            soi = _soi_radius(cfg)
            stop_r = float(soi) if soi is not None and soi > float(np.linalg.norm(r0)) else 100.0 * cfg.planet.radius
            if stop_r <= float(np.linalg.norm(r0)):
                stop_r = 100.0 * cfg.planet.radius
        stop_active = True
    if cfg.duration_s is not None:
        t_end = float(cfg.duration_s)
        if t_end <= 0:
            raise ValueError("duration_s pozitif olmalı")
        return stop_r, stop_active, t_end, note
    if els.conic in ("elliptic", "circular") and els.period is not None:
        t_end = float(cfg.revolutions) * els.period
        note = f"duration = revolutions * period = {cfg.revolutions} * {els.period:.6g} s"
        return stop_r, stop_active, t_end, note
    # Bağlı olmayan / radyal: hedef yarıçapa kadar
    target = stop_r if stop_r is not None else 100.0 * cfg.planet.radius
    tr = _time_to_radius(r0, v0, mu, target)
    if tr is None or not math.isfinite(tr):
        # güvenli üst sınır
        tr = 10.0 * max(float(np.linalg.norm(r0)) / max(float(np.linalg.norm(v0)), 1e-6), 1.0)
        note = "time_to_radius failed; heuristic duration used"
    t_end = tr * 1.05 + 1.0
    note = (note + f"; unbound orbit -> stop_radius={target:.6g} m, t_end={t_end:.6g} s").strip("; ")
    return stop_r, stop_active, t_end, note


def _bounce_update(
    planet: Planet,
    r_vec: np.ndarray,
    v_vec: np.ndarray,
    obj: ObjectSpec,
    restitution: float,
    friction: float,
) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """Yüzey çarpışmasında hız güncellemesi (spin yok, impuls modeli)."""
    r = np.asarray(r_vec, dtype=float)
    v = np.asarray(v_vec, dtype=float)
    rn = float(np.linalg.norm(r))
    rhat = r / rn
    r_surf = planet.surface_radius_dir(rhat)
    r_proj = rhat * (r_surf + obj.radius)
    n = planet.surface_normal(r_proj)
    # çarpışma yüzeyi için normal: oblate'te elipsoit normali; kürede rhat
    u = planet.surface_velocity(r_proj)
    v_rel = v - u
    vn = float(np.dot(v_rel, n))
    if vn >= 0.0:
        return r_proj, v, {"applied": False, "reason": "outward velocity", "vn": vn}
    e = restitution
    jn = -(1.0 + e) * vn  # birim kütle başına normal impuls (pozitif)
    vn_new = vn + jn  # = -e vn
    vt = v_rel - vn * n
    vt_mag = float(np.linalg.norm(vt))
    dvt = min(vt_mag, friction * jn) if friction > 0 else 0.0
    vt_new = vt * (1.0 - dvt / vt_mag) if vt_mag > 1e-15 else vt
    v_rel_new = vn_new * n + vt_new
    v_new = v_rel_new + u
    rel_speed_before = float(np.linalg.norm(v_rel))
    rel_speed_after = float(np.linalg.norm(v_rel_new))
    return r_proj, v_new, {
        "applied": True,
        "normal": n.tolist(),
        "surface_velocity": u.tolist(),
        "vn_before": vn,
        "vn_after": vn_new,
        "vt_before": vt_mag,
        "vt_after": float(np.linalg.norm(vt_new)),
        "normal_impulse_per_mass": jn,
        "friction_impulse_per_mass": dvt,
        "relative_speed_before": rel_speed_before,
        "relative_speed_after": rel_speed_after,
        "relative_energy_loss_per_mass": 0.5 * (rel_speed_before**2 - rel_speed_after**2),
    }


def _nudge_out(cfg: SimulationConfig, r: np.ndarray) -> np.ndarray:
    """clearance ~0 ise dışa doğru 1 µm it (olay tespiti için)."""
    if _clearance(cfg, r) < 1e-9:
        rn = float(np.linalg.norm(r))
        n = r / rn
        if cfg.planet.is_oblate:
            n = cfg.planet.surface_normal(r)
        return r + _CLEARANCE_EPS * n
    return r


# --------------------------------------------------------------------------
# Örnekleme ve tanılama
# --------------------------------------------------------------------------
def _build_samples(cfg: SimulationConfig, t_arr: np.ndarray, y_arr: np.ndarray) -> Dict[str, np.ndarray]:
    t = np.asarray(t_arr, dtype=float)
    y = np.asarray(y_arr, dtype=float)
    r = y[:, 0:3]
    v = y[:, 3:6]
    r_norm = np.linalg.norm(r, axis=1)
    speed = np.linalg.norm(v, axis=1)
    alt = np.array([cfg.planet.altitude(r[i]) for i in range(len(t))])
    clearance = alt - cfg.obj.radius
    energy = np.array([_energy(cfg, r[i], v[i]) for i in range(len(t))])
    hvec = np.cross(r, v)
    h = np.linalg.norm(hvec, axis=1)
    hz = hvec[:, 2]
    return {
        "t": t,
        "r": r,
        "v": v,
        "r_norm": r_norm,
        "speed": speed,
        "altitude": alt,
        "clearance": clearance,
        "energy": energy,
        "h": h,
        "hz": hz,
        "h_vec": hvec,
    }


def _diagnostics(cfg: SimulationConfig, samples: Dict[str, np.ndarray]) -> Dict[str, Any]:
    e = samples["energy"]
    h = samples["h"]
    hvec = samples["h_vec"]
    e0 = float(e[0])
    h0 = float(h[0])
    hv0 = hvec[0]
    diag: Dict[str, Any] = {
        "energy_initial_J_kg": e0,
        "energy_final_J_kg": float(e[-1]),
        "energy_change_J_kg": float(e[-1] - e0),
        "h_initial_m2_s": h0,
        "h_final_m2_s": float(h[-1]),
        "hz_initial_m2_s": float(hv0[2]),
        "hz_final_m2_s": float(samples["hz"][-1]),
        "pure_kepler": _is_pure_kepler(cfg),
    }
    diag["energy_relative_max_deviation"] = (
        float(np.max(np.abs(e - e0)) / abs(e0)) if abs(e0) > 1e-14 else float(np.max(np.abs(e - e0)))
    )
    diag["h_vector_relative_max_deviation"] = (
        float(np.max(np.linalg.norm(hvec - hv0, axis=1)) / h0) if h0 > 1e-14 else float(np.max(np.linalg.norm(hvec - hv0, axis=1)))
    )
    diag["hz_relative_max_deviation"] = (
        float(np.max(np.abs(samples["hz"] - hv0[2])) / max(abs(float(hv0[2])), 1e-30))
        if abs(float(hv0[2])) > 1e-14 * max(h0, 1e-30)
        else None
    )
    if _j2_on(cfg):
        diag["conserved_quantities_note"] = "J2: enerji ve h_z korunur; h vektörü korunmaz."
    elif _atmo_on(cfg):
        diag["conserved_quantities_note"] = "Atmosfer sürüklemesi: enerji ve açısal momentum korunmaz."
    elif _thrust_continuous(cfg):
        diag["conserved_quantities_note"] = "Sürekli itki: enerji ve açısal momentum korunmaz (kütle azalır)."
    else:
        diag["conserved_quantities_note"] = "Saf iki-cisim: enerji ve h vektörü korunur."
    return diag


def _revolution_info(els: OrbitElements, t_end: float) -> Dict[str, Any]:
    """Periyot, tur sayısı, periapsis/apoapsis geçiş zamanları (iki-cisim)."""
    out: Dict[str, Any] = {"period_s": els.period, "revolutions_estimated": None, "periapsis_passage_times_s": [], "apoapsis_passage_times_s": []}
    if els.period is None or els.conic not in ("elliptic", "circular"):
        return out
    T = els.period
    n = 2.0 * math.pi / T
    out["revolutions_estimated"] = float(t_end / T)
    # M0 (periapsis'ten itibaren ortalama anomali)
    if els.e > 1e-12:
        E0 = math.atan2(math.sqrt(max(0.0, 1.0 - els.e * els.e)) * math.sin(els.nu), els.e + math.cos(els.nu))
        M0 = (E0 - els.e * math.sin(E0)) % (2.0 * math.pi)
    else:
        M0 = 0.0
    t_to_peri = ((2.0 * math.pi - M0) % (2.0 * math.pi)) / n
    if t_to_peri < 1e-12 * T:
        t_to_peri = T
    t_to_apo = ((math.pi - M0) % (2.0 * math.pi)) / n
    if t_to_apo < 1e-12 * T:
        t_to_apo = 0.5 * T if abs(M0 - math.pi) < 1e-9 else t_to_apo
    per_times = []
    k = 0
    while t_to_peri + k * T <= t_end + 1e-9 and k < 500:
        per_times.append(t_to_peri + k * T)
        k += 1
    apo_times = []
    k = 0
    while t_to_apo + k * T <= t_end + 1e-9 and k < 500:
        apo_times.append(t_to_apo + k * T)
        k += 1
    out["periapsis_passage_times_s"] = per_times
    out["apoapsis_passage_times_s"] = apo_times
    out["first_periapsis_time_s"] = t_to_peri
    out["first_apoapsis_time_s"] = t_to_apo
    # M0 < pi ise ilk olay periapsis? Apoapsis'ten sonra periapsis gelir; sıralama yukarıda ayrı ayrı.
    return out


# --------------------------------------------------------------------------
# DOP853
# --------------------------------------------------------------------------
def _run_dop853(cfg: SimulationConfig, r0: np.ndarray, v0: np.ndarray, t_end: float, stop_r: Optional[float], stop_active: bool):
    mu = cfg.planet.mu
    atmo_on = _atmo_on(cfg)
    j2_on = _j2_on(cfg)
    soi = _soi_radius(cfg)
    obj = cfg.obj
    thr = cfg.thrust
    ball_r = obj.radius

    def rhs(t: float, y: np.ndarray) -> np.ndarray:
        r = y[0:3]
        v = y[3:6]
        a = total_acceleration(cfg.planet, r, v, t, obj, thr, atmosphere_enabled=atmo_on, use_j2=j2_on)
        return np.array([v[0], v[1], v[2], a[0], a[1], a[2]])

    def ev_impact(t, y):
        return _clearance(cfg, y[0:3])

    ev_impact.terminal = True
    ev_impact.direction = -1
    events = [ev_impact]
    ev_names = ["impact"]

    def ev_energy(t, y):
        return _energy(cfg, y[0:3], y[3:6])

    ev_energy.terminal = False
    ev_energy.direction = 1
    events.append(ev_energy)
    ev_names.append("energy_zero")

    if soi is not None:
        def ev_soi(t, y):
            return float(np.linalg.norm(y[0:3])) - soi

        ev_soi.terminal = False
        ev_soi.direction = 1
        events.append(ev_soi)
        ev_names.append("soi")
    if stop_active and stop_r is not None:
        def ev_stop(t, y):
            return stop_r - float(np.linalg.norm(y[0:3]))

        ev_stop.terminal = True
        ev_stop.direction = -1
        events.append(ev_stop)
        ev_names.append("stop_radius")

    y = np.concatenate([r0, v0])
    t = 0.0
    atol = np.array([cfg.atol_pos] * 3 + [cfg.atol_vel] * 3)
    impact_times: List[float] = []
    bounces: List[Dict[str, Any]] = []
    energy_time: Optional[float] = None
    soi_time: Optional[float] = None
    stop_time: Optional[float] = None
    end_reason = "time_end"
    t_list: List[np.ndarray] = []
    y_list: List[np.ndarray] = []
    first_chunk = True

    init_energy = _energy(cfg, r0, v0)
    if init_energy >= 0.0:
        energy_time = 0.0
    if soi is not None and float(np.linalg.norm(r0)) >= soi:
        soi_time = 0.0

    for _seg in range(cfg.max_bounces + 2):
        if t >= t_end - 1e-12:
            break
        sol = solve_ivp(
            rhs,
            (t, t_end),
            y,
            method="DOP853",
            rtol=cfg.rtol,
            atol=atol,
            events=events,
            dense_output=True,
            max_step=cfg.max_step if cfg.max_step is not None else np.inf,
        )
        if not sol.success and sol.status != 1:
            # status 1 = terminal event; diğer hatalar
            raise RuntimeError(f"solve_ivp başarısız: {sol.message}")
        t_stop = float(sol.t[-1])
        # Örnekleme
        seg_len = max(t_stop - t, 0.0)
        n_seg = max(8, int(round(cfg.n_samples * seg_len / max(t_end, 1e-12)))) if t_end > 0 else 8
        n_seg = min(max(n_seg, 8), 5000)
        if sol.sol is not None and t_stop > t:
            t_eval = np.linspace(t, t_stop, n_seg)
            try:
                y_eval = sol.sol(t_eval).T
            except Exception:
                t_eval = sol.t
                y_eval = sol.y.T
        else:
            t_eval = sol.t
            y_eval = sol.y.T
        if first_chunk:
            t_list.append(t_eval)
            y_list.append(y_eval)
            first_chunk = False
        else:
            t_list.append(t_eval[1:] if len(t_eval) > 1 else t_eval)
            y_list.append(y_eval[1:] if len(y_eval) > 1 else y_eval)

        # Olaylar
        for j, name in enumerate(ev_names):
            te = sol.t_events[j]
            if te is None or len(te) == 0:
                continue
            for k, tv in enumerate(te):
                tv = float(tv)
                if tv < t - 1e-12:
                    continue
                if name == "energy_zero":
                    if energy_time is None and tv > 1e-12:
                        energy_time = tv
                elif name == "soi":
                    if soi_time is None and tv > 1e-12:
                        soi_time = tv
                elif name == "stop_radius":
                    if stop_time is None:
                        stop_time = tv
                elif name == "impact":
                    # t=0'daki yapay sıfırı atla
                    if tv <= 1e-12 and not (np.linalg.norm(r0) <= cfg.planet.radius + ball_r + 2 * _CLEARANCE_EPS):
                        # gerçekten yüzeyde başlıyorsa ve içe gidiyorsa impact olabilir; yine de >=0 kabul
                        pass
                    impact_times.append(tv)

        if sol.status == 1:
            # terminal olay: hangisi?
            if len(sol.t_events[0]) > 0 and abs(float(sol.t_events[0][-1]) - t_stop) < 1e-9 * max(1.0, abs(t_stop)):
                # impact terminal
                y_imp = sol.y_events[0][-1]
                t_imp = float(sol.t_events[0][-1])
                impact_times[-1] = t_imp
                r_imp = y_imp[0:3]
                v_imp = y_imp[3:6]
                if not cfg.bounce:
                    end_reason = "impact"
                    break
                # sekme uygula
                r_proj, v_new, binfo = _bounce_update(cfg.planet, r_imp, v_imp, obj, cfg.restitution, cfg.friction)
                binfo.update({"time_s": t_imp, "index": len(bounces), "r_impact": r_proj.tolist(), "v_before": v_imp.tolist(), "v_after": v_new.tolist()})
                bounces.append(binfo)
                if (not binfo.get("applied", False)) or abs(binfo.get("vn_after", 0.0)) < cfg.rest_tolerance:
                    end_reason = "rest" if binfo.get("applied", False) else "impact"
                    # son durumu kaydet
                    t = t_imp
                    y = np.concatenate([r_proj, v_new])
                    break
                if len(bounces) >= cfg.max_bounces:
                    end_reason = "max_bounces"
                    t = t_imp
                    y = np.concatenate([r_proj, v_new])
                    break
                # sekme sonrası devam
                t = t_imp
                r_next = _nudge_out(cfg, r_proj)
                y = np.concatenate([r_next, v_new])
                continue
            elif len(ev_names) > 0 and "stop_radius" in ev_names:
                idx_stop = ev_names.index("stop_radius")
                if len(sol.t_events[idx_stop]) > 0:
                    end_reason = "stop_radius"
                    t = t_stop
                    y = sol.y[:, -1]
                    break
            end_reason = "event"
            t = t_stop
            y = sol.y[:, -1]
            break
        else:
            t = t_stop
            y = sol.y[:, -1]
            if t >= t_end - 1e-12:
                break

    t_arr = np.concatenate(t_list) if t_list else np.array([0.0])
    y_arr = np.vstack(y_list) if y_list else np.array([np.concatenate([r0, v0])])
    events_out = {
        "impact_times_s": impact_times,
        "impact_time_s": impact_times[0] if impact_times else None,
        "bounces": bounces,
        "bounce_count": len([b for b in bounces if b.get("applied", False)]),
        "energy_zero_time_s": energy_time,
        "soi_crossing_time_s": soi_time,
        "stop_radius_time_s": stop_time,
        "end_reason": end_reason,
    }
    return t_arr, y_arr, events_out


# --------------------------------------------------------------------------
# RK4
# --------------------------------------------------------------------------
def _auto_rk4_dt(cfg: SimulationConfig, r0, v0, t_end: float) -> float:
    if cfg.rk4_dt is not None:
        return float(cfg.rk4_dt)
    mu = cfg.planet.mu
    rn = float(np.linalg.norm(r0))
    vn = float(np.linalg.norm(v0))
    t_orb = 2.0 * math.pi * math.sqrt(rn**3 / mu)
    ts = [10.0, t_orb / 400.0]
    if t_end > 0:
        ts.append(t_end / 4000.0)
    # Yoğun atmosferde sürükleme zaman ölçeği τ_D = 2β/(ρ v_rel) küçülür; RK4'ün
    # kararlı kalması için adımı τ_D/10 ile sınırla (R8 araştırma notu uyarısı).
    if _atmo_on(cfg):
        try:
            h0 = cfg.planet.altitude(r0)
            rho = cfg.planet.atmosphere.density(h0)
            area = cfg.obj.cross_section_area
            if rho > 0.0 and area > 0.0 and cfg.obj.drag_coefficient > 0.0:
                beta = current_mass(cfg.obj, cfg.thrust, 0.0) / (cfg.obj.drag_coefficient * area)
                v_rel0 = float(np.linalg.norm(v0 - cfg.planet.surface_velocity(r0)))
                if v_rel0 > 0.0:
                    tau_d = 2.0 * beta / (rho * v_rel0)
                    ts.append(tau_d / 10.0)
        except Exception:
            pass
    return max(min(ts), 1e-6)


def _rk4_step(f, t: float, y: np.ndarray, dt: float) -> np.ndarray:
    k1 = f(t, y)
    k2 = f(t + 0.5 * dt, y + 0.5 * dt * k1)
    k3 = f(t + 0.5 * dt, y + 0.5 * dt * k2)
    k4 = f(t + dt, y + dt * k3)
    return y + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


def _run_rk4(cfg: SimulationConfig, r0: np.ndarray, v0: np.ndarray, t_end: float, stop_r: Optional[float], stop_active: bool):
    atmo_on = _atmo_on(cfg)
    j2_on = _j2_on(cfg)
    soi = _soi_radius(cfg)
    obj = cfg.obj
    thr = cfg.thrust
    ball_r = obj.radius
    dt = _auto_rk4_dt(cfg, r0, v0, t_end)
    if dt <= 0:
        raise ValueError("rk4_dt pozitif olmalı")
    max_steps = 2_000_000
    if t_end / dt > max_steps:
        raise RuntimeError(
            f"RK4 adım sayısı çok fazla ({t_end/dt:.3g}); rk4_dt büyütün veya DOP853 kullanın"
        )

    def f(t: float, y: np.ndarray) -> np.ndarray:
        r, v = y[0:3], y[3:6]
        a = total_acceleration(cfg.planet, r, v, t, obj, thr, atmosphere_enabled=atmo_on, use_j2=j2_on)
        return np.concatenate([v, a])

    def clearance_of(y: np.ndarray) -> float:
        return _clearance(cfg, y[0:3])

    y = np.concatenate([r0, v0])
    t = 0.0
    ts = [0.0]
    ys = [y.copy()]
    impact_times: List[float] = []
    bounces: List[Dict[str, Any]] = []
    energy_time: Optional[float] = None
    soi_time: Optional[float] = None
    stop_time: Optional[float] = None
    end_reason = "time_end"
    if _energy(cfg, r0, v0) >= 0.0:
        energy_time = 0.0
    if soi is not None and float(np.linalg.norm(r0)) >= soi:
        soi_time = 0.0

    def integrate_to(t_now: float, y_now: np.ndarray, dt_local: float) -> Tuple[float, np.ndarray]:
        """Bir adımı (veya olay kökünü) ilerlet; (t_new, y_new)."""
        y_new = _rk4_step(f, t_now, y_now, dt_local)
        return t_now + dt_local, y_new

    steps = 0
    while t < t_end - 1e-15:
        h = min(dt, t_end - t)
        y_prev = y
        t_prev = t
        y_next = _rk4_step(f, t, y, h)
        # 1) Çarpışma?
        c_prev = clearance_of(y_prev)
        c_next = clearance_of(y_next)
        if c_next <= 0.0 and c_prev > 0.0:
            # kökü bisect et
            lo, hi = 0.0, h
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                ym = _rk4_step(f, t_prev, y_prev, mid)
                if clearance_of(ym) > 0.0:
                    lo = mid
                else:
                    hi = mid
            h_hit = 0.5 * (lo + hi)
            y_hit = _rk4_step(f, t_prev, y_prev, h_hit)
            t_hit = t_prev + h_hit
            impact_times.append(t_hit)
            y_prev_hit = y_hit
            if not cfg.bounce:
                ts.append(t_hit)
                ys.append(y_hit)
                t, y = t_hit, y_hit
                end_reason = "impact"
                break
            r_proj, v_new, binfo = _bounce_update(cfg.planet, y_hit[0:3], y_hit[3:6], obj, cfg.restitution, cfg.friction)
            binfo.update({"time_s": t_hit, "index": len(bounces), "r_impact": r_proj.tolist(), "v_before": y_hit[3:6].tolist(), "v_after": v_new.tolist()})
            bounces.append(binfo)
            y_post = np.concatenate([_nudge_out(cfg, r_proj), v_new])
            ts.append(t_hit)
            ys.append(y_post.copy())
            t, y = t_hit, y_post
            if (not binfo.get("applied", False)) or abs(binfo.get("vn_after", 0.0)) < cfg.rest_tolerance:
                end_reason = "rest" if binfo.get("applied", False) else "impact"
                break
            if len(bounces) >= cfg.max_bounces:
                end_reason = "max_bounces"
                break
            # sekme sonrası aynı adımı tekrar dene (küçük bir adımla)
            continue
        # 2) Enerji sıfır geçişi
        E_prev = _energy(cfg, y_prev[0:3], y_prev[3:6])
        E_next = _energy(cfg, y_next[0:3], y_next[3:6])
        if E_prev < 0.0 <= E_next and energy_time is None:
            frac = (-E_prev) / (E_next - E_prev) if E_next != E_prev else 0.0
            energy_time = t_prev + frac * h
        # 3) SOI geçişi
        if soi is not None:
            r_prev = float(np.linalg.norm(y_prev[0:3]))
            r_next_ = float(np.linalg.norm(y_next[0:3]))
            if r_prev < soi <= r_next_ and soi_time is None:
                frac = (soi - r_prev) / (r_next_ - r_prev) if r_next_ != r_prev else 0.0
                soi_time = t_prev + frac * h
        # 4) stop yarıçapı
        if stop_active and stop_r is not None:
            if float(np.linalg.norm(y_next[0:3])) >= stop_r:
                r_prev = float(np.linalg.norm(y_prev[0:3]))
                r_next_ = float(np.linalg.norm(y_next[0:3]))
                frac = (stop_r - r_prev) / (r_next_ - r_prev) if r_next_ != r_prev else 1.0
                frac = min(max(frac, 0.0), 1.0)
                stop_time = t_prev + frac * h
                t = t_prev + frac * h
                y = y_prev + frac * (y_next - y_prev)
                ts.append(t)
                ys.append(y.copy())
                end_reason = "stop_radius"
                break
        t = t_prev + h
        y = y_next
        ts.append(t)
        ys.append(y.copy())
        steps += 1
        if steps > max_steps:
            raise RuntimeError("RK4 maksimum adım sayısı aşıldı")
    events_out = {
        "impact_times_s": impact_times,
        "impact_time_s": impact_times[0] if impact_times else None,
        "bounces": bounces,
        "bounce_count": len([b for b in bounces if b.get("applied", False)]),
        "energy_zero_time_s": energy_time,
        "soi_crossing_time_s": soi_time,
        "stop_radius_time_s": stop_time,
        "end_reason": end_reason,
        "rk4_dt_s": dt,
        "rk4_steps": len(ts) - 1,
    }
    return np.array(ts), np.vstack(ys), events_out


# --------------------------------------------------------------------------
# Analitik Kepler
# --------------------------------------------------------------------------
def _run_kepler(cfg: SimulationConfig, r0: np.ndarray, v0: np.ndarray, t_end: float, stop_r: Optional[float], stop_active: bool):
    if not _is_pure_kepler(cfg):
        raise ValueError("Analitik Kepler yalnızca saf iki-cisim (J2/sürükleme/sürekli itki yok) için geçerli")
    mu = cfg.planet.mu
    els = orbit_elements(r0, v0, mu=mu)
    if els.radial:
        raise ValueError("Radyal yörünge için analitik Kepler desteklenmiyor")
    n = max(int(cfg.n_samples), 10)
    ts = np.linspace(0.0, t_end, n)
    rs, vs = propagate_kepler_times(r0, v0, mu, ts)
    # Çarpışma tespiti (clearance işareti) ve ilk çarpma zamanı
    clearances = np.array([_clearance(cfg, rs[i]) for i in range(n)])
    impact_times: List[float] = []
    end_reason = "time_end"
    if np.any(clearances[1:] <= 0.0):
        idx = int(np.argmax(clearances[1:] <= 0.0)) + 1
        # bisection on t
        lo, hi = ts[idx - 1], ts[idx]
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            r_m, _, _ = propagate_kepler(r0, v0, mu, mid)
            if _clearance(cfg, r_m) > 0.0:
                lo = mid
            else:
                hi = mid
        t_hit = 0.5 * (lo + hi)
        impact_times.append(t_hit)
        end_reason = "impact"
        if not cfg.bounce:
            # örneklemeyi çarpma zamanına kadar kes
            keep = ts < t_hit
            ts = np.concatenate([ts[keep], [t_hit]])
            r_hit, v_hit, _ = propagate_kepler(r0, v0, mu, t_hit)
            rs = np.vstack([rs[keep], r_hit])
            vs = np.vstack([vs[keep], v_hit])
        else:
            # sekme analitik modda desteklenmiyor
            raise ValueError("Sekme (bounce) analitik Kepler modunda desteklenmiyor; dop853/rk4 kullanın")
    # SOI / stop geçişi: örneklemden ilk geçiş zamanı (enterpolasyon)
    soi = _soi_radius(cfg)
    soi_time = None
    r_norms = np.linalg.norm(rs, axis=1)
    if soi is not None:
        if r_norms[0] >= soi:
            soi_time = 0.0
        else:
            idxs = np.where(r_norms >= soi)[0]
            if len(idxs) > 0:
                i1 = int(idxs[0])
                # doğrusal interpolasyon (yeterli; ayrıca kesin kök bulunabilir)
                r_prev, r_here = r_norms[i1 - 1], r_norms[i1]
                frac = (soi - r_prev) / (r_here - r_prev) if r_here != r_prev else 0.0
                soi_time = float(ts[i1 - 1] + frac * (ts[i1] - ts[i1 - 1]))
    stop_time = None
    if stop_active and stop_r is not None:
        if r_norms[0] >= stop_r:
            stop_time = 0.0
        else:
            idxs = np.where(r_norms >= stop_r)[0]
            if len(idxs) > 0:
                i1 = int(idxs[0])
                stop_time = float(ts[i1 - 1] + (stop_r - r_norms[i1 - 1]) / (r_norms[i1] - r_norms[i1 - 1]) * (ts[i1] - ts[i1 - 1]))
                # kes
                ts = ts[:i1]
                rs = rs[:i1]
                vs = vs[:i1]
                end_reason = "stop_radius"
    energy_time = 0.0 if els.energy >= 0.0 else None
    events_out = {
        "impact_times_s": impact_times,
        "impact_time_s": impact_times[0] if impact_times else None,
        "bounces": [],
        "bounce_count": 0,
        "energy_zero_time_s": energy_time,
        "soi_crossing_time_s": soi_time,
        "stop_radius_time_s": stop_time,
        "end_reason": end_reason,
    }
    y = np.hstack([rs, vs])
    return ts, y, events_out


# --------------------------------------------------------------------------
# Ana giriş / public API
# --------------------------------------------------------------------------
def _status_from(cfg: SimulationConfig, events: Dict[str, Any], final_elements: OrbitElements, end_reason: str, t_end: float) -> str:
    if end_reason == "impact":
        return "impact"
    if end_reason == "rest":
        return "rest"
    # "Kaçtı" etiketi enerji kriterine (epsilon >= 0) ve çarpışma olmamasına bağlıdır.
    # SOI geçişi ayrı bir olaydır (escape_definitions.soi); bağlı bir yörünge keyfi bir
    # SOI yarıçapını geçse bile "escaped" sayılmaz (status "orbiting" kalır).
    if final_elements.escapes_energy or not final_elements.bound:
        return "escaped"
    clears = orbit_clears_surface(final_elements, cfg.planet, cfg.obj.radius)
    if clears is False:
        return "suborbital"
    return "orbiting"


def _config_summary(cfg: SimulationConfig, method: str, stop_r: Optional[float], stop_active: bool, t_end_used: float, duration_note: str) -> Dict[str, Any]:
    atmo = _atmo_on(cfg)
    j2 = _j2_on(cfg)
    thr = cfg.thrust
    thr_d: Optional[Dict[str, Any]] = None
    if thr is not None:
        thr_d = asdict(thr)
        if thr.mode == "constant":
            thr_d["burn_duration_s"] = thr.burn_duration()
            thr_d["mass_flow_kg_s"] = thr.mass_flow
            thr_d["exhaust_velocity_m_s"] = thr.exhaust_velocity
            thr_d["ideal_delta_v_rocket_eq_m_s"] = (
                thr.exhaust_velocity * math.log((cfg.obj.mass + thr.propellant_mass_kg) / cfg.obj.mass)
                if thr.propellant_mass_kg > 0
                else 0.0
            )
    return {
        "method": method,
        "planet": cfg.planet.summary(),
        "launch": asdict(cfg.launch),
        "object": asdict(cfg.obj),
        "thrust": thr_d,
        "bounce": {"enabled": cfg.bounce, "restitution": cfg.restitution, "friction": cfg.friction},
        "atmosphere_enabled": atmo,
        "use_j2": j2,
        "soi_radius_m": _soi_radius(cfg),
        "stop_radius_m": stop_r,
        "stop_active": stop_active,
        "duration_s": t_end_used,
        "duration_note": duration_note,
        "revolutions_requested": cfg.revolutions,
        "tolerances": {"rtol": cfg.rtol, "atol_pos": cfg.atol_pos, "atol_vel": cfg.atol_vel, "max_step": cfg.max_step, "rk4_dt": cfg.rk4_dt},
    }


def run_simulation(cfg: SimulationConfig) -> SimulationResult:
    """Tek bir yöntemle simülasyon çalıştır (cfg.method)."""
    method = cfg.method
    if method == "all":
        return run_all(cfg)
    r0, v0, meta = _prepare_initial(cfg)
    stop_r, stop_active, t_end, dur_note = _auto_stop_and_duration(cfg, r0, v0)
    mu = cfg.planet.mu
    init_els = orbit_elements(r0, v0, mu=mu, planet=cfg.planet if _j2_on(cfg) else None)
    if method == "dop853":
        t_arr, y_arr, events = _run_dop853(cfg, r0, v0, t_end, stop_r, stop_active)
    elif method == "rk4":
        t_arr, y_arr, events = _run_rk4(cfg, r0, v0, t_end, stop_r, stop_active)
    elif method == "kepler":
        t_arr, y_arr, events = _run_kepler(cfg, r0, v0, t_end, stop_r, stop_active)
    else:
        raise ValueError(method)
    samples = _build_samples(cfg, t_arr, y_arr)
    final_els = orbit_elements(y_arr[-1, 0:3], y_arr[-1, 3:6], mu=mu, planet=cfg.planet if _j2_on(cfg) else None)
    diag = _diagnostics(cfg, samples)
    status = _status_from(cfg, events, final_els, events.get("end_reason", "time_end"), t_end)
    soi = _soi_radius(cfg)
    esc_defs = {
        "energy_threshold": {
            "definition": "v >= v_esc  <=>  specific_energy >= 0 (Phi(inf)=0)",
            "reached": events.get("energy_zero_time_s") is not None,
            "time_s": events.get("energy_zero_time_s"),
            "initial_energy_J_kg": init_els.energy,
        },
        "soi": {
            "definition": "r >= SOI radius (kullanici/preset tanimli)",
            "configured_radius_m": soi,
            "crossed": events.get("soi_crossing_time_s") is not None,
            "time_s": events.get("soi_crossing_time_s"),
        },
    }
    multi = _revolution_info(init_els, float(samples["t"][-1]))
    multi["approximate_for_perturbed"] = not _is_pure_kepler(cfg)
    result = SimulationResult(
        method=method,
        status=status,
        initial_state={"r0_m": r0.tolist(), "v0_m_s": v0.tolist(), "meta": meta},
        planet_summary=cfg.planet.summary(),
        config_summary=_config_summary(cfg, method, stop_r, stop_active, t_end, dur_note),
        initial_elements=init_els.to_dict(),
        final_elements=final_els.to_dict(),
        escape_definitions=esc_defs,
        events=events,
        diagnostics=diag,
        multi_revolution=multi,
        samples=samples,
        comparisons=None,
        messages=[],
    )
    return result


def _interp_comparison(t_ref: np.ndarray, r_ref: np.ndarray, v_ref: np.ndarray, t_cmp: np.ndarray, r_cmp: np.ndarray, v_cmp: np.ndarray) -> Dict[str, Any]:
    """İki çözümü ortak zaman ızgarasında karşılaştır (lineer enterpolasyon)."""
    t_min = max(float(t_ref[0]), float(t_cmp[0]))
    t_max = min(float(t_ref[-1]), float(t_cmp[-1]))
    if t_max <= t_min:
        return {"common_interval_s": [t_min, t_max], "note": "ortak zaman aralığı yok"}
    # referans ızgarayı kullan, cmp'yi enterpole et
    mask = (t_ref >= t_min) & (t_ref <= t_max)
    ts = t_ref[mask]
    rr = r_ref[mask]
    vv = v_ref[mask]
    if len(ts) > 4000:
        idx = np.linspace(0, len(ts) - 1, 4000).astype(int)
        ts, rr, vv = ts[idx], rr[idx], vv[idx]
    rc = np.column_stack([np.interp(ts, t_cmp, r_cmp[:, k]) for k in range(3)])
    vc = np.column_stack([np.interp(ts, t_cmp, v_cmp[:, k]) for k in range(3)])
    dr = np.linalg.norm(rc - rr, axis=1)
    dv = np.linalg.norm(vc - vv, axis=1)
    r_scale = max(float(np.mean(np.linalg.norm(rr, axis=1))), 1.0)
    v_scale = max(float(np.mean(np.linalg.norm(vv, axis=1))), 1e-9)
    return {
        "common_interval_s": [t_min, t_max],
        "n_points": int(len(ts)),
        "position_max_abs_diff_m": float(np.max(dr)),
        "position_rms_diff_m": float(np.sqrt(np.mean(dr**2))),
        "position_max_rel_diff": float(np.max(dr) / r_scale),
        "velocity_max_abs_diff_m_s": float(np.max(dv)),
        "velocity_rms_diff_m_s": float(np.sqrt(np.mean(dv**2))),
        "velocity_max_rel_diff": float(np.max(dv) / v_scale),
        "final_position_diff_m": float(dr[-1]),
        "final_velocity_diff_m_s": float(dv[-1]),
    }


def _run_numeric_as_samples(cfg: SimulationConfig, method: str, r0, v0, t_end, stop_r, stop_active):
    if method == "dop853":
        t, y, ev = _run_dop853(cfg, r0, v0, t_end, stop_r, stop_active)
    else:
        t, y, ev = _run_rk4(cfg, r0, v0, t_end, stop_r, stop_active)
    return t, y, ev


def run_all(cfg: SimulationConfig) -> SimulationResult:
    """DOP853 + RK4 + (mümkünse) analitik Kepler; karşılaştırma raporu ile."""
    # 1) DOP853 ana sonuç
    base_cfg = SimulationConfig(**{**cfg.__dict__, "method": "dop853"})
    res = run_simulation(base_cfg)
    r0 = np.array(res.initial_state["r0_m"], dtype=float)
    v0 = np.array(res.initial_state["v0_m_s"], dtype=float)
    stop_r, stop_active, t_end, dur_note = _auto_stop_and_duration(cfg, r0, v0)
    comps: Dict[str, Any] = {}
    messages: List[str] = []
    t_num = res.samples["t"]
    r_num = res.samples["r"]
    v_num = res.samples["v"]

    # 2) RK4
    try:
        t_rk, y_rk, ev_rk = _run_rk4(cfg, r0, v0, t_end, stop_r, stop_active)
        comps["rk4_vs_dop853"] = _interp_comparison(t_num, r_num, v_num, t_rk, y_rk[:, 0:3], y_rk[:, 3:6])
        comps["rk4_vs_dop853"]["rk4_dt_s"] = ev_rk.get("rk4_dt_s")
        comps["rk4_vs_dop853"]["rk4_steps"] = ev_rk.get("rk4_steps")
        comps["rk4_vs_dop853"]["rk4_end_reason"] = ev_rk.get("end_reason")
    except Exception as exc:  # pragma: no cover
        comps["rk4_vs_dop853"] = {"skipped": True, "reason": str(exc)}
        messages.append(f"RK4 karşılaştırması atlandı: {exc}")

    # 3) Analitik Kepler
    if _is_pure_kepler(cfg) and not cfg.bounce:
        try:
            t_k, y_k, ev_k = _run_kepler(cfg, r0, v0, t_end, stop_r, stop_active)
            comps["kepler_vs_dop853"] = _interp_comparison(t_k, y_k[:, 0:3], y_k[:, 3:6], t_num, r_num, v_num)
            comps["kepler_vs_dop853"]["kepler_end_reason"] = ev_k.get("end_reason")
            comps["kepler_vs_dop853"]["kepler_impact_time_s"] = ev_k.get("impact_time_s")
            # RK4 vs Kepler
            if "rk4_vs_dop853" in comps and "skipped" not in comps["rk4_vs_dop853"]:
                comps["rk4_vs_kepler"] = _interp_comparison(t_k, y_k[:, 0:3], y_k[:, 3:6], t_rk, y_rk[:, 0:3], y_rk[:, 3:6])
        except Exception as exc:  # pragma: no cover
            comps["kepler_vs_dop853"] = {"skipped": True, "reason": str(exc)}
            messages.append(f"Analitik Kepler karşılaştırması atlandı: {exc}")
    else:
        comps["kepler_vs_dop853"] = {
            "skipped": True,
            "reason": "Pertürbasyon (J2 / atmosfer / sürekli itki / sekme) aktifken analitik Kepler geçerli değildir.",
        }
        messages.append("Analitik Kepler karşılaştırması: pertürbasyonlar nedeniyle atlandı.")
    res.method = "all"
    res.comparisons = comps
    res.messages = messages
    res.config_summary["method"] = "all"
    return res


def compare_truth_kepler(res_sim: SimulationResult, planet: Planet) -> Dict[str, Any]:
    """Bir simülasyon sonucunu aynı başlangıç koşullarıyla analitik Kepler'e karşı kıyasla."""
    r0 = np.array(res_sim.initial_state["r0_m"], dtype=float)
    v0 = np.array(res_sim.initial_state["v0_m_s"], dtype=float)
    t = res_sim.samples["t"]
    rs, vs = propagate_kepler_times(r0, v0, planet.mu, t)
    return _interp_comparison(t, rs, vs, t, res_sim.samples["r"], res_sim.samples["v"])
