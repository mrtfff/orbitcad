// OrbitCAD — 3B simülasyon sayfası denetleyicisi
import * as C from './constants.js';
import { Planet, defaultAtmosphere } from './planet.js';
import { PRESETS } from './presets-data.js';
import {
  buildPlanet, planetDescriptorFromPlanet, getExamples, getExample, materializeScenario, scenarioToJSON,
} from './scenarios.js';
import { runSimulation, normalizeSimConfig, interpolateStateAt } from './simulate.js';
import { orbitElements, orbitClearsSurface, hillRadius, laplaceSoi, stateFromElements } from './elements.js';
import { localFrame } from './launch.js';
import {
  OBJECT_TEMPLATES, getTemplate, templateForObject, massFromDensity, objectFromTemplate, objectWeightOnPlanet,
  templateGroups, getTemplate as getObjTemplate,
} from './materials.js';
import { Viewer3D } from './viewer3d.js';
import { downloadBlob, downloadText, buildTechnicalSvg } from './cadExport.js';

const $ = (id) => document.getElementById(id);
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
const store = {
  get(key, fallback) { try { const v = localStorage.getItem(key); return v === null ? fallback : JSON.parse(v); } catch { return fallback; } },
  set(key, val) { try { localStorage.setItem(key, JSON.stringify(val)); } catch { /* ignore */ } },
  del(key) { try { localStorage.removeItem(key); } catch { /* ignore */ } },
};
const escHtml = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

// ---------------------------------------------------------------------------
// Biçimlendirme yardımcıları
// ---------------------------------------------------------------------------
function fmtNum(x, sig = 5) {
  if (x === null || x === undefined || Number.isNaN(x)) return '—';
  if (!Number.isFinite(x)) return x > 0 ? '∞' : '−∞';
  const a = Math.abs(x);
  if (a !== 0 && (a >= 1e6 || a < 1e-3)) return x.toExponential(Math.max(1, sig - 1)).replace('e+', 'e');
  return Number(x.toPrecision(sig)).toString();
}
function fmtLen(m, sig = 5) {
  if (m === null || m === undefined || Number.isNaN(m)) return '—';
  if (!Number.isFinite(m)) return '∞';
  const a = Math.abs(m);
  if (a < 1) return `${fmtNum(m * 1000, sig)} mm`;
  if (a < 1000) return `${fmtNum(m, sig)} m`;
  if (a < 1e9) return `${fmtNum(m / 1000, sig)} km`;
  return `${fmtNum(m / 1e6, sig)} bin km`;
}
function fmtSpeed(ms, sig = 5) {
  if (ms === null || ms === undefined || Number.isNaN(ms)) return '—';
  const a = Math.abs(ms);
  if (a < 1000) return `${fmtNum(ms, sig)} m/s`;
  if (a < 1e6) return `${fmtNum(ms / 1000, sig)} km/s`;
  return `${fmtNum(ms, sig)} m/s`;
}
function fmtTime(s) {
  if (s === null || s === undefined || Number.isNaN(s)) return '—';
  const a = Math.abs(s);
  if (a < 120) return `${fmtNum(s, 5)} s`;
  if (a < 7200) return `${fmtNum(s / 60, 5)} dk`;
  if (a < 172800) return `${fmtNum(s / 3600, 5)} sa`;
  return `${fmtNum(s / 86400, 5)} gün`;
}
function fmtEnergy(jkg) {
  if (jkg === null || jkg === undefined) return '—';
  return Math.abs(jkg) > 1e5 ? `${fmtNum(jkg / 1e6, 5)} MJ/kg` : `${fmtNum(jkg, 5)} J/kg`;
}
function fmtH(h) {
  if (h === null || h === undefined) return '—';
  return `${fmtNum(h, 5)} m²/s`;
}
function fmtMass(kg) {
  if (kg === null || kg === undefined) return '—';
  return Math.abs(kg) >= 1000 ? `${fmtNum(kg, 5)} kg` : `${fmtNum(kg, 5)} kg`;
}
function fmtAngle(rad) { return `${fmtNum(rad * C.RAD2DEG, 5)}°`; }
const STATUS_TR = { orbiting: 'Yörüngede', escaped: 'Kaçtı (enerji ≥ 0)', impact: 'Yüzeye çarptı', rest: 'Yüzeyde durdu', suborbital: 'Alt-yörünge (bağlı, çarpacak)', time_end: 'Süre doldu', max_bounces: 'Azami sekme' };
const CONIC_TR = { circular: 'dairesel', elliptic: 'elips', parabolic: 'parabol', hyperbolic: 'hiperbol', radial: 'radyal' };
const METHOD_TR = { all: 'Karşılaştır (RK45 + RK4 + Kepler)', rk45: 'RK45 adaptif', rk4: 'RK4 sabit adım', kepler: 'Analitik Kepler' };

// ---------------------------------------------------------------------------
// Metrik tanımları (filtrelenebilir kartlar)
// ---------------------------------------------------------------------------
const METRICS = [
  { id: 'time', label: 'Canlı zaman', cls: '' },
  { id: 'speed', label: 'Hız (inertial)', cls: '' },
  { id: 'altitude', label: 'İrtifa (yüzeyden)', cls: '' },
  { id: 'radius', label: 'Merkeze uzaklık r', cls: '' },
  { id: 'energy', label: 'Özgül enerji ε', cls: 'green' },
  { id: 'h', label: 'Açısal momentum h', cls: 'green' },
  { id: 'conic', label: 'Canlı yörünge sınıfı', cls: 'green' },
  { id: 'a', label: 'Yarı büyük eksen a', cls: '' },
  { id: 'e', label: 'Eksantriklik e', cls: '' },
  { id: 'rp', label: 'Periapsis r_p', cls: '' },
  { id: 'ra', label: 'Apoapsis r_a', cls: '' },
  { id: 'period', label: 'Periyot T', cls: '' },
  { id: 'inc', label: 'Eğim i', cls: '' },
  { id: 'vesc', label: 'Yerel kaçış hızı v_esc', cls: 'orange' },
  { id: 'vc', label: 'Yerel dairesel hız v_c', cls: 'orange' },
  { id: 'vinf', label: 'Hiperbolik artık hız v∞', cls: 'orange' },
  { id: 'mass', label: 'Nesne kütlesi', cls: 'purple' },
  { id: 'weight', label: 'Ağırlık (yüzeyde m·g_eff)', cls: 'purple' },
  { id: 'status', label: 'Simülasyon sonucu', cls: 'yellow' },
  { id: 'escape', label: 'Enerji eşiği (ε ≥ 0)', cls: 'yellow' },
  { id: 'soi', label: 'SOI geçişi', cls: 'yellow' },
  { id: 'bounces', label: 'Sekme sayısı', cls: 'yellow' },
];
const FILTER_KEY = 'orbitcad.filters.v1';
const LAYER_IDS = { planet: 'layerPlanet', orbit: 'layerOrbit', trail: 'layerTrail', velocity: 'layerVelocity', soi: 'layerSOI', apsides: 'layerApsides', groundTrack: 'layerGroundTrack', stars: 'layerStars' };
const state = {
  planet: null, planetPresetKey: 'earth', objectTemplateId: 'custom',
  savedPlanets: store.get('orbitcad.savedPlanets.v1', []),
  hiddenMetrics: new Set(store.get(FILTER_KEY, [])),
  layers: store.get('orbitcad.layers.v1', { planet: true, orbit: true, trail: true, velocity: true, soi: false, apsides: true, groundTrack: true, stars: true }),
  cameraMode: store.get('orbitcad.cameraMode', 'auto'),
  result: null, cfg: null, currentTime: 0, playing: false, lastTick: 0,
  dragMode: false, dragState: null, sampleIdx: 0,
  viewer: null, currentExampleId: '02-dunya-yatay-firlatma-eliptik',
  updating: false, lastEls: null, lastInterp: null,
  rangeCustom: false, viewRange: null, // görüntülenen tur aralığı (tam simülasyon her zaman hesaplanır)
};
window.__orbitcad = state; // test/otomasyon için

// ---------------------------------------------------------------------------
// UI: seçenek listeleri
// ---------------------------------------------------------------------------
function populatePlanetPreset() {
  const sel = $('planetPreset');
  const groups = [
    ['Güneş Sistemi', ['earth', 'moon', 'mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto', 'ceres', 'vesta', 'titan', 'ganymede', 'europa', 'enceladus', 'mimas']],
    ['Küçük gezengenekler', ['gezengenek_1m_kaya', 'gezengenek_10m_kaya', 'gezengenek_1km_kaya', 'gezengenek_10km_demir', 'gezengenek_100km_buz', 'gezengenek_1000km_kaya']],
  ];
  let html = '<option value="">— Özel / senaryodan —</option>';
  for (const [g, keys] of groups) {
    html += `<optgroup label="${g}">`;
    for (const k of keys) if (PRESETS[k]) html += `<option value="preset:${k}">${escHtml(PRESETS[k].name)}</option>`;
    html += '</optgroup>';
  }
  if (state.savedPlanets.length) {
    html += '<optgroup label="Kayıtlı gezegenlerim">';
    state.savedPlanets.forEach((p, i) => { html += `<option value="saved:${i}">${escHtml(p.name)}</option>`; });
    html += '</optgroup>';
  }
  sel.innerHTML = html;
}
function populateObjectTemplates() {
  const sel = $('objectTemplate');
  let html = '';
  for (const [group, arr] of templateGroups()) {
    html += `<optgroup label="${group}">`;
    for (const t of arr) html += `<option value="${t.id}">${escHtml(t.name)}</option>`;
    html += '</optgroup>';
  }
  sel.innerHTML = html;
}
function populateScenarios() {
  const sel = $('scenarioSelect');
  const groups = new Map();
  for (const ex of getExamples()) {
    if (!groups.has(ex.group)) groups.set(ex.group, []);
    groups.get(ex.group).push(ex);
  }
  let html = '';
  for (const [g, arr] of groups) {
    html += `<optgroup label="${escHtml(g)}">`;
    for (const ex of arr) html += `<option value="${ex.id}">${escHtml(ex.name)}</option>`;
    html += '</optgroup>';
  }
  sel.innerHTML = html;
}

// ---------------------------------------------------------------------------
// Gezegen formu
// ---------------------------------------------------------------------------
function formatInput(x, sig = 10) {
  if (x === null || x === undefined || Number.isNaN(x)) return '';
  if (!Number.isFinite(x)) return '';
  return String(Number(Number(x).toPrecision(sig)));
}
const uniformJ2 = (f) => (2 * f - f * f) / 5;

