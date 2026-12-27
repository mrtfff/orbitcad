"""Fiziksel sabitler ve birim dönüşümleri / Physical constants and unit helpers.

Tüm iç hesaplar SI birimleriyle yapılır: m, kg, s, rad, rad/s.
All internal calculations use SI units: m, kg, s, rad, rad/s.
"""
from __future__ import annotations

import math

# --- Temel sabitler / Fundamental constants ---------------------------------
# CODATA 2022 recommended value (uncertainty 1.5e-15 in G's last digits)
G = 6.67430e-11  # m^3 kg^-1 s^-2
G_UNCERTAINTY = 1.5e-15
G0_STD = 9.80665  # standart yerçekimi ivmesi / standard gravity (m/s^2)

# --- Dünya (referans) -------------------------------------------------------
# IAU 2015 Resolution B3 nominal equatorial radius, and NASA/IAU mean radius.
EARTH_EQUATORIAL_RADIUS = 6.3781e6  # m (IAU 2015 nominal R_eE, rounded)
EARTH_EQUATORIAL_RADIUS_WGS84 = 6.378137e6  # m
EARTH_MEAN_RADIUS = 6.3710e6  # m (volumetric mean radius, NASA)
EARTH_POLAR_RADIUS = 6.356752314245e6  # m (WGS84)
EARTH_FLATTENING = 1.0 / 298.257223563  # WGS84
# IERS 2010 / WGS 84 best estimate of Earth's GM (IAU 2015 Res. B3 nominal GM_E^N = 3.986004e14 m^3/s^2)
EARTH_MU = 3.986004418e14  # m^3/s^2 (IERS 2010 / WGS 84; not the rounded IAU nominal)
EARTH_MASS = EARTH_MU / G  # kg (GM_E / G = ~5.97221967e24 kg, CODATA 2022 G)
EARTH_MASS_NASA_ROUNDED = 5.9722e24  # kg (NASA fact sheet, rounded)
EARTH_OMEGA = 7.2921150e-5  # rad/s (sidereal rotation rate, WGS84)
EARTH_J2 = 1.08262668e-3  # Earth's dynamical form factor (EGM2008 / WGS84)
EARTH_MEAN_DENSITY = 5514.0  # kg/m^3 (approx.)
EARTH_SURFACE_GRAV = EARTH_MU / EARTH_MEAN_RADIUS**2  # 9.820... m/s^2 (GM/R_mean^2)
EARTH_STANDARD_G = 9.80665  # m/s^2 (effective, incl. rotation/oblateness, sea level)
EARTH_ESCAPE_SPEED_MEAN = math.sqrt(2 * EARTH_MU / EARTH_MEAN_RADIUS)  # ~11186 m/s
EARTH_CIRCULAR_SPEED_MEAN = math.sqrt(EARTH_MU / EARTH_MEAN_RADIUS)  # ~7909 m/s

# --- Güneş ve astronomik birimler / Sun & astronomical units ----------------
SUN_MU = 1.32712440018e20  # m^3/s^2 (IAU nominal GM_sun)
SUN_MASS = SUN_MU / G  # kg
AU = 149597870700.0  # m (IAU 2012 exact)
DAY = 86400.0  # s
SIDEREAL_DAY = 86164.0905  # s
JULIAN_YEAR = 365.25 * DAY  # s
GREGORIAN_YEAR = 365.2425 * DAY  # s
DEG = math.pi / 180.0
ARCMIN = DEG / 60.0
ARCSEC = DEG / 3600.0

# Yaygın kütle/yoğunluk referansları / common density references (kg/m^3)
DENSITY_ICE = 917.0
DENSITY_REGOLITH = 1500.0
DENSITY_ROCK = 2700.0
DENSITY_IRON = 7874.0
DENSITY_OSMIUM = 22590.0


def rotation_rate_from_period(period_s: float) -> float:
    """Açısal hız (rad/s) from rotation period in seconds."""
    if period_s <= 0:
        raise ValueError("Dönme periyodu pozitif olmalı / rotation period must be positive")
    return 2.0 * math.pi / period_s


def rotation_period_from_rate(omega: float) -> float:
    """Dönme periyodu (s) from angular speed in rad/s (mutlak değer)."""
    w = abs(omega)
    if w == 0:
        return math.inf
    return 2.0 * math.pi / w


def earth_radii(length_m: float) -> float:
    """Uzunluğu Dünya ortalama yarıçapı katına çevir."""
    return length_m / EARTH_MEAN_RADIUS


def earth_gravities(accel_ms2: float) -> float:
    """İvmeyi Dünya ortalama yüzey çekimi (GM/R_mean^2) katına çevir."""
    return accel_ms2 / EARTH_SURFACE_GRAV


def earth_masses(mass_kg: float) -> float:
    return mass_kg / EARTH_MASS


def earth_densities(rho: float) -> float:
    return rho / EARTH_MEAN_DENSITY


def escape_speed_point(mu: float, r: float) -> float:
    """Küresel kütleçekimi için kaçış hızı / point-mass escape speed."""
    return math.sqrt(2.0 * mu / r)


def circular_speed_point(mu: float, r: float) -> float:
    return math.sqrt(mu / r)
