"""Grafik çıktıları / Plotting helpers (matplotlib, Agg).

Üretilenler:
- {prefix}_trajectory_2d.png : yörünge düzlemi izdüşümü (gezegen + iz + başlangıç/bitiş)
- {prefix}_trajectory_3d.png : 3B görünüm
- {prefix}_overview.png      : 3 panel: irtifa(t), hız(t), enerji & h(t)
"""
from __future__ import annotations

import math
import os
from typing import Any, Dict, List, Optional

import matplotlib

matplotlib.use("Agg")

# Bazı sistemlerde mpl_toolkits (mplot3d) sistem paketinden gelir ve matplotlib
# sürümüyle uyumsuz olabilir; kullanıcı site-packages'taki uyumlu kopyayı öne al.
try:  # pragma: no cover - ortam düzeltmesi
    import site as _site
    import mpl_toolkits as _mpl_toolkits

    _cand = os.path.join(_site.getusersitepackages(), "mpl_toolkits")
    if os.path.isdir(_cand) and _cand not in _mpl_toolkits.__path__:
        _mpl_toolkits.__path__.insert(0, _cand)
except Exception:
    pass

import matplotlib.pyplot as plt
import numpy as np

from .simulate import SimulationResult


def _orbit_plane_basis(result: SimulationResult):
    r0 = np.array(result.initial_state["r0_m"], dtype=float)
    v0 = np.array(result.initial_state["v0_m_s"], dtype=float)
    h = np.cross(r0, v0)
    hn = float(np.linalg.norm(h))
    e1 = r0 / np.linalg.norm(r0)
    if hn > 1e-12 * np.linalg.norm(r0) * max(np.linalg.norm(v0), 1e-30):
        hhat = h / hn
        e2 = np.cross(hhat, e1)
        e2 = e2 / np.linalg.norm(e2)
        hhat_out = hhat
    else:
        # radyal yörünge: herhangi bir dik vektör seç
        ref = np.array([0.0, 0.0, 1.0])
        if abs(float(np.dot(ref, e1))) > 0.9:
            ref = np.array([1.0, 0.0, 0.0])
        e2 = np.cross(ref, e1)
        e2 = e2 / np.linalg.norm(e2)
        hhat_out = np.cross(e1, e2)
    return e1, e2, hhat_out