function setRotationModeUI() {
  const mode = $('rotationMode').value;
  const rotating = mode === 'rotating' || mode === 'rotating_oblate';
  const oblate = mode === 'rotating_oblate' || mode === 'oblate_static';
  $('rotationPeriodH').disabled = !rotating;
  $('retrograde').disabled = !rotating;
  $('flattening').disabled = !oblate;
  $('j2').disabled = !oblate;
  $('j2Auto').disabled = !oblate;
  $('useJ2').disabled = !oblate;
  if (!rotating) $('retrograde').checked = $('retrograde').checked && false;
  if (!oblate) { $('j2Auto').checked = false; $('useJ2').checked = false; }
  if (oblate && !$('j2Auto').disabled && $('j2Auto').checked) { $('j2').readOnly = true; } else $('j2').readOnly = false;
}
function updateLinkedInputStates() {
  const a = $('paramA').value, b = $('paramB').value;
  const map = { R: 'planetR', M: 'planetM', g: 'planetG', rho: 'planetRho' };
  for (const k of ['R', 'M', 'g', 'rho']) {
    const el = $(map[k]);
    const indep = (k === a || k === b);
    el.readOnly = !indep;
    el.title = indep ? 'Bağımsız parametre (düzenlenebilir)' : 'Türetilmiş parametre (otomatik)';
  }
}

/** Planet nesnesini form alanlarına yaz. */
function loadPlanetIntoForm(planet, presetValue = undefined, opts = {}) {
  state.planet = planet;
  if (presetValue !== undefined) $('planetPreset').value = presetValue;
  const modeMap = { static: 'static', rotating_sphere: 'rotating', rotating_oblate: 'rotating_oblate', oblate_static: 'oblate_static' };
  $('rotationMode').value = modeMap[planet.rotationMode] || 'static';
  // bağlantılı param çifti: mevcut seçim geçerliyse koru, değilse R,M
  if ($('paramA').value === $('paramB').value) $('paramB').value = $('paramA').value === 'M' ? 'R' : 'M';
  updateLinkedInputStates();
  const p = planet;
  const vals = { R: p.radius / 1000, M: p.mass, g: p.g, rho: p.density };
  const map = { R: 'planetR', M: 'planetM', g: 'planetG', rho: 'planetRho' };
  for (const k of ['R', 'M', 'g', 'rho']) $(map[k]).value = formatInput(vals[k], k === 'M' ? 10 : 8);
  const per = Number.isFinite(p.rotationPeriod) ? p.rotationPeriod / 3600 : NaN;
  $('rotationPeriodH').value = Number.isFinite(per) ? formatInput(per, 8) : '';
  $('retrograde').checked = p.omega < 0;
  $('omegaRadS').value = formatInput(p.omega, 8);
  $('flattening').value = p.isOblate ? formatInput(p.flattening, 8) : '';
  const uniform = p.isOblate ? uniformJ2(p.flattening) : 0;
  const isAuto = p.isOblate && Math.abs(p.j2Value - uniform) < 1e-10 * Math.max(1e-12, uniform);
  $('j2Auto').checked = !!isAuto;
  $('j2').value = p.isOblate ? formatInput(p.j2Value, 8) : '';
  $('j2').readOnly = !!isAuto;
  $('useJ2').checked = p.isOblate && (opts.useJ2 === undefined ? true : !!opts.useJ2);
  $('soiKm').value = p.soi_radius !== null && p.soi_radius !== undefined ? formatInput(p.soi_radius / 1000, 9) : '';
  const atm = p.atmosphere;
  $('atmoEnabled').checked = !!atm.enabled;
  $('atmoRho0').value = formatInput(atm.rho0, 6);
  $('atmoH').value = formatInput(atm.scale_height / 1000, 6);
  $('atmoTop').value = formatInput(atm.top_altitude / 1000, 6);
  $('savePlanetName').value = '';
  setRotationModeUI();
  updatePlanetDerivedReadouts(p);
  updateObjectComputed();
}
function updatePlanetDerivedReadouts(planet) {
  $('omegaRadS').value = formatInput(planet.omega, 8);
  $('radiiSummary').textContent = `${fmtNum(planet.equatorialRadius / 1000, 8)} / ${fmtNum(planet.polarRadius / 1000, 8)} km`;
  const vc = Math.sqrt(planet.mu / planet.radius), vesc = Math.sqrt(2 * planet.mu / planet.radius);
  $('planetSummary').innerHTML =
    `R⊕ = <b>${fmtNum(C.earthRadii(planet.radius), 4)}</b> · M⊕ = <b>${fmtNum(C.earthMasses(planet.mass), 4)}</b> · g⊕ = <b>${fmtNum(C.earthGravities(planet.g), 4)}</b><br>` +
    `g = ${fmtNum(planet.g, 6)} m/s² · ρ = ${fmtNum(planet.density, 6)} kg/m³ · μ = ${fmtNum(planet.mu, 6)} m³/s²<br>` +
    `v_c(R) = ${fmtSpeed(vc)} · v_esc(R) = ${fmtSpeed(vesc)} · model: <b>${planet.rotationMode}</b>` +
    (planet.isOblate ? `<br>etkin yüzey g: ekvator ${fmtNum(planet.surfaceGravityEffective(0), 5)} · kutup ${fmtNum(planet.surfaceGravityEffective(90), 5)} m/s²` : '');
  // Uyarılar
  const warns = [];
  if (planet.density > 23000) warns.push(`ρ=${fmtNum(planet.density, 4)} kg/m³ osmiyumun (22.590) üzerinde — fiziksel olarak olağandışı.`);
  if (planet.density < 100) warns.push(`ρ=${fmtNum(planet.density, 4)} kg/m³ çok düşük — gaz/bulut benzeri, katı gezegen değil.`);
  if (planet.radius < 200e3) warns.push(`R=${fmtNum(planet.radius / 1000, 4)} km < 200 km: kendi kütleçekimiyle yuvarlaklaşmamış olabilir (küre varsayımı).`);
  if (planet.g > 50) warns.push(`g=${fmtNum(planet.g, 4)} m/s² > 50: egzotik yoğunluk / Dünya dışı rejim.`);
  if (planet.isRotating) {
    const Tmin = Math.sqrt(3 * Math.PI / (C.G * planet.density));
    if (planet.rotationPeriod < Tmin) warns.push(`Dönme periyodu ${fmtNum(planet.rotationPeriod / 3600, 4)} sa < kırılma sınırı ${fmtNum(Tmin / 3600, 4)} sa — akışkan cisim dağılırdı.`);
  }
  const wEl = $('planetWarnings');
  if (warns.length) { wEl.hidden = false; wEl.innerHTML = '⚠ ' + warns.join('<br>⚠ '); } else { wEl.hidden = true; wEl.textContent = ''; }
  $('hudPlanetName').textContent = planet.name;
  $('hudPlanetSub').textContent = `R=${fmtLen(planet.radius)} · g=${fmtNum(planet.g, 5)} m/s² · ρ=${fmtNum(planet.density, 5)} kg/m³`;
}

/** Form alanlarından Planet nesnesi üret; activeField verilirse onu geri yazma. */
function applyPlanetControls(activeField = null) {
  if (state.updating) return;
  state.updating = true;
  try {
    const mode = $('rotationMode').value;
    const rotating = mode === 'rotating' || mode === 'rotating_oblate';
    const oblate = mode === 'rotating_oblate' || mode === 'oblate_static';
    setRotationModeUI();
    if (oblate && $('j2Auto').checked) $('j2').value = formatInput(uniformJ2(Number($('flattening').value) || 0), 8);
    const a = $('paramA').value, b = $('paramB').value;
    const read = (k) => {
      if (k === 'R') return Number($('planetR').value) * 1000;
      if (k === 'M') return Number($('planetM').value);
      if (k === 'g') return Number($('planetG').value);
      if (k === 'rho') return Number($('planetRho').value);
      return NaN;
    };
    const pair = {};
    pair[a] = read(a); pair[b] = read(b);
    if (!Object.values(pair).every((v) => Number.isFinite(v) && v > 0)) return;
    let omega = 0;
    if (rotating) {
      const perH = Math.abs(Number($('rotationPeriodH').value));
      if (!(perH > 0)) { $('rotationPeriodH').value = '23.9345'; }
      const per = Math.abs(Number($('rotationPeriodH').value));
      omega = (2 * Math.PI) / (per * 3600) * ($('retrograde').checked ? -1 : 1);
    }
    let f = oblate ? Number($('flattening').value) : 0;
    if (oblate && !(f > 0 && f < 1)) { f = 0.0033528; $('flattening').value = formatInput(f, 8); }
    const j2 = oblate ? ($('j2Auto').checked ? null : Number($('j2').value)) : 0;
    const atm = {
      enabled: $('atmoEnabled').checked, rho0: Number($('atmoRho0').value), scale_height: Number($('atmoH').value) * 1000,
      top_altitude: Number($('atmoTop').value) * 1000, reference: state.planet?.atmosphere.reference || '',
    };
    const soiEl = $('soiKm').value.trim();
    const soi = soiEl === '' ? null : Number(soiEl) * 1000;
    const prev = state.planet;
    const planet = Planet.fromParameters({
      ...pair, name: prev?.name || 'Özel Gezegen', omega, shape: oblate ? 'oblate' : 'sphere', flattening: f, j2,
      atmosphere: atm, soi_radius: soi, hill_radius_ref: prev?.hill_radius_ref ?? null, description: prev?.description || '',
    });
    state.planet = planet;
    // aktif olmayan bağlantılı alanları güncelle
    const vals = { R: planet.radius / 1000, M: planet.mass, g: planet.g, rho: planet.density };
    const map = { R: 'planetR', M: 'planetM', g: 'planetG', rho: 'planetRho' };
    for (const k of ['R', 'M', 'g', 'rho']) {
      if (k !== activeField) $(map[k]).value = formatInput(vals[k], k === 'M' ? 10 : 8);
    }
    updatePlanetDerivedReadouts(planet);
    updateObjectComputed();
  } catch (e) {
    // geçersiz ara değerlerde sessiz kal; Hesapla'da hata gösterilir
  } finally {
    state.updating = false;
  }
}

