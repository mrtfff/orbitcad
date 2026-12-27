import math

import numpy as np
import pytest

from orbit_tool import constants as C
from orbit_tool.elements import OrbitElements, orbit_elements, state_from_elements, state_from_parabolic
from orbit_tool.kepler import (
    propagate_kepler,
    solve_barker,
    solve_kepler_elliptic,
    solve_kepler_hyperbolic,
)
from orbit_tool.planet import Planet


@pytest.fixture(scope="module")
def earth():
    return Planet.from_parameters(name="E", R=C.EARTH_MEAN_RADIUS, M=C.EARTH_MASS)


def test_roundtrip_elements(earth):
    mu = earth.mu
    for params in [
        (12_000e3, 0.5, 0.7, 0.3, 1.2, 0.8),
        (-15_000e3, 1.5, 0.4, 0.1, 0.6, 0.5),
        (7_000e3, 0.0, 0.5, 0.2, 0.0, 0.0),
    ]:
        r, v = state_from_elements(*params, mu)
        el = orbit_elements(r, v, mu=mu)
        assert el.a == pytest.approx(params[0], rel=1e-10)
        assert el.e == pytest.approx(params[1], abs=1e-10)
        assert el.i == pytest.approx(params[2], abs=1e-10)
        assert el.raan == pytest.approx(params[3], abs=1e-10)
        assert el.argp == pytest.approx(params[4], abs=1e-10)
        assert el.nu == pytest.approx(params[5], abs=1e-10)


def test_energy_angular_momentum_integrals(earth):
    mu = earth.mu
    r, v = state_from_elements(12_000e3, 0.5, 0.7, 0.3, 1.2, 0.8, mu)
    el = orbit_elements(r, v, mu=mu)
    assert el.energy == pytest.approx(-mu / (2 * el.a), rel=1e-12)
    assert el.h == pytest.approx(math.sqrt(mu * el.p), rel=1e-12)
    assert el.e**2 == pytest.approx(1 + 2 * el.energy * el.h**2 / mu**2, rel=1e-10)
    assert el.rp == pytest.approx(el.a * (1 - el.e), rel=1e-12)
    assert el.ra == pytest.approx(el.a * (1 + el.e), rel=1e-12)


def test_kepler_solver_accuracy():
    for e, M in [(0.0, 1.234), (0.5, 2.0), (0.9, 0.1), (0.99, 0.01), (0.999, 5.9)]:
        E = solve_kepler_elliptic(M, e)
        assert abs(E - e * math.sin(E) - (M % (2 * math.pi))) < 1e-11
    for e, M in [(1.1, 0.5), (2.0, 10.0), (5.0, -3.0)]:
        H = solve_kepler_hyperbolic(M, e)
        assert abs(e * math.sinh(H) - H - M) < 1e-10 * (1 + abs(M))
    for Mp in [0.0, 0.5, 10.0, -3.0]:
        D = solve_barker(Mp)
        assert abs(D + D**3 / 3 - Mp) < 1e-12 * (1 + abs(Mp))


def test_analytic_propagation_conserves_energy_and_matches_initial(earth):
    mu = earth.mu
    r, v = state_from_elements(10_000e3, 0.3, 0.5, 0.2, 0.7, 0.4, mu)
    el0 = orbit_elements(r, v, mu=mu)
    for t in [0.0, 500.0, 3000.0, 2.5 * el0.period]:
        rr, vv, info = propagate_kepler(r, v, mu, t)
        el = orbit_elements(rr, vv, mu=mu)
        assert el.energy == pytest.approx(el0.energy, rel=1e-10)
        assert el.e == pytest.approx(el0.e, rel=1e-8)
    # bir periyot sonra aynı konum
    rr, vv, _ = propagate_kepler(r, v, mu, el0.period)
    assert np.linalg.norm(rr - r) / np.linalg.norm(r) < 1e-10
    assert np.linalg.norm(vv - v) / np.linalg.norm(v) < 1e-10


def test_parabolic_propagation(earth):
    mu = earth.mu
    r, v = state_from_parabolic(2 * 7_000e3, 0.4, 0.3, 0.5, 0.2, mu)
    el = orbit_elements(r, v, mu=mu)
    assert el.conic == "parabolic"
    rr, vv, _ = propagate_kepler(r, v, mu, 1000.0)
    el2 = orbit_elements(rr, vv, mu=mu)
    assert el2.conic == "parabolic"
    assert abs(el2.energy) < 1e-3 * abs(el.energy + 1e9) or abs(el2.energy) < 1.0
    assert np.linalg.norm(rr) > np.linalg.norm(r)


def test_hyperbolic_v_infinity(earth):
    mu = earth.mu
    r0 = np.array([7_000e3, 0.0, 0.0])
    vesc = math.sqrt(2 * mu / r0[0])
    v0 = np.array([0.0, 1.1 * vesc, 0.0])
    el = orbit_elements(r0, v0, mu=mu)
    assert el.conic == "hyperbolic" and el.energy > 0
    v_inf_expected = math.sqrt((1.1 * vesc) ** 2 - vesc**2)
    assert math.sqrt(2 * el.energy) == pytest.approx(v_inf_expected, rel=1e-12)
    rr, vv, _ = propagate_kepler(r0, v0, mu, 5000.0)
    el2 = orbit_elements(rr, vv, mu=mu)
    assert el2.energy == pytest.approx(el.energy, rel=1e-10)
    assert np.linalg.norm(rr) > 5 * r0[0]


def test_radial_raises(earth):
    r0 = np.array([7_000e3, 0.0, 0.0])
    v0 = np.array([1000.0, 0.0, 0.0])
    with pytest.raises(ValueError):
        propagate_kepler(r0, v0, earth.mu, 10.0)
    el = orbit_elements(r0, v0, mu=earth.mu)
    assert el.radial and el.conic == "radial"
