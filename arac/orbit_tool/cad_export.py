"""Teknik çizim / CAD benzeri SVG dışa aktarımı (bağımlılıksız).

`export_technical_svg(result, path)`: yörünge düzlemi izdüşümünü ölçekli,
ölçülendirmeli ve başlık bloklu bir SVG teknik resim olarak yazar.
CAD yol haritasındaki 2B teknik resim adımının ilk sürümüdür.
"""
from __future__ import annotations

import html
import math
import os
from typing import Any, List, Optional, Tuple

import numpy as np

from .simulate import SimulationResult


def _basis(result: SimulationResult) -> Tuple[np.ndarray, np.ndarray]:
    r0 = np.array(result.initial_state["r0_m"], dtype=float)
    v0 = np.array(result.initial_state["v0_m_s"], dtype=float)
    h = np.cross(r0, v0)
    e1 = r0 / np.linalg.norm(r0)
    if np.linalg.norm(h) > 1e-12 * np.linalg.norm(r0) * max(np.linalg.norm(v0), 1e-30):
        hhat = h / np.linalg.norm(h)
        e2 = np.cross(hhat, e1)
    else:
        ref = np.array([0.0, 0.0, 1.0]) if abs(e1[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
        e2 = np.cross(ref, e1)
    e2 = e2 / np.linalg.norm(e2)
    return e1, e2


def _nice_length(x: float) -> float:
    """1, 2, 5 × 10^k biçiminde okunaklı uzunluk."""
    if x <= 0:
        return 1.0
    exp = math.floor(math.log10(x))
    base = x / (10**exp)
    for m in (1.0, 2.0, 5.0, 10.0):
        if base <= m + 1e-12:
            return m * (10**exp)
    return 10 ** (exp + 1)


def _fmt(x: float, nd: int = 4) -> str:
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return "—"
    return f"{x:.{nd}g}"


def export_technical_svg(result: SimulationResult, path: str) -> str:
    """Simülasyon sonucunu ölçülü SVG teknik çizim olarak kaydet."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    e1, e2 = _basis(result)
    r = result.samples["r"]
    x = (r @ e1) / 1000.0  # km
    y = (r @ e2) / 1000.0
    planet = result.config_summary["planet"]
    R = float(planet["R_mean_m"]) / 1000.0
    Re = float(planet.get("R_equatorial_m", planet["R_mean_m"])) / 1000.0
    Rp = float(planet.get("R_polar_m", planet["R_mean_m"])) / 1000.0
    is_oblate = planet.get("shape") == "oblate"

    # Çizim alanı
    W, H = 1400, 920
    left, right, top, bottom = 70.0, 980.0, 70.0, 840.0
    # Sınırlar: gezegen + yörünge
    xs = [float(x.min()), float(x.max()), -Re, Re]
    ys = [float(y.min()), float(y.max()), -Rp, Rp]
    xmin, xmax = min(xs), max(xs)
    ymin, ymax = min(ys), max(ys)
    span_x = max(xmax - xmin, 2 * Re, 1e-9)
    span_y = max(ymax - ymin, 2 * Rp, 1e-9)
    # eşit ölçek
    scale = min((right - left) / span_x, (bottom - top) / span_y)
    cx_km = 0.5 * (xmin + xmax)
    cy_km = 0.5 * (ymin + ymax)
    cx_px = 0.5 * (left + right)
    cy_px = 0.5 * (top + bottom)

    def px(xk: float, yk: float) -> Tuple[float, float]:
        return cx_px + (xk - cx_km) * scale, cy_px - (yk - cy_km) * scale

    def polyline(points: List[Tuple[float, float]], stroke: str, width: float = 1.5, dash: str = "", opacity: float = 1.0) -> str:
        pts = " ".join(f"{a:.2f},{b:.2f}" for a, b in points)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<polyline points="{pts}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" opacity="{opacity}"{d}/>'

    # downsample
    step = max(1, len(x) // 4000)
    orbit_pts = [px(float(x[i]), float(y[i])) for i in range(0, len(x), step)]
    if (len(x) - 1) % step != 0:
        orbit_pts.append(px(float(x[-1]), float(y[-1])))

    svg: List[str] = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">')
    svg.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')
    svg.append(f'<rect x="20" y="20" width="{W-40}" height="{H-40}" fill="none" stroke="#222" stroke-width="1.5"/>')
    # çerçeve
    svg.append(f'<rect x="{left:.1f}" y="{top:.1f}" width="{right-left:.1f}" height="{bottom-top:.1f}" fill="#fbfbfd" stroke="#333" stroke-width="1"/>')
    # ızgara (düzgün aralıklı, ince)
    grid_step = _nice_length(max(span_x, span_y) / 8.0)
    gx = math.floor(xmin / grid_step) * grid_step
    while gx <= xmax + 1e-9:
        a, _ = px(gx, ymin)
        svg.append(f'<line x1="{a:.2f}" y1="{top:.1f}" x2="{a:.2f}" y2="{bottom:.1f}" stroke="#ececf2" stroke-width="0.8"/>')
        svg.append(f'<text x="{a+3:.2f}" y="{bottom-5:.1f}" font-size="10" fill="#888">{_fmt(gx, 4)}</text>')
        gx += grid_step
    gy = math.floor(ymin / grid_step) * grid_step
    while gy <= ymax + 1e-9:
        _, b = px(xmin, gy)
        svg.append(f'<line x1="{left:.1f}" y1="{b:.2f}" x2="{right:.1f}" y2="{b:.2f}" stroke="#ececf2" stroke-width="0.8"/>')
        svg.append(f'<text x="{left+4:.1f}" y="{b-2:.2f}" font-size="10" fill="#888">{_fmt(gy, 4)}</text>')
        gy += grid_step
    svg.append(f'<text x="{right-8:.1f}" y="{top+16:.1f}" text-anchor="end" font-size="11" fill="#666">x [km] · y [km] — ızgara aralığı {_fmt(grid_step, 3)} km</text>')

    # gezegen
    pcx, pcy = px(0.0, 0.0)
    if is_oblate:
        rx, ry = Re * scale, Rp * scale
        # oblate elipsoit: ekvator düzlemi izdüşümde (x-y düzlemi) dönme eksenine dik değilse
        # basit görsel: ekvatoral yarıçap Re, düşey eksen için ortalama (görsel yaklaşım)
        svg.append(f'<ellipse cx="{pcx:.2f}" cy="{pcy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="#cfe0f4" stroke="#2b4c7e" stroke-width="1.5"/>')
        planet_label = f"{html.escape(str(planet['name']))} — oblate (Re={_fmt(Re,5)} km, Rp={_fmt(Rp,5)} km)"
    else:
        rr = R * scale
        svg.append(f'<circle cx="{pcx:.2f}" cy="{pcy:.2f}" r="{rr:.2f}" fill="#cfe0f4" stroke="#2b4c7e" stroke-width="1.5"/>')
        planet_label = f"{html.escape(str(planet['name']))} — R={_fmt(R,5)} km"
    svg.append(f'<line x1="{left:.1f}" y1="{pcy:.2f}" x2="{right:.1f}" y2="{pcy:.2f}" stroke="#9aa7b8" stroke-width="0.7" stroke-dasharray="4,4"/>')
    svg.append(f'<line x1="{pcx:.2f}" y1="{top:.1f}" x2="{pcx:.2f}" y2="{bottom:.1f}" stroke="#9aa7b8" stroke-width="0.7" stroke-dasharray="4,4"/>')
    svg.append(f'<text x="{pcx + R*scale + 10:.2f}" y="{pcy + 48:.2f}" font-size="12" fill="#2b4c7e">{planet_label}</text>')

    # yörünge
    svg.append(polyline(orbit_pts, "#e4572e", width=2.0))

    # başlangıç / bitiş / olaylar
    s0 = px(float(x[0]), float(y[0]))
    s1 = px(float(x[-1]), float(y[-1]))
    svg.append(f'<circle cx="{s0[0]:.2f}" cy="{s0[1]:.2f}" r="5" fill="#2e9e5b" stroke="#14532d" stroke-width="0.8"/>')
    svg.append(f'<text x="{s0[0]+8:.2f}" y="{s0[1]+22:.2f}" font-size="11" fill="#14532d">BAŞLANGIÇ</text>')
    svg.append(f'<path d="M {s1[0]-5:.2f},{s1[1]-5:.2f} L {s1[0]+5:.2f},{s1[1]+5:.2f} M {s1[0]-5:.2f},{s1[1]+5:.2f} L {s1[0]+5:.2f},{s1[1]-5:.2f}" stroke="#b8860b" stroke-width="2"/>')
    svg.append(f'<text x="{s1[0]+8:.2f}" y="{s1[1]+16:.2f}" font-size="11" fill="#7a5b00">BİTİŞ</text>')
    t = result.samples["t"]
    for te, col, lbl in (
        (result.events.get("impact_time_s"), "#d62728", "ÇARPIŞMA"),
        (result.events.get("soi_crossing_time_s"), "#8e44ad", "SOI"),
    ):
        if te is not None:
            i = int(np.argmin(np.abs(t - te)))
            q = px(float(x[i]), float(y[i]))
            svg.append(f'<circle cx="{q[0]:.2f}" cy="{q[1]:.2f}" r="4.5" fill="{col}" stroke="#fff" stroke-width="0.6"/>')
            svg.append(f'<text x="{q[0]+7:.2f}" y="{q[1]-7:.2f}" font-size="11" fill="{col}">{lbl} t={_fmt(float(te),4)} s</text>')

    # apsis işaretleri ve ölçülendirme
    el = result.initial_elements
    if el.get("rp_vec") is not None and el.get("ra_vec") is not None and el.get("conic") in ("elliptic", "circular"):
        rp_v = np.array(el["rp_vec"], dtype=float)
        ra_v = np.array(el["ra_vec"], dtype=float)
        p_rp = px(float(rp_v @ e1) / 1000.0, float(rp_v @ e2) / 1000.0)
        p_ra = px(float(ra_v @ e1) / 1000.0, float(ra_v @ e2) / 1000.0)
        svg.append(f'<circle cx="{p_rp[0]:.2f}" cy="{p_rp[1]:.2f}" r="3.5" fill="#1f77b4"/>')
        svg.append(f'<text x="{p_rp[0]+6:.2f}" y="{p_rp[1]-14:.2f}" font-size="11" fill="#1f77b4">P (periapsis) r_p={_fmt(float(np.linalg.norm(rp_v))/1000,5)} km</text>')
        if el["conic"] == "elliptic" and el["e"] > 1e-9:
            svg.append(f'<circle cx="{p_ra[0]:.2f}" cy="{p_ra[1]:.2f}" r="3.5" fill="#6a3d9a"/>')
            svg.append(f'<text x="{p_ra[0]+6:.2f}" y="{p_ra[1]-6:.2f}" font-size="11" fill="#6a3d9a">A (apoapsis) r_a={_fmt(float(np.linalg.norm(ra_v))/1000,5)} km</text>')
            # 2a ölçü çizgisi (P-A arası, hafif kaydırılmış)
            ox, oy = p_ra[0] - p_rp[0], p_ra[1] - p_rp[1]
            L = math.hypot(ox, oy)
            if L > 1:
                nx, ny = -oy / L, ox / L
                off = 26.0
                q1 = (p_rp[0] + nx * off, p_rp[1] + ny * off)
                q2 = (p_ra[0] + nx * off, p_ra[1] + ny * off)
                svg.append(f'<line x1="{q1[0]:.2f}" y1="{q1[1]:.2f}" x2="{q2[0]:.2f}" y2="{q2[1]:.2f}" stroke="#444" stroke-width="0.9" marker-start="url(#arr)" marker-end="url(#arr)"/>')
                svg.append(f'<line x1="{p_rp[0]:.2f}" y1="{p_rp[1]:.2f}" x2="{q1[0]:.2f}" y2="{q1[1]:.2f}" stroke="#999" stroke-width="0.5"/>')
                svg.append(f'<line x1="{p_ra[0]:.2f}" y1="{p_ra[1]:.2f}" x2="{q2[0]:.2f}" y2="{q2[1]:.2f}" stroke="#999" stroke-width="0.5"/>')
                mx, my = 0.5 * (q1[0] + q2[0]), 0.5 * (q1[1] + q2[1])
                svg.append(f'<text x="{mx:.2f}" y="{my - 6:.2f}" text-anchor="middle" font-size="11" fill="#222">2a = {_fmt(float(el["a"])*2/1000,6)} km</text>')

    # ölçek çubuğu
    bar_km = _nice_length(span_x / 5.0)
    bar_px = bar_km * scale
    bx, by = left + 20.0, bottom - 28.0
    svg.append(f'<line x1="{bx:.2f}" y1="{by:.2f}" x2="{bx+bar_px:.2f}" y2="{by:.2f}" stroke="#111" stroke-width="2"/>')
    svg.append(f'<line x1="{bx:.2f}" y1="{by-5:.2f}" x2="{bx:.2f}" y2="{by+5:.2f}" stroke="#111" stroke-width="1.5"/>')
    svg.append(f'<line x1="{bx+bar_px:.2f}" y1="{by-5:.2f}" x2="{bx+bar_px:.2f}" y2="{by+5:.2f}" stroke="#111" stroke-width="1.5"/>')
    svg.append(f'<text x="{bx+bar_px/2:.2f}" y="{by-8:.2f}" text-anchor="middle" font-size="11" fill="#111">Ölçek: {_fmt(bar_km,4)} km</text>')

    # başlık bloğu
    tx = right + 28.0
    ty = top + 8.0
    svg.append(f'<rect x="{tx-8:.1f}" y="{ty-8:.1f}" width="{W - tx - 24:.1f}" height="{bottom-top-8:.1f}" fill="#f6f8fb" stroke="#333" stroke-width="1"/>')
    svg.append(f'<text x="{tx+4:.1f}" y="{ty+20:.1f}" font-size="18" font-weight="bold" fill="#111">TEKNİK ÇİZİM</text>')
    svg.append(f'<text x="{tx+4:.1f}" y="{ty+40:.1f}" font-size="11" fill="#555">orbit_tool 0.1.0 — yörünge düzlemi izdüşümü (ölçekli)</text>')
    svg.append(f'<line x1="{tx+4:.1f}" y1="{ty+50:.1f}" x2="{W-40:.1f}" y2="{ty+50:.1f}" stroke="#333" stroke-width="0.8"/>')
    rows = [
        ("Gezegen", str(planet["name"])),
        ("Model", str(planet["rotation_mode"])),
        ("R_mean", f"{_fmt(float(planet['R_mean_m'])/1000,6)} km"),
        ("M", f"{_fmt(float(planet['mass_kg']),6)} kg"),
        ("g = GM/R²", f"{_fmt(float(planet['g_gravitational_m_s2']),5)} m/s²"),
        ("rho", f"{_fmt(float(planet['density_kg_m3']),5)} kg/m³"),
        ("Yöntem", str(result.method)),
        ("Durum", str(result.status)),
        ("Yörünge", str(el.get("conic"))),
        ("e", _fmt(el.get("e"), 6)),
        ("a", "—" if not math.isfinite(el.get("a", math.inf)) else f"{_fmt(float(el['a'])/1000, 6)} km"),
        ("r_p", f"{_fmt(float(el.get('rp', 0))/1000, 6)} km"),
        ("r_a", "—" if el.get("ra") is None else f"{_fmt(float(el['ra'])/1000, 6)} km"),
        ("T", "—" if el.get("period") is None else f"{_fmt(float(el['period'])/60, 6)} dk"),
        ("i", f"{_fmt(math.degrees(float(el.get('i', 0))), 5)}°"),
        ("h", f"{_fmt(float(el.get('h', 0))/1e9, 6)} ×10⁹ m²/s"),
        ("epsilon", f"{_fmt(float(el.get('energy', 0))/1e6, 6)} MJ/kg"),
        ("t_bitis", f"{_fmt(float(t[-1]), 6)} s"),
        ("çarpışma t", _fmt(result.events.get("impact_time_s"), 6) + " s" if result.events.get("impact_time_s") is not None else "—"),
        ("SOI geçişi", _fmt(result.events.get("soi_crossing_time_s"), 6) + " s" if result.events.get("soi_crossing_time_s") is not None else "—"),
        ("Enerji eşiği", "EVET" if result.escape_definitions["energy_threshold"]["reached"] else "hayır"),
    ]
    ry = ty + 72.0
    for k, v in rows:
        svg.append(f'<text x="{tx+4:.1f}" y="{ry:.1f}" font-size="11" fill="#555">{html.escape(k)}</text>')
        svg.append(f'<text x="{tx+118:.1f}" y="{ry:.1f}" font-size="11" fill="#111">{html.escape(str(v))}</text>')
        ry += 19.0
    # not
    ry += 8
    notes = [
        "Notlar:",
        "• İzdüşüm: başlangıç konumu e1, yörünge normaline dik e2.",
        "• P/A: periapsis/apoapsis (başlangıç elemanları).",
        "• Gezegen oblate ise görsel elips Re×Rp yaklaşımıdır.",
        "• Bu SVG, CAD teknik resim katmanının ilk sürümüdür;",
        "  DXF/STEP/STL dışa aktarımı yol haritasındadır.",
    ]
    for ln in notes:
        svg.append(f'<text x="{tx+4:.1f}" y="{ry:.1f}" font-size="10" fill="#555">{html.escape(ln)}</text>')
        ry += 15.0
    # ok işaretleyici tanımı
    svg.append('<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#444"/></marker></defs>')
    svg.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    return path


def export_dxf(result: SimulationResult, path: str) -> str:
    """Basit ASCII DXF R12 teknik çizimi (yörünge düzlemi izdüşümü, metre birimi).

    Katmanlar: ORBIT (kırmızı), PLANET (mavi), LABELS (yeşil), ANNOT (sarı).
    Not: R12 uyumlu minimal DXF; CIRCLE gezegen için ortalama yarıçapı kullanır.
    """
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    e1, e2 = _basis(result)
    r = result.samples["r"]
    x = r @ e1  # m
    y = r @ e2
    planet = result.config_summary["planet"]
    R = float(planet["R_mean_m"])
    el = result.initial_elements

    def pair(code: int, value: Any) -> str:
        return f"{code}\n{value}"

    out: List[str] = []

    def add(*items: Any) -> None:
        out.extend(str(i) for i in items)

    # HEADER
    add(pair(0, "SECTION"), pair(2, "HEADER"), pair(9, "$ACADVER"), pair(1, "AC1009"), pair(9, "$INSUNITS"), pair(70, 6), pair(0, "ENDSEC"))
    # TABLES / LAYERS
    add(pair(0, "SECTION"), pair(2, "TABLES"), pair(0, "TABLE"), pair(2, "LAYER"), pair(70, 5))
    for name, color in (("0", 7), ("ORBIT", 1), ("PLANET", 5), ("LABELS", 3), ("ANNOT", 2)):
        add(pair(0, "LAYER"), pair(2, name), pair(70, 0), pair(62, color), pair(6, "CONTINUOUS"))
    add(pair(0, "ENDTAB"), pair(0, "ENDSEC"))
    # ENTITIES
    add(pair(0, "SECTION"), pair(2, "ENTITIES"))
    # Gezegen
    add(pair(0, "CIRCLE"), pair(8, "PLANET"), pair(10, "0.0"), pair(20, "0.0"), pair(30, "0.0"), pair(40, f"{R:.6f}"))
    # Yörünge: downsample edilmiş LINE segmentleri
    step = max(1, len(x) // 1200)
    idx = list(range(0, len(x), step))
    if idx[-1] != len(x) - 1:
        idx.append(len(x) - 1)
    for a, b in zip(idx[:-1], idx[1:]):
        add(
            pair(0, "LINE"), pair(8, "ORBIT"),
            pair(10, f"{x[a]:.6f}"), pair(20, f"{y[a]:.6f}"), pair(30, "0.0"),
            pair(11, f"{x[b]:.6f}"), pair(21, f"{y[b]:.6f}"), pair(31, "0.0"),
        )
    # Ölçek / metin yüksekliği
    span = max(float(x.max() - x.min()), float(y.max() - y.min()), 2 * R, 1.0)
    th = span / 45.0

    def text(txt: str, tx: float, ty: float, layer: str = "LABELS", height: Optional[float] = None) -> None:
        add(pair(0, "TEXT"), pair(8, layer), pair(10, f"{tx:.6f}"), pair(20, f"{ty:.6f}"), pair(30, "0.0"), pair(40, f"{(height or th):.6f}"), pair(1, txt))

    text(f"PLANET: {planet['name']}  R_mean={R/1000:.3f} km", R * 1.15, R * 0.25, "ANNOT", th * 0.9)
    text("START", float(x[0]) + th * 0.5, float(y[0]) + th * 0.5, "LABELS", th * 0.8)
    text("END", float(x[-1]) + th * 0.5, float(y[-1]) - th * 1.2, "LABELS", th * 0.8)
    # P / A
    if el.get("rp_vec") is not None and el.get("conic") in ("elliptic", "circular"):
        rp_v = np.array(el["rp_vec"], dtype=float)
        px_, py_ = float(rp_v @ e1), float(rp_v @ e2)
        add(pair(0, "CIRCLE"), pair(8, "ANNOT"), pair(10, f"{px_:.6f}"), pair(20, f"{py_:.6f}"), pair(30, "0.0"), pair(40, f"{th*0.35:.6f}"))
        text(f"P r_p={float(np.linalg.norm(rp_v))/1000:.3f} km", px_ + th * 0.5, py_ - th * 1.5, "LABELS", th * 0.8)
        if el.get("ra_vec") is not None and el.get("conic") == "elliptic" and el["e"] > 1e-9:
            ra_v = np.array(el["ra_vec"], dtype=float)
            ax_, ay_ = float(ra_v @ e1), float(ra_v @ e2)
            add(pair(0, "CIRCLE"), pair(8, "ANNOT"), pair(10, f"{ax_:.6f}"), pair(20, f"{ay_:.6f}"), pair(30, "0.0"), pair(40, f"{th*0.35:.6f}"))
            text(f"A r_a={float(np.linalg.norm(ra_v))/1000:.3f} km", ax_ + th * 0.5, ay_ - th * 1.5, "LABELS", th * 0.8)
    text(f"orbit_tool 0.1.0  method={result.method}  status={result.status}  e={el.get('e', float('nan')):.6g}", -span * 0.45, -span * 0.45, "ANNOT", th * 0.8)
    add(pair(0, "ENDSEC"), pair(0, "EOF"))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    return path