// ---------------------------------------------------------------------------
// Nesne / top
// ---------------------------------------------------------------------------
function updateObjectComputed() {
  const p = state.planet;
  const radius = Number($('objRadius').value) || 0;
  const mass = Number($('objMass').value) || 0;
  const cd = Number($('objCd').value) || 0;
  const areaEl = $('objArea').value.trim();
  const A = areaEl === '' ? Math.PI * radius * radius : Number(areaEl);
  const volume = (4 / 3) * Math.PI * radius ** 3;
  const density = volume > 0 ? mass / volume : 0;
  const lat = Number($('launchLat').value) || 0;
  const gUse = p ? p.surfaceGravityEffective(lat) : 9.80665;
  const weight = mass * gUse;
  const sigma = A > 0 ? mass / (cd * A) : NaN;
  $('objComputed').innerHTML =
    `Kütle = <b>${fmtMass(mass)}</b> · Ağırlık (yüzey, ${fmtNum(lat, 4)}°) = <b>${fmtNum(weight, 5)} N</b><br>` +
    `Yoğunluk = ${fmtNum(density, 5)} kg/m³ · Hacim = ${fmtNum(volume * 1000, 5)} L · A = ${fmtNum(A, 5)} m² · β = m/(C_D A) = ${fmtNum(sigma, 5)} kg/m²`;
  const t = getTemplate(state.objectTemplateId);
  $('objTemplateNote').textContent = t.note || '';
}
function applyObjectTemplate(id, { keepRadius = false } = {}) {
  const t = getTemplate(id);
  state.objectTemplateId = id;
  $('objectTemplate').value = id;
  if (!keepRadius) $('objRadius').value = formatInput(t.radius, 6);
  const radius = Number($('objRadius').value) || t.radius;
  let mass;
  if (t.density) mass = massFromDensity(t.density, radius);
  else if (t.mass !== null && t.mass !== undefined) mass = t.mass;
  else mass = Number($('objMass').value) || 0.43;
  $('objMass').value = formatInput(mass, 8);
  $('objCd').value = formatInput(t.cd, 4);
  $('objArea').value = '';
  updateObjectComputed();
}

// ---------------------------------------------------------------------------
// Senaryo yükleme
// ---------------------------------------------------------------------------
function setPlanetPresetForDescriptor(desc, planet) {
  $('planetPreset').value = desc.preset ? `preset:${desc.preset}` : '';
}
function applyScenario(ex, { autoRun = true } = {}) {
  if (!ex) return;
  const sc = ex.config ? ex : { id: ex.id, name: ex.name || 'Senaryo', desc: ex.desc || '', config: ex };
  const cfgIn = sc.config;
  state.rangeCustom = false; // yeni senaryoda görüntü aralığı tüm turlar (1–N) olur
  const planet = buildPlanet(cfgIn.planet);
  // preset eşleşmesi
  let presetVal = '';
  if (cfgIn.planet && cfgIn.planet.preset) presetVal = `preset:${cfgIn.planet.preset}`;
  loadPlanetIntoForm(planet, presetVal, { useJ2: cfgIn.use_j2 === undefined ? planet.isOblate : !!cfgIn.use_j2 });
  // varsa kullanıcı bağlantı çifti R,M varsayılan kalsın
  // Fırlatma
  const l = cfgIn.launch || {};
  $('launchAltitudeKm').value = formatInput((l.altitude ?? 0) / 1000, 9);
  $('launchLat').value = formatInput(l.latitude_deg ?? 0, 8);
  $('launchLon').value = formatInput(l.longitude_deg ?? 0, 8);
  $('launchAz').value = formatInput(l.azimuth_deg ?? 90, 8);
  $('launchElev').value = formatInput(l.elevation_deg ?? 0, 8);
  $('launchSpeedKms').value = formatInput((l.speed ?? 7800) / 1000, 10);
  $('speedFrame').value = l.speed_frame || 'surface';
  // Nesne
  const o = cfgIn.obj || {};
  const obj = { radius: o.radius ?? 0.11, mass: o.mass ?? 0.43, drag_coefficient: o.drag_coefficient ?? 0.47, area: o.area ?? null };
  const tpl = templateForObject(obj);
  state.objectTemplateId = tpl.id;
  $('objectTemplate').value = tpl.id;
  $('objRadius').value = formatInput(obj.radius, 8);
  $('objMass').value = formatInput(obj.mass, 9);
  $('objCd').value = formatInput(obj.drag_coefficient, 6);
  $('objArea').value = obj.area === null || obj.area === undefined ? '' : formatInput(obj.area, 8);
  // İtki
  const th = cfgIn.thrust;
  if (th) {
    $('thrustMode').value = th.mode === 'constant' ? 'constant' : 'impulse';
    $('thrustDirection').value = th.direction || 'prograde';
    $('thrustDeltaV').value = formatInput(th.delta_v ?? 1000, 8);
    $('thrustN').value = formatInput(th.thrust_N ?? 10, 8);
    $('thrustIsp').value = formatInput(th.isp_s ?? 300, 8);
    $('thrustPropellant').value = formatInput(th.propellant_mass_kg ?? 1, 8);
    $('thrustMaxDuration').value = th.max_duration_s === null || th.max_duration_s === undefined ? '' : formatInput(th.max_duration_s, 8);
    if (th.fixed_vector) { $('fixedX').value = th.fixed_vector[0]; $('fixedY').value = th.fixed_vector[1]; $('fixedZ').value = th.fixed_vector[2]; }
  } else {
    $('thrustMode').value = 'none';
  }
  updateThrustUI();
  // Çarpışma
  $('bounceEnabled').checked = !!cfgIn.bounce;
  $('restitution').value = cfgIn.restitution ?? 0.5;
  $('restitutionVal').textContent = Number($('restitution').value).toFixed(2);
  $('friction').value = cfgIn.friction ?? 0;
  // Çözüm
  $('method').value = cfgIn.method || 'rk45';
  $('revolutions').value = cfgIn.revolutions ?? 3;
  $('revolutionsQuick').value = $('revolutions').value;
  $('durationS').value = cfgIn.duration_s === null || cfgIn.duration_s === undefined ? '' : formatInput(cfgIn.duration_s, 9);
  $('stopRadiusKm').value = cfgIn.stop_radius === null || cfgIn.stop_radius === undefined ? '' : formatInput(cfgIn.stop_radius / 1000, 9);
  $('maxStepS').value = cfgIn.max_step === null || cfgIn.max_step === undefined ? '' : formatInput(cfgIn.max_step, 8);
  $('rk4DtS').value = cfgIn.rk4_dt === null || cfgIn.rk4_dt === undefined ? '' : formatInput(cfgIn.rk4_dt, 8);
  $('nSamples').value = cfgIn.n_samples ?? 1200;
  $('maxBounces').value = cfgIn.max_bounces ?? 50;
  // atmosfer / J2 override
  if (cfgIn.atmosphere_enabled === false || cfgIn.atmosphere_enabled === true) {
    // planet.atmosphere.enabled zaten senaryodan gelir; yine de senkronla
    if (planet.atmosphere.enabled !== cfgIn.atmosphere_enabled) {
      $('atmoEnabled').checked = !!cfgIn.atmosphere_enabled;
      // planet atmosferini de güncelle
    }
  }
  if (cfgIn.soi_radius !== undefined && cfgIn.soi_radius !== null) $('soiKm').value = formatInput(cfgIn.soi_radius / 1000, 9);
  // Senaryo açıklaması
  state.currentExampleId = sc.id || null;
  if (sc.id && getExample(sc.id)) $('scenarioSelect').value = sc.id;
  $('scenarioDesc').textContent = sc.desc || '';
  $('savePlanetName').value = '';
  updateLinkedInputStates();
  updatePlanetDerivedReadouts(state.planet);
  updateObjectComputed();
  updateLaunchQuickHints();
  if (autoRun) runFromUI();
}

// ---------------------------------------------------------------------------
// İtki arayüzü
// ---------------------------------------------------------------------------
function updateThrustUI() {
  const mode = $('thrustMode').value;
  $('thrustFields').hidden = mode === 'none';
  $('thrustImpulseRow').hidden = mode !== 'impulse';
  $('thrustConstantRow').hidden = mode !== 'constant';
  $('thrustFixedRow').hidden = $('thrustDirection').value !== 'fixed';
  const sum = $('thrustSummary');
  if (mode === 'none') { sum.textContent = ''; return; }
  if (mode === 'impulse') {
    sum.textContent = `t=0'da anlık Δv = ${fmtNum(Number($('thrustDeltaV').value) || 0, 6)} m/s — ${$('thrustDirection').selectedOptions[0].textContent}.`;
    return;
  }
  const F = Number($('thrustN').value) || 0, isp = Number($('thrustIsp').value) || 0, prop = Number($('thrustPropellant').value) || 0;
  const mdot = F / (isp * C.G0 || 1);
  const tb = mdot > 0 ? prop / mdot : 0;
  const m0 = (Number($('objMass').value) || 0) + prop;
  const dv = isp > 0 && prop > 0 && m0 > prop ? isp * C.G0 * Math.log(m0 / (m0 - prop)) : 0;
  sum.textContent = `ṁ = ${fmtNum(mdot, 5)} kg/s · yanma süresi ≈ ${fmtTime(Math.min(tb, Number($('thrustMaxDuration').value) || Infinity))} · ideal Δv (roket denklemi) ≈ ${fmtSpeed(dv)}. Başlangıç kütlesi = kuru + yakıt = ${fmtMass(m0)}, kuru kütle = ${fmtMass(m0 - prop)}.`;
}
function updateLaunchQuickHints() {
  // sadece buton başlıkları için; gerçek hesap tıklanınca yapılır
}

