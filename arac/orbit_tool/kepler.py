"""Analitik iki-cisim yörünge yayılımı / Analytic two-body (Kepler) propagation.

Sağlanan başlangıç durumu (r0, v0) ve süre t için konum ve hızı kapalı
formüllerle hesaplar: eliptik (Kepler denklemi), hiperbolik (hiperbolik Kepler)
ve parabolik (Barker denklemi). Radyal yörünge (h=0) için analitik yayılım
desteklenmez; sayısal entegrasyon kullanılmalıdır.
"""
from __future__ import annotations

import math
from typing import Any, Dict, Iterable, Optional, Tuple

import numpy as np

from .elements import orbit_elements

_TWO_PI = 2.0 * math.pi


def solve_kepler_elliptic(M: float, e: float, tol: float = 1e-14, max_iter: int = 100) -> float:
    """E - e sin E = M (0 <= e < 1) çözümü; M herhangi bir reel sayı."""
    if not (0.0 <= e < 1.0):
        raise ValueError("Eliptik Kepler için 0 <= e < 1 gerekli")
    Mmod = math.fmod(M, _TWO_PI)
    if Mmod < 0:
        Mmod += _TWO_PI
    # İyi başlangıç tahmini (Danby / klasik): yüksek e'de yakınsamayı hızlandırır
    if e < 0.8:
        E = Mmod + e * math.sin(Mmod)
    else:
        E = Mmod + 0.85 * e * (1.0 if math.sin(Mmod) >= 0 else -1.0)
    # Newton-Raphson, güvenli aralıkla [0, 2pi]
    for _ in range(max_iter):
        s = math.sin(E)
        c = math.cos(E)
        f = E - e * s - Mmod
        fp = 1.0 - e * c
        if abs(fp) < 1e-15:
            break
        dE = -f / fp
        E += dE
        if abs(dE) < tol:
            break
    else:  # pragma: no cover - fallback
        lo, hi = 0.0, _TWO_PI
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if mid - e * math.sin(mid) < Mmod:
                lo = mid
            else:
                hi = mid
        E = 0.5 * (lo + hi)
    return E


def solve_kepler_hyperbolic(M: float, e: float, tol: float = 1e-14, max_iter: int = 100) -> float:
    """e sinh H - H = M (e > 1) çözümü."""
    if e <= 1.0:
        raise ValueError("Hiperbolik Kepler için e > 1 gerekli")
    # Başlangıç tahmini: küçük |M| için (6M/e)^(1/3), büyük |M| için asinh(M/e)
    if abs(M) < 1.0:
        H = math.copysign((6.0 * abs(M) / e) ** (1.0 / 3.0), M)
    else:
        H = math.copysign(math.asinh(abs(M) / e), M)
    for _ in range(max_iter):
        sh = math.sinh(H)
        ch = math.cosh(H)
        f = e * sh - H - M
        fp = e * ch - 1.0
        dH = -f / fp
        H += dH
        if abs(dH) < tol * (1.0 + abs(H)):
            break
    return H


def solve_barker(Mp: float, tol: float = 1e-14, max_iter: int = 100) -> float:
    """D + D^3/3 = Mp çözümü (parabolik Barker denklemi)."""
    D = math.copysign((3.0 * abs(Mp)) ** (1.0 / 3.0), Mp) if Mp != 0 else 0.0
    for _ in range(max_iter):
        f = D + D**3 / 3.0 - Mp
        fp = 1.0 + D * D
        dD = -f / fp
        D += dD
        if abs(dD) < tol * (1.0 + abs(D)):
            break
    return D


