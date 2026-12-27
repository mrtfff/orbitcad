// Teknik çizim dışa aktarımı (SVG + DXF R12) — cad_export.py'nin JS portu
import { add, scale, dot, cross, norm, normalize } from './constants.js';

function fmt(x, nd = 4) {
  if (x === null || x === undefined || Number.isNaN(x) || !Number.isFinite(x)) return '—';
  return Number(x).toPrecision(nd).replace(/(\.\d*?)0+(e|$)/, '$1$2').replace(/\.e/, 'e');
}
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }

function orbitBasis(result) {
  const r0 = result.initial_state.r0_m, v0 = result.initial_state.v0_m_s;
  const h = cross(r0, v0);
  const e1 = normalize(r0);
  let e2;
  if (norm(h) > 1e-12 * norm(r0) * Math.max(norm(v0), 1e-30)) {
    e2 = normalize(cross(normalize(h), e1));
  } else {
    const ref = Math.abs(e1[2]) < 0.9 ? [0, 0, 1] : [1, 0, 0];
    e2 = normalize(cross(ref, e1));
  }
  return { e1, e2 };
}
export function technicalGeometry(result) {
  const { e1, e2 } = orbitBasis(result);
  const r = result.samples.r;
  const x = r.map((q) => (q[0] * e1[0] + q[1] * e1[1] + q[2] * e1[2]) / 1000); // km
  const y = r.map((q) => (q[0] * e2[0] + q[1] * e2[1] + q[2] * e2[2]) / 1000);
  const p = result.config_summary.planet;
  const R = p.R_mean_m / 1000, Re = (p.R_equatorial_m ?? p.R_mean_m) / 1000, Rp = (p.R_polar_m ?? p.R_mean_m) / 1000;
  const isOblate = p.shape === 'oblate';
  return { e1, e2, x, y, R, Re, Rp, isOblate, p };
}

function niceLength(x) {
  if (!(x > 0)) return 1;
  const exp = Math.floor(Math.log10(x));
  const base = x / 10 ** exp;
  for (const m of [1, 2, 5, 10]) if (base <= m + 1e-12) return m * 10 ** exp;
  return 10 ** (exp + 1);
}

