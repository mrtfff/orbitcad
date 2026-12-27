"""orbit-tool komut satırı arayüzü / CLI."""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
from typing import Any, Dict, List, Optional

import numpy as np

from . import __version__, constants as C
from .analysis import horizontal_orbit_thresholds, surface_launch_thresholds
from .cad_export import export_dxf, export_technical_svg
from .config_file import load_simulation_config, planet_from_dict, simulation_config_from_dict
from .elements import orbit_clears_surface, orbit_elements
from .forces import ObjectSpec, ThrustSpec
from .launch import LaunchConfig, launch_state
from .planet import Planet
from .plots import plot_launch_curve, plot_simulation
from .presets import get_preset, list_presets
from .simulate import SimulationConfig, SimulationResult, run_simulation


def _fmt(x: Any, nd: int = 6) -> str:
    if x is None:
        return "—"
    if isinstance(x, float):
        if math.isnan(x) or math.isinf(x):
            return "—"
        return f"{x:.{nd}g}"
    return str(x)


def format_report(res: SimulationResult) -> str:
    p = res.planet_summary
    el = res.initial_elements
    ev = res.events
    diag = res.diagnostics
    esc = res.escape_definitions
    lines: List[str] = []
    lines.append("=" * 78)
    lines.append(f"orbit-tool {__version__} — {p['name']} | yöntem: {res.method} | durum: {res.status}")
    lines.append("=" * 78)
    lines.append(
        f"Gezegen: R_mean={p['R_mean_m']/1000:.3f} km ({p['R_mean_earth']:.4f} R⊕), "
        f"M={p['mass_kg']:.4g} kg ({p['mass_earth']:.4f} M⊕), g=GM/R²={p['g_gravitational_m_s2']:.5f} m/s² "
        f"({p['g_gravitational_earth']:.4f} g⊕), rho={p['density_kg_m3']:.1f} kg/m³, mod={p['rotation_mode']}"
    )
    lines.append(
        f"  R_e={p['R_equatorial_m']/1000:.3f} km, R_p={p['R_polar_m']/1000:.3f} km, f={p['flattening']:.6g}, J2={p['j2']:.6g}, "
        f"omega={p['omega_rad_s']:.6g} rad/s, T_rot={_fmt(p['rotation_period_h'])} h, SOI={_fmt(None if p['soi_radius_m'] is None else p['soi_radius_m']/1000)} km"
    )
    lines.append("")
    lines.append("Başlangıç koşulları:")
    m = res.initial_state["meta"]
    lines.append(
        f"  h_platform={m['altitude_platform_m']/1000:.3f} km, top r={m['ball_radius_m']:.3f} m, lat={m['latitude_deg']:.3f}°, "
        f"az={m['azimuth_deg']:.3f}°, elev={m['elevation_deg']:.3f}°, v_rel={m['v_rel_m_s']/1000:.4f} km/s, "
        f"v_surface={m['v_surface_m_s']/1000:.4f} km/s, v0_inertial={m['v0_m_s']/1000:.4f} km/s"
    )
    lines.append(
        f"  r0={el['r']/1000:.3f} km, yörünge: {el['conic']}, e={el['e']:.6g}, a={_fmt(el['a']/1000 if math.isfinite(el['a']) else None)} km, "
        f"rp={el['rp']/1000:.3f} km, ra={_fmt(None if el['ra'] is None else el['ra']/1000)} km, T={_fmt(None if el['period'] is None else el['period']/60)} dk"
    )
    lines.append(
        f"  i={math.degrees(el['i']):.3f}°, RAAN={math.degrees(el['raan']):.3f}°, argp={math.degrees(el['argp']):.3f}°, nu={math.degrees(el['nu']):.3f}°, "
        f"gamma={math.degrees(el['flight_path_angle']):.3f}°, enerji={el['energy']/1e6:.6g} MJ/kg, h={el['h']/1e9:.6g}×10⁹ m²/s"
    )
    lines.append("")
    lines.append("Olaylar / çıkış tanımları:")
    lines.append(
        f"  Enerji eşiği (v≥v_esc, ε≥0): {'EVET' if esc['energy_threshold']['reached'] else 'hayır'} "
        f"(t={_fmt(esc['energy_threshold']['time_s'])} s); başlangıç ε={_fmt(esc['energy_threshold']['initial_energy_J_kg'])} J/kg"
    )
    lines.append(
        f"  SOI (r={_fmt(None if esc['soi']['configured_radius_m'] is None else esc['soi']['configured_radius_m']/1000)} km): "
        f"{'GEÇİLDİ' if esc['soi']['crossed'] else 'geçilmedi'} (t={_fmt(esc['soi']['time_s'])} s)"
    )
    lines.append(
        f"  Çarpışma: t={_fmt(ev.get('impact_time_s'))} s; sekme sayısı={ev.get('bounce_count', 0)}; "
        f"bittiği neden={ev.get('end_reason')}; süre={_fmt(res.samples['t'][-1])} s"
    )
    mr = res.multi_revolution
    lines.append(
        f"  Çok turlu: T={_fmt(None if mr.get('period_s') is None else mr['period_s']/60)} dk, tahmini tur={_fmt(mr.get('revolutions_estimated'))}; "
        f"ilk periapsis t={_fmt(mr.get('first_periapsis_time_s'))} s; periapsis geçişleri={len(mr.get('periapsis_passage_times_s', []))}"
    )
    lines.append("")
    lines.append("Tanılama / doğrulama:")
    lines.append(
        f"  Enerji rel. max sapma={_fmt(diag['energy_relative_max_deviation'])}; h vektörü rel. max sapma={_fmt(diag['h_vector_relative_max_deviation'])}; "
        f"h_z rel. max sapma={_fmt(diag.get('hz_relative_max_deviation'))}"
    )
    lines.append(f"  Not: {diag.get('conserved_quantities_note')}")
    if res.comparisons:
        lines.append("")
        lines.append("Yöntem karşılaştırmaları:")
        for key, comp in res.comparisons.items():
            if isinstance(comp, dict) and comp.get("skipped"):
                lines.append(f"  {key}: atlandı — {comp.get('reason')}")
            elif isinstance(comp, dict) and "position_max_abs_diff_m" in comp:
                lines.append(
                    f"  {key}: konum max |Δ|={comp['position_max_abs_diff_m']:.4g} m, hız max |Δ|={comp['velocity_max_abs_diff_m_s']:.4g} m/s, "
                    f"son konum |Δ|={comp['final_position_diff_m']:.4g} m (ortak aralık {comp['common_interval_s'][0]:.4g}–{comp['common_interval_s'][1]:.4g} s)"
                )
    if res.messages:
        lines.append("")
        for msg in res.messages:
            lines.append(f"  ! {msg}")
    lines.append("=" * 78)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# argparse komutları