// ---------------------------------------------------------------------------
// Form → config
// ---------------------------------------------------------------------------
function buildObjectFromForm() {
  const areaTxt = $('objArea').value.trim();
  return {
    name: state.planet ? `${getTemplate(state.objectTemplateId).name}` : 'top',
    mass: Number($('objMass').value), radius: Number($('objRadius').value),
    drag_coefficient: Number($('objCd').value), area: areaTxt === '' ? null : Number(areaTxt),
  };
}
function buildThrustFromForm() {
  const mode = $('thrustMode').value;
  if (mode === 'none') return null;
  const direction = $('thrustDirection').value;
  const base = { mode, direction, fixed_vector: [Number($('fixedX').value) || 0, Number($('fixedY').value) || 0, Number($('fixedZ').value) || 0] };
  if (mode === 'impulse') return { ...base, delta_v: Number($('thrustDeltaV').value) || 0 };
  return {
    ...base, thrust_N: Number($('thrustN').value) || 0, isp_s: Number($('thrustIsp').value) || 300,
    propellant_mass_kg: Number($('thrustPropellant').value) || 0,
    max_duration_s: $('thrustMaxDuration').value.trim() === '' ? null : Number($('thrustMaxDuration').value),
  };
}
function buildConfigFromForm() {
  applyPlanetControls();
  const planet = state.planet;
  if (!planet) throw new Error('Gezegen tanımlı değil');
  const numOrNull = (id) => { const t = $(id).value.trim(); return t === '' ? null : Number(t); };
  const cfg = {
    planet,
    launch: {
      altitude: (Number($('launchAltitudeKm').value) || 0) * 1000,
      latitude_deg: Number($('launchLat').value) || 0, longitude_deg: Number($('launchLon').value) || 0,
      azimuth_deg: Number($('launchAz').value) || 0, elevation_deg: Number($('launchElev').value) || 0,
      speed: (Number($('launchSpeedKms').value) || 0) * 1000, speed_frame: $('speedFrame').value,
    },
    obj: buildObjectFromForm(),
    thrust: buildThrustFromForm(),
    bounce: $('bounceEnabled').checked,
    restitution: Number($('restitution').value), friction: Number($('friction').value) || 0,
    atmosphere_enabled: $('atmoEnabled').checked, use_j2: planet.isOblate && $('useJ2').checked,
    soi_radius: $('soiKm').value.trim() === '' ? null : Number($('soiKm').value) * 1000,
    duration_s: numOrNull('durationS'),
    revolutions: Number($('revolutions').value) || 3,
    stop_radius: $('stopRadiusKm').value.trim() === '' ? null : Number($('stopRadiusKm').value) * 1000,
    max_bounces: Number($('maxBounces').value) || 50,
    method: $('method').value,
    max_step: numOrNull('maxStepS'),
    rk4_dt: numOrNull('rk4DtS'),
    n_samples: (() => {
      // Çok turlu yörüngede örnek yoğunluğu: tur başına en az ~100 örnek (oynatma ve
      // eğri interpolasyonu için); sabit süre girildiyse kullanıcı değeri korunur.
      const nUser = Math.max(50, Math.min(12000, Number($('nSamples').value) || 1200));
      const revs = Number($('revolutions').value) || 3;
      const fixedDur = numOrNull('durationS') !== null;
      return Math.min(12000, fixedDur ? nUser : Math.max(nUser, Math.ceil(revs * 100)));
    })(),
  };
  return cfg;
}

// ---------------------------------------------------------------------------
// Simülasyon çalıştırma ve sonuç işleme
// ---------------------------------------------------------------------------
function setLoading(on) { $('viewportLoading').hidden = !on; }

// ---------------------------------------------------------------------------
// Görüntü aralığı (tur aralığı): tam simülasyon hesaplanır; görüntüleyici ve zaman
// çubuğu yalnızca seçilen tur aralığını [revFrom, revTo] (dahil) gösterir.
// ---------------------------------------------------------------------------
const fmtRevs = (v) => String(Number(Number(v).toFixed(2)));
const revRangeEps = 1e-6;

/** Sonuçtan görüntü penceresini hesaplar; revFrom/revTo alanlarını da günceller. */
function computeViewRange(res, planet) {
  const ts = res.samples.t;
  const total = ts[ts.length - 1];
  const per = res.initial_elements.period;
  const totalRevs = per > 0 && Number.isFinite(per) ? total / per : null;
  const fromEl = $('revFrom'), toEl = $('revTo'), allBtn = $('btnRevAll');
  let from = 1, to = 1, t0 = ts[0], t1 = total, full = true;
  if (totalRevs !== null && totalRevs > 1e-9) {
    if (!state.rangeCustom) { from = 1; to = totalRevs; }
    else {
      from = Number(fromEl.value); to = Number(toEl.value);
      if (!Number.isFinite(from)) from = 1;
      if (!Number.isFinite(to)) to = totalRevs;
      from = Math.min(Math.max(1, from), totalRevs);
      to = Math.min(Math.max(from, to), totalRevs);
    }
    t0 = (from - 1) * per;
    t1 = Math.min(total, to * per);
    full = from <= 1 + revRangeEps && to >= totalRevs - revRangeEps;
    fromEl.value = fmtRevs(from); toEl.value = fmtRevs(to);
    fromEl.disabled = false; toEl.disabled = false; allBtn.disabled = false;
  } else {
    // bağlı olmayan yörünge (kaçış / çarpma): tur aralığı uygulanmaz, tüm süre görünür
    fromEl.value = '1'; toEl.value = '1';
    fromEl.disabled = true; toEl.disabled = true; allBtn.disabled = true;
    from = 1; to = 1; t0 = ts[0]; t1 = total; full = true;
  }
  t0 = Math.max(ts[0], Math.min(total, t0));
  t1 = Math.max(t0, Math.min(total, t1));
  // pencere başındaki osculating elemanlar (apsis işaretleri için)
  let elsStart = null;
  try {
    const st = interpolateStateAt(res.samples, t0);
    elsStart = orbitElements(st.r, st.v, planet.mu, res.config_summary.use_j2 ? planet : null);
  } catch { elsStart = null; }
  return { t0, t1, full, from, to, totalRevs, elsStart };
}

/** Sonuç aynı kalır, yalnızca görüntülenen tur aralığı değişir: görüntüleyiciyi yeniden kurar. */
function applyRangeChange(silent = false) {
  const res = state.result;
  if (!res || !state.planet) return;
  const range = computeViewRange(res, state.planet);
  state.viewRange = range;
  state.playing = false;
  $('btnPlay').textContent = '▶';
  state.currentTime = range.t0;
  state.viewer.setResult(res, state.planet, range);
  $('layerGroundTrack').disabled = !(state.planet.isRotating && Math.abs(state.planet.omega) > 1e-15);
  $('layerSOI').disabled = !(res.config_summary.soi_radius_m);
  updateTimelineUI();
  updateMetricCards();
  updateHudForResult(res);
  if (!silent) {
    if (range.totalRevs === null) toast('Yörünge bağlı değil (kaçış/çarpma): tur aralığı uygulanmaz, tüm süre görünür.', '', 2600, 'range');
    else toast(range.full ? 'Görüntü: tüm turlar (1.–' + fmtRevs(range.totalRevs) + '.)' : `Görüntü: ${fmtNum(range.from, 4)}.–${fmtNum(range.to, 4)}. turlar (t = ${fmtNum(range.t0, 6)} – ${fmtNum(range.t1, 6)} s)`, '', 2200, 'range');
  }
}
function runFromUI() {
  setLoading(true);
  let res, cfg;
  try {
    // formu senkronize et
    cfg = buildConfigFromForm();
    const planet = cfg.planet;
    // senaryo kaydı için descriptor
    const planetDesc = planetDescriptorFromPlanet(planet);
    // kayıt: teknik sayfa için mevcut senaryo
    state.cfg = { ...cfg, planet };
    res = runSimulation(cfg);
    state.result = res;
    state.playing = false;
    state.currentExampleId = state.currentExampleId || null;
    $('btnPlay').textContent = '▶';
    // localStorage: son çalıştırılan senaryo (teknik çizim sayfası okur)
    store.set('orbitcad.currentScenario.v1', {
      version: 1, name: 'Mevcut senaryo', desc: '3B sayfasından aktarılan son hesaplama',
      config: { ...cfg, planet: planetDesc, n_samples: cfg.n_samples },
    });
    // görüntü aralığı (tur aralığı): kullanıcı özel aralık seçmediyse tüm turlar (1–N)
    const range = computeViewRange(res, planet);
    state.viewRange = range;
    state.currentTime = range.t0;
    // viewer — tam sonuç + görüntülenecek pencere
    state.viewer.setResult(res, planet, range);
    state.speedRef = Math.max(1e-9, C.norm(res.initial_state.v0_m_s));
    // katman UI
    $('layerGroundTrack').disabled = !(planet.isRotating && Math.abs(planet.omega) > 1e-15);
    $('layerSOI').disabled = !(res.config_summary.soi_radius_m);
    state.viewer.setLayers(state.layers);
    // arayüz güncelle
    updateStatusBlock(res);
    updateDiagnosticsUI(res);
    buildMetricCards();
    updateMetricCards();
    updateTimelineUI();
    updateHudForResult(res);
    $('viewportLoading').hidden = true;
  } catch (e) {
    setLoading(false);
    console.error(e);
    toast('Hesaplama hatası: ' + e.message, 'error', 6000);
    return;
  }
  setLoading(false);
}
function updateHudForResult(res) {
  const p = res.planet_summary;
  $('hudPlanetName').textContent = p.name;
  $('hudPlanetSub').textContent = `R=${fmtLen(p.R_mean_m)} · g=${fmtNum(p.g_gravitational_m_s2, 5)} m/s² · ρ=${fmtNum(p.density_kg_m3, 5)} kg/m³`;
  const scaleUnit = state.planet.radius;
  $('scaleHint').textContent = `1 sahne birimi = R = ${fmtLen(scaleUnit)} · yörünge ölçeği ${fmtNum(state.viewer.orbitMaxR, 4)} R`;
}
function updateStatusBlock(res) {
  const b = $('statusBadge');
  b.textContent = STATUS_TR[res.status] || res.status;
  b.className = 'status-badge ' + res.status;
  $('statusMethod').textContent = `${res.method} · ${METHOD_TR[res.method] || res.method}`;
  const ev = res.events;
  const parts = [];
  if (ev.impact_time_s !== null && ev.impact_time_s !== undefined) parts.push(`çarpışma t=${fmtTime(ev.impact_time_s)}`);
  if (ev.bounce_count) parts.push(`${ev.bounce_count} sekme`);
  if (ev.stop_radius_time_s !== null && ev.stop_radius_time_s !== undefined) parts.push(`durdurma t=${fmtTime(ev.stop_radius_time_s)}`);
  if (ev.soi_crossing_time_s !== null && ev.soi_crossing_time_s !== undefined) parts.push(`SOI t=${fmtTime(ev.soi_crossing_time_s)}`);
  if (res.initial_elements.period !== null) parts.push(`T=${fmtTime(res.initial_elements.period)}`);
  $('statusDetail').textContent = parts.length ? parts.join(' · ') : 'Olay yok (süre sonuna kadar).';
}

