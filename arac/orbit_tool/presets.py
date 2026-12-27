"""Gezegen presetleri / Planet presets.

Değerler NASA Planetary Fact Sheets, JPL Solar System Dynamics ve IAU
nominal sabitlerine dayanır (ayrıntılı kaynaklar: arastirma/12-...).
R = hacim ortalaması yarıçap; M = kütle; omega = yan dönme (sidereal) açısal hızı;
f = basıklık; J2 = ikinci zonal harmonik; yörünge yarıçapı = yıldız/ebeveyn
etrafındaki yarı büyük eksen (SOI hesabı için).
"""
from __future__ import annotations

import math
from typing import Dict, List, Optional

from . import constants as C
from .planet import Atmosphere, Planet
from .elements import hill_radius, laplace_soi


def _soi_pair(a_orb: float, m_body: float, m_parent: float) -> tuple[Optional[float], Optional[float]]:
    if a_orb <= 0 or m_body <= 0 or m_parent <= 0:
        return None, None
    return laplace_soi(a_orb, m_body, m_parent), hill_radius(a_orb, m_body, m_parent)


# ---------------------------------------------------------------------------
# Gerçekçi cisimler / Realistic bodies
# ---------------------------------------------------------------------------
def _real_bodies() -> Dict[str, Planet]:
    out: Dict[str, Planet] = {}

    # --- Dünya ---
    earth_soi, earth_hill = _soi_pair(C.AU, C.EARTH_MASS, C.SUN_MASS)
    out["earth"] = Planet(
        name="Dünya",
        mass=C.EARTH_MASS,
        radius=C.EARTH_MEAN_RADIUS,
        omega=C.EARTH_OMEGA,
        shape="oblate",
        flattening=C.EARTH_FLATTENING,
        j2=C.EARTH_J2,
        atmosphere=Atmosphere(enabled=True, rho0=1.225, scale_height=8500.0, top_altitude=100_000.0, reference="US Standard Atmosphere 1976 (troposfer yaklaşımı)"),
        soi_radius=earth_soi,
        hill_radius_ref=earth_hill,
        description="Dönen + basık referans gezegen",
    )

    # --- Ay ---
    moon_a = 384_400e3
    moon_soi, moon_hill = _soi_pair(moon_a, 7.346e22, C.EARTH_MASS)
    out["moon"] = Planet(
        name="Ay",
        mass=7.346e22,
        radius=1_737_400.0,
        omega=2.6617e-6,
        shape="sphere",
        j2=0.0,
        atmosphere=Atmosphere(enabled=False),
        soi_radius=moon_soi,
        hill_radius_ref=moon_hill,
        description="Dünya'nın uydusu; küresel dönen model",
    )

    # --- Mars ---
    mars_soi, mars_hill = _soi_pair(1.523679 * C.AU, 6.4171e23, C.SUN_MASS)
    out["mars"] = Planet(
        name="Mars",
        mass=6.4171e23,
        radius=3_389_500.0,
        omega=7.088218e-5,
        shape="oblate",
        flattening=1.0 / 169.8,
        j2=1.96045e-3,
        atmosphere=Atmosphere(enabled=True, rho0=0.020, scale_height=11_100.0, top_altitude=200_000.0, reference="NASA Mars Fact Sheet (yaklaşık)"),
        soi_radius=mars_soi,
        hill_radius_ref=mars_hill,
        description="Basık + ince atmosfer",
    )

    # --- Merkür ---
    merc_soi, merc_hill = _soi_pair(0.387098 * C.AU, 3.3011e23, C.SUN_MASS)
    out["mercury"] = Planet(
        name="Merkür",
        mass=3.3011e23,
        radius=2_439_700.0,
        omega=1.2400e-6,
        shape="sphere",
        atmosphere=Atmosphere(enabled=False),
        soi_radius=merc_soi,
        hill_radius_ref=merc_hill,
        description="Küçük, atmosfersiz, yavaş dönen",
    )

    # --- Venüs ---
    venus_soi, venus_hill = _soi_pair(0.723332 * C.AU, 4.8675e24, C.SUN_MASS)
    out["venus"] = Planet(
        name="Venüs",
        mass=4.8675e24,
        radius=6_051_800.0,
        omega=-2.992e-7,  # retrograde
        shape="sphere",
        atmosphere=Atmosphere(enabled=True, rho0=65.0, scale_height=15_900.0, top_altitude=250_000.0, reference="Venus atmosferi (yaklaşık)"),
        soi_radius=venus_soi,
        hill_radius_ref=venus_hill,
        description="Retrograd dönüş, çok yoğun atmosfer",
    )

    # --- Jüpiter ---
    jup_soi, jup_hill = _soi_pair(5.2044 * C.AU, 1.898125e27, C.SUN_MASS)
    out["jupiter"] = Planet(
        name="Jüpiter",
        mass=1.898125e27,
        radius=69_911_000.0,
        omega=1.7585e-4,
        shape="oblate",
        flattening=0.06487,
        j2=1.4697e-2,
        atmosphere=Atmosphere(enabled=True, rho0=0.16, scale_height=27_000.0, top_altitude=1_000_000.0, reference="1 bar seviyesi (yaklaşık)"),
        soi_radius=jup_soi,
        hill_radius_ref=jup_hill,
        description="Gaz devi; güçlü basıklık ve J2",
    )

    # --- Satürn ---
    sat_soi, sat_hill = _soi_pair(9.5826 * C.AU, 5.68317e26, C.SUN_MASS)
    out["saturn"] = Planet(
        name="Satürn",
        mass=5.68317e26,
        radius=58_232_000.0,
        omega=1.6379e-4,
        shape="oblate",
        flattening=0.09796,
        j2=1.6298e-2,
        atmosphere=Atmosphere(enabled=True, rho0=0.19, scale_height=59_500.0, top_altitude=1_000_000.0, reference="1 bar seviyesi (yaklaşık)"),
        soi_radius=sat_soi,
        hill_radius_ref=sat_hill,
        description="En basık gaz devi",
    )

    # --- Uranüs ---
    ura_soi, ura_hill = _soi_pair(19.2184 * C.AU, 8.68099e25, C.SUN_MASS)
    out["uranus"] = Planet(
        name="Uranüs",
        mass=8.68099e25,
        radius=25_362_000.0,
        omega=-1.0125e-4,  # retrograde
        shape="oblate",
        flattening=0.0229,
        j2=3.343e-3,
        atmosphere=Atmosphere(enabled=True, rho0=0.10, scale_height=27_700.0, top_altitude=1_000_000.0, reference="yaklaşık"),
        soi_radius=ura_soi,
        hill_radius_ref=ura_hill,
        description="Yan yatmış (98°) dönen gaz devi",
    )

    # --- Neptün ---
    nep_soi, nep_hill = _soi_pair(30.11 * C.AU, 1.024092e26, C.SUN_MASS)
    out["neptune"] = Planet(
        name="Neptün",
        mass=1.024092e26,
        radius=24_622_000.0,
        omega=1.083e-4,
        shape="oblate",
        flattening=0.0171,
        j2=3.408e-3,
        atmosphere=Atmosphere(enabled=True, rho0=0.13, scale_height=27_000.0, top_altitude=1_000_000.0, reference="yaklaşık"),
        soi_radius=nep_soi,
        hill_radius_ref=nep_hill,
        description="Buz devi",
    )

    # --- Plüton ---
    pluto_soi, pluto_hill = _soi_pair(39.482 * C.AU, 1.303e22, C.SUN_MASS)
    out["pluto"] = Planet(
        name="Plüton",
        mass=1.303e22,
        radius=1_188_300.0,
        omega=1.138e-5,
        shape="sphere",
        atmosphere=Atmosphere(enabled=False),
        soi_radius=pluto_soi,
        hill_radius_ref=pluto_hill,
        description="Cüce gezegen",
    )

    # --- Ceres ---
    ceres_soi, ceres_hill = _soi_pair(2.77 * C.AU, 9.38416e20, C.SUN_MASS)
    out["ceres"] = Planet(
        name="Ceres",
        mass=9.38416e20,
        radius=469_700.0,
        omega=1.923e-4,
        shape="sphere",
        atmosphere=Atmosphere(enabled=False),
        soi_radius=ceres_soi,
        hill_radius_ref=ceres_hill,
        description="Asteroit kuşağı cüce gezegeni",
    )

    # --- Vesta ---
    vesta_soi, vesta_hill = _soi_pair(2.362 * C.AU, 2.5903e20, C.SUN_MASS)
    out["vesta"] = Planet(
        name="Vesta",
        mass=2.5903e20,
        radius=261_400.0,
        omega=3.267e-4,
        shape="sphere",
        atmosphere=Atmosphere(enabled=False),
        soi_radius=vesta_soi,
        hill_radius_ref=vesta_hill,
        description="Düzensiz asteroit; küre yaklaşımı",
    )

    # --- Titan ---
    titan_a = 1_221_870e3
    titan_soi, titan_hill = _soi_pair(titan_a, 1.34525e23, 1.898125e27)
    out["titan"] = Planet(
        name="Titan",
        mass=1.34525e23,
        radius=2_574_760.0,
        omega=4.561e-6,
        shape="sphere",
        atmosphere=Atmosphere(enabled=True, rho0=5.3, scale_height=20_700.0, top_altitude=600_000.0, reference="Titan azot atmosferi (yaklaşık)"),
        soi_radius=titan_soi,
        hill_radius_ref=titan_hill,
        description="Kalın atmosferli Satürn uydusu",
    )

    # --- Ganymede ---
    gan_a = 1_070_400e3
    gan_soi, gan_hill = _soi_pair(gan_a, 1.4815e23, 1.898125e27)
    out["ganymede"] = Planet(
        name="Ganymede",
        mass=1.4815e23,
        radius=2_631_200.0,
        omega=1.016e-5,
        shape="sphere",
        atmosphere=Atmosphere(enabled=False),
        soi_radius=gan_soi,
        hill_radius_ref=gan_hill,
        description="Güneş sisteminin en büyük uydusu",
    )

    # --- Europa ---
    eur_a = 671_100e3
    eur_soi, eur_hill = _soi_pair(eur_a, 4.7998e22, 1.898125e27)
    out["europa"] = Planet(
        name="Europa",
        mass=4.7998e22,
        radius=1_560_800.0,
        omega=C.rotation_rate_from_period(85.228 * 3600.0),  # 3.551 d
        shape="sphere",
        atmosphere=Atmosphere(enabled=False),
        soi_radius=eur_soi,
        hill_radius_ref=eur_hill,
        description="Buzlu Jüpiter uydusu",
    )

    # --- Enceladus ---
    enc_a = 238_040e3
    enc_soi, enc_hill = _soi_pair(enc_a, 1.08027e20, 5.68317e26)
    out["enceladus"] = Planet(
        name="Enceladus",
        mass=1.08027e20,
        radius=252_100.0,
        omega=5.307e-5,
        shape="sphere",
        atmosphere=Atmosphere(enabled=False),
        soi_radius=enc_soi,
        hill_radius_ref=enc_hill,
        description="Küçük buzul uydu",
    )

    # --- Mimas ---
    mim_a = 185_540e3
    mim_soi, mim_hill = _soi_pair(mim_a, 3.7509e19, 5.68317e26)
    out["mimas"] = Planet(
        name="Mimas",
        mass=3.7509e19,
        radius=198_200.0,
        omega=C.rotation_rate_from_period(22.618 * 3600.0),  # 0.942 d
        shape="sphere",
        atmosphere=Atmosphere(enabled=False),
        soi_radius=mim_soi,
        hill_radius_ref=mim_hill,
        description="Küçük buzul uydu; küre yaklaşımı",
    )

    return out


