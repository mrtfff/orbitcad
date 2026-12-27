"""Analiz yardımcıları / Analysis helpers: fırlatma eşikleri, özet tablolar."""
from __future__ import annotations

import math
from typing import Any, Dict, Optional

import numpy as np

from .elements import orbit_elements, orbit_clears_surface
from .planet import Planet


def horizontal_orbit_thresholds(
    planet: Planet,
    altitude: float = 0.0,
    ball_radius: float = 0.0,
) -> Dict[str, float]:
    """Dairesel gezegen için yatay fırlatma eşikleri (inertial hızlar).

    - v_circular: yüzeyi sıyıran dairesel yörünge hızı sqrt(mu/r0)
    - v_min_no_impact: yatay fırlatmada yörüngenin periapsisi yüzey + top
      yarıçapının altına inmeyecek en küçük hız (küresel gezegen):
        v_min^2 = (2 mu / r0) * R_eff / (r0 + R_eff), R_eff = R + r_ball
    - v_escape: sqrt(2 mu / r0) (enerji eşiği)
    Burada r0 = R + ball_radius + altitude (top merkezi).
    """
    if planet.is_oblate:
        # oblate için yaklaşık: ortalama yarıçap kullanılır; kesin sonuç simülasyonda
        R = planet.radius
    else:
        R = planet.radius
    r0 = R + ball_radius + altitude
    mu = planet.mu
    R_eff = R + ball_radius
    v_circ = math.sqrt(mu / r0)
    v_esc = math.sqrt(2.0 * mu / r0)
    v_min = math.sqrt((2.0 * mu / r0) * R_eff / (r0 + R_eff))
    return {
        "R_mean_m": R,
        "r0_m": r0,
        "v_circular_m_s": v_circ,
        "v_min_no_impact_m_s": v_min,
        "v_escape_m_s": v_esc,
        "v_circular_km_s": v_circ / 1000.0,
        "v_min_no_impact_km_s": v_min / 1000.0,
        "v_escape_km_s": v_esc / 1000.0,
    }


def surface_launch_thresholds(
    planet: Planet,
    altitude: float = 0.0,
    latitude_deg: float = 0.0,
    ball_radius: float = 0.0,
) -> Dict[str, Any]:
    """Dönen gezegende doğuya/batıya YATAY fırlatma için yüzeye göre hızlar.

    Yerel yüzey hızı u = |Omega x r| = |omega| r cos(lat) (küresel modelde;
    oblate için r yüzey noktasına göre). Yatay fırlatmada inertial hız
    aynı doğrultuda u ile toplanır:
      doğuya:  v_rel = v_inertial - u
      batıya:  v_rel = v_inertial + u
    (v_inertial = v_c veya v_esc). Dikey/radyal fırlatmada ise yüzey hızı
    dik olduğundan v_rel = sqrt(v_inertial^2 - u^2); genel azimut A için
    v_rel = sqrt(v_inertial^2 - u^2 cos^2 A) - u sin A.
    """
    up = np.array([math.cos(math.radians(latitude_deg)), 0.0, math.sin(math.radians(latitude_deg))])
    r_s = planet.surface_radius_dir(up)
    r0 = r_s + ball_radius + altitude
    mu = planet.mu
    v_c = math.sqrt(mu / r0)
    v_esc = math.sqrt(2.0 * mu / r0)
    # yüzey hızı büyüklüğü (r0 noktasında)
    u = abs(planet.omega) * r0 * math.cos(math.radians(latitude_deg))
    th = horizontal_orbit_thresholds(planet, altitude, ball_radius)
    return {
        "latitude_deg": latitude_deg,
        "r0_m": r0,
        "v_circular_inertial_m_s": v_c,
        "v_escape_inertial_m_s": v_esc,
        "surface_speed_east_m_s": u,
        "v_rel_circular_east_m_s": max(0.0, v_c - u),
        "v_rel_circular_west_m_s": v_c + u,
        "v_rel_escape_east_m_s": max(0.0, v_esc - u),
        "v_rel_escape_west_m_s": v_esc + u,
        "v_rel_escape_radial_m_s": math.sqrt(max(0.0, v_esc**2 - u**2)),
        "v_rel_circular_radial_m_s": math.sqrt(max(0.0, v_c**2 - u**2)),
        "v_min_no_impact_inertial_m_s": th["v_min_no_impact_m_s"],
    }


def orbit_report(planet: Planet, r_vec, v_vec, ball_radius: float = 0.0, use_j2: bool = False) -> Dict[str, Any]:
    """Durum vektörü için kapsamlı özet (elemanlar + çarpışma + enerji)."""
    els = orbit_elements(r_vec, v_vec, mu=planet.mu, planet=planet if use_j2 else None)
    els_kepler = orbit_elements(r_vec, v_vec, mu=planet.mu)
    clears = orbit_clears_surface(els_kepler, planet, ball_radius=ball_radius)
    r = np.asarray(r_vec, dtype=float)
    v = np.asarray(v_vec, dtype=float)
    return {
        "elements": els.to_dict(),
        "elements_kepler": els_kepler.to_dict(),
        "clears_surface": clears,
        "altitude_m": planet.altitude(r) - ball_radius,
        "escape_speed_here_m_s": planet.escape_speed(r) if use_j2 else math.sqrt(2.0 * planet.mu / np.linalg.norm(r)),
        "v_over_v_escape": float(np.linalg.norm(v)) / (planet.escape_speed(r) if use_j2 else math.sqrt(2.0 * planet.mu / np.linalg.norm(r))),
        "energy_kepler_J_kg": els_kepler.energy,
        "energy_with_j2_J_kg": els.energy,
    }
