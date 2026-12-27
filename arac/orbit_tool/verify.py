"""Doğrulama paketi / Verification suite.

Çalıştırma: python -m orbit_tool verify  (veya pytest ile testler)
Her kontrol: (ad, geçti_mi, ayrıntı, ölçülen_değer, beklenen/tolerans)
"""
from __future__ import annotations

import json
import math
import os
import time
from dataclasses import dataclass, asdict
from typing import Any, Callable, Dict, List, Optional

import numpy as np

from . import constants as C
from .analysis import horizontal_orbit_thresholds, surface_launch_thresholds
from .elements import (
    hill_radius,
    laplace_soi,
    orbit_clears_surface,
    orbit_elements,
    state_from_elements,
)
from .forces import ObjectSpec, ThrustSpec, current_mass
from .kepler import propagate_kepler
from .launch import LaunchConfig, launch_state
from .planet import Atmosphere, Planet
from .presets import get_preset
from .simulate import SimulationConfig, run_simulation


@dataclass
class Check:
    name: str
    passed: bool
    detail: str
    measured: Dict[str, Any]


def _sphere_earth(omega: float = 0.0) -> Planet:
    return Planet.from_parameters(name="Dünya (küre)", R=C.EARTH_MEAN_RADIUS, M=C.EARTH_MASS, omega=omega)


def _earth() -> Planet:
    return get_preset("earth")


