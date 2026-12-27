import json
import math

import numpy as np
import pytest

from orbit_tool import constants as C
from orbit_tool.config_file import load_simulation_config, simulation_config_from_dict
from orbit_tool.elements import orbit_clears_surface, orbit_elements
from orbit_tool.forces import ObjectSpec, ThrustSpec, current_mass
from orbit_tool.launch import LaunchConfig
from orbit_tool.planet import Atmosphere, Planet
from orbit_tool.presets import get_preset
from orbit_tool.simulate import SimulationConfig, run_simulation


def sphere_earth():
    return Planet.from_parameters(name="Dünya (küre)", R=C.EARTH_MEAN_RADIUS, M=C.EARTH_MASS)


def test_circular_orbit_all_methods():
    p = sphere_earth()
    r0 = p.radius + 400e3
    vc = math.sqrt(p.mu / r0)
    cfg = SimulationConfig(
        planet=p,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vc),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        revolutions=1,
        method="all",
        n_samples=600,
    )
    res = run_simulation(cfg)
    assert res.status == "orbiting"
    assert res.diagnostics["energy_relative_max_deviation"] < 1e-9
    assert res.diagnostics["h_vector_relative_max_deviation"] < 1e-9
    comp = res.comparisons
    assert comp["kepler_vs_dop853"]["position_max_abs_diff_m"] < 1e-2
    assert "position_max_abs_diff_m" in comp["rk4_vs_dop853"]
    assert len(res.multi_revolution["periapsis_passage_times_s"]) >= 1
    # JSON serializable
    json.dumps(res.to_dict())


def test_horizontal_launch_classification():
    p = sphere_earth()
    r0 = p.radius + 400e3
    th = {"vc": math.sqrt(p.mu / r0), "vesc": math.sqrt(2 * p.mu / r0)}
    r_vec = np.array([r0, 0.0, 0.0])
    cases = {
        "impact": (0.9 * th["vc"], "elliptic", False),
        "circular": (th["vc"], "circular", True),
        "ellipse": (1.1 * th["vc"], "elliptic", True),
        "parabolic": (th["vesc"], "parabolic", None),
        "hyperbolic": (1.1 * th["vesc"], "hyperbolic", True),
    }
    for name, (speed, conic, clears_exp) in cases.items():
        el = orbit_elements(r_vec, np.array([0.0, speed, 0.0]), mu=p.mu)
        assert el.conic == conic
        if clears_exp is not None:
            assert orbit_clears_surface(el, p, 0.0) is clears_exp


def test_simulation_escape_definitions_separate():
    p = sphere_earth()
    r0 = p.radius + 400e3
    vesc = math.sqrt(2 * p.mu / r0)
    cfg = SimulationConfig(
        planet=p,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=1.1 * vesc),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        duration_s=30000.0,
        stop_radius=8.0e7,
        soi_radius=4.0e7,
        method="dop853",
        n_samples=1200,
    )
    res = run_simulation(cfg)
    assert res.status == "escaped"
    assert res.escape_definitions["energy_threshold"]["reached"] is True
    assert res.escape_definitions["energy_threshold"]["time_s"] == 0.0
    assert res.escape_definitions["soi"]["crossed"] is True
    assert res.escape_definitions["soi"]["time_s"] > 0.0
    assert res.events["end_reason"] == "stop_radius"


def test_soi_crossing_does_not_override_energy_status():
    """Bağlı ama apojiti SOI'yi aşan elips: SOI geçilir, enerji eşiği aşılmaz, status orbiting."""
    p = sphere_earth()
    r0 = p.radius + 400e3
    vesc = math.sqrt(2 * p.mu / r0)
    cfg = SimulationConfig(
        planet=p,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=0.999 * vesc),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        duration_s=40000.0,
        soi_radius=2.0e7,
        method="dop853",
        n_samples=1500,
    )
    res = run_simulation(cfg)
    assert res.status == "orbiting"
    assert res.escape_definitions["energy_threshold"]["reached"] is False
    assert res.escape_definitions["soi"]["crossed"] is True
    assert res.escape_definitions["soi"]["time_s"] > 0.0


def test_bounce_off_surface():
    p = sphere_earth()
    cfg = SimulationConfig(
        planet=p,
        launch=LaunchConfig(altitude=10.0, azimuth_deg=0, elevation_deg=0, speed=0.0),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        bounce=True,
        restitution=0.5,
        duration_s=30.0,
        method="dop853",
    )
    res = run_simulation(cfg)
    bs = res.events["bounces"]
    assert len(bs) >= 5 and res.status == "rest"
    assert bs[0]["vn_after"] == pytest.approx(-0.5 * bs[0]["vn_before"], rel=1e-12)
    assert bs[0]["time_s"] == pytest.approx(math.sqrt(2 * 10.0 / p.g), rel=0.02)


def test_bounce_zero_restitution_rests():
    p = sphere_earth()
    cfg = SimulationConfig(
        planet=p,
        launch=LaunchConfig(altitude=5.0, azimuth_deg=0, elevation_deg=0, speed=0.0),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        bounce=True,
        restitution=0.0,
        duration_s=10.0,
        method="dop853",
    )
    res = run_simulation(cfg)
    assert res.status == "rest"
    assert res.events["bounce_count"] == 1