def _small_bodies() -> Dict[str, Planet]:
    """Küçük gezengenekler / small 'planetesimal' spheres (math. models)."""
    specs = [
        ("gezengenek_1m_kaya", "Kaya topu 1 m", 1.0, C.DENSITY_ROCK, 0.0),
        ("gezengenek_10m_kaya", "Kaya topu 10 m", 10.0, C.DENSITY_ROCK, 0.0),
        ("gezengenek_1km_kaya", "Kaya gezengeneği 1 km", 1_000.0, C.DENSITY_ROCK, 0.0),
        ("gezengenek_10km_demir", "Demir gezengeneği 10 km", 10_000.0, C.DENSITY_IRON, 0.0),
        ("gezengenek_100km_buz", "Buz gezengeneği 100 km", 100_000.0, C.DENSITY_ICE, 0.0),
        ("gezengenek_1000km_kaya", "Kaya gezengeneği 1000 km", 1_000_000.0, C.DENSITY_ROCK, 0.0),
    ]
    out: Dict[str, Planet] = {}
    for key, name, R, rho, omega in specs:
        out[key] = Planet.from_parameters(
            name=name,
            R=R,
            rho=rho,
            omega=omega,
            shape="sphere",
            atmosphere=Atmosphere(enabled=False),
            description="Küçük gezengenek (küre, sabit yoğunluk)",
        )
    return out