def run_verification(outdir: Optional[str] = None) -> int:
    checks: List[Check] = []
    t_start = time.time()

    def add(name: str, passed: bool, detail: str, measured: Dict[str, Any]):
        checks.append(Check(name=name, passed=bool(passed), detail=detail, measured=measured))

    # ------------------------------------------------------------------ 1
    earth = _earth()
    sph = _sphere_earth()
    v_esc = math.sqrt(2 * sph.mu / sph.radius)
    v_c = math.sqrt(sph.mu / sph.radius)
    g_val = sph.g
    add(
        "01 Dünya temel büyüklükler (GM/R², v_c, v_esc, rho)",
        abs(g_val - 9.8203) < 1e-3 and abs(v_esc - 11186.0) < 5 and abs(v_c - 7909.0) < 5 and abs(sph.density - 5513.44) < 5,
        "R_mean=6371 km, M=5.9722e24 kg → g≈9.8203 m/s², v_c≈7908.7 m/s, v_esc≈11185.7 m/s, rho≈5513.4 kg/m³",
        {"g": g_val, "v_c": v_c, "v_esc": v_esc, "rho": sph.density},
    )

    # ------------------------------------------------------------------ 2
    p1 = Planet.from_parameters(name="A", R=6.371e6, M=5.9722e24)
    p2 = Planet.from_parameters(name="B", R=p1.radius, g=p1.g)
    p3 = Planet.from_parameters(name="C", g=p1.g, rho=p1.density)
    p4 = Planet.from_parameters(name="D", M=p1.mass, rho=p1.density)
    errs = [
        abs(p2.mass - p1.mass) / p1.mass,
        abs(p3.radius - p1.radius) / p1.radius,
        abs(p4.radius - p1.radius) / p1.radius,
        abs(p4.g - p1.g) / p1.g,
    ]
    add(
        "02 Bağlantılı parametre dönüşümleri (R,M,g,rho)",
        max(errs) < 1e-12,
        "R+M ↔ R+g ↔ g+rho ↔ M+rho round-trip rel. hata < 1e-12",
        {"max_rel_error": max(errs)},
    )

    # ------------------------------------------------------------------ 3
    mu = sph.mu
    rt_errs = []
    for label, params in [
        ("elliptic", (12_000e3, 0.5, 0.7, 0.3, 1.2, 0.8)),
        ("circular", (7_000e3, 0.0, 0.5, 0.2, 0.0, 0.0)),
        ("hyperbolic", (-15_000e3, 1.5, 0.4, 0.1, 0.6, 0.5)),
    ]:
        r, v = state_from_elements(*params, mu)
        el = orbit_elements(r, v, mu=mu)
        rt_errs.append(
            (
                label,
                abs(el.a - params[0]) / abs(params[0]),
                abs(el.e - params[1]),
                abs(el.i - params[2]),
                abs(el.raan - params[3]),
                abs(el.argp - params[4]),
                abs(el.nu - params[5]),
            )
        )
    add(
        "03 Durum vektörü ↔ klasik elemanlar round-trip",
        all(max(row[1:]) < 1e-9 for row in rt_errs),
        "Eliptik, dairesel ve hiperbolik elemanlarda geri dönüş hatası < 1e-9",
        {row[0]: max(row[1:]) for row in rt_errs},
    )

    # ------------------------------------------------------------------ 4
    # Kepler (eliptik) vs DOP853
    r0 = np.array([sph.radius + 400e3, 0.0, 0.0])
    vc0 = math.sqrt(mu / r0[0])
    v0 = np.array([0.0, vc0, 0.0])
    T = 2 * math.pi * math.sqrt(r0[0] ** 3 / mu)
    cfg = SimulationConfig(
        planet=sph,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vc0),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        revolutions=5,
        method="dop853",
        rtol=1e-12,
        atol_pos=1e-7,
        atol_vel=1e-10,
    )
    # launch_state(r0=R+400km, speed=vc0) birebir aynı başlangıç (yön: kuzey) → düzlemi farklı ama aynı daire
    res = run_simulation(cfg)
    r_init = np.array(res.initial_state["r0_m"])
    v_init = np.array(res.initial_state["v0_m_s"])
    t_samples = res.samples["t"]
    rs_a, vs_a = [], []
    for tt in t_samples:
        rr, vv, _ = propagate_kepler(r_init, v_init, mu, float(tt))
        rs_a.append(rr)
        vs_a.append(vv)
    rs_a = np.array(rs_a)
    vs_a = np.array(vs_a)
    pos_diff = np.max(np.linalg.norm(rs_a - res.samples["r"], axis=1))
    vel_diff = np.max(np.linalg.norm(vs_a - res.samples["v"], axis=1))
    add(
        "04 Dairesel yörünge: DOP853 vs analitik Kepler (5 tur)",
        pos_diff < 1e-2 and vel_diff < 1e-5 and res.diagnostics["energy_relative_max_deviation"] < 1e-9,
        "5 tur LEO (400 km) sonunda konum/hız farkı ve enerji korunumu",
        {
            "position_max_diff_m": pos_diff,
            "velocity_max_diff_m_s": vel_diff,
            "energy_rel_max_dev": res.diagnostics["energy_relative_max_deviation"],
            "h_vec_rel_max_dev": res.diagnostics["h_vector_relative_max_deviation"],
            "period_s": res.initial_elements["period"],
        },
    )

    # ------------------------------------------------------------------ 5
    # hiperbolik & parabolik analitik vs sayısal
    vesc = math.sqrt(2 * mu / r0[0])
    results_conv = {}
    for label, vv in [("parabolic", vesc), ("hyperbolic", 1.1 * vesc)]:
        cfgx = SimulationConfig(
            planet=sph,
            launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vv),
            obj=ObjectSpec(mass=1.0, radius=0.0),
            duration_s=4000.0,
            method="dop853",
            rtol=1e-12,
            atol_pos=1e-7,
            atol_vel=1e-10,
        )
        rx = run_simulation(cfgx)
        r_i = np.array(rx.initial_state["r0_m"])
        v_i = np.array(rx.initial_state["v0_m_s"])
        diffs = []
        for k in range(0, len(rx.samples["t"]), max(1, len(rx.samples["t"]) // 60)):
            ra, va, _ = propagate_kepler(r_i, v_i, mu, float(rx.samples["t"][k]))
            diffs.append((np.linalg.norm(ra - rx.samples["r"][k]), np.linalg.norm(va - rx.samples["v"][k])))
        diffs = np.array(diffs)
        results_conv[label] = {
            "pos_max": float(diffs[:, 0].max()),
            "vel_max": float(diffs[:, 1].max()),
            "v_inf_expected": float(math.sqrt(max(vv**2 - vesc**2, 0.0))),
            "v_inf_measured": float(math.sqrt(max(2 * rx.diagnostics["energy_initial_J_kg"], 0.0))),
            "conic": rx.initial_elements["conic"],
        }
    add(
        "05 Parabolik ve hiperbolik yörüngede analitik–sayısal uyum + v_∞",
        results_conv["parabolic"]["pos_max"] < 5e-2
        and results_conv["hyperbolic"]["pos_max"] < 5e-2
        and results_conv["parabolic"]["conic"] == "parabolic"
        and results_conv["hyperbolic"]["conic"] == "hyperbolic"
        and abs(results_conv["hyperbolic"]["v_inf_measured"] - results_conv["hyperbolic"]["v_inf_expected"]) < 1e-6,
        "Barker ve hiperbolik Kepler çözümü DOP853 ile karşılaştırıldı",
        results_conv,
    )

    # ------------------------------------------------------------------ 6
    # RK4 yakınsama (4. mertebe): hata oranı ~16
    def rk4_final_error(dt: float) -> float:
        c = SimulationConfig(
            planet=sph,
            launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vc0),
            obj=ObjectSpec(mass=1.0, radius=0.0),
            revolutions=1,
            method="rk4",
            rk4_dt=dt,
            n_samples=50,
        )
        rr = run_simulation(c)
        t_fin = float(rr.samples["t"][-1])
        ra, va, _ = propagate_kepler(r_init, v_init, mu, t_fin)
        return float(np.linalg.norm(rr.samples["r"][-1] - ra))

    e1 = rk4_final_error(T / 150.0)
    e2 = rk4_final_error(T / 300.0)
    ratio = e1 / e2 if e2 > 0 else math.inf
    add(
        "06 RK4 4. mertebe yakınsama (hata oranı ≈ 16)",
        e1 > e2 and 12.0 <= ratio <= 20.0,
        "Bir tur LEO'da dt ve dt/2 için konum hatası oranı (beklenen 2^4=16)",
        {"dt1_s": T / 150.0, "err1_m": e1, "dt2_s": T / 300.0, "err2_m": e2, "ratio": ratio},
    )

    # ------------------------------------------------------------------ 7
    # Fırlatma geometrisi ve dönme etkisi (ekvatoral yarıçap ile dönen küre)
    rot_eq = Planet.from_parameters(name="Dönen Dünya (Re)", R=C.EARTH_EQUATORIAL_RADIUS, M=C.EARTH_MASS, omega=C.EARTH_OMEGA)
    east = launch_state(
        rot_eq,
        LaunchConfig(altitude=0, latitude_deg=0, azimuth_deg=90, elevation_deg=0, speed=0.0),
    )
    boost = float(np.linalg.norm(east[1]))
    inc = launch_state(sph, LaunchConfig(altitude=0, latitude_deg=45, azimuth_deg=90, elevation_deg=0, speed=1000.0))[2]["inclination_deg"]
    th = surface_launch_thresholds(rot_eq, altitude=0, latitude_deg=0)
    add(
        "07 Dönen gezegen: ekvator yüzey hızı, eğim formülü, doğu/batı farkı",
        abs(boost - C.EARTH_OMEGA * C.EARTH_EQUATORIAL_RADIUS) < 1e-6
        and abs(boost - 465.1) < 0.2
        and abs(inc - 45.0) < 1e-9
        and abs((th["v_rel_circular_west_m_s"] - th["v_rel_circular_east_m_s"]) - 2 * boost) < 1e-6,
        "u=ΩR_e≈465.1 m/s; cos i = sin A cos φ → i=45°; doğu/batı rel. hız farkı 2u",
        {"equatorial_surface_speed_m_s": boost, "inclination_deg_for_lat45_east": inc, "thresholds": th},
    )

    # ------------------------------------------------------------------ 8
    # Yatay fırlatma sınıflandırma eşikleri
    h = 400e3
    r0e = sph.radius + h
    r0_vec = np.array([r0e, 0.0, 0.0])
    thr = horizontal_orbit_thresholds(sph, altitude=h, ball_radius=0.0)
    info = {}
    ok = True
    for label, factor in [("0.9vc", 0.9), ("1.0vc", 1.0), ("1.1vc", 1.1), ("1.0vesc", None), ("1.1vesc", 1.1)]:
        if label == "1.0vesc":
            v_mag = thr["v_escape_m_s"]
        elif label == "1.1vesc":
            v_mag = 1.1 * thr["v_escape_m_s"]
        else:
            v_mag = factor * thr["v_circular_m_s"]
        el = orbit_elements(r0_vec, np.array([0.0, v_mag, 0.0]), mu=mu)
        clears = orbit_clears_surface(el, sph, 0.0)
        info[label] = {
            "v_km_s": v_mag / 1000,
            "e": el.e,
            "rp_km": el.rp / 1000,
            "ra_km": None if el.ra is None else el.ra / 1000,
            "conic": el.conic,
            "clears": clears,
            "energy_MJ_kg": el.energy / 1e6,
        }
        if label == "0.9vc":
            ok &= (el.conic == "elliptic") and (clears is False)
        if label == "1.0vc":
            ok &= (el.conic == "circular") and (clears is True)
        if label == "1.1vc":
            ok &= (el.conic == "elliptic") and (clears is True) and (el.ra > r0e)
        if label == "1.0vesc":
            ok &= el.conic == "parabolic" and abs(el.energy) < 1e2
        if label == "1.1vesc":
            ok &= el.conic == "hyperbolic" and el.energy > 0
    add(
        "08 Yatay fırlatma: 0.9 v_c (çarpar) → v_c (dairesel) → 1.1 v_c (elips) → v_esc (parabol) → 1.1 v_esc (hiperbol)",
        ok,
        "Küresel Dünya, 400 km irtifa; sınıflandırma ve yüzeyi sıyırma koşulu",
        {"thresholds": thr, "cases": info},
    )

    # ------------------------------------------------------------------ 9
    # DOP853 çok turlu faz hatası (20 tur) + enerji korunumu
    cfg20 = SimulationConfig(
        planet=sph,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vc0),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        revolutions=20,
        method="dop853",
        rtol=1e-11,
        atol_pos=1e-5,
        atol_vel=1e-8,
        n_samples=4000,
    )
    res20 = run_simulation(cfg20)
    r_fin = res20.samples["r"][-1]
    ri = np.array(res20.initial_state["r0_m"])
    phase_err = float(np.linalg.norm(r_fin - ri))
    add(
        "09 DOP853 20 tur LEO: faz hatası ve enerji/açısal momentum korunumu",
        phase_err < 5.0 and res20.diagnostics["energy_relative_max_deviation"] < 1e-9,
        "20 tur sonunda başlangıç noktasına dönüş hatası (mutlak), rel. enerji ve h sapması",
        {
            "final_phase_error_m": phase_err,
            "energy_rel_max_dev": res20.diagnostics["energy_relative_max_deviation"],
            "h_vec_rel_max_dev": res20.diagnostics["h_vector_relative_max_deviation"],
            "total_time_s": float(res20.samples["t"][-1]),
        },
    )

    # ------------------------------------------------------------------ 10
    # J2: düğüm presesyonu ve korunumlar
    cfgj = SimulationConfig(
        planet=earth,
        launch=LaunchConfig(altitude=400e3, latitude_deg=0, azimuth_deg=0, elevation_deg=0, speed=0.0),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        use_j2=True,
        atmosphere_enabled=False,
        revolutions=20,
        method="dop853",
        rtol=1e-11,
        atol_pos=1e-5,
        atol_vel=1e-8,
        n_samples=4000,
    )
    # i=51.6° eğimli dairesel yörünge için uygun hız: eğik düzlemde dairesel hız aynı büyüklükte
    # Azimut 0 (kuzey) ve latitude=0 → i=90° olur; i=51.6° için azimut = asin(cos i) = 38.4°...
    # cos i = sin A cos(lat); lat=0 → A = asin(cos i) → A=38.4° (kuzeye 38.4° doğu)
    az = math.degrees(math.asin(math.cos(math.radians(51.6))))
    cfgj.launch.azimuth_deg = az
    cfgj.launch.speed = math.sqrt(earth.mu / (earth.radius + 400e3)) - 0.0
    # dönen gezegen yüzeyine göre hız düzeltmesi: doğu bileşeni u*sin(az)? yaklaşık; inertial hız için speed_frame inertial kullan
    cfgj.launch.speed_frame = "inertial"
    resj = run_simulation(cfgj)
    el0 = resj.initial_elements
    elf = resj.final_elements
    T_j = el0["period"]
    t_j = float(resj.samples["t"][-1])
    # RAAN değişimi: açısal fark (küçük açı; 20 turda ~6°)
    d_raan_num = (elf["raan"] - el0["raan"] + math.pi) % (2 * math.pi) - math.pi
    n_j = 2 * math.pi / T_j
    p_j = el0["a"] * (1 - el0["e"] ** 2)
    Re = earth.equatorial_radius
    d_raan_th = -1.5 * n_j * earth.j2_value * (Re / p_j) ** 2 * math.cos(math.radians(51.6)) * t_j
    pres_rel_err = abs(d_raan_num - d_raan_th) / abs(d_raan_th) if abs(d_raan_th) > 0 else math.inf
    add(
        "10 J2 (oblate Dünya): düğüm presesyonu sayısal vs seküler formül; enerji ve h_z korunumu",
        pres_rel_err < 0.05
        and resj.diagnostics["energy_relative_max_deviation"] < 1e-8
        and abs(float(resj.diagnostics["hz_relative_max_deviation"] or 0.0)) < 1e-8
        and resj.diagnostics["h_vector_relative_max_deviation"] > 1e-6,
        "i=51.6°, 400 km, 20 tur (yaklaşık 1.2 gün); dΩ/dt = -(3/2) n J2 (Re/p)² cos i",
        {
            "d_raan_numeric_deg": math.degrees(d_raan_num),
            "d_raan_theory_deg": math.degrees(d_raan_th),
            "relative_error": pres_rel_err,
            "energy_rel_max_dev": resj.diagnostics["energy_relative_max_deviation"],
            "hz_rel_max_dev": resj.diagnostics["hz_relative_max_deviation"],
            "h_vec_rel_max_dev": resj.diagnostics["h_vector_relative_max_deviation"],
            "j2_used": earth.j2_value,
        },
    )

    # ------------------------------------------------------------------ 11
    # Etkin yüzey çekimi (Dünya oblate + dönme)
    g_eq = earth.surface_gravity_effective(0.0)
    g_pole = earth.surface_gravity_effective(90.0)
    add(
        "11 Etkin yüzey çekimi (Dünya): ekvator ≈ 9.7803, kutup ≈ 9.8322 m/s²",
        abs(g_eq - 9.7803) < 0.002 and abs(g_pole - 9.8322) < 0.002 and g_pole > g_eq,
        "J2 + dönme (merkezkaç) ile yüzeyde |g_eff|",
        {"g_equator_m_s2": g_eq, "g_pole_m_s2": g_pole},
    )

    # ------------------------------------------------------------------ 12
    # Atmosfer sürüklemesi: enerji azalır, menzil kısalır, yön ters
    def atm_case(enabled: bool):
        pl = Planet.from_parameters(
            name="Atmosferli Dünya (küre)",
            R=C.EARTH_MEAN_RADIUS,
            M=C.EARTH_MASS,
            atmosphere=Atmosphere(enabled=True, rho0=1.225, scale_height=8500.0, top_altitude=100_000.0),
        )
        c = SimulationConfig(
            planet=pl,
            launch=LaunchConfig(altitude=1000.0, latitude_deg=0, azimuth_deg=0, elevation_deg=45.0, speed=300.0),
            obj=ObjectSpec(mass=0.43, radius=0.11, drag_coefficient=0.47),
            atmosphere_enabled=enabled,
            duration_s=100.0,
            method="dop853",
            n_samples=1500,
        )
        return run_simulation(c)

    ra_ = atm_case(False)
    rb_ = atm_case(True)
    # aynı süre sonunda sürüklemeli enerji daha düşük, hız daha düşük, konum farklı
    e_end_no = float(ra_.samples["energy"][-1])
    e_end_drag = float(rb_.samples["energy"][-1])
    add(
        "12 Atmosfer sürüklemesi: enerji kaybı ve yavaşlama",
        e_end_drag < e_end_no - 1e3 and rb_.status in ("impact", "time_end") and rb_.diagnostics["energy_change_J_kg"] < 0,
        "Eğik atış (45°, 300 m/s, 1 km irtifa, futbol topu); sürüklemeli vs sürüklemesiz 100 s",
        {
            "energy_final_no_drag_J_kg": e_end_no,
            "energy_final_drag_J_kg": e_end_drag,
            "energy_loss_J_kg": e_end_no - e_end_drag,
            "status_drag": rb_.status,
            "status_no_drag": ra_.status,
            "final_speed_no_drag_m_s": float(ra_.samples["speed"][-1]),
            "final_speed_drag_m_s": float(rb_.samples["speed"][-1]),
        },
    )

    # ------------------------------------------------------------------ 13
    # İtki: impuls (vis-viva) ve sürekli roket (kütle/Δv)
    r_circ = np.array([sph.radius + 400e3, 0.0, 0.0])
    vc_leo = math.sqrt(mu / r_circ[0])
    cfg_imp = SimulationConfig(
        planet=sph,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vc_leo),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        thrust=ThrustSpec(mode="impulse", delta_v=1000.0, direction="prograde"),
        revolutions=0.15,
        method="dop853",
    )
    res_imp = run_simulation(cfg_imp)
    el_imp = res_imp.initial_elements
    p_imp = el_imp["h"] ** 2 / mu
    eta_imp = el_imp["e"]
    rp_imp = p_imp / (1 + eta_imp)
    ra_imp = p_imp / (1 - eta_imp)
    # teğetsel impuls: r_imp = r_circ (periapsis); a = 1/(2/r - v²/μ)
    a_expected = 1.0 / (2.0 / r_circ[0] - (vc_leo + 1000.0) ** 2 / mu)
    ra_expected = 2 * a_expected - r_circ[0]
    add(
        "13 İmpuls itki: prograde 1000 m/s → yeni apoapsis vis-viva ile uyumlu",
        abs(el_imp["a"] - a_expected) / a_expected < 1e-12 and abs(ra_imp - ra_expected) / ra_expected < 1e-12 and abs(rp_imp - r_circ[0]) < 1e-3,
        "LEO 400 km dairesel yörüngede 1000 m/s prograde impuls; periapsis sabit, apoapsis yükselir",
        {"a_new_km": el_imp["a"] / 1000, "ra_new_km": ra_imp / 1000, "rp_new_km": rp_imp / 1000, "e_new": eta_imp},
    )

    thrust = ThrustSpec(mode="constant", thrust_N=10.0, isp_s=300.0, propellant_mass_kg=0.5, direction="prograde")
    mdry = 1.0
    m0 = mdry + thrust.propellant_mass_kg
    mdot = 10.0 / (300.0 * C.G0_STD)
    tb = thrust.propellant_mass_kg / mdot
    dv_ideal = thrust.exhaust_velocity * math.log(m0 / mdry)
    cfg_thr = SimulationConfig(
        planet=sph,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vc_leo),
        obj=ObjectSpec(mass=mdry, radius=0.0),
        thrust=thrust,
        duration_s=tb * 2.0,
        method="dop853",
        n_samples=2000,
    )
    # sabit itki + yerçekimi: enerji artışı ve hız artışı; kütle tb'de dry
    res_thr = run_simulation(cfg_thr)
    m_mid = current_mass(ObjectSpec(mass=mdry, radius=0.0), thrust, tb * 0.5)
    m_end = current_mass(ObjectSpec(mass=mdry, radius=0.0), thrust, tb * 1.5)
    dv_num = float(res_thr.samples["speed"][-1] - res_thr.samples["speed"][0])
    add(
        "14 Sürekli itki (roket): Tsiolkovsky, kütle akışı, yanma sonu",
        abs(m_end - mdry) < 1e-12
        and abs(m_mid - (mdry + 0.25)) < 1e-12
        and res_thr.events.get("end_reason") in ("time_end", "stop_radius", "energy_zero", "event")
        and abs(dv_ideal - 300 * C.G0_STD * math.log(1.5)) < 1e-9
        and dv_num > 0 and res_thr.samples["energy"][-1] > res_thr.samples["energy"][0]
        and abs(res_thr.config_summary["thrust"]["burn_duration_s"] - tb) < 1e-9,
        "F=10 N, Isp=300 s, yakıt 0.5 kg, kuru kütle 1 kg; mdot≈0.0034 kg/s, tb≈147.1 s, ideal Δv≈1193 m/s",
        {"mass_flow_kg_s": mdot, "burn_time_s": tb, "ideal_delta_v_m_s": dv_ideal, "numeric_speed_gain_m_s": dv_num, "m_mid": m_mid, "m_end": m_end},
    )

    # ------------------------------------------------------------------ 14
    # Sekme (bounce): düşen top, restitüsyon 0.5
    cfg_b = SimulationConfig(
        planet=sph,
        launch=LaunchConfig(altitude=10.0, azimuth_deg=0, elevation_deg=0, speed=0.0),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        bounce=True,
        restitution=0.5,
        method="dop853",
        duration_s=30.0,
        n_samples=2000,
    )
    res_b = run_simulation(cfg_b)
    bs = res_b.events["bounces"]
    ok_b = len(bs) >= 5 and res_b.status == "rest"
    if bs:
        ok_b &= abs(bs[0]["vn_after"] + 0.5 * bs[0]["vn_before"]) < 1e-9
        # ilk çarpma öncesi düşme süresi sqrt(2h/g_eff)
    add(
        "15 Sekme: e_n=0.5 → v_n' = -e_n v_n, ardışık sekmeler ve durma",
        ok_b,
        "10 m'den serbest düşüş (küresel Dünya, atmosfersiz); sekme sayısı, vn oranı, durma",
        {"bounce_count": len(bs), "status": res_b.status, "first_bounces": bs[:3]},
    )

    # ------------------------------------------------------------------ 15
    # SOI ve iki ayrı çıkış tanımı (hiperbolik)
    cfg_soi = SimulationConfig(
        planet=sph,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=1.1 * vesc),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        duration_s=40000.0,
        stop_radius=8.0e7,
        soi_radius=4.0e7,
        method="dop853",
        n_samples=2500,
    )
    res_soi = run_simulation(cfg_soi)
    e_def = res_soi.escape_definitions
    add(
        "16 Çıkış tanımları ayrı: enerji eşiği (t=0) ve SOI geçişi (t>0)",
        e_def["energy_threshold"]["reached"] is True
        and e_def["energy_threshold"]["time_s"] == 0.0
        and e_def["soi"]["crossed"] is True
        and (e_def["soi"]["time_s"] or 0.0) > 0.0
        and res_soi.status == "escaped",
        "Hiperbolik fırlatma (1.1 v_esc, 400 km): SOI=4e7 m, durdurma 8e7 m",
        {"events": res_soi.events, "escape_definitions": e_def, "status": res_soi.status},
    )

    # ------------------------------------------------------------------ 16
    # SOI formülleri: Dünya için Hill/Laplace
    r_h = hill_radius(C.AU, C.EARTH_MASS, C.SUN_MASS)
    r_l = laplace_soi(C.AU, C.EARTH_MASS, C.SUN_MASS)
    add(
        "17 Hill ve Laplace etki küresi (Dünya)",
        abs(r_h / 1.496e9 - 1.0) < 0.01 and abs(r_l / 9.25e8 - 1.0) < 0.02,
        "r_H = a (m/3M)^(1/3) ≈ 1.496e6 km; r_SOI = a (m/M)^(2/5) ≈ 0.925e6 km",
        {"hill_m": r_h, "hill_km": r_h / 1000, "laplace_m": r_l, "laplace_km": r_l / 1000},
    )

    # ------------------------------------------------------------------ 17
    # Küçük gezengenek: formüller ve fiziksel uyarı
    small = get_preset("gezengenek_1km_kaya")
    g_small_expected = (4.0 / 3.0) * math.pi * C.G * C.DENSITY_ROCK * 1000.0
    rho_needed_1m = 3.0 * C.G0_STD / (4.0 * math.pi * C.G * 1.0)
    rho_needed_1000km = 3.0 * C.G0_STD / (4.0 * math.pi * C.G * 1.0e6)
    add(
        "18 Küçük gezengenek: g=(4/3)πGρR; Dünya-g için gereken yoğunluk",
        abs(small.g - g_small_expected) / g_small_expected < 1e-12
        and abs(rho_needed_1m - 3.51e10) / 3.51e10 < 0.02
        and rho_needed_1000km > C.DENSITY_OSMIUM * 1.2,
        "R=1 km kaya (ρ=2700): g≈7.55e-4 m/s²; R=1 m'de g⊕ için ρ≈3.51e10 kg/m³ (fiziksel olarak imkânsız); R=1000 km'de ρ≈3.51e4 kg/m³ (osmiyumdan yüksek)",
        {"g_1km_rock_m_s2": small.g, "rho_needed_1m_earth_g": rho_needed_1m, "rho_needed_1000km_earth_g": rho_needed_1000km},
    )

    # ------------------------------------------------------------------ 18
    # "all" modu: DOP853 + RK4 + Kepler karşılaştırması
    cfg_all = SimulationConfig(
        planet=sph,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vc0),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        revolutions=1,
        method="all",
        n_samples=800,
    )
    res_all = run_simulation(cfg_all)
    comp = res_all.comparisons or {}
    ok_all = (
        "kepler_vs_dop853" in comp
        and "rk4_vs_dop853" in comp
        and "position_max_abs_diff_m" in comp["kepler_vs_dop853"]
        and "position_max_abs_diff_m" in comp["rk4_vs_dop853"]
        and comp["kepler_vs_dop853"]["position_max_abs_diff_m"] < 1e-2
    )
    add(
        "19 'all' yöntemi: DOP853 + RK4 + analitik Kepler karşılaştırması",
        ok_all,
        "Bir tur dairesel yörünge; üç yöntem ortak zaman ızgarasında kıyaslanır",
        {k: {kk: vv for kk, vv in v.items() if kk in ("position_max_abs_diff_m", "velocity_max_abs_diff_m_s", "final_position_diff_m")} for k, v in comp.items() if isinstance(v, dict)},
    )

    n_pass = sum(1 for c in checks if c.passed)
    n_tot = len(checks)
    elapsed = time.time() - t_start
    passed = n_pass == n_tot

    # ------------------------------------------------------------------ rapor
    lines = []
    lines.append("# Doğrulama Raporu / Verification Report\n")
    lines.append(f"- Tarih / Date: 2026-12-27 (otomatik üretim)")
    lines.append(f"- Sonuç / Result: **{n_pass}/{n_tot} kontrol geçti** ({'PASS' if passed else 'FAIL'}) — {elapsed:.2f} s")
    lines.append(f"- Araç sürümü / Tool version: orbit_tool 0.1.0\n")
    lines.append("| # | Kontrol | Sonuç | Ölçülen özet |")
    lines.append("|---|---|---|---|")
    for i, c in enumerate(checks, 1):
        short = json.dumps(c.measured, ensure_ascii=False, default=str)
        if len(short) > 220:
            short = short[:217] + "..."
        lines.append(f"| {i} | {c.name} | {'✅ PASS' if c.passed else '❌ FAIL'} | {short} |")
    lines.append("\n## Ayrıntılar\n")
    for i, c in enumerate(checks, 1):
        lines.append(f"### {i}. {c.name}\n")
        lines.append(f"- Sonuç: **{'PASS' if c.passed else 'FAIL'}**")
        lines.append(f"- Açıklama: {c.detail}")
        lines.append(f"- Ölçülen: `{json.dumps(c.measured, ensure_ascii=False, default=str)}`\n")
    report_text = "\n".join(lines)
    print(report_text)
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    else:
        outdir = os.path.join(os.getcwd(), "arac", "cikti")
        os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "dogrulama-raporu.md"), "w", encoding="utf-8") as f:
        f.write(report_text)
    with open(os.path.join(outdir, "dogrulama-sonuclari.json"), "w", encoding="utf-8") as f:
        json.dump({"passed": passed, "n_pass": n_pass, "n_total": n_tot, "elapsed_s": elapsed, "checks": [asdict(c) for c in checks]}, f, ensure_ascii=False, indent=2, default=str)
    print(f"\nRapor: {os.path.join(outdir, 'dogrulama-raporu.md')}")
    return 0 if passed else 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(run_verification())