// ---------------------------------------------------------------------------
// Metrik kartları
// ---------------------------------------------------------------------------
function buildMetricCards() {
  const grid = $('metricCards');
  if (!grid.dataset.built) {
    grid.innerHTML = METRICS.map((m) => `<div class="metric-card ${m.cls}" data-metric="${m.id}"><div class="metric-label">${escHtml(m.label)}</div><div class="metric-value" id="mv-${m.id}">—</div></div>`).join('');
    grid.dataset.built = '1';
    // filtre paneli
    const fp = $('filterPanel');
    fp.innerHTML = METRICS.map((m) => `<label class="check"><input type="checkbox" data-filter="${m.id}" ${state.hiddenMetrics.has(m.id) ? '' : 'checked'}> ${escHtml(m.label)}</label>`).join('');
    fp.addEventListener('change', (e) => {
      const id = e.target.dataset.filter; if (!id) return;
      if (e.target.checked) state.hiddenMetrics.delete(id); else state.hiddenMetrics.add(id);
      store.set(FILTER_KEY, [...state.hiddenMetrics]);
      applyFilterVisibility();
    });
  }
  applyFilterVisibility();
}
function applyFilterVisibility() {
  for (const m of METRICS) {
    const card = document.querySelector(`.metric-card[data-metric="${m.id}"]`);
    if (card) card.classList.toggle('hidden', state.hiddenMetrics.has(m.id));
  }
  const vis = METRICS.length - [...state.hiddenMetrics].filter((id) => METRICS.some((m) => m.id === id)).length;
  $('filterCount').textContent = `${vis}/${METRICS.length} gösteriliyor`;
}
function setMetric(id, val) {
  const el = $('mv-' + id);
  if (el) el.innerHTML = val;
}
function computeLiveContext() {
  const res = state.result;
  if (!res) return null;
  const T = res.samples.t[res.samples.t.length - 1];
  const t = Math.min(Math.max(state.currentTime, 0), T);
  const interp = interpolateStateAt(res.samples, t);
  const p = state.planet;
  const useJ2 = res.config_summary.use_j2;
  let els;
  try { els = orbitElements(interp.r, interp.v, p.mu, useJ2 ? p : null); } catch { els = null; }
  state.lastInterp = interp; state.lastEls = els;
  return { res, t, T, r: interp.r, v: interp.v, els, planet: p };
}
function updateMetricCards() {
  const ctx = computeLiveContext();
  if (!ctx) return;
  const { res, t, T, r, v, els, planet } = ctx;
  const p = res.planet_summary;
  const obj = res.config_summary.object;
  const vn = C.norm(v), rn = C.norm(r);
  const alt = planet.altitude(r);
  const energy = 0.5 * vn * vn + (res.config_summary.use_j2 ? planet.potential(r) : -planet.mu / rn);
  const h = C.norm(C.cross(r, v));
  const vesc = res.config_summary.use_j2 ? planet.escapeSpeed(r) : Math.sqrt(2 * planet.mu / rn);
  const vc = Math.sqrt(planet.mu / rn);
  const lat = Number($('launchLat').value) || 0;
  const winRange = activeRange();
  setMetric('time', `${fmtTime(t)} <small>/ ${fmtTime(winRange.t1)}</small>`);
  setMetric('speed', `${fmtSpeed(vn)}`);
  setMetric('altitude', `${fmtLen(alt)}`);
  setMetric('radius', `${fmtLen(rn)}`);
  setMetric('energy', `${fmtEnergy(energy)}`);
  setMetric('h', `${fmtH(h)}`);
  if (els) {
    setMetric('conic', `${CONIC_TR[els.conic] || els.conic} <small>${els.bound ? 'bağlı' : 'kaçış'}</small>`);
    setMetric('a', els.a === null || !Number.isFinite(els.a) ? '∞' : `${fmtLen(Math.abs(els.a))}${els.a < 0 ? ' <small>(negatif)</small>' : ''}`);
    setMetric('e', `${fmtNum(els.e, 6)}`);
    setMetric('rp', `${fmtLen(els.rp)}`);
    setMetric('ra', els.ra === null ? '—' : `${fmtLen(els.ra)}`);
    setMetric('period', els.period === null ? '—' : `${fmtTime(els.period)}`);
    setMetric('inc', fmtAngle(els.i));
    setMetric('vinf', els.energy > 0 ? fmtSpeed(Math.sqrt(2 * els.energy)) : '— <small>(bağlı)</small>');
  }
  setMetric('vesc', `${fmtSpeed(vesc)}`);
  setMetric('vc', `${fmtSpeed(vc)}`);
  setMetric('mass', `${fmtMass(obj.mass)}`);
  setMetric('weight', `${fmtNum(obj.mass * planet.surfaceGravityEffective(lat), 5)} N <small>g_eff=${fmtNum(planet.surfaceGravityEffective(lat), 5)}</small>`);
  setMetric('status', `${escHtml(STATUS_TR[res.status] || res.status)}`);
  const ed = res.escape_definitions;
  setMetric('escape', `${ed.energy_threshold.reached ? 'EVET' : 'hayır'}${ed.energy_threshold.time_s !== null ? ` <small>t=${fmtTime(ed.energy_threshold.time_s)}</small>` : ''}`);
  setMetric('soi', ed.soi.configured_radius_m ? `${ed.soi.crossed ? 'GEÇİLDİ' : 'geçilmedi'}${ed.soi.time_s !== null && ed.soi.time_s !== undefined ? ` <small>t=${fmtTime(ed.soi.time_s)}</small>` : ''}` : '—');
  setMetric('bounces', `${res.events.bounce_count}`);
  $('liveOrbitLine').textContent = `Canlı (osculating): ${els ? CONIC_TR[els.conic] : '—'} · r=${fmtLen(rn)} · v=${fmtSpeed(vn)} · yüzeye açıklık=${fmtLen(alt - obj.radius)}`;
}

// ---------------------------------------------------------------------------
// Tanılama / karşılaştırma
// ---------------------------------------------------------------------------
function kvRows(rows) {
  return rows.map(([k, v]) => `<div class="kv-row"><span class="k">${escHtml(k)}</span><span class="v">${v}</span></div>`).join('');
}
function fmtSci(x, digits = 3) { if (x === null || x === undefined || Number.isNaN(x)) return '—'; return Number(x).toExponential(digits).replace('e+', 'e'); }
function updateDiagnosticsUI(res) {
  const ev = res.events, d = res.diagnostics, mr = res.multi_revolution;
  $('eventsList').innerHTML = kvRows([
    ['Bitiş nedeni', escHtml(ev.end_reason)], ['Çarpışma zamanı', ev.impact_time_s !== null ? fmtTime(ev.impact_time_s) : '—'],
    ['Sekme sayısı', `${ev.bounce_count ?? 0}`], ['İlk sekme t', ev.bounces && ev.bounces.length ? fmtTime(ev.bounces[0].time_s) : '—'],
    ['Enerji eşiği zamanı', ev.energy_zero_time_s !== null ? (ev.energy_zero_time_s === 0 ? '0 (başlangıçta)' : fmtTime(ev.energy_zero_time_s)) : '—'],
    ['SOI geçiş zamanı', ev.soi_crossing_time_s !== null && ev.soi_crossing_time_s !== undefined ? fmtTime(ev.soi_crossing_time_s) : '—'],
    ['Durdurma yarıçapı t', ev.stop_radius_time_s !== null && ev.stop_radius_time_s !== undefined ? fmtTime(ev.stop_radius_time_s) : '—'],
    ['Entegrasyon süresi', fmtTime(res.samples.t[res.samples.t.length - 1])],
    ...(ev.rk4_dt_s ? [['RK4 dt / adım', `${fmtNum(ev.rk4_dt_s, 4)} s / ${ev.rk4_steps} adım`]] : []),
  ]);
  $('diagnosticsList').innerHTML = kvRows([
    ['Özgül enerji (ilk → son)', `${fmtEnergy(d.energy_initial_J_kg)} → ${fmtEnergy(d.energy_final_J_kg)}`],
    ['Enerji rel. max sapma', fmtSci(d.energy_relative_max_deviation)],
    ['h vektörü rel. max sapma', fmtSci(d.h_vector_relative_max_deviation)],
    ['h_z rel. max sapma', d.hz_relative_max_deviation === null ? '— (h_z≈0)' : fmtSci(d.hz_relative_max_deviation)],
    ['Korunum notu', escHtml(d.conserved_quantities_note)],
  ]);
  $('multiRevList').innerHTML = kvRows([
    ['Periyot', mr.period_s !== null ? fmtTime(mr.period_s) : '—'],
    ['Tahmini tur', mr.revolutions_estimated !== null ? fmtNum(mr.revolutions_estimated, 4) : '—'],
    ['İlk periapsis', mr.first_periapsis_time_s !== undefined ? fmtTime(mr.first_periapsis_time_s) : '—'],
    ['İlk apoapsis', mr.first_apoapsis_time_s !== undefined ? fmtTime(mr.first_apoapsis_time_s) : '—'],
    ['Periapsis geçişi (sayı)', `${(mr.periapsis_passage_times_s || []).length}`],
    ['Pertürbasyonlu (yaklaşık)', mr.approximate_for_perturbed ? 'evet' : 'hayır'],
  ]);
  // Karşılaştırma tablosu
  const comps = res.comparisons;
  let html = '';
  if (comps) {
    const rows = [['rk4_vs_rk45', 'RK4 ↔ RK45'], ['kepler_vs_rk45', 'Kepler ↔ RK45'], ['rk4_vs_kepler', 'RK4 ↔ Kepler']];
    const valid = rows.filter(([k]) => comps[k] && !comps[k].skipped && comps[k].position_max_abs_diff_m !== undefined);
    if (valid.length) {
      html += '<table class="comp-table"><thead><tr><th>Karşılaştırma</th><th>konum max |Δ| [m]</th><th>hız max |Δ| [m/s]</th><th>son konum |Δ| [m]</th></tr></thead><tbody>';
      for (const [k, name] of valid) {
        const c = comps[k];
        html += `<tr><td>${name}</td><td>${fmtSci(c.position_max_abs_diff_m, 2)}</td><td>${fmtSci(c.velocity_max_abs_diff_m_s, 2)}</td><td>${fmtSci(c.final_position_diff_m, 2)}</td></tr>`;
      }
      html += '</tbody></table>';
    }
    for (const [k, c] of Object.entries(comps)) {
      if (c && c.skipped) html += `<div class="msg">${escHtml(k)} atlandı — ${escHtml(c.reason)}</div>`;
    }
  } else html = '<div class="msg">Bu yöntemde karşılaştırma yok. Yöntem olarak “Karşılaştır” seçin.</div>';
  $('comparisonTable').innerHTML = html;
  $('messagesList').innerHTML = (res.messages || []).map((m) => `<div class="msg">${escHtml(m)}</div>`).join('');
}

