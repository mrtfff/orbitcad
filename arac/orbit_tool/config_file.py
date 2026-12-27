"""JSON konfigürasyonundan SimulationConfig üretme / JSON config loader."""
from __future__ import annotations

import json
import math
from typing import Any, Dict, Optional

from . import constants as C
from .forces import ObjectSpec, ThrustSpec
from .launch import LaunchConfig
from .planet import Atmosphere, Planet
from .presets import get_preset
from .simulate import SimulationConfig


def _linked_from(d: Dict[str, Any]):
    mapping = {"R_m": "R", "M_kg": "M", "g_m_s2": "g", "rho_kg_m3": "rho"}
    out = {mapping[k]: d[k] for k in mapping if k in d and d[k] is not None}
    return out


def planet_from_dict(d: Dict[str, Any]) -> Planet:
    preset = d.get("preset")
    linked = _linked_from(d)
    if preset:
        base = get_preset(preset)
        if linked:
            if len(linked) != 2:
                raise ValueError("R_m, M_kg, g_m_s2, rho_kg_m3'ten tam olarak ikisi verilmeli")
            base = base.with_linked(**linked)
    else:
        if len(linked) != 2:
            raise ValueError("Preset yoksa R_m, M_kg, g_m_s2, rho_kg_m3'ten tam olarak ikisi verilmeli")
        base = Planet.from_parameters(
            name=d.get("name", "Gezegen"),
            omega=float(d.get("omega_rad_s", 0.0)),
            shape=d.get("shape", "sphere"),
            flattening=float(d.get("flattening", 0.0)),
            j2=d.get("j2"),
            **linked,
        )

    kwargs: Dict[str, Any] = dict(
        name=d.get("name", base.name),
        mass=base.mass,
        radius=base.radius,
        omega=base.omega,
        shape=base.shape,
        flattening=base.flattening,
        j2=base.j2,
        atmosphere=Atmosphere(**base.atmosphere.__dict__),
        soi_radius=base.soi_radius,
        hill_radius_ref=base.hill_radius_ref,
        description=d.get("description", base.description),
    )
    # Dönme modu
    mode = d.get("rotation_mode")
    if mode is not None:
        m = mode.lower()
        if m in ("static",):
            kwargs["omega"] = 0.0
            kwargs["shape"] = "sphere"
            kwargs["flattening"] = 0.0
            kwargs["j2"] = 0.0
        elif m in ("rotating", "rotating_sphere"):
            kwargs["shape"] = "sphere"
            kwargs["flattening"] = 0.0
            kwargs["j2"] = 0.0
        elif m in ("rotating_oblate", "oblate"):
            kwargs["shape"] = "oblate"
        elif m in ("oblate_static",):
            kwargs["shape"] = "oblate"
            kwargs["omega"] = 0.0
        else:
            raise ValueError(f"Bilinmeyen rotation_mode: {mode}")
    if "omega_rad_s" in d and d["omega_rad_s"] is not None:
        kwargs["omega"] = float(d["omega_rad_s"])
    if "rotation_period_h" in d and d["rotation_period_h"] is not None:
        per = float(d["rotation_period_h"])
        sign = -1.0 if d.get("retrograde", False) or per < 0 else 1.0
        kwargs["omega"] = sign * C.rotation_rate_from_period(abs(per) * 3600.0)
    if "shape" in d and mode is None:
        kwargs["shape"] = d["shape"]
    if "flattening" in d and d["flattening"] is not None:
        kwargs["flattening"] = float(d["flattening"])
    if "j2" in d:
        kwargs["j2"] = d["j2"]
    if "atmosphere" in d and d["atmosphere"] is not None:
        atm_kwargs = dict(kwargs["atmosphere"].__dict__)
        atm_kwargs.update(d["atmosphere"])
        # JSON'da yaygın aliaslar
        for src, dst in (("rho0_kg_m3", "rho0"), ("scale_height_m", "scale_height"), ("top_altitude_m", "top_altitude")):
            if src in atm_kwargs:
                atm_kwargs[dst] = atm_kwargs.pop(src)
        kwargs["atmosphere"] = Atmosphere(**atm_kwargs)
    if "soi_radius_m" in d:
        kwargs["soi_radius"] = d["soi_radius_m"]
    if "hill_radius_ref_m" in d:
        kwargs["hill_radius_ref"] = d["hill_radius_ref_m"]
    return Planet(**kwargs)


