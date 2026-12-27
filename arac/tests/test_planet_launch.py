import math

import numpy as np
import pytest

from orbit_tool import constants as C
from orbit_tool.analysis import horizontal_orbit_thresholds, surface_launch_thresholds
from orbit_tool.launch import LaunchConfig, launch_state
from orbit_tool.planet import Atmosphere, Planet
from orbit_tool.presets import get_preset, list_presets


def test_earth_constants_and_linked_parameters():
    p = Planet.from_parameters(name="E", R=C.EARTH_MEAN_RADIUS, M=C.EARTH_MASS)
    assert abs(p.g - C.EARTH_MU / C.EARTH_MEAN_RADIUS**2) < 1e-12
    assert abs(p.density - 5513.44) < 1.0
    p2 = Planet.from_parameters(name="E2", R=p.radius, g=p.g)
    p3 = Planet.from_parameters(name="E3", g=p.g, rho=p.density)
    assert abs(p2.mass - p.mass) / p.mass < 1e-12
    assert abs(p3.radius - p.radius) / p.radius < 1e-12
    with pytest.raises(ValueError):
        Planet.from_parameters(R=1e6, M=1e20, g=9.8)


def test_oblateness_and_j2_geometry():
    p = Planet.from_parameters(name="O", R=C.EARTH_MEAN_RADIUS, M=C.EARTH_MASS, shape="oblate", flattening=0.01, omega=1e-4)
    re, rp = p.equatorial_radius, p.polar_radius
    assert re > p.radius > rp
    assert abs((re**2 * rp) ** (1 / 3) - p.radius) / p.radius < 1e-12
    # düzgün yoğunluklu elipsoit J2 = (2f - f²)/5
    assert abs(p.j2_value - (2 * 0.01 - 0.01**2) / 5) < 1e-15


def test_earth_preset_effective_gravity():
    earth = get_preset("earth")
    g_eq = earth.surface_gravity_effective(0.0)
    g_pole = earth.surface_gravity_effective(90.0)
    assert abs(g_eq - 9.7803) < 0.002
    assert abs(g_pole - 9.8322) < 0.002
    assert g_pole > g_eq


def test_presets_exist_and_connected():
    keys = {r["key"] for r in list_presets()}
    for k in ["earth", "moon", "mars", "jupiter", "gezengenek_1km_kaya"]:
        assert k in keys
    p = get_preset("mars")
    assert p.is_oblate and p.j2_value > 0


def test_launch_geometry_inclination_and_rotation():
    sph = Planet.from_parameters(name="S", R=C.EARTH_MEAN_RADIUS, M=C.EARTH_MASS)
    r0, v0, meta = launch_state(sph, LaunchConfig(altitude=1000.0, latitude_deg=45.0, azimuth_deg=90.0, elevation_deg=0.0, speed=1000.0))
    assert abs(meta["inclination_deg"] - 45.0) < 1e-9
    assert abs(meta["v0_m_s"] - 1000.0) < 1e-9
    rot = Planet.from_parameters(name="R", R=C.EARTH_EQUATORIAL_RADIUS, M=C.EARTH_MASS, omega=C.EARTH_OMEGA)
    r0e, v0e, metae = launch_state(rot, LaunchConfig(altitude=0.0, latitude_deg=0.0, azimuth_deg=90.0, elevation_deg=0.0, speed=0.0))
    assert abs(metae["v_surface_m_s"] - 465.098) < 0.01
    # doğuya fırlatma boost'u, batıya fırlatmada eksi olmalı
    _, v_east, _ = launch_state(rot, LaunchConfig(altitude=0.0, latitude_deg=0.0, azimuth_deg=90.0, elevation_deg=0.0, speed=1000.0))
    _, v_west, _ = launch_state(rot, LaunchConfig(altitude=0.0, latitude_deg=0.0, azimuth_deg=270.0, elevation_deg=0.0, speed=1000.0))
    assert np.linalg.norm(v_east) > 1000 and np.linalg.norm(v_west) < 1000
    # yavaş dönen daha az boost
    slow = rot.with_linked(R=rot.radius, M=rot.mass, omega=C.EARTH_OMEGA * 0.5)
    assert launch_state(slow, LaunchConfig(altitude=0.0, speed=0.0))[2]["v_surface_m_s"] == pytest.approx(metae["v_surface_m_s"] / 2, rel=1e-12)


def test_thresholds_for_horizontal_launch():
    p = Planet.from_parameters(name="S", R=C.EARTH_MEAN_RADIUS, M=C.EARTH_MASS)
    th = horizontal_orbit_thresholds(p, altitude=400e3, ball_radius=0.0)
    r0 = C.EARTH_MEAN_RADIUS + 400e3
    assert th["v_circular_m_s"] == pytest.approx(math.sqrt(p.mu / r0), rel=1e-12)
    assert th["v_escape_m_s"] == pytest.approx(math.sqrt(2 * p.mu / r0), rel=1e-12)
    assert th["v_min_no_impact_m_s"] < th["v_circular_m_s"] < th["v_escape_m_s"]
    st = surface_launch_thresholds(p, altitude=0.0, latitude_deg=0.0)
    assert st["surface_speed_east_m_s"] == 0.0
    assert st["v_rel_circular_east_m_s"] == pytest.approx(st["v_rel_circular_west_m_s"])


def test_rotating_east_west_escape_thresholds():
    """Yatay doğu/batı fırlatmada v_rel = v_esc ∓ u; dikeyde sqrt(v_esc²-u²)."""
    rot = Planet.from_parameters(name="R", R=C.EARTH_EQUATORIAL_RADIUS, M=C.EARTH_MASS, omega=C.EARTH_OMEGA)
    st = surface_launch_thresholds(rot, altitude=0.0, latitude_deg=0.0)
    u = st["surface_speed_east_m_s"]
    vesc = st["v_escape_inertial_m_s"]
    assert st["v_rel_escape_east_m_s"] == pytest.approx(vesc - u, abs=1e-9)
    assert st["v_rel_escape_west_m_s"] == pytest.approx(vesc + u, abs=1e-9)
    assert st["v_rel_escape_radial_m_s"] == pytest.approx(math.sqrt(vesc**2 - u**2), abs=1e-9)
    assert st["v_rel_circular_east_m_s"] == pytest.approx(st["v_circular_inertial_m_s"] - u, abs=1e-9)
    assert st["v_rel_circular_west_m_s"] == pytest.approx(st["v_circular_inertial_m_s"] + u, abs=1e-9)