// ---------------------------------------------------------------------------
// Zaman çizelgesi / oynatma
// ---------------------------------------------------------------------------
function sampleIndexAt(t) {
  const ts = state.result.samples.t;
  const n = ts.length;
  if (t <= ts[0]) return 0;
  if (t >= ts[n - 1]) return n - 1;
  let lo = 0, hi = n - 1;
  while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (ts[mid] <= t) lo = mid; else hi = mid; }
  const f = (t - ts[lo]) / (ts[hi] - ts[lo] || 1);
  return lo + f;
}
function timelineInfoText(res, t, range) {
  const ts = res.samples.t;
  const total = ts[ts.length - 1];
  const per = res.initial_elements.period;
  let revTxt = '';
  if (per > 0) {
    revTxt = ` · ${fmtNum(total / per, 4)} tur`;
    if (range && !range.full) revTxt += ` (görüntü ${fmtNum(range.from, 4)}.–${fmtNum(range.to, 6)}. tur)`;
  }
  return `t = ${fmtNum(t, 6)} s · toplam ${fmtNum(total, 6)} s${revTxt} · ${res.samples.t.length} örnek`;
}
function activeRange() {
  const res = state.result;
  const T = res ? res.samples.t[res.samples.t.length - 1] : 0;
  const r = state.viewRange;
  if (r && Number.isFinite(r.t0) && Number.isFinite(r.t1)) return r;
  return { t0: 0, t1: T, full: true };
}
function updateRotationHud() {
  const el = $('hudRotation'); if (!el) return;
  const p = state.planet;
  if (!p) { el.textContent = ''; return; }
  if (!p.isRotating || Math.abs(p.omega) < 1e-15) {
    el.textContent = p.isOblate ? 'Dönme: yok (sabit oblate)' : 'Dönme: yok (sabit küre)';
    el.title = '';
    return;
  }
  const T = p.rotationPeriod;
  let perTxt = '—';
  if (Number.isFinite(T)) perTxt = T < 72 * 3600 ? `${fmtNum(T / 3600, 5)} sa` : `${fmtNum(T / 86400, 4)} gün`;
  const deg = ((((state.viewer && state.viewer.spinAngle) || 0) * C.RAD2DEG) % 360 + 360) % 360;
  el.textContent = `↻ T = ${perTxt} · açı = ${fmtNum(deg, 5)}°`;
  el.title = `Görsel dönüş fiziksel ω·t ile aynıdır (${p.omega < 0 ? 'retrograd / batı' : 'prograd / doğu'}). Dönüşü net görmek için oynatma hızını "Dönme / 8 sn" yap.`;
}
function updateTimelineUI() {
  const res = state.result;
  if (!res) return;
  const range = activeRange();
  state.currentTime = Math.max(range.t0, Math.min(range.t1, state.currentTime));
  $('timeSlider').min = String(range.t0);
  $('timeSlider').max = String(range.t1);
  $('timeSlider').value = String(state.currentTime);
  $('timeLabel').textContent = `${fmtTime(state.currentTime)} / ${fmtTime(range.t1)}`;
  $('timelineInfo').textContent = timelineInfoText(res, state.currentTime, range);
  updateRotationHud();
  const chips = [];
  const ev = res.events, ed = res.escape_definitions;
  const eps = Math.max(1e-9, Math.abs(range.t1) * 1e-9);
  const inWin = (tt) => tt !== null && tt !== undefined && tt >= range.t0 - eps && tt <= range.t1 + eps;
  if (inWin(ed.energy_threshold.time_s)) chips.push(['energy', 'Enerji eşiği', ed.energy_threshold.time_s]);
  if (inWin(ed.soi.time_s)) chips.push(['soi', 'SOI', ed.soi.time_s]);
  if (inWin(ev.impact_time_s)) chips.push(['impact', 'Çarpışma', ev.impact_time_s]);
  if (ev.bounce_count && inWin(ev.bounces[0]?.time_s ?? 0)) chips.push(['bounce', `Sekme ×${ev.bounce_count}`, ev.bounces[0]?.time_s ?? 0]);
  if (inWin(ev.stop_radius_time_s)) chips.push(['stop', 'Durdurma', ev.stop_radius_time_s]);
  $('eventChips').innerHTML = chips.map(([cls, lbl, tt]) => `<button type="button" class="event-chip ${cls}" data-t="${tt}"><span class="dot"></span>${escHtml(lbl)} · ${fmtTime(tt)}</button>`).join('');
  for (const chip of $$('#eventChips .event-chip')) {
    chip.addEventListener('click', () => {
      state.currentTime = Number(chip.dataset.t); state.playing = false; $('btnPlay').textContent = '▶'; refreshAtCurrentTime(0);
    });
  }
}
function refreshAtCurrentTime(dt) {
  const res = state.result; if (!res) return;
  const range = activeRange();
  state.currentTime = Math.max(range.t0, Math.min(range.t1, state.currentTime));
  const ctx = computeLiveContext(); if (!ctx) return;
  const { t, r, v } = ctx;
  const sidx = sampleIndexAt(t);
  state.viewer.updateAtTime(t, r, v, sidx, state.speedRef);
  state.viewer.updateCamera(dt, state.viewer.ball.position.clone());
  state.viewer.render(dt);
  $('timeSlider').value = String(t);
  $('timeLabel').textContent = `${fmtTime(t)} / ${fmtTime(range.t1)}`;
  $('timelineInfo').textContent = timelineInfoText(res, t, range);
  updateRotationHud();
  updateMetricCards();
}
let lastTs = 0;
function frameLoop(ts) {
  const dt = Math.min(0.1, (ts - lastTs) / 1000 || 0.016); // yavaş makinelerde (>=10 fps) oynatma hızı düşmesin
  lastTs = ts;
  if (state.result) {
    if (state.playing) {
      const T = state.result.samples.t[state.result.samples.t.length - 1];
      const range = activeRange();
      const sp = $('speedSelect').value;
      let rate;
      if (sp === 'period') rate = (state.result.initial_elements.period || T) / 8;
      else if (sp === 'rotation') {
        const rp = state.planet && state.planet.isRotating && Number.isFinite(state.planet.rotationPeriod) ? state.planet.rotationPeriod : (state.result.initial_elements.period || T);
        rate = rp / 8; // bir tam görsel dönüş 8 saniyede
      } else rate = Number(sp);
      state.currentTime += dt * rate;
      if (state.currentTime >= range.t1) {
        if ($('loopCheck').checked) {
          const span = Math.max(1e-9, range.t1 - range.t0);
          state.currentTime = range.t0 + ((state.currentTime - range.t1) % span);
        } else { state.currentTime = range.t1; state.playing = false; $('btnPlay').textContent = '▶'; }
      }
    }
    refreshAtCurrentTime(dt);
  } else if (state.viewer) {
    state.viewer.updateCamera(dt, state.viewer.ball.position);
    state.viewer.render(dt);
  }
  requestAnimationFrame(frameLoop);
}
function togglePlay() {
  if (!state.result) return;
  const range = activeRange();
  if (!state.playing && state.currentTime >= range.t1 - 1e-9) state.currentTime = range.t0;
  state.playing = !state.playing;
  $('btnPlay').textContent = state.playing ? '❚❚' : '▶';
}

// ---------------------------------------------------------------------------
// Toast & dialog
// ---------------------------------------------------------------------------
const MAX_TOASTS = 3;
/**
 * Bildirim göster. key verilirse aynı anahtarlı mevcut bildirim güncellenir (yenisi eklenmez);
 * ekranda en fazla MAX_TOASTS bildirim kalır, en eskiler kaldırılır. Böylece art arda
 * değişikliklerde (ör. tur sayısını spinner ile artırma) bildirimler ekranı kaplamaz.
 */
function toast(msg, type = '', ms = 3200, key = null) {
  const wrap = $('toastWrap');
  const arm = (el, ttl) => {
    clearTimeout(el._timer);
    el.style.opacity = '1'; el.style.transition = '';
    el._timer = setTimeout(() => {
      el.style.opacity = '0'; el.style.transition = 'opacity .3s';
      el._timer = setTimeout(() => el.remove(), 320);
    }, ttl);
  };
  let el = null;
  if (key) {
    el = wrap.querySelector(`.toast[data-key="${key}"]`);
    if (!el) { el = document.createElement('div'); el.dataset.key = key; }
  } else {
    el = document.createElement('div');
  }
  el.className = 'toast ' + type;
  el.textContent = msg;
  wrap.appendChild(el); // güncellenen bildirim en sona (yaş sırası)
  arm(el, ms);
  while (wrap.children.length > MAX_TOASTS) wrap.firstElementChild.remove();
  return el;
}

