// OrbitCAD — Teknik çizim sayfası (2B CAD: SVG ekran + SVG/PNG/DXF indirme)
import {
  buildTechnicalSvg, buildTechnicalDxf, technicalGeometry, downloadText, downloadBlob, svgToPngBlob,
} from './cadExport.js';
import { getExamples, getExample, materializeScenario } from './scenarios.js';
import { runSimulation } from './simulate.js';

const $ = (id) => document.getElementById(id);
const store = {
  get(key, fallback) { try { const v = localStorage.getItem(key); return v === null ? fallback : JSON.parse(v); } catch { return fallback; } },
};
const escHtml = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const fmt = (x, nd = 5) => {
  if (x === null || x === undefined || Number.isNaN(x) || !Number.isFinite(x)) return '—';
  const a = Math.abs(x);
  if (a !== 0 && (a >= 1e6 || a < 1e-3)) return x.toExponential(Math.max(1, nd - 1)).replace('e+', 'e');
  return String(Number(x.toPrecision(nd)));
};
const tsName = (prefix, ext) => {
  const d = new Date(); const p = (n) => String(n).padStart(2, '0');
  return `${prefix}_${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}_${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}.${ext}`;
};
const slug = (s) => String(s || 'orbitcad').toLowerCase()
  .replace(/ğ/g, 'g').replace(/ü/g, 'u').replace(/ş/g, 's').replace(/ı/g, 'i').replace(/ö/g, 'o').replace(/ç/g, 'c')
  .replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || 'orbitcad';

const state = {
  svg: '', dxf: '', result: null, planetName: 'orbitcad', source: 'current', exampleId: null,
  layers: { grid: true, planet: true, orbit: true, markers: true, labels: true, dims: true, title: true },
};

function populateExamples() {
  const sel = $('teknikExample');
  let html = '';
  for (const ex of getExamples()) html += `<option value="${escHtml(ex.id)}">${escHtml(ex.name)}</option>`;
  sel.innerHTML = html;
  const q = new URLSearchParams(location.search).get('scenario');
  if (q && getExample(q)) { sel.value = q; state.source = 'examples'; state.exampleId = q; }
  else state.exampleId = sel.value || '02-dunya-yatay-firlatma-eliptik';
}

function layerClass() {
  return Object.entries(state.layers).filter(([, v]) => !v).map(([k]) => 'hide-' + k).join(' ');
}
function applyLayers() {
  $('svgPanel').className = 'svg-panel ' + layerClass();
}

function currentScenario() {
  if (state.source === 'examples') {
    const ex = getExample($('teknikExample').value || state.exampleId);
    if (ex) return ex;
  }
  const saved = store.get('orbitcad.currentScenario.v1', null);
  if (saved && saved.config) return saved;
  return getExample($('teknikExample').value || state.exampleId) || getExamples()[0];
}

function updateInfo(result) {
  const p = result.config_summary.planet, el = result.initial_elements, ev = result.events;
  const g = technicalGeometry(result);
  $('teknikBadges').innerHTML =
    `<span class="badge badge-cyan">${escHtml(result.method)}</span>` +
    `<span class="badge ${result.status === 'impact' ? 'badge-red' : result.status === 'escaped' ? 'badge-green' : 'badge-purple'}">${escHtml(result.status)}</span>` +
    `<span class="badge badge-soft">${escHtml(el.conic || '—')}</span>`;
  const rows = [
    ['Gezegen', escHtml(p.name)],
    ['Model', escHtml(p.rotation_mode)],
    ['İzdüşüm düzlemi', 'e1 = r₀ yönü, e2 = ĥ × e1'],
    ['Gezegen yarıçapı', g.isOblate ? `${fmt(g.Re, 6)} × ${fmt(g.Rp, 6)} km (elips)` : `${fmt(g.R, 6)} km`],
    ['Çizim tuvali', 'viewBox 1400×920 px · PNG 1600×1052 px'],
    ['Yörünge örneği', `${result.samples.t.length} nokta`],
    ['e / a', `${fmt(el.e, 6)} / ${Number.isFinite(el.a) ? fmt(el.a / 1000, 7) + ' km' : '—'}`],
    ['r_p / r_a', `${fmt(el.rp / 1000, 7)} / ${el.ra === null ? '—' : fmt(el.ra / 1000, 7)} km`],
    ['Çarpışma t', ev.impact_time_s !== null ? `${fmt(ev.impact_time_s, 6)} s` : '—'],
    ['SOI geçiş t', ev.soi_crossing_time_s !== null && ev.soi_crossing_time_s !== undefined ? `${fmt(ev.soi_crossing_time_s, 6)} s` : '—'],
  ];
  $('teknikInfo').innerHTML = rows.map(([k, v]) => `<div class="kv-row"><span class="k">${k}</span><span class="v">${v}</span></div>`).join('');
  $('teknikDxfInfo').innerHTML = [
    ['ORBIT', 'yörünge (LINE zinciri, kırmızı)'], ['PLANET', 'gezegen CIRCLE (mavi)'],
    ['LABELS', 'başlangıç / bitiş / P / A metinleri (yeşil)'], ['ANNOT', 'antet ve ölçü işaretleri (sarı)'],
  ].map(([k, v]) => `<div class="kv-row"><span class="k">${k}</span><span class="v">${escHtml(v)}</span></div>`).join('');
}

