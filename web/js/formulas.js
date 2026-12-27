// OrbitCAD — Formül kütüphanesi sayfası (KaTeX + arama + kategori + TR/EN)
import { FORMULAS } from './formulas-data.js';
import '../vendor/katex/katex.min.js';

const $ = (id) => document.getElementById(id);
const escHtml = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const katex = globalThis.katex;
if (!katex) throw new Error('KaTeX yüklenemedi (vendor/katex/katex.min.js)');

const CATEGORY_NAMES = {
  '01-gravitasyon': 'Gravitasyon',
  '02-iki-cisim': 'İki cisim problemi',
  '03-kepler': 'Kepler ve yörünge elemanları',
  '04-firlatma': 'Fırlatma ve yerel çerçeve',
  '05-kacis-soi': 'Kaçış hızı ve SOI',
  '06-donen-gezegen': 'Dönen gezegen',
  '07-basiklik-j2': 'Basıklık ve J2',
  '08-atmosfer': 'Atmosfer ve sürükleme',
  '09-itti': 'İtki (impuls ve sürekli)',
  '10-carpisma': 'Çarpışma ve sekme',
  '11-sayisal': 'Sayısal yöntemler',
  '12-kucuk-gezegenler': 'Küçük gezegenler',
  '13-donusumler': 'Birim dönüşümleri ve sabitler',
};

// LaTeX'i bir kez diz (dil bağımsız), kartlar HTML dizesinden kurulur
const texCache = new Map();
function texHtml(f) {
  if (!texCache.has(f.id)) {
    let html;
    try {
      html = katex.renderToString(f.latex, { displayMode: true, throwOnError: false, strict: false });
    } catch (e) {
      html = `<code>${escHtml(f.latex)}</code>`;
    }
    texCache.set(f.id, html);
  }
  return texCache.get(f.id);
}
// Arama için normalize edilmiş metin
const haystack = FORMULAS.map((f) => [f.id, f.category, CATEGORY_NAMES[f.category] || '', f.name_tr, f.name_en, f.latex, f.variables, f.assumptions, f.code]
  .join(' ').toLocaleLowerCase('tr'));

const state = {
  q: '', category: 'all', lang: 'tr',
  get filtered() {
    const q = state.q.trim().toLocaleLowerCase('tr');
    const terms = q.split(/\s+/).filter(Boolean);
    return FORMULAS.filter((f, i) => {
      if (state.category !== 'all' && f.category !== state.category) return false;
      if (!terms.length) return true;
      const hay = haystack[i];
      return terms.every((t) => hay.includes(t));
    });
  },
};

function chipLabel(f) {
  const n = state.lang === 'en' ? f.name_en : f.name_tr;
  return n || f.name_tr || f.id;
}

function buildChips() {
  const counts = new Map();
  for (const f of FORMULAS) counts.set(f.category, (counts.get(f.category) || 0) + 1);
  const cats = [...counts.keys()];
  const el = $('categoryChips');
  el.innerHTML = `<button type="button" class="chip ${state.category === 'all' ? 'active' : ''}" data-cat="all">Tümü · ${FORMULAS.length}</button>` +
    cats.map((c) => `<button type="button" class="chip ${state.category === c ? 'active' : ''}" data-cat="${escHtml(c)}" title="${escHtml(c)}">${escHtml(CATEGORY_NAMES[c] || c)} · ${counts.get(c)}</button>`).join('');
  for (const btn of el.querySelectorAll('.chip')) {
    btn.addEventListener('click', () => {
      state.category = btn.dataset.cat;
      for (const b of el.querySelectorAll('.chip')) b.classList.toggle('active', b === btn);
      render();
    });
  }
}

function cardHtml(f) {
  return `<article class="formula-card" data-id="${escHtml(f.id)}" data-category="${escHtml(f.category)}">
    <div class="fc-head"><span class="fc-id">${escHtml(f.id)}</span>
      <span class="fc-cat">${escHtml(CATEGORY_NAMES[f.category] || f.category)}</span></div>
    <div class="fc-name">${escHtml(chipLabel(f))}</div>
    <div class="fc-tex">${texHtml(f)}</div>
    ${f.variables ? `<p class="fc-vars"><b>Değişkenler:</b> ${escHtml(f.variables)}</p>` : ''}
    ${f.assumptions ? `<p class="fc-assump"><b>Varsayımlar / not:</b> ${escHtml(f.assumptions)}</p>` : ''}
    ${f.code ? `<div class="fc-code">kod: ${escHtml(f.code)}</div>` : ''}
  </article>`;
}

function render() {
  const list = state.filtered;
  $('formulaGrid').innerHTML = list.map(cardHtml).join('');
  $('formulaEmpty').hidden = list.length > 0;
  const catTxt = state.category === 'all' ? 'tüm kategoriler' : (CATEGORY_NAMES[state.category] || state.category);
  $('formulaResultCount').textContent = `${list.length} / ${FORMULAS.length} formül gösteriliyor · ${catTxt}`;
  $('formulaCountBadge').textContent = `${FORMULAS.length} formül · 13 kategori`;
  // URL durumunu koru (paylaşılabilir arama)
  try {
    const u = new URL(location.href);
    if (state.q) u.searchParams.set('q', state.q); else u.searchParams.delete('q');
    if (state.category !== 'all') u.searchParams.set('cat', state.category); else u.searchParams.delete('cat');
    if (state.lang === 'en') u.searchParams.set('lang', 'en'); else u.searchParams.delete('lang');
    history.replaceState(null, '', u);
  } catch { /* ignore */ }
  window.__formulasState = { q: state.q, category: state.category, lang: state.lang, shown: list.length, total: FORMULAS.length };
}

function setLang(lang) {
  state.lang = lang;
  $('langTr').classList.toggle('active', lang === 'tr');
  $('langEn').classList.toggle('active', lang === 'en');
  $('formulaSearch').placeholder = lang === 'en'
    ? 'Search: name, id, LaTeX, variable, code… (e.g. J2, escape, vis-viva)'
    : 'Ara: ad, id, LaTeX, değişken, kod… (ör. J2, kaçış, vis-viva)';
  render();
}

function setCategory(cat) {
  state.category = cat && FORMULAS.some((f) => f.category === cat) ? cat : 'all';
  buildChips();
}

function init() {
  const u = new URLSearchParams(location.search);
  state.q = u.get('q') || '';
  state.lang = u.get('lang') === 'en' ? 'en' : 'tr';
  $('formulaSearch').value = state.q;
  setCategory(u.get('cat') || 'all');
  $('langTr').classList.toggle('active', state.lang === 'tr');
  $('langEn').classList.toggle('active', state.lang === 'en');
  let timer = null;
  $('formulaSearch').addEventListener('input', (e) => {
    clearTimeout(timer);
    const v = e.target.value;
    timer = setTimeout(() => { state.q = v; render(); }, 110);
  });
  $('formulaSearch').addEventListener('keydown', (e) => { if (e.key === 'Enter') { clearTimeout(timer); state.q = e.target.value; render(); } });
  $('langTr').addEventListener('click', () => setLang('tr'));
  $('langEn').addEventListener('click', () => setLang('en'));
  render();
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
else init();
