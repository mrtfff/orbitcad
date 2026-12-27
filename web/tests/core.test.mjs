import test from 'node:test';
import assert from 'node:assert/strict';
import { PRESETS } from '../js/presets-data.js';
import { Planet } from '../js/planet.js';
import { launchState, defaultLaunchConfig } from '../js/launch.js';
import { orbitElements, stateFromElements, orbitClearsSurface, hillRadius, laplaceSoi } from '../js/elements.js';
import { propagateKepler, solveKeplerElliptic, solveKeplerHyperbolic, solveBarker } from '../js/kepler.js';
import { runSimulation } from '../js/simulate.js';
import { G, EARTH_MU, EARTH_MEAN_RADIUS, AU, SUN_MASS, DEG, TWO_PI } from '../js/constants.js';

function earthSphere(over = {}) {
  return Planet.fromPresetData(PRESETS.earth, { rotation_mode: 'static', ...over });
}
function relErr(a, b) { return Math.abs(a - b) / Math.abs(b); }
const approx = (a, b, tol = 1e-9, msg = '') => assert.ok(Math.abs(a - b) <= tol, `${msg} expected ${b}, got ${a}`);

test('Dünya temel büyüklükler ve bağlantılı parametreler', () => {
  const e = Planet.fromPresetData(PRESETS.earth);
  approx(e.g, 9.820250487, 1e-6, 'g');
  approx(e.density, 5513.414, 0.01, 'rho');
  approx(e.escapeSpeedSurface(0) / 1000, 11.182902, 1e-5, 'v_esc eq');
  approx(e.escapeSpeedSurface(90) / 1000, 11.192561, 1e-5, 'v_esc pole');
  approx(e.surfaceGravityEffective(0), 9.780284, 1e-4, 'g_eff eq');
  approx(e.surfaceGravityEffective(90), 9.832069, 1e-4, 'g_eff pole');
  const p1 = Planet.fromParameters({ R: EARTH_MEAN_RADIUS, M: EARTH_MU / G });
  const p2 = Planet.fromParameters({ R: p1.radius, g: p1.g });
  const p3 = Planet.fromParameters({ g: p1.g, rho: p1.density });
  assert.ok(relErr(p2.mass, p1.mass) < 1e-12);
  assert.ok(relErr(p3.radius, p1.radius) < 1e-12);
});

test('Durum ↔ eleman round-trip (elips, daire, hiperbol)', () => {
  const mu = EarthMu();
  for (const [label, par] of [['elliptic', [12e6, 0.5, 0.7, 0.3, 1.2, 0.8]], ['circular', [7e6, 0, 0.5, 0.2, 0, 0]], ['hyperbolic', [-15e6, 1.5, 0.4, 0.1, 0.6, 0.5]]]) {
    const s = stateFromElements(...par, mu);
    const el = orbitElements(s.r, s.v, mu);
    approx(el.a, par[0], 1e-4, label + ' a');
    approx(el.e, par[1], 1e-10, label + ' e');
    approx(el.i, par[2], 1e-10, label + ' i');
    approx(el.raan, par[3], 1e-10, label + ' raan');
    approx(el.argp, par[4], 1e-10, label + ' argp');
    approx(el.nu, par[5], 1e-10, label + ' nu');
  }
});
function EarthMu() { return EARTH_MU; }

test('Kepler çözücüleri (yüksek e dahil)', () => {
  for (const [e, M] of [[0, 1.234], [0.5, 2], [0.9, 0.1], [0.99, 0.01], [0.999, 5.9]]) {
    const E = solveKeplerElliptic(M, e);
    assert.ok(Math.abs(E - e * Math.sin(E) - ((M % TWO_PI + TWO_PI) % TWO_PI)) < 1e-10);
  }
  for (const [e, M] of [[1.1, 0.5], [2, 10], [5, -3]]) {
    const H = solveKeplerHyperbolic(M, e);
    assert.ok(Math.abs(e * Math.sinh(H) - H - M) < 1e-9 * (1 + Math.abs(M)));
  }
  for (const Mp of [0, 0.5, 10, -3]) {
    const D = solveBarker(Mp);
    assert.ok(Math.abs(D + D ** 3 / 3 - Mp) < 1e-12 * (1 + Math.abs(Mp)));
  }
});

