"""Kuvvetler: kütleçekimi (J2 dahil), atmosfer sürüklemesi, itki / Forces."""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Optional, Tuple

import numpy as np

from . import constants as C
from .planet import Planet


@dataclass
class ObjectSpec:
    """Fırlatılan nesne / projectile."""

    mass: float = 0.43  # kg (itki yoksa toplam kütle; sürekli itkide kuru kütle)
    radius: float = 0.11  # m (top yarıçapı; çarpışma ve kesit alanı için)
    drag_coefficient: float = 0.47
    area: Optional[float] = None  # m^2; None ise pi r^2
    name: str = "top"

    def __post_init__(self) -> None:
        if self.mass <= 0:
            raise ValueError("Nesne kütlesi pozitif olmalı")
        if self.radius < 0:
            raise ValueError("Nesne yarıçapı negatif olamaz")
        if self.drag_coefficient < 0:
            raise ValueError("C_D negatif olamaz")

    @property
    def cross_section_area(self) -> float:
        return math.pi * self.radius**2 if self.area is None else float(self.area)


@dataclass
class ThrustSpec:
    """İtki konfigürasyonu.

    mode = "impulse": t=0'da anlık delta_v (yön: direction).
    mode = "constant": sabit itki F [N], Isp [s], yakıt kütlesi [kg];
        başlangıç kütlesi = object.mass + propellant_mass_kg (object.mass = kuru kütle).
        mdot = F / (Isp * g0); yanma süresi = min(propellant/mdot, max_duration_s).
    direction: "prograde" | "retrograde" | "radial_out" | "radial_in" |
               "tangential" (hızın yerey göre teğetsel bileşeni) | "fixed".
    """

    mode: str = "impulse"
    delta_v: float = 0.0
    direction: str = "prograde"
    fixed_vector: Tuple[float, float, float] = (0.0, 1.0, 0.0)
    thrust_N: float = 0.0
    isp_s: float = 300.0
    propellant_mass_kg: float = 0.0
    max_duration_s: Optional[float] = None

    def __post_init__(self) -> None:
        if self.mode not in ("impulse", "constant"):
            raise ValueError("thrust mode 'impulse' veya 'constant' olmalı")
        if self.direction not in ("prograde", "retrograde", "radial_out", "radial_in", "tangential", "fixed"):
            raise ValueError("Geçersiz itki yönü")
        if self.mode == "constant":
            if self.thrust_N < 0 or self.isp_s <= 0:
                raise ValueError("Sabit itkide thrust_N >= 0 ve isp_s > 0 gerekli")
            if self.propellant_mass_kg < 0:
                raise ValueError("Yakıt kütlesi negatif olamaz")

    @property
    def exhaust_velocity(self) -> float:
        return self.isp_s * C.G0_STD

    @property
    def mass_flow(self) -> float:
        if self.mode != "constant" or self.thrust_N <= 0:
            return 0.0
        return self.thrust_N / self.exhaust_velocity

    def burn_duration(self) -> float:
        """Yakıt bitene veya max_duration'a kadar yanma süresi [s]."""
        if self.mode != "constant" or self.thrust_N <= 0 or self.propellant_mass_kg <= 0:
            return 0.0
        t_fuel = self.propellant_mass_kg / self.mass_flow
        if self.max_duration_s is not None:
            return min(t_fuel, self.max_duration_s)
        return t_fuel

    def total_delta_v_ideal(self, dry_mass_kg: float) -> float:
        """Roket denklemi (yerçekimi/sürükleme yok) ile ideal delta-v [m/s]."""
        if self.mode == "impulse":
            return abs(self.delta_v)
        if self.thrust_N <= 0 or self.propellant_mass_kg <= 0 or dry_mass_kg <= 0:
            return 0.0
        return self.exhaust_velocity * math.log((dry_mass_kg + self.propellant_mass_kg) / dry_mass_kg)


def direction_vector(
    direction: str,
    r_vec: np.ndarray,
    v_vec: np.ndarray,
    fixed_vector: Tuple[float, float, float] = (0.0, 1.0, 0.0),
) -> np.ndarray:
    """İtki yönü birim vektörü."""
    r = np.asarray(r_vec, dtype=float)
    v = np.asarray(v_vec, dtype=float)
    rhat = r / np.linalg.norm(r)
    vn = float(np.linalg.norm(v))
    if direction == "prograde" and vn > 0:
        return v / vn
    if direction == "retrograde" and vn > 0:
        return -v / vn
    if direction == "radial_out":
        return rhat
    if direction == "radial_in":
        return -rhat
    if direction == "tangential":
        vt = v - float(np.dot(v, rhat)) * rhat
        n = float(np.linalg.norm(vt))
        return vt / n if n > 0 else rhat
    if direction == "fixed":
        f = np.asarray(fixed_vector, dtype=float)
        n = float(np.linalg.norm(f))
        if n == 0:
            raise ValueError("fixed_vector sıfır olamaz")
        return f / n
    # prograde/retrograde fakat hız sıfır: güvenli geri dönüş
    return rhat