def propagate_kepler(
    r0_vec: Any,
    v0_vec: Any,
    mu: float,
    t: float,
    planet=None,
) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """(r0, v0) durumundan t süre sonraki (r, v) durumunu analitik hesapla.

    planet verilirse sadece mu'su kullanılır (saf iki-cisim); J2/sürükleme/itki
    bu fonksiyonda YOKTUR. Dönen dict: conic, revolutions, anomali, a, e, period.
    """
    r0 = np.asarray(r0_vec, dtype=float).reshape(3)
    v0 = np.asarray(v0_vec, dtype=float).reshape(3)
    mu = float(mu)
    els = orbit_elements(r0, v0, mu=mu)
    if els.radial:
        raise ValueError("Radyal yörünge (h=0) için analitik Kepler yayılımı desteklenmiyor")
    ehat = els.ehat
    qhat = els.qhat
    assert ehat is not None and qhat is not None
    e = els.e
    p = els.p
    info: Dict[str, Any] = {"conic": els.conic, "e": e, "a": els.a, "p": p}

    if e < 1.0 - 1e-10:
        # Eliptik / dairesel
        a = els.a
        if not math.isfinite(a) or a <= 0:
            a = 0.5 * p / (1.0 - e * e) if e < 1 else math.inf
        n = math.sqrt(mu / a**3)
        rhat = r0 / np.linalg.norm(r0)
        nu0 = math.atan2(float(np.dot(rhat, qhat)), float(np.dot(rhat, ehat)))
        E0 = math.atan2(math.sqrt(max(0.0, 1.0 - e * e)) * math.sin(nu0), e + math.cos(nu0))
        M0 = E0 - e * math.sin(E0)
        M_unwrapped = M0 + n * t
        revs = math.floor(M_unwrapped / _TWO_PI)
        M = M_unwrapped - revs * _TWO_PI
        E = solve_kepler_elliptic(M, e)
        r = a * (1.0 - e * math.cos(E))
        nu = math.atan2(math.sqrt(max(0.0, 1.0 - e * e)) * math.sin(E), math.cos(E) - e)
        cosnu, sinnu = math.cos(nu), math.sin(nu)
        r_vec = r * (cosnu * ehat + sinnu * qhat)
        h = math.sqrt(mu * p)
        v_vec = (mu / h) * (-sinnu * ehat + (e + cosnu) * qhat)
        info.update({"revolutions": int(revs), "E": E, "M": M, "n": n, "period": _TWO_PI / n})
        return r_vec, v_vec, info

    if e > 1.0 + 1e-10:
        # Hiperbolik
        p_val = p
        a_abs = p_val / (e * e - 1.0)
        n_h = math.sqrt(mu / a_abs**3)
        rhat = r0 / np.linalg.norm(r0)
        nu0 = math.atan2(float(np.dot(rhat, qhat)), float(np.dot(rhat, ehat)))
        # H0 = 2 atanh( sqrt((e-1)/(e+1)) tan(nu0/2) )
        k = math.sqrt((e - 1.0) / (e + 1.0))
        th = k * math.tan(0.5 * nu0)
        th = max(-1.0 + 1e-15, min(1.0 - 1e-15, th))
        H0 = 2.0 * math.atanh(th)
        M0 = e * math.sinh(H0) - H0
        M = M0 + n_h * t
        H = solve_kepler_hyperbolic(M, e)
        ch, sh = math.cosh(H), math.sinh(H)
        r = a_abs * (e * ch - 1.0)
        nu = math.atan2(math.sqrt(e * e - 1.0) * sh, e - ch)
        cosnu, sinnu = math.cos(nu), math.sin(nu)
        r_vec = r * (cosnu * ehat + sinnu * qhat)
        h = math.sqrt(mu * p_val)
        v_vec = (mu / h) * (-sinnu * ehat + (e + cosnu) * qhat)
        info.update({"revolutions": 0, "H": H, "M": M, "a_abs": a_abs, "n_h": n_h})
        return r_vec, v_vec, info

    # Parabolik (e ≈ 1)
    p_val = p
    kappa = 0.5 * math.sqrt(p_val**3 / mu)
    rhat = r0 / np.linalg.norm(r0)
    nu0 = math.atan2(float(np.dot(rhat, qhat)), float(np.dot(rhat, ehat)))
    D0 = math.tan(0.5 * nu0)
    Mp0 = D0 + D0**3 / 3.0
    Mp = Mp0 + t / kappa
    D = solve_barker(Mp)
    nu = 2.0 * math.atan(D)
    r = 0.5 * p_val * (1.0 + D * D)
    cosnu, sinnu = math.cos(nu), math.sin(nu)
    r_vec = r * (cosnu * ehat + sinnu * qhat)
    h = math.sqrt(mu * p_val)
    v_vec = (mu / h) * (-sinnu * ehat + (1.0 + cosnu) * qhat)
    info.update({"revolutions": 0, "D": D, "Mp": Mp, "kappa": kappa})
    return r_vec, v_vec, info


def propagate_kepler_times(
    r0_vec: Any,
    v0_vec: Any,
    mu: float,
    times: Iterable[float],
    planet=None,
) -> Tuple[np.ndarray, np.ndarray]:
    """Birden çok zaman için analitik yayılım; (N,3) dizileri döndürür."""
    ts = np.asarray(list(times), dtype=float)
    rs = np.empty((len(ts), 3))
    vs = np.empty((len(ts), 3))
    r0 = np.asarray(r0_vec, dtype=float).reshape(3)
    v0 = np.asarray(v0_vec, dtype=float).reshape(3)
    els = orbit_elements(r0, v0, mu=mu)
    if els.radial:
        raise ValueError("Radyal yörünge için analitik yayılım desteklenmiyor")
    for i, t in enumerate(ts):
        rs[i], vs[i], _ = propagate_kepler(r0, v0, mu, float(t), planet=planet)
    return rs, vs


def time_to_true_anomaly_elliptic(nu: float, e: float, a: float, mu: float, nu0: float = 0.0) -> float:
    """nu0'dan nu'ya (aynı yönde, ileri) geçen süre (eliptik)."""
    def M_of(n: float) -> float:
        E = math.atan2(math.sqrt(max(0.0, 1.0 - e * e)) * math.sin(n), e + math.cos(n))
        return E - e * math.sin(E)
    dM = (M_of(nu) - M_of(nu0)) % _TWO_PI
    n = math.sqrt(mu / a**3)
    return dM / n
