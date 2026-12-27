"""Fırlatma geometrisi / Launch geometry and initial state construction.

Koordinat sistemi / Frame:
- Inertial, gezegen merkezli, z = dönme ekseni, x-y = ekvator düzlemi.
- Fırlatma noktası: jeodezik enlem (oblate için) / jeosentrik enlem (küre için),
  boylam lambda; yerel çerçeve ENU: up (yüzey normali), east, north.
- `altitude`: fırlatma platformunun (topun alt noktasının) yüzeyden yüksekliği.
  Top merkezi: yüzey noktası + (altitude + ball_radius) * up.
- `elevation_deg`: yerel yatayın üstüne açı (flight path angle gamma):
  0 = tam yatay, 90 = dik yukarı, negatif = aşağı.
- `azimuth_deg`: kuzeyden saat yönünde (0 = kuzey, 90 = doğu, 180 = güney).
- `speed`: varsayılan olarak yüzeye (yerel zemine) göre hız; `speed_frame="inertial"`
  ise inertial çerçevedeki hız.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Dict, Tuple

import numpy as np

from .planet import Planet

# Olay tespitinde t=0'da sıfır clearance sorununu önlemek için küçük ofset [m]
_CLEARANCE_EPS = 1e-6


@dataclass
class LaunchConfig:
    altitude: float = 0.0  # m, platform yüksekliği (yerden)
    latitude_deg: float = 0.0  # derece, jeodezik (oblate) / jeosentrik (küre)
    longitude_deg: float = 0.0
    azimuth_deg: float = 90.0  # kuzeyden saat yönü; 90 = doğu
    elevation_deg: float = 0.0  # ufkun üstüne; 0 = yatay
    speed: float = 7800.0  # m/s
    speed_frame: str = "surface"  # "surface" | "inertial"

    def __post_init__(self) -> None:
        if self.altitude < 0:
            raise ValueError("altitude negatif olamaz")
        if not (-90.0 <= self.latitude_deg <= 90.0):
            raise ValueError("latitude_deg [-90, 90] aralığında olmalı")
        if not (-90.0 <= self.elevation_deg <= 90.0):
            raise ValueError("elevation_deg [-90, 90] aralığında olmalı")
        if self.speed < 0:
            raise ValueError("speed negatif olamaz")
        if self.speed_frame not in ("surface", "inertial"):
            raise ValueError("speed_frame 'surface' veya 'inertial' olmalı")


def local_frame(latitude_deg: float, longitude_deg: float = 0.0):
    """Yerel ENU birim vektörleri (up, east, north) ve enlem/boylam (rad)."""
    lat = math.radians(latitude_deg)
    lon = math.radians(longitude_deg)
    cl, sl = math.cos(lat), math.sin(lat)
    co, so = math.cos(lon), math.sin(lon)
    up = np.array([cl * co, cl * so, sl])
    east = np.array([-so, co, 0.0])
    north = np.array([-sl * co, -sl * so, cl])
    return up, east, north, lat, lon


def launch_point(planet: Planet, latitude_deg: float, longitude_deg: float = 0.0):
    """Yüzey noktası ve yerel çerçeve.

    Küre: r_surf = R * up (jeosentrik enlem).
    Oblate: jeodezik enlem kullanılır; yüzey noktası elipsoid üzerinde,
    up = elipsoid dış normali.
    """
    up, east, north, lat, lon = local_frame(latitude_deg, longitude_deg)
    if not planet.is_oblate:
        r_surf = planet.radius * up
    else:
        re = planet.equatorial_radius
        e2 = 2.0 * planet.flattening - planet.flattening**2
        n_curv = re / math.sqrt(1.0 - e2 * math.sin(lat) ** 2)
        r_surf = np.array(
            [
                n_curv * math.cos(lat) * math.cos(lon),
                n_curv * math.cos(lat) * math.sin(lon),
                n_curv * (1.0 - e2) * math.sin(lat),
            ]
        )
    return r_surf, up, east, north


def launch_state(
    planet: Planet,
    launch: LaunchConfig,
    ball_radius: float = 0.0,
) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """Fırlatma konfigürasyonundan inertial başlangıç durumu (r0, v0) üret."""
    if ball_radius < 0:
        raise ValueError("ball_radius negatif olamaz")
    r_surf, up, east, north = launch_point(planet, launch.latitude_deg, launch.longitude_deg)
    lat_rad = math.radians(launch.latitude_deg)
    gamma = math.radians(launch.elevation_deg)
    az = math.radians(launch.azimuth_deg)

    # Yerel yatay yön (azimut): 0 = kuzey, 90 = doğu
    horiz = math.sin(az) * east + math.cos(az) * north
    direction = math.cos(gamma) * horiz + math.sin(gamma) * up
    direction = direction / np.linalg.norm(direction)

    # Topun merkezi: platform + top yarıçapı; t=0 olayı için mikroskobik ofset
    radial_center_extra = launch.altitude + ball_radius + _CLEARANCE_EPS
    r0 = r_surf + radial_center_extra * up

    v_surface = planet.surface_velocity(r0)  # Omega x r0 (static ise 0)
    v_rel = launch.speed * direction
    if launch.speed_frame == "surface":
        v0 = v_rel + v_surface
    else:
        v0 = v_rel.copy()

    gamma_deg = launch.elevation_deg
    if abs(math.cos(gamma)) > 1e-12:
        inclination = math.acos(
            float(np.clip(math.sin(az) * math.cos(lat_rad), -1.0, 1.0))
        )
        inclination_deg = math.degrees(inclination)
    else:
        inclination_deg = None

    meta: Dict[str, Any] = {
        "latitude_deg": launch.latitude_deg,
        "longitude_deg": launch.longitude_deg,
        "altitude_platform_m": launch.altitude,
        "ball_radius_m": ball_radius,
        "r_surface_m": float(np.linalg.norm(r_surf)),
        "r0_m": float(np.linalg.norm(r0)),
        "clearance0_m": float(np.linalg.norm(r0)) - planet.surface_radius_dir(r0 / np.linalg.norm(r0)) - ball_radius,
        "v_surface_m_s": float(np.linalg.norm(v_surface)),
        "v_surface_vector_m_s": v_surface.tolist(),
        "v_rel_m_s": float(np.linalg.norm(v_rel)),
        "v0_m_s": float(np.linalg.norm(v0)),
        "speed_frame": launch.speed_frame,
        "elevation_deg": gamma_deg,
        "azimuth_deg": launch.azimuth_deg,
        "direction_vector": direction.tolist(),
        "inclination_deg": inclination_deg,
        "equatorial_rotation_boost_m_s": float(planet.omega * planet.equatorial_radius) if planet.is_rotating else 0.0,
    }
    return r0, v0, meta