test('Analitik yayılım periyot ve enerji korunumu', () => {
  const p = earthSphere(); const mu = p.mu;
  const s = stateFromElements(10e6, 0.3, 0.5, 0.2, 0.7, 0.4, mu);
  const el0 = orbitElements(s.r, s.v, mu);
  for (const t of [0, 500, 3000, 2.5 * el0.period]) {
    const o = propagateKepler(s.r, s.v, mu, t);
    const el = orbitElements(o.r, o.v, mu);
    approx(el.e, el0.e, 1e-8, 'e');
    approx(el.energy, el0.energy, 1e-2, 'energy');
  }
  const o = propagateKepler(s.r, s.v, mu, el0.period);
  assert.ok(Math.hypot(o.r[0] - s.r[0], o.r[1] - s.r[1], o.r[2] - s.r[2]) / 10e6 < 1e-9);
});

test('Fırlatma geometrisi: eğim, dönme boost, doğu/batı', () => {
  const sph = earthSphere();
  const ls = launchState(sph, defaultLaunchConfig({ altitude: 1000, latitude_deg: 45, azimuth_deg: 90, elevation_deg: 0, speed: 1000 }), 0);
  approx(ls.meta.inclination_deg, 45, 1e-9, 'inclination');
  const rot = Planet.fromPresetData(PRESETS.earth, { shape: 'sphere', flattening: 0, j2: 0, omega: 7.2921150e-5 });
  const east = launchState(rot, defaultLaunchConfig({ altitude: 0, latitude_deg: 0, azimuth_deg: 90, speed: 0 }), 0);
  approx(east.meta.v0_m_s, rot.omega * rot.radius, 1e-6, 'equatorial boost u=omega*R (R_mean)');
  approx(east.meta.v0_m_s, 464.580647, 1e-4, 'equatorial boost mean radius');
  const sphRot = new Planet({ ...sph, omega: 7.2921150e-5 });
  const circ = Math.sqrt(sphRot.mu / (sphRot.radius + 400e3));
  const ve = Math.sqrt(2 * sphRot.mu / (sphRot.radius + 400e3));
  const u = 7.2921150e-5 * (sphRot.radius + 400e3); // fırlatma yarıçapındaki yüzey hızı
  // Yatay doğu/batı: v_rel = v_esc ∓ u. Kodda surface_launch_thresholds yok; launch_state ile doğrula.
  const le = launchState(sphRot, defaultLaunchConfig({ altitude: 400e3, latitude_deg: 0, azimuth_deg: 90, elevation_deg: 0, speed: ve - u, speed_frame: 'surface' }), 0);
  approx(le.meta.v0_m_s, ve, 1e-6, 'east relative escape');
  const lw = launchState(sphRot, defaultLaunchConfig({ altitude: 400e3, latitude_deg: 0, azimuth_deg: 270, elevation_deg: 0, speed: ve + u, speed_frame: 'surface' }), 0);
  approx(lw.meta.v0_m_s, ve, 1e-6, 'west relative escape');
});

test('Yatay fırlatma sınıflandırması ve yüzeyi sıyırma', () => {
  const p = earthSphere(); const r0 = p.radius + 400e3; const vc = Math.sqrt(p.mu / r0), ve = Math.sqrt(2 * p.mu / r0);
  const els = (v) => orbitElements([r0, 0, 0], [0, v, 0], p.mu);
  let e = els(0.9 * vc); assert.equal(e.conic, 'elliptic'); assert.equal(orbitClearsSurface(e, p, 0), false);
  e = els(vc); assert.equal(e.conic, 'circular'); assert.equal(orbitClearsSurface(e, p, 0), true);
  e = els(1.1 * vc); assert.equal(e.conic, 'elliptic'); assert.equal(orbitClearsSurface(e, p, 0), true); assert.ok(e.ra > r0);
  e = els(ve); assert.equal(e.conic, 'parabolic'); assert.ok(Math.abs(e.energy) < 1e-3);
  e = els(1.1 * ve); assert.equal(e.conic, 'hyperbolic'); assert.ok(e.energy > 0);
});

