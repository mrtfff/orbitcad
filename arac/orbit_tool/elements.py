"""Yörünge elemanları ve iki-cisim hareket integralleri / Orbit elements & integrals."""
from __future__ import annotations

import math
from dataclasses import dataclass, asdict
from typing import Any, Dict, Optional

import numpy as np

from .planet import Planet

# Yörünge sınıflandırma toleransları / classification tolerances
E_CIRCULAR_TOL = 1e-8
E_PARABOLIC_TOL = 1e-8
H_RELATIVE_TOL = 1e-12


def _vec(x: Any) -> np.ndarray:
    return np.asarray(x, dtype=float).reshape(3)


def norm(x: Any) -> float:
    return float(np.linalg.norm(_vec(x)))


def specific_energy(
    r_vec: Any, v_vec: Any, mu: Optional[float] = None, planet: Optional[Planet] = None
) -> float:
    """Özgül mekanik enerji [J/kg] = v^2/2 + Phi(r).

    planet verilirse J2 potansiyeli dahil edilir; aksi halde -mu/r kullanılır.
    """
    r = _vec(r_vec)
    v = _vec(v_vec)
    rn = float(np.linalg.norm(r))
    if planet is not None:
        phi = planet.potential(r)
    else:
        if mu is None:
            raise ValueError("mu veya planet verilmeli")
        phi = -mu / rn
    return 0.5 * float(np.dot(v, v)) + phi


def angular_momentum(r_vec: Any, v_vec: Any) -> np.ndarray:
    """Özgül açısal momentum vektörü h = r x v [m^2/s]."""
    return np.cross(_vec(r_vec), _vec(v_vec))


def eccentricity_vector(r_vec: Any, v_vec: Any, mu: float) -> np.ndarray:
    """Laplace-Runge-Lenz (eksantriklik) vektörü e = (v x h)/mu - r_hat."""
    r = _vec(r_vec)
    v = _vec(v_vec)
    rn = float(np.linalg.norm(r))
    h = np.cross(r, v)
    return np.cross(v, h) / mu - r / rn


def kepler_period(a: float, mu: float) -> float:
    """Eliptik yörünge periyodu T = 2 pi sqrt(a^3 / mu)."""
    if a <= 0:
        raise ValueError("Eliptik yörünge için a > 0 olmalı")
    return 2.0 * math.pi * math.sqrt(a**3 / mu)


def mean_motion(a: float, mu: float) -> float:
    if a <= 0:
        raise ValueError("Eliptik yörünge için a > 0 olmalı")
    return math.sqrt(mu / a**3)


def hill_radius(semi_major_axis: float, planet_mass: float, star_mass: float) -> float:
    """Hill küresi yarıçapı r_H = a (m / (3M))^(1/3)."""
    return semi_major_axis * (planet_mass / (3.0 * star_mass)) ** (1.0 / 3.0)


def laplace_soi(semi_major_axis: float, planet_mass: float, star_mass: float) -> float:
    """Laplace etki küresi yarıçapı r_SOI = a (m / M)^(2/5)."""
    return semi_major_axis * (planet_mass / star_mass) ** (2.0 / 5.0)


def _safe_angle(y: float, x: float) -> float:
    return math.atan2(y, x)


@dataclass
class OrbitElements:
    """Bir durum vektörünün yörünge elemanları (osculating)."""

    mu: float
    r: float
    v: float
    energy: float
    h: float
    h_vec: np.ndarray
    e: float
    e_vec: np.ndarray
    a: float
    a_abs: float
    p: float
    rp: float
    ra: Optional[float]
    period: Optional[float]
    mean_motion: Optional[float]
    i: float
    raan: float
    argp: float
    nu: float
    flight_path_angle: float
    conic: str
    radial: bool
    bound: bool
    escapes_energy: bool
    rp_vec: Optional[np.ndarray]
    ra_vec: Optional[np.ndarray]
    periapsis_clearance: Optional[float] = None
    ehat: Optional[np.ndarray] = None
    qhat: Optional[np.ndarray] = None

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        for k in ("h_vec", "e_vec", "rp_vec", "ra_vec", "ehat", "qhat"):
            val = d.get(k)
            if val is not None:
                d[k] = [float(x) for x in np.asarray(val)]
        return d