function generate({ notify = false } = {}) {
  const sc = currentScenario();
  if (!sc) { $('teknikStatus').textContent = 'Çizilecek senaryo bulunamadı.'; return; }
  try {
    const cfg = materializeScenario(sc);
    const result = runSimulation(cfg);
    const svg = buildTechnicalSvg(result);
    const dxf = buildTechnicalDxf(result);
    state.result = result; state.svg = svg; state.dxf = dxf;
    state.planetName = result.config_summary.planet.name || 'orbitcad';
    const host = $('svgHost');
    host.innerHTML = svg;
    applyLayers();
    updateInfo(result);
    const el = result.initial_elements;
    $('teknikStatus').innerHTML =
      `Kaynak: <b>${escHtml(sc.name || sc.id || 'senaryo')}</b> · gezegen: <b>${escHtml(state.planetName)}</b> · ` +
      `yöntem: <b>${escHtml(result.method)}</b> · durum: <b>${escHtml(result.status)}</b> · ` +
      `e = ${fmt(el.e, 6)} · r_p = ${fmt(el.rp / 1000, 6)} km` +
      (el.period !== null ? ` · T = ${fmt(el.period / 60, 6)} dk` : '') + '.';
    if (notify) $('teknikStatus').insertAdjacentHTML('beforeend', ' <span style="color:var(--green);">Yeniden çizildi.</span>');
  } catch (e) {
    console.error(e);
    $('teknikStatus').textContent = 'Hata: ' + e.message;
    $('svgHost').innerHTML = `<div class="empty" style="color:#b91c1c;">Çizim üretilemedi: ${escHtml(e.message)}</div>`;
  }
}

function wire() {
  populateExamples();
  const srcSel = $('teknikSource');
  srcSel.value = state.source;
  const syncSourceUI = () => { $('examplesField').style.display = srcSel.value === 'examples' ? '' : 'none'; };
  if (state.source === 'examples') $('teknikSource').value = 'examples';
  syncSourceUI();
  srcSel.addEventListener('change', () => {
    state.source = srcSel.value; syncSourceUI();
    if (state.source === 'examples' && getExample($('teknikExample').value)) generate();
    else generate();
  });
  $('teknikExample').addEventListener('change', () => {
    state.source = 'examples'; state.exampleId = $('teknikExample').value;
    srcSel.value = 'examples'; syncSourceUI(); generate();
  });
  $('btnTeknikRun').addEventListener('click', () => generate({ notify: true }));

  for (const k of Object.keys(state.layers)) {
    const el = $('layerT' + k[0].toUpperCase() + k.slice(1));
    if (!el) continue;
    el.checked = state.layers[k];
    el.addEventListener('change', () => { state.layers[k] = el.checked; applyLayers(); });
  }

  $('btnDlSvg').addEventListener('click', () => {
    if (!state.svg) return;
    downloadText(state.svg, tsName('orbitcad_teknik_' + slug(state.planetName), 'svg'), 'image/svg+xml;charset=utf-8');
    $('teknikStatus').insertAdjacentHTML('beforeend', ' <span style="color:var(--green);">SVG indirildi.</span>');
  });
  $('btnDlPng').addEventListener('click', async () => {
    if (!state.svg) return;
    try {
      const blob = await svgToPngBlob(state.svg, 1600, 1052);
      downloadBlob(blob, tsName('orbitcad_teknik_' + slug(state.planetName), 'png'));
      $('teknikStatus').insertAdjacentHTML('beforeend', ' <span style="color:var(--green);">PNG indirildi (1600×1052).</span>');
    } catch (e) {
      $('teknikStatus').insertAdjacentHTML('beforeend', ` <span style="color:var(--red);">PNG hatası: ${escHtml(e.message)}</span>`);
    }
  });
  $('btnDlDxf').addEventListener('click', () => {
    if (!state.dxf) return;
    downloadText(state.dxf, tsName('orbitcad_teknik_' + slug(state.planetName), 'dxf'), 'application/dxf;charset=utf-8');
    $('teknikStatus').insertAdjacentHTML('beforeend', ' <span style="color:var(--green);">DXF indirildi.</span>');
  });
  $('btnPrint').addEventListener('click', () => window.print());
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', wire);
else wire();
generate();
window.__teknik = state;