_PRESETS: Optional[Dict[str, Planet]] = None


def all_presets() -> Dict[str, Planet]:
    global _PRESETS
    if _PRESETS is None:
        _PRESETS = {}
        _PRESETS.update(_real_bodies())
        _PRESETS.update(_small_bodies())
    return _PRESETS


def get_preset(name: str) -> Planet:
    key = name.strip().lower()
    presets = all_presets()
    if key not in presets:
        raise KeyError(f"Bilinmeyen preset: {name!r}. Mevcut: {', '.join(sorted(presets))}")
    # Kopya döndür (çağıran değiştirirse preset bozulmasın)
    p = presets[key]
    return Planet(
        name=p.name,
        mass=p.mass,
        radius=p.radius,
        omega=p.omega,
        shape=p.shape,
        flattening=p.flattening,
        j2=p.j2,
        atmosphere=Atmosphere(**{**p.atmosphere.__dict__}),
        soi_radius=p.soi_radius,
        hill_radius_ref=p.hill_radius_ref,
        description=p.description,
    )


def list_presets() -> List[Dict[str, object]]:
    rows = []
    for key, p in all_presets().items():
        s = p.summary()
        rows.append(
            {
                "key": key,
                "name": p.name,
                "shape": p.shape,
                "rotation_mode": p.rotation_mode,
                "R_km": p.radius / 1000.0,
                "M_kg": p.mass,
                "g_m_s2": p.g,
                "rho_kg_m3": p.density,
                "v_esc_km_s": s["escape_speed_mean_m_s"] / 1000.0,
                "period_h": s["rotation_period_h"],
                "J2": p.j2_value,
                "atmosphere": p.atmosphere.enabled,
                "soi_km": None if p.soi_radius is None else p.soi_radius / 1000.0,
            }
        )
    return rows