def plot_simulation(result: SimulationResult, outdir: str, prefix: str = "sim", dpi: int = 150) -> List[str]:
    """Simülasyon sonucundan PNG grafikler üret; dosya yollarını döndür."""
    os.makedirs(outdir, exist_ok=True)
    s = result.samples
    t = s["t"]
    r = s["r"]
    v = s["v"]
    planet = result.config_summary["planet"]
    R = float(planet["R_mean_m"])
    Re = float(planet.get("R_equatorial_m", R))
    Rp = float(planet.get("R_polar_m", R))
    is_oblate = planet.get("shape") == "oblate"
    paths: List[str] = []

    # ---------- 2D yörünge düzlemi ----------
    e1, e2, hhat = _orbit_plane_basis(result)
    x2 = r @ e1
    y2 = r @ e2
    fig, ax = plt.subplots(figsize=(7.2, 7.2))
    # gezegen: küre -> daire; oblate -> elips (ekvatoral düzlemdeyse)
    theta = np.linspace(0, 2 * math.pi, 361)
    if is_oblate:
        # İzdüşümde yaklaşık: gezegen merkezli; yarıçap ortalaması kullan
        ax.fill(Re * np.cos(theta) / 1000.0, Rp * np.sin(theta) / 1000.0, color="#2b4c7e", alpha=0.85, zorder=1, label="Gezegen (Re x Rp)")
    else:
        ax.fill(R * np.cos(theta) / 1000.0, R * np.sin(theta) / 1000.0, color="#2b4c7e", alpha=0.85, zorder=1, label="Gezegen")
    ax.plot(x2 / 1000.0, y2 / 1000.0, color="#e4572e", lw=1.6, label="Yörünge", zorder=2)
    ax.plot(x2[0] / 1000.0, y2[0] / 1000.0, "o", color="#2ecc71", ms=7, label="Başlangıç", zorder=3)
    ax.plot(x2[-1] / 1000.0, y2[-1] / 1000.0, "x", color="#f1c40f", ms=9, mew=2, label="Bitiş", zorder=3)
    for te, col in ((result.events.get("impact_time_s"), "#ff2d2d"), (result.events.get("soi_crossing_time_s"), "#9b59b6")):
        if te is not None:
            i = int(np.argmin(np.abs(t - te)))
            ax.plot(x2[i] / 1000.0, y2[i] / 1000.0, "*", color=col, ms=12, zorder=4)
    ax.set_aspect("equal", adjustable="datalim")
    ax.set_xlabel("Yörünge düzlemi x [km]")
    ax.set_ylabel("Yörünge düzlemi y [km]")
    ax.set_title(f"{planet['name']} — yörünge izdüşümü ({result.method}, {result.status})")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="best", fontsize=8)
    fig.tight_layout()
    p = os.path.join(outdir, f"{prefix}_trajectory_2d.png")
    fig.savefig(p, dpi=dpi)
    plt.close(fig)
    paths.append(p)

    # ---------- 3D ----------
    try:
        fig = plt.figure(figsize=(8.2, 7.2))
        ax = fig.add_subplot(111, projection="3d")
        # gezegen küresi
        u = np.linspace(0, 2 * math.pi, 40)
        vv = np.linspace(0, math.pi, 20)
        xs = R * np.outer(np.cos(u), np.sin(vv)) / 1000.0
        ys = R * np.outer(np.sin(u), np.sin(vv)) / 1000.0
        zs = R * np.outer(np.ones_like(u), np.cos(vv)) / 1000.0
        ax.plot_surface(xs, ys, zs, color="#2b4c7e", alpha=0.55, linewidth=0, shade=True)
        # 3B iz: downsampling
        step = max(1, len(t) // 3000)
        ax.plot(r[::step, 0] / 1000.0, r[::step, 1] / 1000.0, r[::step, 2] / 1000.0, color="#e4572e", lw=1.4)
        ax.scatter([r[0, 0] / 1000.0], [r[0, 1] / 1000.0], [r[0, 2] / 1000.0], color="#2ecc71", s=25)
        ax.scatter([r[-1, 0] / 1000.0], [r[-1, 1] / 1000.0], [r[-1, 2] / 1000.0], color="#f1c40f", marker="x", s=40)
        ax.set_xlabel("x [km]")
        ax.set_ylabel("y [km]")
        ax.set_zlabel("z [km]")
        ax.set_title(f"{planet['name']} — 3B yörünge")
        try:
            maxr = float(np.max(np.linalg.norm(r, axis=1))) / 1000.0
            lim = max(R / 1000.0, min(maxr, 50.0 * R / 1000.0))
            ax.set_box_aspect((1, 1, 1))
            ax.set_xlim(-lim, lim)
            ax.set_ylim(-lim, lim)
            ax.set_zlim(-lim, lim)
        except Exception:
            pass
        fig.tight_layout()
        p = os.path.join(outdir, f"{prefix}_trajectory_3d.png")
        fig.savefig(p, dpi=dpi)
        plt.close(fig)
        paths.append(p)
    except Exception:
        try:
            plt.close("all")
        except Exception:
            pass

    # ---------- Özet paneller ----------
    fig, axes = plt.subplots(3, 1, figsize=(9.5, 11.0), sharex=True)
    ax0, ax1, ax2 = axes
    ax0.plot(t, s["altitude"] / 1000.0, color="#1f77b4", lw=1.5)
    ax0.axhline(0.0, color="k", lw=0.8, ls="--")
    ax0.set_ylabel("İrtifa (merkez) [km]")
    ax0.set_title(f"{planet['name']} — {result.status} ({result.method})")
    ax0.grid(True, alpha=0.3)
    ax1.plot(t, s["speed"], color="#d62728", lw=1.5, label="Hız")
    ax1.set_ylabel("Hız [m/s]")
    ax1.ticklabel_format(axis="y", style="plain", useOffset=False)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="best", fontsize=8)
    e = s["energy"]
    e0 = float(e[0])
    ax2.plot(t, e - e0, color="#2ca02c", lw=1.5, label="ΔE = E - E₀ [J/kg]")
    ax2.set_xlabel("Zaman [s]")
    ax2.set_ylabel("ΔE [J/kg]")
    ax2.ticklabel_format(axis="y", style="sci", scilimits=(0, 0), useOffset=False)
    ax2.grid(True, alpha=0.3)
    ax2b = ax2.twinx()
    h0 = float(s["h"][0])
    dh = (s["h"] - h0) / h0 * 100.0 if h0 > 0 else s["h"] - h0
    ax2b.plot(t, dh, color="#9467bd", lw=1.2, ls="--", label="Δh/h₀ [%]")
    ax2b.set_ylabel("Δh/h₀ [%]")
    ax2b.ticklabel_format(axis="y", style="sci", scilimits=(0, 0), useOffset=False)
    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2b.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labels1 + labels2, loc="best", fontsize=8)
    fig.tight_layout()
    p = os.path.join(outdir, f"{prefix}_overview.png")
    fig.savefig(p, dpi=dpi)
    plt.close(fig)
    paths.append(p)
    return paths


def plot_launch_curve(
    planet,
    speeds: np.ndarray,
    periapsis_radii: np.ndarray,
    eccentricities: np.ndarray,
    outpath: str,
    altitude: float = 0.0,
    dpi: int = 150,
) -> str:
    """Yatay fırlatma hızına karşı periapsis yarıçapı ve eksantriklik (küresel model)."""
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.plot(speeds / 1000.0, periapsis_radii / planet.radius, color="#1f77b4", lw=1.6, label="r_p / R")
    ax.axhline(1.0, color="k", ls="--", lw=0.9, label="yüzey (r_p = R)")
    ax.set_xlabel("Yatay fırlatma hızı [km/s]")
    ax.set_ylabel("Periapsis yarıçapı / R")
    ax2 = ax.twinx()
    ax2.plot(speeds / 1000.0, eccentricities, color="#d62728", lw=1.3, ls="-.", label="e")
    ax2.set_ylabel("Eksantriklik e")
    ax.set_title(f"{planet.name}: yatay fırlatma — hız vs periapsis (irtifa {altitude/1000:.0f} km)")
    ax.grid(True, alpha=0.3)
    l1, lab1 = ax.get_legend_handles_labels()
    l2, lab2 = ax2.get_legend_handles_labels()
    ax.legend(l1 + l2, lab1 + lab2, loc="best", fontsize=8)
    fig.tight_layout()
    fig.savefig(outpath, dpi=dpi)
    plt.close(fig)
    return outpath