# ---------------------------------------------------------------------------
def cmd_presets(args: argparse.Namespace) -> int:
    rows = list_presets()
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0
    headers = ["key", "ad", "şekil", "R km", "M kg", "g m/s²", "rho kg/m³", "v_esc km/s", "T_rot h", "J2", "atmo", "SOI km"]
    print(" | ".join(headers))
    print("-" * 130)
    for r in rows:
        print(
            " | ".join(
                [
                    str(r["key"]),
                    str(r["name"]),
                    str(r["rotation_mode"]),
                    f"{r['R_km']:.3f}",
                    f"{r['M_kg']:.4g}",
                    f"{r['g_m_s2']:.4f}",
                    f"{r['rho_kg_m3']:.1f}",
                    f"{r['v_esc_km_s']:.3f}",
                    _fmt(r["period_h"]),
                    _fmt(r["J2"]),
                    "açık" if r["atmosphere"] else "kapalı",
                    _fmt(None if r["soi_km"] is None else r["soi_km"]),
                ]
            )
        )
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    p = get_preset(args.preset)
    print(json.dumps(p.summary(), ensure_ascii=False, indent=2))
    return 0


def _build_config_from_args(args: argparse.Namespace) -> SimulationConfig:
    if args.config:
        cfg = load_simulation_config(args.config)
        if args.method:
            cfg.method = args.method
        if args.outdir:
            pass
        return cfg
    if not args.preset:
        raise SystemExit("--preset veya --config gerekli")
    p = get_preset(args.preset)
    # Dönme/şekil geçersiz kılmaları
    pd: Dict[str, Any] = {"preset": args.preset}
    if args.rotation_mode:
        pd["rotation_mode"] = args.rotation_mode
    if args.rotation_period_h is not None:
        pd["rotation_period_h"] = args.rotation_period_h
    if args.shape:
        pd["shape"] = args.shape
    if args.flattening is not None:
        pd["flattening"] = args.flattening
    if args.soi_km is not None:
        pd["soi_radius_m"] = args.soi_km * 1000.0
    p = planet_from_dict(pd)
    obj = ObjectSpec(
        mass=args.mass_kg,
        radius=args.ball_radius_m,
        drag_coefficient=args.cd,
        area=args.area_m2,
        name="top",
    )
    launch = LaunchConfig(
        altitude=args.altitude_km * 1000.0,
        latitude_deg=args.latitude_deg,
        longitude_deg=args.longitude_deg,
        azimuth_deg=args.azimuth_deg,
        elevation_deg=args.elevation_deg,
        speed=args.speed_kms * 1000.0,
        speed_frame=args.speed_frame,
    )
    thrust = None
    if args.thrust_mode == "impulse" and args.delta_v_ms != 0:
        thrust = ThrustSpec(mode="impulse", delta_v=args.delta_v_ms, direction=args.thrust_direction)
    elif args.thrust_mode == "constant" and args.thrust_N > 0:
        thrust = ThrustSpec(
            mode="constant",
            thrust_N=args.thrust_N,
            isp_s=args.isp_s,
            propellant_mass_kg=args.propellant_kg,
            direction=args.thrust_direction,
            max_duration_s=args.thrust_duration_s,
        )
    kwargs: Dict[str, Any] = dict(
        planet=p,
        launch=launch,
        obj=obj,
        thrust=thrust,
        bounce=args.bounce,
        restitution=args.restitution,
        friction=args.friction,
        duration_s=args.duration_s,
        revolutions=args.revolutions,
        method=args.method or "dop853",
        n_samples=args.n_samples,
        max_step=args.max_step_s,
    )
    if args.no_atmosphere:
        kwargs["atmosphere_enabled"] = False
    elif args.atmosphere:
        kwargs["atmosphere_enabled"] = True
    if args.no_j2:
        kwargs["use_j2"] = False
    if args.stop_radius_km is not None:
        kwargs["stop_radius"] = args.stop_radius_km * 1000.0
    if args.soi_km is not None:
        kwargs["soi_radius"] = args.soi_km * 1000.0
    return SimulationConfig(**kwargs)