test('Simülasyon: dairesel yörünge RK45 vs Kepler vs RK4 (all)', () => {
  const p = earthSphere(); const r0 = p.radius + 400e3, vc = Math.sqrt(p.mu / r0);
  const res = runSimulation({ planet: p, launch: { altitude: 400e3, latitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: vc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, atmosphere_enabled: false, revolutions: 1, method: 'all', n_samples: 700 });
  assert.equal(res.status, 'orbiting');
  assert.ok(res.diagnostics.energy_relative_max_deviation < 1e-7, 'energy drift ' + res.diagnostics.energy_relative_max_deviation);
  assert.ok(res.diagnostics.h_vector_relative_max_deviation < 1e-7, 'h drift ' + res.diagnostics.h_vector_relative_max_deviation);
  const c = res.comparisons;
  assert.ok(c.kepler_vs_rk45.position_max_abs_diff_m < 0.5, 'kepler diff ' + c.kepler_vs_rk45.position_max_abs_diff_m);
  assert.ok(c.rk4_vs_rk45.position_max_abs_diff_m < 50);
  assert.ok(res.multi_revolution.periapsis_passage_times_s.length >= 1);
});

test('Simülasyon: eliptik 8200 m/s yatay (örnek 02)', () => {
  const p = earthSphere(); const r0 = p.radius + 400e3;
  const res = runSimulation({ planet: p, launch: { altitude: 400e3, latitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: 8200, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, atmosphere_enabled: false, revolutions: 2, method: 'rk45', n_samples: 800 });
  approx(res.initial_elements.e, 0.14220154, 1e-6, 'e');
  approx(res.initial_elements.ra / 1000, 9015.925, 0.02, 'ra');
  approx(res.multi_revolution.period_s / 60, 116.322, 0.01, 'period');
  assert.equal(res.status, 'orbiting');
});

test('Kaçış tanımları ayrı: enerji eşiği ve SOI', () => {
  const p = earthSphere(); const r0 = p.radius + 400e3; const vesc = Math.sqrt(2 * p.mu / r0);
  const res = runSimulation({ planet: p, launch: { altitude: 400e3, azimuth_deg: 0, elevation_deg: 0, speed: 1.1 * vesc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, duration_s: 40000, stop_radius: 8e7, soi_radius: 4e7, method: 'rk45', n_samples: 800 });
  assert.equal(res.status, 'escaped');
  assert.equal(res.escape_definitions.energy_threshold.reached, true);
  assert.equal(res.escape_definitions.energy_threshold.time_s, 0);
  assert.equal(res.escape_definitions.soi.crossed, true);
  approx(res.escape_definitions.soi.time_s, 5294.43, 1.0, 'SOI time');
  assert.equal(res.events.end_reason, 'stop_radius');
  // Bağlı ama geniş elips SOI geçerse status escaped olmamalı
  const res2 = runSimulation({ planet: p, launch: { altitude: 400e3, azimuth_deg: 0, elevation_deg: 0, speed: 0.999 * vesc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, duration_s: 40000, soi_radius: 2e7, method: 'rk45', n_samples: 600 });
  assert.equal(res2.status, 'orbiting');
  assert.equal(res2.escape_definitions.energy_threshold.reached, false);
  assert.equal(res2.escape_definitions.soi.crossed, true);
});

test('Sekme: e_n=0.5, 10 m düşüş → 9 sekme ve durma', () => {
  const p = earthSphere();
  const res = runSimulation({ planet: p, launch: { altitude: 10, azimuth_deg: 0, elevation_deg: 0, speed: 0 }, obj: { mass: 1, radius: 0 }, bounce: true, restitution: 0.5, duration_s: 30, method: 'rk45', n_samples: 600 });
  assert.equal(res.status, 'rest');
  assert.ok(res.events.bounce_count >= 5);
  const b0 = res.events.bounces[0];
  approx(b0.vn_after, -0.5 * b0.vn_before, 1e-9, 'vn ratio');
  approx(b0.time_s, Math.sqrt(2 * 10 / p.g), 0.05, 'first impact time');
  // e_n = 0 → ilk çarpmada durur
  const r0 = runSimulation({ planet: p, launch: { altitude: 5, azimuth_deg: 0, elevation_deg: 0, speed: 0 }, obj: { mass: 1, radius: 0 }, bounce: true, restitution: 0, duration_s: 10, method: 'rk45' });
  assert.equal(r0.status, 'rest');
  assert.equal(r0.events.bounce_count, 1);
});

test('İtki: impuls ve sürekli roket', () => {
  const p = earthSphere(); const r0 = p.radius + 400e3, vc = Math.sqrt(p.mu / r0);
  const imp = runSimulation({ planet: p, launch: { altitude: 400e3, azimuth_deg: 0, elevation_deg: 0, speed: vc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, thrust: { mode: 'impulse', delta_v: 1000, direction: 'prograde' }, atmosphere_enabled: false, revolutions: 0.15, method: 'rk45' });
  approx(imp.initial_elements.rp, r0, 0.01, 'rp');
  assert.ok(imp.initial_elements.ra > r0 + 1e6);
  const th = { mode: 'constant', thrust_N: 10, isp_s: 300, propellant_mass_kg: 0.5, direction: 'prograde' };
  const tb = 0.5 / (10 / (300 * 9.80665));
  const res = runSimulation({ planet: p, launch: { altitude: 400e3, azimuth_deg: 0, elevation_deg: 0, speed: vc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, thrust: th, atmosphere_enabled: false, duration_s: 2 * tb, method: 'rk45' });
  approx(res.config_summary.thrust.burn_duration_s, tb, 1e-9, 'burn');
  approx(res.config_summary.thrust.ideal_delta_v_rocket_eq_m_s, 1192.8763, 1e-4, 'ideal dv');
  const dvNum = res.samples.speed[res.samples.speed.length - 1] - res.samples.speed[0];
  assert.ok(dvNum > 1100 && dvNum < 1200);
});

test('Atmosfer sürüklemesi Python ile uyumlu', () => {
  const pl = Planet.fromPresetData(PRESETS.earth, { rotation_mode: 'static', atmosphere: { enabled: true } });
  const common = { planet: pl, launch: { altitude: 1000, latitude_deg: 0, azimuth_deg: 0, elevation_deg: 45, speed: 300, speed_frame: 'inertial' }, obj: { mass: 0.43, radius: 0.11, drag_coefficient: 0.47 }, duration_s: 100, method: 'rk45' };
  const a = runSimulation({ ...common, atmosphere_enabled: false });
  const b = runSimulation({ ...common, atmosphere_enabled: true });
  approx(a.events.impact_time_s, 47.5571189, 0.02, 'no-drag impact');
  approx(b.events.impact_time_s, 57.1114504, 0.05, 'drag impact');
  assert.ok(b.samples.energy[b.samples.energy.length - 1] < a.samples.energy[a.samples.energy.length - 1]);
});

test('J2 (oblate Dünya): düğüm presesyonu ve korunumlar', () => {
  const earth = Planet.fromPresetData(PRESETS.earth);
  const az = Math.asin(Math.cos(51.6 * DEG)) / DEG;
  const r0 = earth.equatorialRadius + 400e3, v = Math.sqrt(earth.mu / r0);
  const res = runSimulation({ planet: earth, launch: { altitude: 400e3, latitude_deg: 0, azimuth_deg: az, elevation_deg: 0, speed: v, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, use_j2: true, atmosphere_enabled: false, revolutions: 20, method: 'rk45', n_samples: 2000 });
  const el0 = res.initial_elements, elf = res.final_elements;
  const dNum = ((elf.raan - el0.raan + Math.PI) % TWO_PI + TWO_PI) % TWO_PI - Math.PI;
  const n = TWO_PI / el0.period, p = el0.a * (1 - el0.e ** 2), Re = earth.equatorialRadius;
  const t = res.samples.t[res.samples.t.length - 1];
  const dTh = -1.5 * n * earth.j2Value * (Re / p) ** 2 * Math.cos(51.6 * DEG) * t;
  assert.ok(Math.abs(dNum - dTh) / Math.abs(dTh) < 0.05, `dOmega num ${dNum} th ${dTh}`);
  assert.ok(res.diagnostics.energy_relative_max_deviation < 1e-7);
  assert.ok(Math.abs(res.diagnostics.hz_relative_max_deviation) < 1e-7);
  assert.ok(res.diagnostics.h_vector_relative_max_deviation > 1e-4);
  // etkin g
  approx(earth.surfaceGravityEffective(0), 9.780284, 1e-4);
  approx(earth.surfaceGravityEffective(90), 9.832069, 1e-4);
});

test('Hill/Laplace ve küçük gezengenek fiziği', () => {
  const rh = hillRadius(AU, EARTH_MU / G, SUN_MASS), rl = laplaceSoi(AU, EARTH_MU / G, SUN_MASS);
  approx(rh / 1.49656e9, 1, 0.01, 'Hill');
  approx(rl / 9.2465e8, 1, 0.02, 'Laplace');
  const sm = Planet.fromPresetData(PRESETS.gezengenek_1km_kaya);
  approx(sm.g, (4 / 3) * Math.PI * G * 2700 * 1000, 1e-12, 'small g');
  approx(sm.escapeSpeed(sm.radius ? [sm.radius, 0, 0] : [1, 0, 0]), Math.sqrt(2 * G * sm.mass / sm.radius), 1e-6, 'small vesc');
  const rhoNeed = 3 * 9.80665 / (4 * Math.PI * G * 1);
  approx(rhoNeed / 3.508e10, 1, 0.01, 'rho for 1g at 1m');
});