// ---------------------------------------------------------------------------
// Sürükle-bırak fırlatma
// ---------------------------------------------------------------------------
function setDragMode(on) {
  state.dragMode = on;
  if (on && state.playing) { state.playing = false; $('btnPlay').textContent = '▶'; } // sürükleme sırasında zaman durur
  state.viewer.setDragMode(on);
  $('btnDragLaunch').setAttribute('aria-pressed', on ? 'true' : 'false');
  $('btnDragLaunch').textContent = on ? '🎯 Sürükle-bırak AKTİF — kapatmak için tıkla' : '🎯 Sürükle-bırak fırlatma (3B sahnede)';
  $('dragBanner').hidden = !on;
  if (!on) { state.dragState = null; if (state.planet) state.viewer.setLaunchPreview([0, 0, 0], [0, 0, 1], false); }
}
// Önizleme oku gövde çerçevesinde (t = 0 yönelimi) tutulur; launchGroup gezegenle birlikte
// döndüğü için gezegen hangi açıdaysa ok da yüzeydeki güncel yerinde görünür.
function previewBodyPoint(up) {
  const rs = state.planet.surfaceRadiusDir(up);
  return up.map((v) => v * rs * 1.01);
}
function updatePreviewFromControls() {
  const { up, east, north } = localFrame(Number($('launchLat').value) || 0, Number($('launchLon').value) || 0);
  const az = (Number($('launchAz').value) || 0) * C.DEG, elv = (Number($('launchElev').value) || 0) * C.DEG;
  const dir = C.normalize(C.add(C.scale(C.add(C.scale(east, Math.sin(az)), C.scale(north, Math.cos(az))), Math.cos(elv)), C.scale(up, Math.sin(elv))));
  state.viewer.setLaunchPreview(previewBodyPoint(up), dir, true);
}
function setupDragLaunch() {
  const canvas = state.viewer.renderer.domElement;
  $('btnDragLaunch').addEventListener('click', () => setDragMode(!state.dragMode));
  canvas.addEventListener('pointerdown', (ev) => {
    if (!state.dragMode) return;
    const hit = state.viewer.pickPlanet(ev.clientX, ev.clientY);
    if (!hit) return;
    // tıklanan nokta sahnenin (atalet) çerçevesindedir; gezegen dönmüş olabileceğinden
    // gövde çerçevesine çevrilir (fizikte enlem/boylam gövdeye sabittir).
    const dirBody = C.normalize(state.viewer.inertialToBody(hit.dirPhys));
    const lat = Math.asin(C.clamp(dirBody[2], -1, 1)) * C.RAD2DEG;
    const lon = Math.atan2(dirBody[1], dirBody[0]) * C.RAD2DEG;
    $('launchLat').value = formatInput(lat, 6); $('launchLon').value = formatInput(lon, 6);
    updateObjectComputed();
    state.dragState = { site: { pointScene: hit.pointScene, dirBody }, startX: ev.clientX, startY: ev.clientY, moved: false };
    state.viewer.setLaunchPreview(previewBodyPoint(dirBody), dirBody, true);
    canvas.setPointerCapture(ev.pointerId);
    ev.preventDefault();
  });
  canvas.addEventListener('pointermove', (ev) => {
    if (!state.dragMode || !state.dragState) return;
    const st = state.dragState;
    if (Math.hypot(ev.clientX - st.startX, ev.clientY - st.startY) < 4) return;
    const hit = state.viewer.planeHit(ev.clientX, ev.clientY, st.site.pointScene);
    if (!hit) return;
    const dThree = hit.clone().sub(st.site.pointScene);
    // sürükleme vektörü sahne (atalet) çerçevesinde ölçülür → gövde çerçevesine çevrilir
    const dPhys = state.viewer.inertialToBody([dThree.x, -dThree.z, dThree.y]);
    const lat = Number($('launchLat').value) || 0, lon = Number($('launchLon').value) || 0;
    const { up, east, north } = localFrame(lat, lon);
    const cu = C.dot(dPhys, up), ce = C.dot(dPhys, east), cn = C.dot(dPhys, north);
    const hor = Math.hypot(ce, cn);
    if (hor > 1e-9) {
      const az = ((Math.atan2(ce, cn) * C.RAD2DEG) % 360 + 360) % 360;
      $('launchAz').value = formatInput(az, 5);
    }
    const elv = C.clamp(Math.atan2(cu, Math.max(hor, 1e-12)) * C.RAD2DEG, -15, 90);
    $('launchElev').value = formatInput(elv, 5);
    st.moved = true;
    updatePreviewFromControls();
    ev.preventDefault();
  });
  const finish = (ev) => {
    if (!state.dragState) return;
    const st = state.dragState;
    state.dragState = null;
    state.viewer.setLaunchPreview([0, 0, 0], [0, 0, 1], false);
    try { canvas.releasePointerCapture(ev.pointerId); } catch { /* ignore */ }
    setDragMode(false);
    runFromUI();
  };
  canvas.addEventListener('pointerup', finish);
  canvas.addEventListener('pointercancel', () => { if (state.dragState) { state.dragState = null; state.viewer.setLaunchPreview([0, 0, 0], [0, 0, 1], false); setDragMode(false); } });
}

// ---------------------------------------------------------------------------
// Dışa aktarım
// ---------------------------------------------------------------------------
function timestampName(prefix, ext) {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, '0');
  return `${prefix}_${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}_${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}.${ext}`;
}
function currentScenarioJSON() {
  const cfg = buildConfigFromForm();
  const planet = planetDescriptorFromPlanet(cfg.planet);
  return {
    version: 1, name: state.planet?.name || 'Senaryo', description: 'OrbitCAD web senaryosu',
    config: { ...cfg, planet },
  };
}
function exportScenarioJSON() {
  try {
    const data = currentScenarioJSON();
    downloadText(JSON.stringify(data, null, 2), timestampName('orbitcad_senaryo', 'json'), 'application/json;charset=utf-8');
    toast('Senaryo JSON indirildi.', 'success');
  } catch (e) { toast('JSON oluşturulamadı: ' + e.message, 'error'); }
}
function exportPNG() {
  if (!state.result) { toast('Önce hesaplayın.', 'error'); return; }
  try {
    const url = state.viewer.screenshotDataURL();
    fetch(url).then((r) => r.blob()).then((b) => { downloadBlob(b, timestampName('orbitcad_3b', 'png')); toast('PNG ekran görüntüsü indirildi.', 'success'); });
  } catch (e) { toast('PNG oluşturulamadı: ' + e.message, 'error'); }
}
function exportGLB() {
  if (!state.result) { toast('Önce hesaplayın.', 'error'); return; }
  setLoading(true);
  state.viewer.exportGLB((res, err) => {
    setLoading(false);
    if (!res) { toast('GLB oluşturulamadı: ' + (err?.message || 'bilinmeyen hata'), 'error'); return; }
    const blob = res instanceof ArrayBuffer ? new Blob([res], { type: 'model/gltf-binary' }) : new Blob([JSON.stringify(res)], { type: 'model/gltf+json' });
    downloadBlob(blob, timestampName('orbitcad_sahne', res instanceof ArrayBuffer ? 'glb' : 'gltf'));
    toast('GLB sahne indirildi (gezegen + yörünge + işaretler).', 'success');
  });
}

// ---------------------------------------------------------------------------
// Hızlı hız butonları
// ---------------------------------------------------------------------------
function setQuickSpeed(kind) {
  applyPlanetControls();
  const p = state.planet;
  if (!p) return;
  const alt = (Number($('launchAltitudeKm').value) || 0) * 1000;
  const r0 = p.radius + alt + (Number($('objRadius').value) || 0);
  const mu = p.mu;
  let v;
  if (kind === 'vc') v = Math.sqrt(mu / r0);
  else if (kind === 'vesc') v = Math.sqrt(2 * mu / r0);
  else {
    const Reff = p.radius + (Number($('objRadius').value) || 0);
    v = Math.sqrt((2 * mu / r0) * Reff / (r0 + Reff));
  }
  $('launchSpeedKms').value = formatInput(v / 1000, 10);
  $('speedFrame').value = 'inertial';
  $('launchElev').value = '0';
  const names = { vc: 'Dairesel hız', vesc: 'Kaçış hızı', vmin: 'Sıyıran yörünge minimum hızı' };
  toast(`${names[kind]}: ${fmtSpeed(v)} (inertial, yatay; ${p.isOblate ? 'ortalama R ile yaklaşık' : 'küresel'}).`, '', 3800, 'speed');
}

