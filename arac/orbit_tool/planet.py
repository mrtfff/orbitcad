"""Gezegen modeli / Planet model.

Bağımsız parametre çifti: (R, M), (R, g), (R, rho), (M, rho), (M, g), (g, rho).
Burada R = hacim ortalaması yarıçap (volumetric mean radius), g = GM/R^2
(gravitasyonel yüzey çekimi, merkezkaç dahil değil), rho = M / ((4/3) pi R^3).

Basıklık (oblate) modelinde:
    R_e = R * (1 - f)^(-1/3),  R_p = R_e * (1 - f)
    R = (R_e^2 R_p)^(1/3)  (hacim eşdeğeri yarıçap)
J2 verilmezse düzgün yoğunluklu elipsoit yaklaşımı kullanılır:
    J2 = (2f - f^2)/5.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from typing import Any, Dict, Optional, Tuple

import numpy as np

from . import constants as C


@dataclass
class Atmosphere:
    """Üstel atmosfer modeli / Exponential atmosphere model.

    rho(h) = rho0 * exp(-h / H)  for 0 <= h <= top_altitude, else 0.
    Sürükleme: a_D = -0.5 * rho * C_D * A / m * |v_rel| * v_rel
    v_rel = v - Omega x r  (atmosfer gezegenle birlikte döner).
    """

    enabled: bool = False
    rho0: float = 1.225  # kg/m^3 at h=0
    scale_height: float = 8500.0  # m
    top_altitude: float = 100_000.0  # m (cut-off altitude)
    reference: str = ""

    def density(self, altitude: float) -> float:
        if not self.enabled or altitude < 0.0 or altitude > self.top_altitude:
            return 0.0
        return self.rho0 * math.exp(-altitude / self.scale_height)


@dataclass
class Planet:
    name: str
    mass: float  # kg
    radius: float  # m, volumetric mean radius R
    omega: float = 0.0  # rad/s, z ekseni etrafında / about z axis (signed)
    shape: str = "sphere"  # "sphere" | "oblate"
    flattening: float = 0.0
    j2: Optional[float] = None
    atmosphere: Atmosphere = field(default_factory=Atmosphere)
    soi_radius: Optional[float] = None  # m, kullanıcı/etki küresi tanımı
    hill_radius_ref: Optional[float] = None  # m, referans Hill yarıçapı
    description: str = ""

    # ------------------------------------------------------------------ init
    def __post_init__(self) -> None:
        if self.mass <= 0 or self.radius <= 0:
            raise ValueError("Kütle ve yarıçap pozitif olmalı / mass and radius must be positive")
        self.shape = self.shape.lower()
        if self.shape not in ("sphere", "oblate"):
            raise ValueError("shape 'sphere' veya 'oblate' olmalı")
        if self.flattening < 0.0 or self.flattening >= 1.0:
            raise ValueError("flattening 0 <= f < 1 aralığında olmalı")
        if self.shape == "sphere":
            # Küresel modelde basıklık ve J2 gravitasyonel alanda kullanılmaz.
            self.flattening = 0.0
            if self.j2 is None:
                self.j2 = 0.0
        else:
            if self.flattening <= 0.0:
                raise ValueError("oblate şekil için flattening > 0 gerekli")
            if self.j2 is None:
                self.j2 = (2.0 * self.flattening - self.flattening**2) / 5.0

    # ------------------------------------------------------- linked parameters
    @classmethod
    def from_parameters(
        cls,
        R: Optional[float] = None,
        M: Optional[float] = None,
        g: Optional[float] = None,
        rho: Optional[float] = None,
        **kwargs: Any,
    ) -> "Planet":
        """R, M, g, rho'dan tam olarak ikisini vererek gezegen kur.

        R [m], M [kg], g [m/s^2] = GM/R^2, rho [kg/m^3].
        """
        given = {k: v for k, v in dict(R=R, M=M, g=g, rho=rho).items() if v is not None}
        if len(given) != 2:
            raise ValueError(
                "R, M, g, rho parametrelerinden tam olarak ikisi verilmeli; "
                f"verilen: {list(given)}"
            )
        keys = set(given)
        Rm = given.get("R")
        Mm = given.get("M")
        gm = given.get("g")
        rhom = given.get("rho")
        if keys == {"R", "M"}:
            pass
        elif keys == {"R", "g"}:
            Mm = gm * Rm**2 / C.G
        elif keys == {"R", "rho"}:
            Mm = rhom * (4.0 / 3.0) * math.pi * Rm**3
        elif keys == {"M", "rho"}:
            Rm = (3.0 * Mm / (4.0 * math.pi * rhom)) ** (1.0 / 3.0)
        elif keys == {"M", "g"}:
            Rm = math.sqrt(C.G * Mm / gm)
        elif keys == {"g", "rho"}:
            Rm = 3.0 * gm / (4.0 * math.pi * C.G * rhom)
            Mm = gm * Rm**2 / C.G
        else:  # pragma: no cover
            raise ValueError("Beklenmeyen parametre kombinasyonu")
        return cls(
            name=kwargs.pop("name", "Gezegen"),
            mass=float(Mm),
            radius=float(Rm),
            **kwargs,
        )

    @property
    def parameters(self) -> Dict[str, float]:
        """Dört bağlantılı parametre: R, M, g, rho (SI)."""
        return {"R": self.radius, "M": self.mass, "g": self.g, "rho": self.density}

    def with_linked(
        self,
        R: Optional[float] = None,
        M: Optional[float] = None,
        g: Optional[float] = None,
        rho: Optional[float] = None,
        **overrides: Any,
    ) -> "Planet":
        """İki bağlantılı parametreyi değiştirip yeni gezegen döndür."""
        if sum(x is not None for x in (R, M, g, rho)) != 2:
            raise ValueError("R, M, g, rho'dan tam olarak ikisi verilmeli")
        base_kwargs = dict(
            name=self.name,
            omega=self.omega,
            shape=self.shape,
            flattening=self.flattening,
            j2=self.j2,
            atmosphere=replace(self.atmosphere),
            soi_radius=self.soi_radius,
            hill_radius_ref=self.hill_radius_ref,
            description=self.description,
        )
        base_kwargs.update(overrides)
        return Planet.from_parameters(R=R, M=M, g=g, rho=rho, **base_kwargs)

    # ---------------------------------------------------------- basic derived
    @property
    def mu(self) -> float:
        """Standart gravitasyonel parametre GM [m^3/s^2]."""
        return C.G * self.mass

    @property
    def g(self) -> float:
        """Gravitasyonel yüzey çekimi GM/R^2 [m/s^2] (R = hacim ort. yarıçap)."""
        return self.mu / self.radius**2

    @property
    def density(self) -> float:
        """Ortalama yoğunluk [kg/m^3]."""
        return self.mass / ((4.0 / 3.0) * math.pi * self.radius**3)

    @property
    def volume(self) -> float:
        return (4.0 / 3.0) * math.pi * self.radius**3

    @property
    def is_oblate(self) -> bool:
        return self.shape == "oblate"

    @property
    def is_rotating(self) -> bool:
        return abs(self.omega) > 0.0

    @property
    def rotation_mode(self) -> str:
        if not self.is_rotating:
            return "oblate_static" if self.is_oblate else "static"
        return "rotating_oblate" if self.is_oblate else "rotating_sphere"

    @property
    def rotation_period(self) -> float:
        return C.rotation_period_from_rate(self.omega)

    @property
    def equatorial_radius(self) -> float:
        if not self.is_oblate:
            return self.radius
        return self.radius * (1.0 - self.flattening) ** (-1.0 / 3.0)

    @property
    def polar_radius(self) -> float:
        if not self.is_oblate:
            return self.radius
        return self.equatorial_radius * (1.0 - self.flattening)

    @property
    def j2_value(self) -> float:
        return float(self.j2 or 0.0)

    # --------------------------------------------------------- surface geometry
    def surface_radius_dir(self, unit_vec: np.ndarray) -> float:
        """Yöndeki yüzey yarıçapı (merkezden) / surface radius along direction."""
        n = np.asarray(unit_vec, dtype=float)
        n = n / np.linalg.norm(n)
        if not self.is_oblate:
            return self.radius
        re, rp = self.equatorial_radius, self.polar_radius
        return 1.0 / math.sqrt((n[0] ** 2 + n[1] ** 2) / re**2 + n[2] ** 2 / rp**2)

    def surface_radius_latitude(self, latitude_rad: float) -> float:
        """Jeosentrik enlemde yüzey yarıçapı / surface radius at geocentric latitude."""
        if not self.is_oblate:
            return self.radius
        re, rp = self.equatorial_radius, self.polar_radius
        c, s = math.cos(latitude_rad), math.sin(latitude_rad)
        return 1.0 / math.sqrt(c * c / re**2 + s * s / rp**2)

    def surface_radius_at(self, r_vec: np.ndarray) -> float:
        r = np.asarray(r_vec, dtype=float)
        return self.surface_radius_dir(r / np.linalg.norm(r))

    def altitude(self, r_vec: np.ndarray) -> float:
        """Yüzeyden radyal yükseklik (merkez) [m] / radial altitude of point."""
        r = np.asarray(r_vec, dtype=float)
        rn = float(np.linalg.norm(r))
        return rn - self.surface_radius_dir(r / rn)

    def surface_normal(self, r_vec: np.ndarray) -> np.ndarray:
        """Yüzey dış normali (birim) / outward unit surface normal."""
        r = np.asarray(r_vec, dtype=float)
        if not self.is_oblate:
            return r / np.linalg.norm(r)
        re, rp = self.equatorial_radius, self.polar_radius
        n = np.array([r[0] / re**2, r[1] / re**2, r[2] / rp**2])
        return n / np.linalg.norm(n)

    def surface_velocity(self, r_vec: np.ndarray) -> np.ndarray:
        """Dönen yüzeyin inertial hızı Omega x r / inertial surface velocity."""
        r = np.asarray(r_vec, dtype=float)
        return np.array([-self.omega * r[1], self.omega * r[0], 0.0])

    # ------------------------------------------------------------- gravitation
    def potential(self, r_vec: np.ndarray) -> float:
        """Gravitasyonel potansiyel Phi(r) [J/kg], sonsuzda 0.

        Phi = -mu/r + mu J2 Re^2 P2(cos theta) / r^3   (J2 terimi oblate ise)
        """
        r = np.asarray(r_vec, dtype=float)
        rn = float(np.linalg.norm(r))
        if rn == 0.0:
            raise ValueError("r=0 potansiyel tekili")
        phi = -self.mu / rn
        if self.is_oblate and self.j2_value != 0.0:
            re = self.equatorial_radius
            cos_th = r[2] / rn
            p2 = 0.5 * (3.0 * cos_th**2 - 1.0)
            phi += self.mu * self.j2_value * re**2 * p2 / rn**3
        return phi

    def gravity_accel(self, r_vec: np.ndarray) -> np.ndarray:
        """Gravitasyonel ivme (J2 dahil, eğer oblate) [m/s^2]."""
        r = np.asarray(r_vec, dtype=float)
        rn = float(np.linalg.norm(r))
        if rn == 0.0:
            raise ValueError("r=0 çekim tekili")
        a = -self.mu * r / rn**3
        if self.is_oblate and self.j2_value != 0.0:
            re = self.equatorial_radius
            z2_r2 = (r[2] / rn) ** 2
            fac = 1.5 * self.j2_value * self.mu * re**2 / rn**5
            ax = fac * r[0] * (5.0 * z2_r2 - 1.0)
            ay = fac * r[1] * (5.0 * z2_r2 - 1.0)
            az = fac * r[2] * (5.0 * z2_r2 - 3.0)
            a = a + np.array([ax, ay, az])
        return a

    def centrifugal_accel(self, r_vec: np.ndarray) -> np.ndarray:
        """Merkezkaç ivmesi (dönen çerçevede) +Omega^2 (x, y, 0)."""
        r = np.asarray(r_vec, dtype=float)
        w2 = self.omega**2
        return np.array([w2 * r[0], w2 * r[1], 0.0])

    def effective_gravity(self, r_vec: np.ndarray) -> np.ndarray:
        """Dönen çerçevede etkin çekim (gravitasyon + merkezkaç) [m/s^2]."""
        return self.gravity_accel(r_vec) + self.centrifugal_accel(r_vec)

    def escape_speed(self, r_vec: np.ndarray) -> float:
        """Verilen konumda enerji kriterine göre kaçış hızı [m/s].

        v_esc = sqrt(-2 Phi(r)); J2 varsa potansiyel J2 terimini içerir.
        Dönen çerçeveden bağımsızdır (inertial hız içindir).
        """
        phi = self.potential(r_vec)
        if phi >= 0.0:
            return 0.0
        return math.sqrt(-2.0 * phi)

    def escape_speed_surface(self, latitude_deg: float = 0.0) -> float:
        """Yüzeydeki kaçış hızı (verilen jeosentrik enlemde)."""
        lat = math.radians(latitude_deg)
        up = np.array([math.cos(lat), 0.0, math.sin(lat)])
        r_s = self.surface_radius_dir(up)
        return self.escape_speed(up * r_s)

    def circular_speed(self, radius: float) -> float:
        """Küresel iki-cisim dairesel hızı sqrt(mu/r) [m/s]."""
        return math.sqrt(self.mu / radius)

    def surface_gravity_effective(self, latitude_deg: float = 0.0) -> float:
        """Yüzeyde etkin çekim büyüklüğü |g_grav + g_merkezkaç| [m/s^2]."""
        lat = math.radians(latitude_deg)
        up = np.array([math.cos(lat), 0.0, math.sin(lat)])
        r_vec = up * self.surface_radius_dir(up)
        return float(np.linalg.norm(self.effective_gravity(r_vec)))

    # ---------------------------------------------------------------- summary
    def summary(self) -> Dict[str, Any]:
        """Rapor/JSON için tüm türetilmiş nicelikler."""
        out: Dict[str, Any] = {
            "name": self.name,
            "shape": self.shape,
            "rotation_mode": self.rotation_mode,
            "R_mean_m": self.radius,
            "R_mean_earth": C.earth_radii(self.radius),
            "R_equatorial_m": self.equatorial_radius,
            "R_polar_m": self.polar_radius,
            "mass_kg": self.mass,
            "mass_earth": C.earth_masses(self.mass),
            "mu_m3_s2": self.mu,
            "g_gravitational_m_s2": self.g,
            "g_gravitational_earth": C.earth_gravities(self.g),
            "density_kg_m3": self.density,
            "density_g_cm3": self.density / 1000.0,
            "volume_m3": self.volume,
            "escape_speed_mean_m_s": math.sqrt(2.0 * self.mu / self.radius),
            "circular_speed_mean_m_s": math.sqrt(self.mu / self.radius),
            "omega_rad_s": self.omega,
            "rotation_period_s": None if self.rotation_period == math.inf else self.rotation_period,
            "rotation_period_h": None if self.rotation_period == math.inf else self.rotation_period / 3600.0,
            "flattening": self.flattening,
            "j2": self.j2_value,
            "soi_radius_m": self.soi_radius,
            "hill_radius_ref_m": self.hill_radius_ref,
            "atmosphere": {
                "enabled": self.atmosphere.enabled,
                "rho0_kg_m3": self.atmosphere.rho0,
                "scale_height_m": self.atmosphere.scale_height,
                "top_altitude_m": self.atmosphere.top_altitude,
                "reference": self.atmosphere.reference,
            },
        }
        if self.is_rotating:
            out["equatorial_effective_gravity_surface_m_s2"] = self.surface_gravity_effective(0.0)
            out["polar_effective_gravity_surface_m_s2"] = self.surface_gravity_effective(90.0)
        if self.is_oblate:
            out["escape_speed_surface_equator_m_s"] = self.escape_speed_surface(0.0)
            out["escape_speed_surface_pole_m_s"] = self.escape_speed_surface(90.0)
        return out

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"Planet(name={self.name!r}, R={self.radius:.6g} m, M={self.mass:.6g} kg, "
            f"omega={self.omega:.6g} rad/s, shape={self.shape!r}, f={self.flattening:.6g}, "
            f"J2={self.j2_value:.6g})"
        )