def cmd_run(args: argparse.Namespace) -> int:
    cfg = _build_config_from_args(args)
    if args.outdir:
        outdir = args.outdir
    else:
        base = args.preset or "config"
        outdir = os.path.join(os.getcwd(), "arac", "cikti", base)
    os.makedirs(outdir, exist_ok=True)
    res = run_simulation(cfg)
    prefix = args.prefix or "sim"
    res.save_json(os.path.join(outdir, f"{prefix}.json"), include_samples=False)
    res.save_csv(os.path.join(outdir, f"{prefix}_samples.csv"))
    if not args.no_plots:
        try:
            paths = plot_simulation(res, outdir, prefix=prefix)
        except Exception as exc:  # pragma: no cover
            print(f"Grafik üretilemedi: {exc}", file=sys.stderr)
            paths = []
        try:
            export_technical_svg(res, os.path.join(outdir, f"{prefix}_teknik.svg"))
        except Exception as exc:  # pragma: no cover
            print(f"Teknik SVG üretilemedi: {exc}", file=sys.stderr)
        try:
            export_dxf(res, os.path.join(outdir, f"{prefix}_teknik.dxf"))
        except Exception as exc:  # pragma: no cover
            print(f"Teknik DXF üretilemedi: {exc}", file=sys.stderr)
    else:
        paths = []
    print(format_report(res))
    print(f"\nÇıktılar: {outdir}")
    for f in sorted(os.listdir(outdir)):
        if f.startswith(prefix):
            print(f"  - {f}")
    return 0