/** Teknik SVG (viewBox 1400x920). Katman sınıfları: ly-grid, ly-planet, ly-orbit, ly-markers, ly-labels, ly-dims, ly-title */
export function buildTechnicalSvg(result) {
  const g = technicalGeometry(result);
  const { x, y, R, Re, Rp, isOblate, p } = g;
  const W = 1400, H = 920, left = 70, right = 980, top = 70, bottom = 840;
  const xmin = Math.min(...x, -Re), xmax = Math.max(...x, Re);
  const ymin = Math.min(...y, -Rp), ymax = Math.max(...y, Rp);
  const spanX = Math.max(xmax - xmin, 2 * Re, 1e-9), spanY = Math.max(ymax - ymin, 2 * Rp, 1e-9);
  const sc = Math.min((right - left) / spanX, (bottom - top) / spanY);
  const cxKm = 0.5 * (xmin + xmax), cyKm = 0.5 * (ymin + ymax);
  const cxPx = 0.5 * (left + right), cyPx = 0.5 * (top + bottom);
  const px = (xk, yk) => [cxPx + (xk - cxKm) * sc, cyPx - (yk - cyKm) * sc];
  const out = [];
  out.push(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" font-family="DejaVu Sans, Arial, sans-serif">`);
  out.push(`<rect x="0" y="0" width="${W}" height="${H}" fill="#ffffff"/>`);
  out.push(`<rect x="20" y="20" width="${W - 40}" height="${H - 40}" fill="none" stroke="#222" stroke-width="1.5"/>`);
  out.push(`<rect x="${left}" y="${top}" width="${right - left}" height="${bottom - top}" fill="#fbfbfd" stroke="#333" stroke-width="1"/>`);
  // grid
  out.push('<g class="ly-grid">');
  const gs = niceLength(Math.max(spanX, spanY) / 8);
  for (let gx = Math.floor(xmin / gs) * gs; gx <= xmax + 1e-9; gx += gs) {
    const [a] = px(gx, ymin);
    out.push(`<line x1="${a.toFixed(2)}" y1="${top}" x2="${a.toFixed(2)}" y2="${bottom}" stroke="#e9e9f2" stroke-width="0.8"/>`);
    out.push(`<text x="${(a + 3).toFixed(2)}" y="${bottom - 5}" font-size="10" fill="#888">${fmt(gx, 4)}</text>`);
  }
  for (let gy = Math.floor(ymin / gs) * gs; gy <= ymax + 1e-9; gy += gs) {
    const [, b] = px(xmin, gy);
    out.push(`<line x1="${left}" y1="${b.toFixed(2)}" x2="${right}" y2="${b.toFixed(2)}" stroke="#e9e9f2" stroke-width="0.8"/>`);
    out.push(`<text x="${left + 4}" y="${(b - 2).toFixed(2)}" font-size="10" fill="#888">${fmt(gy, 4)}</text>`);
  }
  out.push(`<text x="${right - 8}" y="${top + 16}" text-anchor="end" font-size="11" fill="#666">x [km] · y [km] — ızgara aralığı ${fmt(gs, 3)} km</text>`);
  out.push('</g>');
  // planet
  const [pcx, pcy] = px(0, 0);
  const planetLabel = isOblate
    ? `${p.name} — oblate (Re=${fmt(Re, 5)} km, Rp=${fmt(Rp, 5)} km)`
    : `${p.name} — R=${fmt(R, 5)} km`;
  out.push('<g class="ly-planet">');
  if (isOblate) out.push(`<ellipse cx="${pcx.toFixed(2)}" cy="${pcy.toFixed(2)}" rx="${(Re * sc).toFixed(2)}" ry="${(Rp * sc).toFixed(2)}" fill="#cfe0f4" stroke="#2b4c7e" stroke-width="1.5"/>`);
  else out.push(`<circle cx="${pcx.toFixed(2)}" cy="${pcy.toFixed(2)}" r="${(R * sc).toFixed(2)}" fill="#cfe0f4" stroke="#2b4c7e" stroke-width="1.5"/>`);
  out.push(`<line x1="${left}" y1="${pcy.toFixed(2)}" x2="${right}" y2="${pcy.toFixed(2)}" stroke="#9aa7b8" stroke-width="0.7" stroke-dasharray="4,4"/>`);
  out.push(`<line x1="${pcx.toFixed(2)}" y1="${top}" x2="${pcx.toFixed(2)}" y2="${bottom}" stroke="#9aa7b8" stroke-width="0.7" stroke-dasharray="4,4"/>`);
  out.push('</g>');
  // orbit
  const step = Math.max(1, Math.floor(x.length / 3000));
  const pts = [];
  for (let i = 0; i < x.length; i += step) pts.push(px(x[i], y[i]));
  if ((x.length - 1) % step !== 0) pts.push(px(x[x.length - 1], y[x.length - 1]));
  out.push('<g class="ly-orbit">');
  out.push(`<polyline points="${pts.map((q) => `${q[0].toFixed(2)},${q[1].toFixed(2)}`).join(' ')}" fill="none" stroke="#e4572e" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`);
  out.push('</g>');
  // markers (start/end/events)
  out.push('<g class="ly-markers">');
  const [sx, sy] = px(x[0], y[0]);
  const [ex, ey] = px(x[x.length - 1], y[x.length - 1]);
  out.push(`<circle cx="${sx.toFixed(2)}" cy="${sy.toFixed(2)}" r="5" fill="#2e9e5b" stroke="#14532d" stroke-width="0.8"/>`);
  out.push(`<path d="M ${(ex - 5).toFixed(2)},${(ey - 5).toFixed(2)} L ${(ex + 5).toFixed(2)},${(ey + 5).toFixed(2)} M ${(ex - 5).toFixed(2)},${(ey + 5).toFixed(2)} L ${(ex + 5).toFixed(2)},${(ey - 5).toFixed(2)}" stroke="#b8860b" stroke-width="2"/>`);
  const t = result.samples.t;
  for (const [te, col] of [[result.events.impact_time_s, '#d62728'], [result.events.soi_crossing_time_s, '#8e44ad']]) {
    if (te !== null && te !== undefined) {
      let i = 0, best = Infinity;
      for (let k = 0; k < t.length; k++) { const d = Math.abs(t[k] - te); if (d < best) { best = d; i = k; } }
      const [qx, qy] = px(x[i], y[i]);
      out.push(`<circle cx="${qx.toFixed(2)}" cy="${qy.toFixed(2)}" r="4.5" fill="${col}" stroke="#fff" stroke-width="0.6"/>`);
    }
  }
  const el = result.initial_elements;
  let pRp = null, pRa = null;
  if (el.rpVec && el.conic !== 'radial') {
    pRp = px((el.rpVec[0] * g.e1[0] + el.rpVec[1] * g.e1[1] + el.rpVec[2] * g.e1[2]) / 1000, (el.rpVec[0] * g.e2[0] + el.rpVec[1] * g.e2[1] + el.rpVec[2] * g.e2[2]) / 1000);
    out.push(`<circle cx="${pRp[0].toFixed(2)}" cy="${pRp[1].toFixed(2)}" r="3.5" fill="#1f77b4"/>`);
    if (el.raVec && el.conic === 'elliptic' && el.e > 1e-9) {
      pRa = px((el.raVec[0] * g.e1[0] + el.raVec[1] * g.e1[1] + el.raVec[2] * g.e1[2]) / 1000, (el.raVec[0] * g.e2[0] + el.raVec[1] * g.e2[1] + el.raVec[2] * g.e2[2]) / 1000);
      out.push(`<circle cx="${pRa[0].toFixed(2)}" cy="${pRa[1].toFixed(2)}" r="3.5" fill="#6a3d9a"/>`);
    }
  }
  out.push('</g>');
  // labels — çakışma önleyici yerleşim: her etiket için serbest dikey konum aranır
  out.push('<g class="ly-labels">');
  const placedBoxes = [];
  const textWidth = (s, fs) => s.length * fs * 0.54;
  const makeBox = (x, y, text, anchor, fs) => {
    const w = textWidth(text, fs);
    const x1 = anchor === 'end' ? x - w : anchor === 'middle' ? x - w / 2 : x;
    return { x1: x1 - 3, x2: x1 + w + 3, y1: y - fs - 1, y2: y + 3 };
  };
  const overlaps = (a, b) => !(a.x2 < b.x1 || a.x1 > b.x2 || a.y2 < b.y1 || a.y1 > b.y2);
  // gezegen etiketi sabit: sol altta, ölçek çubuğunun üstünde
  const planetLabelText = planetLabel;
  out.push(`<text x="${(left + 12).toFixed(2)}" y="${(bottom - 54).toFixed(2)}" font-size="12" fill="#2b4c7e">${esc(planetLabelText)}</text>`);
  placedBoxes.push(makeBox(left + 12, bottom - 54, planetLabelText, 'start', 12));
  const placeLabel = (x, y, text, fill, anchor, fs = 11, dyList = [0, -15, 15, -30, 30, -45, 45, -60, 60, -75, 75, -90, 90]) => {
    let yy = y;
    for (const dy of dyList) {
      const b = makeBox(x, y + dy, text, anchor, fs);
      if (!placedBoxes.some((p) => overlaps(b, p))) { yy = y + dy; placedBoxes.push(b); break; }
    }
    out.push(`<text x="${x.toFixed(2)}" y="${yy.toFixed(2)}" text-anchor="${anchor}" font-size="${fs}" fill="${fill}">${esc(text)}</text>`);
  };
  const sideAt = (x) => {
    const half = (left + right) / 2;
    if (x > half + 40) return 'end';
    if (x < half - 40) return 'start';
    return 'start';
  };
  // Başlangıç / bitiş
  const endNear = Math.hypot(ex - sx, ey - sy) < 46;
  const sAnchor = sideAt(sx), eAnchor = sideAt(ex);
  placeLabel(sx + (sAnchor === 'end' ? -9 : 9), sy + 21, 'BAŞLANGIÇ', '#14532d', sAnchor);
  placeLabel(ex + (eAnchor === 'end' ? -9 : 9), ey + (endNear ? 37 : 17), 'BİTİŞ', '#7a5b00', eAnchor);
  // olay etiketleri
  for (const [te, col, lbl] of [[result.events.impact_time_s, '#d62728', 'ÇARPIŞMA'], [result.events.soi_crossing_time_s, '#8e44ad', 'SOI']]) {
    if (te !== null && te !== undefined) {
      let i = 0, best = Infinity;
      for (let k = 0; k < t.length; k++) { const d = Math.abs(t[k] - te); if (d < best) { best = d; i = k; } }
      const [qx, qy] = px(x[i], y[i]);
      const qAn = sideAt(qx);
      placeLabel(qx + (qAn === 'end' ? -7 : 7), qy - 7, `${lbl} t=${fmt(te, 4)} s`, col, qAn);
    }
  }
  // P / A etiketleri
  if (pRp) {
    const pAn = sideAt(pRp[0]);
    placeLabel(pRp[0] + (pAn === 'end' ? -8 : 8), pRp[1] - 13, `P (periapsis) r_p=${fmt(el.rp / 1000, 5)} km`, '#1f77b4', pAn);
    if (pRa) {
      const aAn = sideAt(pRa[0]);
      placeLabel(pRa[0] + (aAn === 'end' ? -8 : 8), pRa[1] - 13, `A (apoapsis) r_a=${fmt(el.ra / 1000, 5)} km`, '#6a3d9a', aAn);
    }
  }
  out.push('</g>');
  // dimensions
  out.push('<g class="ly-dims">');
  if (pRp && pRa) {
    const ox = pRa[0] - pRp[0], oy = pRa[1] - pRp[1], L = Math.hypot(ox, oy);
    if (L > 1) {
      const nx = -oy / L, ny = ox / L, off = 26;
      const q1 = [pRp[0] + nx * off, pRp[1] + ny * off], q2 = [pRa[0] + nx * off, pRa[1] + ny * off];
      out.push(`<line x1="${q1[0].toFixed(2)}" y1="${q1[1].toFixed(2)}" x2="${q2[0].toFixed(2)}" y2="${q2[1].toFixed(2)}" stroke="#444" stroke-width="0.9" marker-start="url(#arr)" marker-end="url(#arr)"/>`);
      out.push(`<line x1="${pRp[0].toFixed(2)}" y1="${pRp[1].toFixed(2)}" x2="${q1[0].toFixed(2)}" y2="${q1[1].toFixed(2)}" stroke="#999" stroke-width="0.5"/>`);
      out.push(`<line x1="${pRa[0].toFixed(2)}" y1="${pRa[1].toFixed(2)}" x2="${q2[0].toFixed(2)}" y2="${q2[1].toFixed(2)}" stroke="#999" stroke-width="0.5"/>`);
      out.push(`<text x="${((q1[0] + q2[0]) / 2).toFixed(2)}" y="${((q1[1] + q2[1]) / 2 - 6).toFixed(2)}" text-anchor="middle" font-size="11" fill="#222">2a = ${fmt(el.a * 2 / 1000, 6)} km</text>`);
    }
  }
  const barKm = niceLength(spanX / 5), barPx = barKm * sc, bx = left + 20, by = bottom - 28;
  out.push(`<line x1="${bx}" y1="${by}" x2="${(bx + barPx).toFixed(2)}" y2="${by}" stroke="#111" stroke-width="2"/>`);
  out.push(`<line x1="${bx}" y1="${by - 5}" x2="${bx}" y2="${by + 5}" stroke="#111" stroke-width="1.5"/>`);
  out.push(`<line x1="${(bx + barPx).toFixed(2)}" y1="${by - 5}" x2="${(bx + barPx).toFixed(2)}" y2="${by + 5}" stroke="#111" stroke-width="1.5"/>`);
  out.push(`<text x="${(bx + barPx / 2).toFixed(2)}" y="${by - 8}" text-anchor="middle" font-size="11" fill="#111">Ölçek: ${fmt(barKm, 4)} km</text>`);
  out.push('</g>');
  // title block
  const tx = right + 28, ty = top + 8;
  out.push('<g class="ly-title">');
  out.push(`<rect x="${tx - 8}" y="${ty - 8}" width="${W - tx - 24}" height="${bottom - top - 8}" fill="#f6f8fb" stroke="#333" stroke-width="1"/>`);
  out.push(`<text x="${tx + 4}" y="${ty + 20}" font-size="18" font-weight="bold" fill="#111">TEKNİK ÇİZİM</text>`);
  out.push(`<text x="${tx + 4}" y="${ty + 40}" font-size="11" fill="#555">orbit-cad web — yörünge düzlemi izdüşümü (ölçekli)</text>`);
  out.push(`<line x1="${tx + 4}" y1="${ty + 50}" x2="${W - 40}" y2="${ty + 50}" stroke="#333" stroke-width="0.8"/>`);
  const rows = [
    ['Gezegen', p.name], ['Model', p.rotation_mode], ['R_mean', `${fmt(p.R_mean_m / 1000, 6)} km`],
    ['M', `${fmt(p.mass_kg, 6)} kg`], ['g = GM/R²', `${fmt(p.g_gravitational_m_s2, 5)} m/s²`],
    ['rho', `${fmt(p.density_kg_m3, 5)} kg/m³`], ['Yöntem', result.method], ['Durum', result.status],
    ['Yörünge', el.conic], ['e', fmt(el.e, 6)],
    ['a', Number.isFinite(el.a) ? `${fmt(el.a / 1000, 6)} km` : '—'],
    ['r_p', `${fmt(el.rp / 1000, 6)} km`], ['r_a', el.ra === null ? '—' : `${fmt(el.ra / 1000, 6)} km`],
    ['T', el.period === null ? '—' : `${fmt(el.period / 60, 6)} dk`], ['i', `${fmt(el.i * 180 / Math.PI, 5)}°`],
    ['h', `${fmt(el.h / 1e9, 6)} ×10⁹ m²/s`], ['epsilon', `${fmt(el.energy / 1e6, 6)} MJ/kg`],
    ['t_bitis', `${fmt(t[t.length - 1], 6)} s`],
    ['çarpışma t', result.events.impact_time_s !== null ? `${fmt(result.events.impact_time_s, 6)} s` : '—'],
    ['SOI geçişi', result.events.soi_crossing_time_s !== null ? `${fmt(result.events.soi_crossing_time_s, 6)} s` : '—'],
    ['Enerji eşiği', result.escape_definitions.energy_threshold.reached ? 'EVET' : 'hayır'],
  ];
  let ry = ty + 72;
  for (const [k, v] of rows) {
    out.push(`<text x="${tx + 4}" y="${ry}" font-size="11" fill="#555">${esc(k)}</text>`);
    out.push(`<text x="${tx + 118}" y="${ry}" font-size="11" fill="#111">${esc(v)}</text>`);
    ry += 19;
  }
  ry += 8;
  for (const ln of ['Notlar:', '• İzdüşüm: başlangıç konumu e1, yörünge normaline dik e2.', '• P/A: periapsis/apoapsis (başlangıç elemanları).', '• Gezegen oblate ise görsel elips Re×Rp yaklaşımıdır.', '• DXF katmanları: ORBIT, PLANET, LABELS, ANNOT.']) {
    out.push(`<text x="${tx + 4}" y="${ry}" font-size="10" fill="#555">${esc(ln)}</text>`);
    ry += 15;
  }
  out.push('</g>');
  out.push('<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#444"/></marker></defs>');
  out.push('</svg>');
  return out.join('\n');
}

/** ASCII DXF R12 teknik çizim (metre; katmanlar ORBIT/PLANET/LABELS/ANNOT). */
export function buildTechnicalDxf(result) {
  const g = technicalGeometry(result);
  const { p } = g;
  // DXF metre koordinatları
  const x = g.x.map((v) => v * 1000), y = g.y.map((v) => v * 1000);
  const R = g.R * 1000;
  const el = result.initial_elements;
  const out = [];
  const pair = (c, v) => { out.push(String(c)); out.push(String(v)); };
  pair(0, 'SECTION'); pair(2, 'HEADER'); pair(9, '$ACADVER'); pair(1, 'AC1009'); pair(9, '$INSUNITS'); pair(70, 6); pair(0, 'ENDSEC');
  pair(0, 'SECTION'); pair(2, 'TABLES'); pair(0, 'TABLE'); pair(2, 'LAYER'); pair(70, 5);
  for (const [name, color] of [['0', 7], ['ORBIT', 1], ['PLANET', 5], ['LABELS', 3], ['ANNOT', 2]]) {
    pair(0, 'LAYER'); pair(2, name); pair(70, 0); pair(62, color); pair(6, 'CONTINUOUS');
  }
  pair(0, 'ENDTAB'); pair(0, 'ENDSEC');
  pair(0, 'SECTION'); pair(2, 'ENTITIES');
  pair(0, 'CIRCLE'); pair(8, 'PLANET'); pair(10, 0); pair(20, 0); pair(30, 0); pair(40, R.toFixed(6));
  const step = Math.max(1, Math.floor(x.length / 1200));
  const idx = [];
  for (let i = 0; i < x.length; i += step) idx.push(i);
  if (idx[idx.length - 1] !== x.length - 1) idx.push(x.length - 1);
  for (let k = 0; k + 1 < idx.length; k++) {
    const a = idx[k], b = idx[k + 1];
    pair(0, 'LINE'); pair(8, 'ORBIT'); pair(10, x[a].toFixed(6)); pair(20, y[a].toFixed(6)); pair(30, 0);
    pair(11, x[b].toFixed(6)); pair(21, y[b].toFixed(6)); pair(31, 0);
  }
  const span = Math.max(Math.max(...x) - Math.min(...x), Math.max(...y) - Math.min(...y), 2 * R, 1);
  const th = span / 45;
  const text = (txt, tx, ty, layer = 'LABELS', height = th) => {
    pair(0, 'TEXT'); pair(8, layer); pair(10, tx.toFixed(6)); pair(20, ty.toFixed(6)); pair(30, 0); pair(40, height.toFixed(6)); pair(1, txt);
  };
  const [sx, sy] = [x[0], y[0]], [ex, ey] = [x[x.length - 1], y[x.length - 1]];
  text(`PLANET: ${p.name}  R_mean=${(R / 1000).toFixed(3)} km`, R * 1.15, R * 0.25, 'ANNOT', th * 0.9);
  text('START', sx + th * 0.5, sy + th * 0.5, 'LABELS', th * 0.8);
  text('END', ex + th * 0.5, ey - th * 1.2, 'LABELS', th * 0.8);
  if (el.rpVec && el.conic !== 'radial') {
    const rp = el.rpVec;
    const px_ = (rp[0] * g.e1[0] + rp[1] * g.e1[1] + rp[2] * g.e1[2]);
    const py_ = (rp[0] * g.e2[0] + rp[1] * g.e2[1] + rp[2] * g.e2[2]);
    pair(0, 'CIRCLE'); pair(8, 'ANNOT'); pair(10, px_.toFixed(6)); pair(20, py_.toFixed(6)); pair(30, 0); pair(40, (th * 0.35).toFixed(6));
    text(`P r_p=${(el.rp / 1000).toFixed(3)} km`, px_ + th * 0.5, py_ - th * 1.5, 'LABELS', th * 0.8);
    if (el.raVec && el.conic === 'elliptic' && el.e > 1e-9) {
      const ra = el.raVec;
      const ax_ = (ra[0] * g.e1[0] + ra[1] * g.e1[1] + ra[2] * g.e1[2]);
      const ay_ = (ra[0] * g.e2[0] + ra[1] * g.e2[1] + ra[2] * g.e2[2]);
      pair(0, 'CIRCLE'); pair(8, 'ANNOT'); pair(10, ax_.toFixed(6)); pair(20, ay_.toFixed(6)); pair(30, 0); pair(40, (th * 0.35).toFixed(6));
      text(`A r_a=${(el.ra / 1000).toFixed(3)} km`, ax_ + th * 0.5, ay_ - th * 1.5, 'LABELS', th * 0.8);
    }
  }
  text(`orbit-cad web  method=${result.method}  status=${result.status}  e=${Number(el.e).toPrecision(6)}`, -span * 0.45, -span * 0.45, 'ANNOT', th * 0.8);
  pair(0, 'ENDSEC'); pair(0, 'EOF');
  return out.join('\n') + '\n';
}

// --- Tarayıcı indirme yardımcıları ---
export function downloadBlob(blob, filename) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = filename;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}
export function downloadText(text, filename, mime = 'text/plain;charset=utf-8') {
  downloadBlob(new Blob([text], { type: mime }), filename);
}
export function svgToPngBlob(svgText, width = 1600, height = 1052) {
  return new Promise((resolve, reject) => {
    const img = new Image();
    const svgBlob = new Blob([svgText], { type: 'image/svg+xml;charset=utf-8' });
    const url = URL.createObjectURL(svgBlob);
    img.onload = () => {
      const canvas = document.createElement('canvas');
      canvas.width = width; canvas.height = height;
      const ctx = canvas.getContext('2d');
      ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, width, height);
      ctx.drawImage(img, 0, 0, width, height);
      URL.revokeObjectURL(url);
      canvas.toBlob((b) => (b ? resolve(b) : reject(new Error('PNG oluşturulamadı'))), 'image/png');
    };
    img.onerror = () => { URL.revokeObjectURL(url); reject(new Error('SVG görsele çevrilemedi')); };
    img.src = url;
  });
}