def orbit_elements(
    r_vec: Any,
    v_vec: Any,
    mu: Optional[float] = None,
    planet: Optional[Planet] = None,
    e_tol: float = 1e-9,
) -> OrbitElements:
    """Durum vektöründen yörünge elemanlarını hesapla.

    Not: J2 varsa elemanlar osculating (anlık) elemanlardır; enerji J2
    potansiyelini içerir. Aciliyet/sınıflandırma iki-cisim varsayımına göredir.
    """
    if planet is not None:
        mu_val = planet.mu
    elif mu is not None:
        mu_val = float(mu)
    else:
        raise ValueError("mu veya planet verilmeli")
    r = _vec(r_vec)
    v = _vec(v_vec)
    rn = float(np.linalg.norm(r))
    vn = float(np.linalg.norm(v))
    if rn <= 0:
        raise ValueError("r=0 için yörünge elemanı tanımsız")
    hvec = np.cross(r, v)
    hn = float(np.linalg.norm(hvec))
    energy = specific_energy(r, v, mu=mu_val, planet=planet)
    radial = hn <= H_RELATIVE_TOL * rn * vn + 1e-30

    if radial:
        evec = -r / rn
        e = 1.0
        p = 0.0
        rp = 0.0
        ra = None
        a = -mu_val / (2.0 * energy) if abs(energy) > 1e-14 * mu_val / rn else math.inf
        a_abs = abs(a)
        hhat = None
        ehat = -r / rn
        qhat = None
        period = None
        nm = None
        inc = 0.0
        raan = 0.0
        argp = 0.0
        nu = 0.0 if np.dot(v, r) >= 0 else math.pi
        gamma = math.copysign(math.pi / 2.0, float(np.dot(v, r))) if vn > 0 else 0.0
        conic = "radial"
        bound = energy < 0.0
    else:
        hhat = hvec / hn
        evec = np.cross(v, hvec) / mu_val - r / rn
        e = float(np.linalg.norm(evec))
        # enerji-eksantriklik tutarlılığı (sayısal gürültüde e'yi sınırla)
        p = hn * hn / mu_val
        if e < e_tol:
            conic = "circular"
            e = 0.0
        elif e < 1.0 - e_tol:
            conic = "elliptic"
        elif abs(e - 1.0) <= e_tol:
            conic = "parabolic"
        else:
            conic = "hyperbolic"

        if conic == "circular":
            rp = p
            ra = p
            a = p
            period = 2.0 * math.pi * math.sqrt(a**3 / mu_val)
            nm = math.sqrt(mu_val / a**3)
        elif conic == "elliptic":
            a = p / (1.0 - e * e)
            rp = p / (1.0 + e)
            ra = p / (1.0 - e)
            period = 2.0 * math.pi * math.sqrt(a**3 / mu_val)
            nm = math.sqrt(mu_val / a**3)
        elif conic == "parabolic":
            a = math.inf
            rp = 0.5 * p
            ra = None
            period = None
            nm = None
        else:  # hyperbolic
            a = p / (1.0 - e * e)  # negative
            rp = p / (1.0 + e)
            ra = None
            period = None
            nm = None
        a_abs = abs(a)

        # ehat: periapsis yönü; e≈0 ise mevcut konum yönü seçilir.
        if e > e_tol:
            ehat = evec / e
        else:
            ehat = r / rn
        qhat = np.cross(hhat, ehat)
        qhat = qhat / np.linalg.norm(qhat)
        rhat = r / rn
        nu = math.atan2(float(np.dot(rhat, qhat)), float(np.dot(rhat, ehat))) % (2.0 * math.pi)

        # Açısal elemanlar
        inc = math.acos(float(np.clip(hhat[2], -1.0, 1.0)))
        nvec = np.cross(np.array([0.0, 0.0, 1.0]), hvec)
        nn = float(np.linalg.norm(nvec))
        if nn > 1e-12 * hn:
            nhat = nvec / nn
            raan = math.atan2(float(nhat[1]), float(nhat[0])) % (2.0 * math.pi)
            if e > e_tol:
                argp = math.atan2(
                    float(np.dot(np.cross(nhat, ehat), hhat)),
                    float(np.dot(nhat, ehat)),
                ) % (2.0 * math.pi)
            else:
                argp = 0.0
        else:
            # ekvatoral yörünge: düğüm çizgisi tanımsız
            nhat = None
            raan = 0.0
            if e > e_tol:
                argp = math.atan2(float(ehat[1]), float(ehat[0])) % (2.0 * math.pi)
            else:
                argp = 0.0

        # Uçuş yolu açısı gamma: hız ile yerel yatay arasındaki açı
        vr = float(np.dot(v, rhat))
        vt = hn / rn
        gamma = math.atan2(vr, vt)

        # rp/ra vektörleri
        if conic != "circular" and e > e_tol:
            rp_vec = rp * ehat
            ra_vec = ra * (-ehat) if ra is not None else None
        else:
            # dairesel: rp/ra kavramı tanımsız; periapsis yönü mevcut konum
            rp_vec = r * 1.0
            ra_vec = r * 1.0 if conic == "circular" else None

    bound = energy < 0.0
    escapes_energy = energy >= 0.0
    elems = OrbitElements(
        mu=mu_val,
        r=rn,
        v=vn,
        energy=energy,
        h=hn,
        h_vec=hvec,
        e=e,
        e_vec=evec,
        a=a,
        a_abs=a_abs,
        p=p,
        rp=rp,
        ra=ra,
        period=period,
        mean_motion=nm,
        i=inc,
        raan=raan,
        argp=argp,
        nu=nu,
        flight_path_angle=gamma,
        conic=conic,
        radial=radial,
        bound=bound,
        escapes_energy=escapes_energy,
        rp_vec=rp_vec if not radial else None,
        ra_vec=ra_vec if not radial else None,
        periapsis_clearance=None,
        ehat=ehat,
        qhat=qhat,
    )
    if planet is not None and not radial:
        elems.periapsis_clearance = periapsis_clearance(elems, planet)
    return elems