def simulation_config_from_dict(data: Dict[str, Any]) -> SimulationConfig:
    """JSON sözlüğünden SimulationConfig üret.

    Örnek anahtarlar:
      preset / planet, launch, object, thrust, bounce, restitution, friction,
      atmosphere_enabled, use_j2, soi_radius_m, duration_s, revolutions,
      stop_radius_m, method, rtol, atol_pos_m, atol_vel_m_s, rk4_dt_s, n_samples
    """
    if "planet" in data and isinstance(data["planet"], dict):
        planet = planet_from_dict(data["planet"])
    elif "preset" in data:
        planet = planet_from_dict({"preset": data["preset"], **{k: v for k, v in data.items() if k in ("R_m", "M_kg", "g_m_s2", "rho_kg_m3")}})
    else:
        raise ValueError("Konfigürasyonda 'planet' veya 'preset' gerekli")

    launch_d = dict(data.get("launch", {}))
    for src, dst in (
        ("altitude_m", "altitude"),
        ("speed_m_s", "speed"),
        ("latitude", "latitude_deg"),
        ("longitude", "longitude_deg"),
        ("azimuth", "azimuth_deg"),
        ("elevation", "elevation_deg"),
        ("angle_deg", "elevation_deg"),
    ):
        if src in launch_d:
            launch_d[dst] = launch_d.pop(src)
    launch = LaunchConfig(**launch_d)

    obj_d = dict(data.get("object", {}))
    obj = ObjectSpec(**obj_d)

    thrust = None
    if data.get("thrust") is not None:
        td = dict(data["thrust"])
        for src, dst in (
            ("delta_v_m_s", "delta_v"),
            ("thrust_N", "thrust_N"),
            ("isp_s", "isp_s"),
            ("propellant_kg", "propellant_mass_kg"),
            ("duration_s", "max_duration_s"),
        ):
            if src in td and src != dst:
                td[dst] = td.pop(src)
        if "fixed_vector" in td and td["fixed_vector"] is not None:
            td["fixed_vector"] = tuple(td["fixed_vector"])
        thrust = ThrustSpec(**td)

    kwargs: Dict[str, Any] = dict(
        planet=planet,
        launch=launch,
        obj=obj,
        thrust=thrust,
        bounce=bool(data.get("bounce", False)),
        restitution=float(data.get("restitution", 0.5)),
        friction=float(data.get("friction", 0.0)),
        atmosphere_enabled=data.get("atmosphere_enabled"),
        use_j2=data.get("use_j2"),
        soi_radius=data.get("soi_radius_m", data.get("soi_radius")),
        duration_s=data.get("duration_s"),
        revolutions=float(data.get("revolutions", 3.0)),
        stop_radius=data.get("stop_radius_m", data.get("stop_radius")),
        max_bounces=int(data.get("max_bounces", 50)),
        rest_tolerance=float(data.get("rest_tolerance", 0.05)),
        method=str(data.get("method", "dop853")),
        rtol=float(data.get("rtol", 1e-11)),
        atol_pos=float(data.get("atol_pos_m", data.get("atol_pos", 1e-5))),
        atol_vel=float(data.get("atol_vel_m_s", data.get("atol_vel", 1e-8))),
        max_step=data.get("max_step_s", data.get("max_step")),
        rk4_dt=data.get("rk4_dt_s", data.get("rk4_dt")),
        n_samples=int(data.get("n_samples", 2500)),
    )
    if kwargs["thrust"] is None:
        kwargs.pop("thrust")
    return SimulationConfig(**kwargs)


def load_simulation_config(path: str) -> SimulationConfig:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return simulation_config_from_dict(data)