def test_thrust_impulse_and_rocket():
    p = sphere_earth()
    r0 = p.radius + 400e3
    vc = math.sqrt(p.mu / r0)
    cfg = SimulationConfig(
        planet=p,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vc),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        thrust=ThrustSpec(mode="impulse", delta_v=1000.0, direction="prograde"),
        revolutions=0.1,
    )
    res = run_simulation(cfg)
    # teğetsel impuls: periapsis aynı, apoapsis yükselir
    assert res.initial_elements["rp"] == pytest.approx(r0, rel=1e-9)
    assert res.initial_elements["ra"] > r0 + 1e6

    th = ThrustSpec(mode="constant", thrust_N=10.0, isp_s=300.0, propellant_mass_kg=0.5)
    obj = ObjectSpec(mass=1.0, radius=0.0)
    tb = th.burn_duration()
    assert tb == pytest.approx(0.5 / (10.0 / (300.0 * C.G0_STD)), rel=1e-12)
    assert current_mass(obj, th, 0.5 * tb) == pytest.approx(1.25, rel=1e-12)
    assert current_mass(obj, th, 2 * tb) == pytest.approx(1.0, rel=1e-12)
    cfg = SimulationConfig(
        planet=p,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=vc),
        obj=obj,
        thrust=th,
        duration_s=2 * tb,
        method="dop853",
    )
    res = run_simulation(cfg)
    assert res.samples["energy"][-1] > res.samples["energy"][0]
    assert res.samples["speed"][-1] > res.samples["speed"][0]


def test_atmosphere_drag_and_override():
    p = Planet.from_parameters(
        name="Atmosferli",
        R=C.EARTH_MEAN_RADIUS,
        M=C.EARTH_MASS,
        atmosphere=Atmosphere(enabled=True, rho0=1.225, scale_height=8500.0, top_altitude=100_000.0),
    )
    common = dict(
        planet=p,
        launch=LaunchConfig(altitude=1000.0, azimuth_deg=0, elevation_deg=45.0, speed=300.0),
        obj=ObjectSpec(mass=0.43, radius=0.11, drag_coefficient=0.47),
        duration_s=100.0,
        method="dop853",
    )
    no_drag = run_simulation(SimulationConfig(atmosphere_enabled=False, **common))
    drag = run_simulation(SimulationConfig(atmosphere_enabled=True, **common))
    assert drag.samples["energy"][-1] < no_drag.samples["energy"][-1]
    assert drag.samples["speed"][-1] < no_drag.samples["speed"][-1]


def test_j2_precession_and_conservation():
    earth = get_preset("earth")
    az = math.degrees(math.asin(math.cos(math.radians(51.6))))
    r0 = earth.radius + 400e3
    cfg = SimulationConfig(
        planet=earth,
        launch=LaunchConfig(altitude=400e3, latitude_deg=0, azimuth_deg=az, elevation_deg=0, speed=math.sqrt(earth.mu / r0), speed_frame="inertial"),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        use_j2=True,
        atmosphere_enabled=False,
        revolutions=20,
        method="dop853",
        n_samples=3000,
    )
    res = run_simulation(cfg)
    el0, elf = res.initial_elements, res.final_elements
    d_raan_num = (elf["raan"] - el0["raan"] + math.pi) % (2 * math.pi) - math.pi
    n = 2 * math.pi / el0["period"]
    Re = earth.equatorial_radius
    p = el0["a"] * (1 - el0["e"] ** 2)
    t = float(res.samples["t"][-1])
    d_raan_th = -1.5 * n * earth.j2_value * (Re / p) ** 2 * math.cos(math.radians(51.6)) * t
    assert d_raan_num == pytest.approx(d_raan_th, rel=0.05)
    assert res.diagnostics["energy_relative_max_deviation"] < 1e-8
    assert abs(res.diagnostics["hz_relative_max_deviation"]) < 1e-8
    assert res.diagnostics["h_vector_relative_max_deviation"] > 1e-6


def test_config_from_dict_roundtrip(tmp_path):
    data = {
        "planet": {"preset": "earth", "atmosphere_enabled": False},
        "launch": {"altitude_m": 400000.0, "azimuth": 90.0, "elevation": 0.0, "speed_m_s": 7672.6, "latitude": 0.0},
        "object": {"mass": 0.43, "radius": 0.11},
        "method": "dop853",
        "revolutions": 1,
    }
    cfg = simulation_config_from_dict(data)
    assert cfg.planet.name == "Dünya"
    assert cfg.launch.altitude == 400000.0
    res = run_simulation(cfg)
    assert res.method == "dop853"
    # dosyadan okuma
    f = tmp_path / "cfg.json"
    f.write_text(json.dumps(data), encoding="utf-8")
    cfg2 = load_simulation_config(str(f))
    assert cfg2.launch.speed == 7672.6