def periapsis_clearance(elems: OrbitElements, planet: Planet) -> Optional[float]:
    """Periapsis noktasında yüzeye göre merkez yüksekliği (R+r_top değil, merkez)."""
    if elems.radial or elems.rp_vec is None:
        return None
    return float(np.linalg.norm(elems.rp_vec)) - planet.surface_radius_dir(elems.rp_vec)


def orbit_clears_surface(
    elems: OrbitElements,
    planet: Planet,
    ball_radius: float = 0.0,
    n_samples: int = 720,
) -> Optional[bool]:
    """Yörüngenin gelecekte gezegen yüzeyiyle (top yarıçapı dahil) kesişip kesişmediği.

    Eliptik (e<1): tam bir tur taranır. Hiperbolik/parabolik: yalnızca periapsis
    noktası ve mevcut nokta kontrol edilir (mevcut nokta yüzeyin üstündeyse ve
    dışa gidiyorsa çarpışma yoktur). Radyal: None (belirsiz; sayısal simülasyon gerekir).
    """
    if elems.radial:
        return None
    if elems.e < 1.0 - E_PARABOLIC_TOL:
        # Tam tur örnekle
        if elems.ehat is None or elems.qhat is None:
            return None
        nus = np.linspace(0.0, 2.0 * math.pi, n_samples, endpoint=False)
        min_c = math.inf
        for nu in nus:
            r_s = elems.p / (1.0 + elems.e * math.cos(nu))
            d = math.cos(nu) * elems.ehat + math.sin(nu) * elems.qhat
            c = r_s - planet.surface_radius_dir(d) - ball_radius
            if c < min_c:
                min_c = c
        return bool(min_c > -1e-6 * planet.radius)
    else:
        # Periapsis noktası kontrolü yeterli (dışa giden hiperbol/parabolde)
        if elems.rp_vec is not None:
            c = float(np.linalg.norm(elems.rp_vec)) - planet.surface_radius_dir(elems.rp_vec) - ball_radius
            # Mevcut nokta zaten yüzeyin üstündeyse ve dışa gidiyorsa:
            if elems.rp <= planet.radius + ball_radius:
                # periapsis yüzey içinde: geçmişte olabilir; mevcut dışa gidiyorsa sorun yok
                # bu ayrımı simülasyon yapar; burada muhafazakâr false döndürülür
                return False
            return bool(c > 0.0)
        return None


def state_from_elements(
    a: float,
    e: float,
    i: float,
    raan: float,
    argp: float,
    nu: float,
    mu: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Klasik elemanlardan (a,e,i,Omega,omega,nu) durum vektörü üret.

    Hiperbol için a negatif girilebilir; p = a(1-e^2) pozitif olur.
    Açılar radyan.
    """
    if e >= 1.0 and a > 0:
        raise ValueError("Hiperbolik yörünge için a negatif olmalı")
    if abs(a) == math.inf:
        raise ValueError("Parabolik yörünge için a=inf desteklenmiyor; p kullanın")
    p = a * (1.0 - e * e)
    if p <= 0:
        raise ValueError("p = a(1-e^2) pozitif olmalı")
    r_pf = p / (1.0 + e * math.cos(nu)) * np.array([math.cos(nu), math.sin(nu), 0.0])
    v_pf = math.sqrt(mu / p) * np.array([-math.sin(nu), e + math.cos(nu), 0.0])

    def r3(th: float) -> np.ndarray:
        c, s = math.cos(th), math.sin(th)
        return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])

    def r1(th: float) -> np.ndarray:
        c, s = math.cos(th), math.sin(th)
        return np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]])

    rot = r3(raan) @ r1(i) @ r3(argp)
    return rot @ r_pf, rot @ v_pf


def state_from_parabolic(p: float, i: float, raan: float, argp: float, nu: float, mu: float):
    """Parabolik yörünge (e=1) için durum vektörü; p = h^2/mu."""
    r_pf = (p / (1.0 + math.cos(nu))) * np.array([math.cos(nu), math.sin(nu), 0.0])
    v_pf = math.sqrt(mu / p) * np.array([-math.sin(nu), 1.0 + math.cos(nu), 0.0])

    def r3(th: float) -> np.ndarray:
        c, s = math.cos(th), math.sin(th)
        return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])

    def r1(th: float) -> np.ndarray:
        c, s = math.cos(th), math.sin(th)
        return np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]])

    rot = r3(raan) @ r1(i) @ r3(argp)
    return rot @ r_pf, rot @ v_pf