def current_mass(obj: ObjectSpec, thrust: Optional[ThrustSpec], t: float) -> float:
    """t anındaki kütle [kg] (sürekli itkide yakıt azalır)."""
    if thrust is None or thrust.mode != "constant" or thrust.thrust_N <= 0 or thrust.propellant_mass_kg <= 0:
        return obj.mass
    tb = thrust.burn_duration()
    if t <= 0.0:
        return obj.mass + thrust.propellant_mass_kg
    if t >= tb:
        used = min(thrust.mass_flow * tb, thrust.propellant_mass_kg)
        return obj.mass + thrust.propellant_mass_kg - used
    return obj.mass + thrust.propellant_mass_kg - thrust.mass_flow * t


def mass_at_time(obj: ObjectSpec, thrust: Optional[ThrustSpec], t: float) -> float:
    return current_mass(obj, thrust, t)


def drag_acceleration(
    planet: Planet,
    r_vec: np.ndarray,
    v_vec: np.ndarray,
    mass: float,
    obj: ObjectSpec,
    atmosphere_enabled: bool = True,
) -> np.ndarray:
    """Atmosferik sürükleme ivmesi (atmosfer gezegenle döner)."""
    if not atmosphere_enabled or not planet.atmosphere.enabled or mass <= 0:
        return np.zeros(3)
    altitude = planet.altitude(r_vec)
    rho = planet.atmosphere.density(altitude)
    if rho <= 0.0:
        return np.zeros(3)
    v_rel = np.asarray(v_vec, dtype=float) - planet.surface_velocity(r_vec)
    speed_rel = float(np.linalg.norm(v_rel))
    if speed_rel == 0.0:
        return np.zeros(3)
    a = -0.5 * rho * obj.drag_coefficient * obj.cross_section_area / mass * speed_rel * v_rel
    return a


def thrust_acceleration(
    planet: Planet,
    r_vec: np.ndarray,
    v_vec: np.ndarray,
    t: float,
    obj: ObjectSpec,
    thrust: Optional[ThrustSpec],
) -> np.ndarray:
    """Sürekli itki ivmesi [m/s^2] (yakıt bittiyse veya süre dolduysa 0)."""
    if thrust is None or thrust.mode != "constant" or thrust.thrust_N <= 0 or thrust.propellant_mass_kg <= 0:
        return np.zeros(3)
    tb = thrust.burn_duration()
    if t < 0.0 or t >= tb:
        return np.zeros(3)
    m = current_mass(obj, thrust, t)
    if m <= 0:
        return np.zeros(3)
    u = direction_vector(thrust.direction, r_vec, v_vec, thrust.fixed_vector)
    return (thrust.thrust_N / m) * u


def total_acceleration(
    planet: Planet,
    r_vec: np.ndarray,
    v_vec: np.ndarray,
    t: float,
    obj: ObjectSpec,
    thrust: Optional[ThrustSpec] = None,
    atmosphere_enabled: bool = False,
    use_j2: bool = True,
) -> np.ndarray:
    """Toplam ivme [m/s^2]: kütleçekimi + (J2) + sürükleme + itki."""
    r = np.asarray(r_vec, dtype=float)
    v = np.asarray(v_vec, dtype=float)
    mu = planet.mu
    rn = float(np.linalg.norm(r))
    a = -mu * r / rn**3
    if use_j2 and planet.is_oblate and planet.j2_value != 0.0:
        re = planet.equatorial_radius
        z2 = (r[2] / rn) ** 2
        fac = 1.5 * planet.j2_value * mu * re**2 / rn**5
        a += np.array(
            [
                fac * r[0] * (5.0 * z2 - 1.0),
                fac * r[1] * (5.0 * z2 - 1.0),
                fac * r[2] * (5.0 * z2 - 3.0),
            ]
        )
    m = current_mass(obj, thrust, t)
    a += drag_acceleration(planet, r, v, m, obj, atmosphere_enabled=atmosphere_enabled)
    a += thrust_acceleration(planet, r, v, t, obj, thrust)
    return a