def cmd_sweep(args: argparse.Namespace) -> int:
    p = get_preset(args.preset)
    if args.rotation_mode:
        pd: Dict[str, Any] = {"preset": args.preset, "rotation_mode": args.rotation_mode}
        if args.rotation_period_h is not None:
            pd["rotation_period_h"] = args.rotation_period_h
        p = planet_from_dict(pd)
    launch = LaunchConfig(
        altitude=args.altitude_km * 1000.0,
        latitude_deg=args.latitude_deg,
        longitude_deg=args.longitude_deg,
        azimuth_deg=args.azimuth_deg,
        elevation_deg=args.elevation_deg,
        speed=1.0,
        speed_frame=args.speed_frame,
    )
    ball_r = args.ball_radius_m
    r0_unit, v0_unit, _ = launch_state(p, launch, ball_radius=ball_r)
    mu = p.mu
    th = horizontal_orbit_thresholds(p, altitude=args.altitude_km * 1000.0, ball_radius=ball_r)
    # hız aralığı
    if args.speed_min_kms is None:
        vmin = 0.5 * th["v_circular_m_s"] / 1000.0
    else:
        vmin = args.speed_min_kms
    if args.speed_max_kms is None:
        vmax = 1.2 * th["v_escape_m_s"] / 1000.0
    else:
        vmax = args.speed_max_kms
    speeds = np.linspace(vmin, vmax, args.n)
    rows: List[Dict[str, Any]] = []
    rp_list, e_list = [], []
    for v_kms in speeds:
        r0, v0, _ = launch_state(p, LaunchConfig(**{**launch.__dict__, "speed": v_kms * 1000.0}), ball_radius=ball_r)
        els = orbit_elements(r0, v0, mu=mu)
        clears = orbit_clears_surface(els, p, ball_radius=ball_r)
        rows.append(
            {
                "v_inertial_km_s": float(np.linalg.norm(v0)) / 1000.0,
                "v_rel_km_s": float(v_kms),
                "e": els.e,
                "a_km": els.a / 1000.0 if math.isfinite(els.a) else None,
                "rp_km": els.rp / 1000.0,
                "ra_km": None if els.ra is None else els.ra / 1000.0,
                "period_min": None if els.period is None else els.period / 60.0,
                "conic": els.conic,
                "clears_surface": clears,
                "energy_MJ_kg": els.energy / 1e6,
            }
        )
        rp_list.append(els.rp)
        e_list.append(els.e)
    outdir = args.outdir or os.path.join("arac", "cikti", f"sweep_{args.preset}")
    os.makedirs(outdir, exist_ok=True)
    csv_path = os.path.join(outdir, "sweep.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    png_path = os.path.join(outdir, "sweep.png")
    plot_launch_curve(p, speeds * 1000.0, np.array(rp_list), np.array(e_list), png_path, altitude=args.altitude_km * 1000.0)
    print(f"{p.name}: yatay fırlatma taraması, irtifa={args.altitude_km} km, az={args.azimuth_deg}°, lat={args.latitude_deg}°, ball_r={ball_r} m")
    print(f"Not: Hız ekseni yüzeye göre ({args.speed_frame}); eşikler inertial çerçevede. Dönen gezegende v_in = v_rel + u·(yön).")
    print(f"Eşikler (inertial): v_min_no_impact={th['v_min_no_impact_km_s']:.4f} km/s, v_circular={th['v_circular_km_s']:.4f} km/s, v_escape={th['v_escape_km_s']:.4f} km/s")
    if abs(p.omega) > 0:
        st = surface_launch_thresholds(p, altitude=args.altitude_km * 1000.0, latitude_deg=args.latitude_deg, ball_radius=ball_r)
        print(f"Yüzey hızı u={st['surface_speed_east_m_s']/1000:.4f} km/s; yüzeye göre doğu dairesel={st['v_rel_circular_east_m_s']/1000:.4f}, batı dairesel={st['v_rel_circular_west_m_s']/1000:.4f} km/s")
    print(f"Yazıldı: {csv_path}, {png_path}")
    # kısa tablo: kritik noktalar
    for vv in (th["v_min_no_impact_km_s"], th["v_circular_km_s"], th["v_escape_km_s"]):
        idx = int(np.argmin(np.abs(speeds - vv)))
        r = rows[idx]
        print(f"  ~{vv:.3f} km/s → v_in={r['v_inertial_km_s']:.4f}, e={r['e']:.4f}, rp={r['rp_km']:.1f} km, sınıf={r['conic']}, yüzeyden kaçar={r['clears_surface']}")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    from .verify import run_verification

    return run_verification(outdir=args.outdir)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="orbit-tool", description="Gezegen etrafında fırlatılan nesne için yörünge hesap aracı (TR)")
    parser.add_argument("--version", action="version", version=f"orbit-tool {__version__}")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("presets", help="Hazır gezegen presetlerini listele")
    sp.add_argument("--json", action="store_true")
    sp.set_defaults(func=cmd_presets)

    sh = sub.add_parser("show", help="Bir presetin tüm türetilmiş parametrelerini JSON göster")
    sh.add_argument("preset")
    sh.set_defaults(func=cmd_show)

    run = sub.add_parser("run", help="Simülasyon çalıştır")
    run.add_argument("--config", help="JSON konfigürasyon dosyası")
    run.add_argument("--preset", help="Preset adı (ör. earth, moon, mars, jupiter, gezengenek_1km_kaya)")
    run.add_argument("--altitude-km", type=float, default=0.0)
    run.add_argument("--speed-kms", type=float, default=7.9)
    run.add_argument("--latitude-deg", type=float, default=0.0)
    run.add_argument("--longitude-deg", type=float, default=0.0)
    run.add_argument("--azimuth-deg", type=float, default=90.0)
    run.add_argument("--elevation-deg", type=float, default=0.0)
    run.add_argument("--mass-kg", type=float, default=1.0)
    run.add_argument("--ball-radius-m", type=float, default=0.0)
    run.add_argument("--cd", type=float, default=0.47)
    run.add_argument("--area-m2", type=float, default=None)
    run.add_argument("--speed-frame", choices=["surface", "inertial"], default="surface")
    run.add_argument("--rotation-mode", choices=["static", "rotating", "rotating_oblate", "oblate_static"], default=None)
    run.add_argument("--rotation-period-h", type=float, default=None)
    run.add_argument("--shape", choices=["sphere", "oblate"], default=None)
    run.add_argument("--flattening", type=float, default=None)
    run.add_argument("--soi-km", type=float, default=None)
    run.add_argument("--stop-radius-km", type=float, default=None)
    run.add_argument("--atmosphere", action="store_true", help="Atmosferi zorla aç")
    run.add_argument("--no-atmosphere", action="store_true", help="Atmosferi kapat")
    run.add_argument("--no-j2", action="store_true", help="J2'yi kapat")
    run.add_argument("--duration-s", type=float, default=None)
    run.add_argument("--revolutions", type=float, default=3.0)
    run.add_argument("--method", choices=["dop853", "rk4", "kepler", "all"], default=None)
    run.add_argument("--n-samples", type=int, default=2500)
    run.add_argument("--max-step-s", type=float, default=None, help="DOP853 azami adım [s] (grazing için küçültün)")
    run.add_argument("--bounce", action="store_true")
    run.add_argument("--restitution", type=float, default=0.5)
    run.add_argument("--friction", type=float, default=0.0)
    run.add_argument("--thrust-mode", choices=["none", "impulse", "constant"], default="none")
    run.add_argument("--delta-v-ms", type=float, default=0.0, help="İmpuls delta-v [m/s]")
    run.add_argument("--thrust-direction", choices=["prograde", "retrograde", "radial_out", "radial_in", "tangential", "fixed"], default="prograde")
    run.add_argument("--thrust-N", type=float, default=0.0)
    run.add_argument("--isp-s", type=float, default=300.0)
    run.add_argument("--propellant-kg", type=float, default=0.0)
    run.add_argument("--thrust-duration-s", type=float, default=None)
    run.add_argument("--outdir", default=None)
    run.add_argument("--prefix", default=None)
    run.add_argument("--no-plots", action="store_true")
    run.set_defaults(func=cmd_run)

    sw = sub.add_parser("sweep", help="Yatay fırlatma hızı taraması (hız → yörünge tipi)")
    sw.add_argument("--preset", default="earth")
    sw.add_argument("--altitude-km", type=float, default=0.0)
    sw.add_argument("--latitude-deg", type=float, default=0.0)
    sw.add_argument("--longitude-deg", type=float, default=0.0)
    sw.add_argument("--azimuth-deg", type=float, default=90.0)
    sw.add_argument("--elevation-deg", type=float, default=0.0)
    sw.add_argument("--speed-frame", choices=["surface", "inertial"], default="surface")
    sw.add_argument("--ball-radius-m", type=float, default=0.0)
    sw.add_argument("--rotation-mode", choices=["static", "rotating", "rotating_oblate", "oblate_static"], default=None)
    sw.add_argument("--rotation-period-h", type=float, default=None)
    sw.add_argument("--speed-min-kms", type=float, default=None)
    sw.add_argument("--speed-max-kms", type=float, default=None)
    sw.add_argument("--n", type=int, default=120)
    sw.add_argument("--outdir", default=None)
    sw.set_defaults(func=cmd_sweep)

    vf = sub.add_parser("verify", help="Doğrulama testlerini çalıştır ve rapor üret")
    vf.add_argument("--outdir", default=None)
    vf.set_defaults(func=cmd_verify)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