// ---------------------------------------------------------------------------
// Başlatma
// ---------------------------------------------------------------------------
function init() {
  populatePlanetPreset();
  populateObjectTemplates();
  populateScenarios();
  // tooltip/başlangıç değerleri
  $('restitutionVal').textContent = Number($('restitution').value).toFixed(2);
  // Viewer
  state.viewer = new Viewer3D($('viewport'));
  state.viewer.setCameraMode(state.cameraMode);
  $('cameraMode').value = state.cameraMode;
  // Katman checkbox'ları
  for (const [k, v] of Object.entries(state.layers)) { const el = $(LAYER_IDS[k]); if (el) el.checked = !!v; }
  setRotationModeUI();

  // ---- olay bağlantıları: gezegen
  $('planetPreset').addEventListener('change', (e) => {
    const v = e.target.value;
    if (!v) return;
    let planet, val = v;
    if (v.startsWith('preset:')) { const key = v.slice(7); planet = buildPlanet({ preset: key }); state.planetPresetKey = key; }
    else if (v.startsWith('saved:')) { const idx = Number(v.slice(6)); const desc = state.savedPlanets[idx]; if (!desc) return; planet = buildPlanet(desc); }
    if (!planet) return;
    loadPlanetIntoForm(planet, val, { useJ2: planet.isOblate });
    toast(`Gezegen yüklendi: ${planet.name}`, '', 1600, 'planet');
    runFromUI();
  });
  for (const id of ['rotationMode', 'rotationPeriodH', 'flattening', 'j2', 'soiKm', 'atmoRho0', 'atmoH', 'atmoTop', 'omegaRadS']) {
    $(id).addEventListener('change', () => {
      if (id === 'rotationMode') {
        const mode = $('rotationMode').value;
        if ((mode === 'rotating_oblate' || mode === 'oblate_static') && !(Number($('flattening').value) > 0)) $('flattening').value = '0.0033528';
        if ((mode === 'rotating' || mode === 'rotating_oblate') && !(Number($('rotationPeriodH').value) > 0)) $('rotationPeriodH').value = '23.9345';
        if (mode === 'rotating_oblate') $('j2Auto').checked = true;
        if (mode === 'rotating_oblate' || mode === 'oblate_static') $('useJ2').checked = true;
        setRotationModeUI();
      }
      applyPlanetControls();
    });
  }
  for (const id of ['planetR', 'planetM', 'planetG', 'planetRho']) {
    $(id).addEventListener('input', () => applyPlanetControls({ planetR: 'R', planetM: 'M', planetG: 'g', planetRho: 'rho' }[id]));
  }
  $('paramA').addEventListener('change', () => {
    if ($('paramA').value === $('paramB').value) $('paramB').value = ({ R: 'M', M: 'R', g: 'rho', rho: 'g' })[$('paramA').value];
    updateLinkedInputStates(); applyPlanetControls();
  });
  $('paramB').addEventListener('change', () => {
    if ($('paramA').value === $('paramB').value) $('paramA').value = ({ R: 'M', M: 'R', g: 'rho', rho: 'g' })[$('paramB').value];
    updateLinkedInputStates(); applyPlanetControls();
  });
  $('retrograde').addEventListener('change', () => applyPlanetControls());
  $('j2Auto').addEventListener('change', () => { setRotationModeUI(); applyPlanetControls(); });
  $('useJ2').addEventListener('change', () => {});
  $('atmoEnabled').addEventListener('change', () => applyPlanetControls());
  // Kaydet / sil
  $('btnSavePlanet').addEventListener('click', () => {
    applyPlanetControls();
    const name = $('savePlanetName').value.trim();
    if (!name) { toast('Gezegen adı yazın.', 'error'); return; }
    const desc = { ...planetDescriptorFromPlanet(state.planet), name };
    const idx = state.savedPlanets.findIndex((p) => p.name === name);
    if (idx >= 0) state.savedPlanets[idx] = desc; else state.savedPlanets.push(desc);
    store.set('orbitcad.savedPlanets.v1', state.savedPlanets);
    populatePlanetPreset();
    $('planetPreset').value = `saved:${state.savedPlanets.findIndex((p) => p.name === name)}`;
    state.planet.name = name; updatePlanetDerivedReadouts(state.planet);
    toast(`Gezegen kaydedildi: ${name}`, 'success');
  });
  $('btnDeletePlanet').addEventListener('click', () => {
    const v = $('planetPreset').value;
    if (!v.startsWith('saved:')) { toast('Silmek için önce kayıtlı bir gezegen seçin.', 'error'); return; }
    const idx = Number(v.slice(6));
    const name = state.savedPlanets[idx]?.name;
    state.savedPlanets.splice(idx, 1);
    store.set('orbitcad.savedPlanets.v1', state.savedPlanets);
    populatePlanetPreset();
    $('planetPreset').value = '';
    toast(`Silindi: ${name || 'gezegen'}`, '');
  });

  // ---- nesne
  $('objectTemplate').addEventListener('change', (e) => applyObjectTemplate(e.target.value));
  $('objRadius').addEventListener('input', () => {
    const t = getTemplate(state.objectTemplateId);
    if (t.density) {
      const r = Number($('objRadius').value) || 0;
      $('objMass').value = formatInput(massFromDensity(t.density, r), 9);
    }
    updateObjectComputed();
  });
  for (const id of ['objMass', 'objCd', 'objArea']) $(id).addEventListener('input', () => updateObjectComputed());

  // ---- fırlatma
  for (const id of ['launchAltitudeKm', 'launchLat', 'launchLon', 'launchAz', 'launchElev', 'launchSpeedKms']) {
    $(id).addEventListener('input', () => { if (id === 'launchLat') { updateObjectComputed(); } });
  }
  $('btnSpeedCirc').addEventListener('click', () => setQuickSpeed('vc'));
  $('btnSpeedEsc').addEventListener('click', () => setQuickSpeed('vesc'));
  $('btnSpeedMin').addEventListener('click', () => setQuickSpeed('vmin'));

  // ---- itki
  $('thrustMode').addEventListener('change', updateThrustUI);
  $('thrustDirection').addEventListener('change', updateThrustUI);
  for (const id of ['thrustDeltaV', 'thrustN', 'thrustIsp', 'thrustPropellant', 'thrustMaxDuration']) $(id).addEventListener('input', updateThrustUI);
  $('objMass').addEventListener('input', updateThrustUI);

  // ---- çarpışma
  $('restitution').addEventListener('input', () => { $('restitutionVal').textContent = Number($('restitution').value).toFixed(2); });

  // ---- senaryo
  $('btnLoadScenario').addEventListener('click', () => { const ex = getExample($('scenarioSelect').value); if (ex) applyScenario(ex); });
  $('scenarioSelect').addEventListener('change', () => { const ex = getExample($('scenarioSelect').value); if (ex) applyScenario(ex); });
  $('btnSaveScenario').addEventListener('click', exportScenarioJSON);
  $('fileScenario').addEventListener('change', (e) => {
    const f = e.target.files[0]; if (!f) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const data = JSON.parse(reader.result);
        const sc = data.config ? { id: data.name, name: data.name || 'Yüklenen senaryo', desc: data.description || '', config: data.config } : { id: 'yuklenen', name: 'Yüklenen senaryo', desc: '', config: data };
        applyScenario(sc);
        toast('Senaryo yüklendi.', 'success');
      } catch (err) { toast('JSON okunamadı: ' + err.message, 'error'); }
      e.target.value = '';
    };
    reader.readAsText(f);
  });

  // ---- çalıştır / sıfırla / yardım
  $('btnRun').addEventListener('click', runFromUI);
  $('btnResetForm').addEventListener('click', () => { applyScenario(getExample('02-dunya-yatay-firlatma-eliptik')); });
  $('btnHelp').addEventListener('click', () => $('helpDialog').showModal());
  $('btnCloseHelp').addEventListener('click', () => $('helpDialog').close());
  $('helpDialog').addEventListener('click', (e) => { if (e.target === $('helpDialog')) $('helpDialog').close(); });

  // ---- zaman çubuğundaki hızlı "Tur sayısı" (kaç yörünge hesaplanacak)
  $('revolutionsQuick').value = $('revolutions').value;
  let revTimer = null;
  $('revolutionsQuick').addEventListener('change', () => {
    let v = Number($('revolutionsQuick').value);
    if (!Number.isFinite(v) || !(v > 0)) { v = 3; }
    // en az 0.25 tur, en çok 100 tur
    v = Math.min(100, Math.max(0.25, v));
    $('revolutionsQuick').value = String(v);
    $('revolutions').value = String(v);
    if ($('durationS').value.trim() !== '') $('durationS').value = ''; // sabit süre tur sayısını ezer; temizle
    clearTimeout(revTimer);
    // Art arda değişimlerde (spinner'a basılı tutma / hızlı yazma) tek hesaplama ve
    // tek, yerinde güncellenen bildirim yapılır; ekran bildirimle dolmaz.
    revTimer = setTimeout(() => {
      runFromUI();
      if (!state.result) return;
      const per = state.result.initial_elements.period;
      if (per > 0) toast(`Tur sayısı ${fmtNum(v, 4)} → toplam süre ${fmtTime(per * v)}; ${fmtNum(v, 4)} turun tamamı hesaplandı ve çizildi.`, 'success', 2400, 'revs');
      else toast('Yörünge bağlı değil (kaçış/çarpma): tur sayısı uygulanmaz; süre otomatik belirlenir.', '', 2800, 'revs');
      // yörünge katmanı kapalıysa kullanıcı sonucu görebilsin diye aç
      if (!state.layers.orbit) { state.layers.orbit = true; $('layerOrbit').checked = true; state.viewer.setLayers(state.layers); store.set('orbitcad.layers.v1', state.layers); }
    }, 120);
  });
  $('revolutions').addEventListener('change', () => {
    const v = Number($('revolutions').value);
    if (Number.isFinite(v) && v > 0) $('revolutionsQuick').value = String(v);
  });

  // ---- görüntü aralığı: Göster [ilk] – [son] tur + Tümü
  let rangeTimer = null;
  const onRangeEdit = () => {
    if (!state.result) return;
    state.rangeCustom = true;
    clearTimeout(rangeTimer);
    // art arda değişimlerde tek uygulama + tek keyed bildirim
    rangeTimer = setTimeout(() => applyRangeChange(), 130);
  };
  $('revFrom').addEventListener('change', onRangeEdit);
  $('revTo').addEventListener('change', onRangeEdit);
  $('btnRevAll').addEventListener('click', () => {
    if (!state.result) return;
    state.rangeCustom = false;
    clearTimeout(rangeTimer);
    applyRangeChange();
  });

  // ---- kamera / katmanlar
  $('cameraMode').addEventListener('change', (e) => { state.cameraMode = e.target.value; state.viewer.setCameraMode(state.cameraMode); store.set('orbitcad.cameraMode', state.cameraMode); });
  $('btnFitView').addEventListener('click', () => { state.viewer.fitView(false); toast('Kamera yörüngeye sığdırıldı.', '', 1400, 'cam'); });
  for (const k of Object.keys(state.layers)) {
    const el = $(LAYER_IDS[k]);
    if (!el) continue;
    el.checked = !!state.layers[k];
    el.addEventListener('change', () => { state.layers[k] = el.checked; state.viewer.setLayers(state.layers); store.set('orbitcad.layers.v1', state.layers); });
  }
  $('layerSOI').disabled = true;

  // ---- sekmeler / filtre
  $$('.tab-btn').forEach((btn) => btn.addEventListener('click', () => {
    $$('.tab-btn').forEach((b) => b.classList.toggle('active', b === btn));
    $$('.tab-pane').forEach((p) => p.classList.toggle('active', p.id === 'tab-' + btn.dataset.tab));
  }));
  $('btnToggleFilters').addEventListener('click', () => { const fp = $('filterPanel'); fp.hidden = !fp.hidden; $('btnToggleFilters').textContent = fp.hidden ? 'Gösterge filtresi ▾' : 'Gösterge filtresi ▴'; });

  // ---- zaman çizelgesi
  $('btnPlay').addEventListener('click', togglePlay);
  $('timeSlider').addEventListener('input', () => { state.currentTime = Number($('timeSlider').value); state.playing = false; $('btnPlay').textContent = '▶'; });
  $('speedSelect').addEventListener('change', () => {});
  $('loopCheck').addEventListener('change', () => {});

  // ---- dışa aktarım
  $('btnExportPng').addEventListener('click', exportPNG);
  $('btnExportGlb').addEventListener('click', exportGLB);
  $('btnExportJson').addEventListener('click', exportScenarioJSON);

  // ---- klavye
  window.addEventListener('keydown', (e) => {
    const tag = (e.target && e.target.tagName || '').toLowerCase();
    const editable = tag === 'input' || tag === 'select' || tag === 'textarea';
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); runFromUI(); return; }
    if (e.key === 'Escape' && state.dragMode) { setDragMode(false); return; }
    if (editable && !(e.ctrlKey || e.metaKey)) return;
    if (e.key === ' ' && !editable) { e.preventDefault(); togglePlay(); }
    else if (e.key === 'ArrowRight' && state.result) { const rg = activeRange(); const step = (e.shiftKey ? 10 : 1) * ((rg.t1 - rg.t0) / 500); state.currentTime = Math.min(rg.t1, state.currentTime + step); state.playing = false; $('btnPlay').textContent = '▶'; }
    else if (e.key === 'ArrowLeft' && state.result) { const rg = activeRange(); const step = (e.shiftKey ? 10 : 1) * ((rg.t1 - rg.t0) / 500); state.currentTime = Math.max(rg.t0, state.currentTime - step); state.playing = false; $('btnPlay').textContent = '▶'; }
    else if (['1', '2', '3', '4'].includes(e.key)) {
      const modes = { '1': 'auto', '2': 'fixed', '3': 'follow', '4': 'free' };
      $('cameraMode').value = modes[e.key]; $('cameraMode').dispatchEvent(new Event('change'));
    }
  });

  setupDragLaunch();
  buildMetricCards();

  // İlk senaryo: kayıtlı mevcut senaryo varsa onu, yoksa varsayılan örneği yükle
  let initial = getExample('02-dunya-yatay-firlatma-eliptik');
  try {
    const saved = store.get('orbitcad.currentScenario.v1', null);
    if (saved && saved.config && saved.config.planet) initial = { id: 'kayitli', name: 'Son çalıştırılan senaryo', desc: 'Tarayıcıda kayıtlı son hesaplama', config: saved.config };
  } catch { /* ignore */ }
  // subject: saved config might include Planet? JSON only, fine.
  applyScenario(initial, { autoRun: true });

  requestAnimationFrame((ts) => { lastTs = ts; requestAnimationFrame(frameLoop); });
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
else init();
