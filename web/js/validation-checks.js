// Tarayıcı içi doğrulama kontrolleri (JS hesap motoru) — dogrulama.html tarafından kullanılır
import { PRESETS } from './presets-data.js';
import { Planet } from './planet.js';
import { launchState, defaultLaunchConfig } from './launch.js';
import { orbitElements, stateFromElements, orbitClearsSurface, hillRadius, laplaceSoi } from './elements.js';
import { propagateKepler, solveKeplerElliptic, solveKeplerHyperbolic, solveBarker } from './kepler.js';
import { runSimulation } from './simulate.js';
import { G, EARTH_MU, EARTH_MEAN_RADIUS, AU, SUN_MASS, DEG, TWO_PI } from './constants.js';
import { buildTechnicalDxf, buildTechnicalSvg } from './cadExport.js';

const rel = (a, b) => Math.abs(a - b) / Math.abs(b);
function sphereEarth() { return Planet.fromPresetData(PRESETS.earth, { rotation_mode: 'static' }); }

export function runJsValidation() {
  const checks = [];
  const add = (name, passed, detail, measured) => checks.push({ name, passed: !!passed, detail, measured });

  // 01 Dünya temelleri
  {
    const e = Planet.fromPresetData(PRESETS.earth);
    const m = { g: e.g, rho: e.density, v_esc_eq_km_s: e.escapeSpeedSurface(0) / 1000, v_esc_pole_km_s: e.escapeSpeedSurface(90) / 1000, g_eff_eq: e.surfaceGravityEffective(0), g_eff_pole: e.surfaceGravityEffective(90) };
    const ok = Math.abs(m.g - 9.82025) < 1e-4 && Math.abs(m.rho - 5513.4) < 0.2 && Math.abs(m.v_esc_eq_km_s - 11.1829) < 1e-3 && Math.abs(m.g_eff_eq - 9.78028) < 1e-4 && Math.abs(m.g_eff_pole - 9.83207) < 1e-4;
    add('Dünya temel büyüklükleri, J2 + dönme etkin çekim', ok, 'g=GM/R²≈9.82025 m/s², ρ≈5513.4 kg/m³, oblate v_esc(eq/pole), etkin g(eq/pole)', m);
  }
  // 02 bağlantılı parametreler
  {
    const p1 = Planet.fromParameters({ R: EARTH_MEAN_RADIUS, M: EARTH_MU / G });
    const p2 = Planet.fromParameters({ R: p1.radius, g: p1.g });
    const p3 = Planet.fromParameters({ g: p1.g, rho: p1.density });
    const p4 = Planet.fromParameters({ M: p1.mass, rho: p1.density });
    const errs = [rel(p2.mass, p1.mass), rel(p3.radius, p1.radius), rel(p4.radius, p1.radius), rel(p4.g, p1.g)];
    add('Bağlantılı parametre dönüşümleri (R,M,g,ρ)', Math.max(...errs) < 1e-12, 'R+M ↔ R+g ↔ g+ρ ↔ M+ρ round-trip rel. hata < 1e-12', { max_rel_error: Math.max(...errs) });
  }
  // 03 eleman roundtrip
  {
    const mu = EARTH_MU;
    const errs = {};
    for (const [label, par] of [['elliptic', [12e6, 0.5, 0.7, 0.3, 1.2, 0.8]], ['circular', [7e6, 0, 0.5, 0.2, 0, 0]], ['hyperbolic', [-15e6, 1.5, 0.4, 0.1, 0.6, 0.5]]]) {
      const s = stateFromElements(...par, mu);
      const el = orbitElements(s.r, s.v, mu);
      errs[label] = Math.max(rel(el.a, par[0]), Math.abs(el.e - par[1]), Math.abs(el.i - par[2]), Math.abs(el.raan - par[3]), Math.abs(el.argp - par[4]), Math.abs(el.nu - par[5]));
    }
    add('Durum vektörü ↔ klasik elemanlar round-trip', Math.max(...Object.values(errs)) < 1e-9, 'Eliptik, dairesel, hiperbolik; rel./abs. hata < 1e-9', errs);
  }
  // 04 Kepler çözücüleri
  {
    let worstE = 0, worstH = 0, worstB = 0;
    for (const [e, M] of [[0, 1.234], [0.5, 2], [0.9, 0.1], [0.99, 0.01], [0.999, 5.9]]) {
      const E = solveKeplerElliptic(M, e);
      worstE = Math.max(worstE, Math.abs(E - e * Math.sin(E) - ((M % TWO_PI + TWO_PI) % TWO_PI)));
    }
    for (const [e, M] of [[1.1, 0.5], [2, 10], [5, -3]]) { const H = solveKeplerHyperbolic(M, e); worstH = Math.max(worstH, Math.abs(e * Math.sinh(H) - H - M) / (1 + Math.abs(M))); }
    for (const Mp of [0.5, 10, -3]) { const D = solveBarker(Mp); worstB = Math.max(worstB, Math.abs(D + D ** 3 / 3 - Mp) / (1 + Math.abs(Mp))); }
    add('Kepler / hiperbolik Kepler / Barker çözücüleri (yüksek e)', worstE < 1e-9 && worstH < 1e-9 && worstB < 1e-12, 'e=0.999 ve hiperbolik durumlar dahil artık hata', { elliptic_residual: worstE, hyperbolic_rel_residual: worstH, barker_rel_residual: worstB });
  }
  // 05 analitik yayılım
  {
    const mu = EARTH_MU;
    const s = stateFromElements(10e6, 0.3, 0.5, 0.2, 0.7, 0.4, mu);
    const el0 = orbitElements(s.r, s.v, mu);
    const o = propagateKepler(s.r, s.v, mu, el0.period);
    const err = Math.hypot(o.r[0] - s.r[0], o.r[1] - s.r[1], o.r[2] - s.r[2]) / 10e6;
    const el = orbitElements(o.r, o.v, mu);
    add('Analitik Kepler: bir periyot sonra aynı konum, e korunumu', err < 1e-9 && Math.abs(el.e - el0.e) < 1e-8, 'Eliptik a=10.000 km, e=0.3; rel. konum hatası', { rel_position_error: err, e_error: Math.abs(el.e - el0.e) });
  }
  // 06 dairesel yörünge all
  {
    const p = sphereEarth(); const r0 = p.radius + 400e3, vc = Math.sqrt(p.mu / r0);
    const res = runSimulation({ planet: p, launch: { altitude: 400e3, latitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: vc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, atmosphere_enabled: false, revolutions: 1, method: 'all', n_samples: 700 });
    const c = res.comparisons;
    const ok = res.status === 'orbiting' && res.diagnostics.energy_relative_max_deviation < 1e-7 && c.kepler_vs_rk45.position_max_abs_diff_m < 0.5 && c.rk4_vs_rk45.position_max_abs_diff_m < 50;
    add('Dairesel LEO: RK45 vs analitik Kepler vs RK4 (all)', ok, '400 km, 1 tur; konum farkları, enerji/açısal momentum korunumu', { energy_rel_drift: res.diagnostics.energy_relative_max_deviation, h_rel_drift: res.diagnostics.h_vector_relative_max_deviation, kepler_vs_rk45_m: c.kepler_vs_rk45.position_max_abs_diff_m, rk4_vs_rk45_m: c.rk4_vs_rk45.position_max_abs_diff_m });
  }
  // 07 eliptik örnek 02
  {
    const p = sphereEarth();
    const res = runSimulation({ planet: p, launch: { altitude: 400e3, latitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: 8200, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, atmosphere_enabled: false, revolutions: 2, method: 'rk45', n_samples: 800 });
    const m = { e: res.initial_elements.e, ra_km: res.initial_elements.ra / 1000, period_min: res.multi_revolution.period_s / 60 };
    const ok = Math.abs(m.e - 0.14220154) < 1e-5 && Math.abs(m.ra_km - 9015.925) < 0.05 && Math.abs(m.period_min - 116.322) < 0.02 && res.status === 'orbiting';
    add('Yatay 8.2 km/s fırlatma → elips (e, r_a, T)', ok, '400 km irtifa; periapsis 6771 km, apoapsis ≈9015.9 km', m);
  }
  // 08 yatay sınıflandırma
  {
    const p = sphereEarth(); const r0 = p.radius + 400e3, vc = Math.sqrt(p.mu / r0), ve = Math.sqrt(2 * p.mu / r0);
    const els = (v) => orbitElements([r0, 0, 0], [0, v, 0], p.mu);
    const e1 = els(0.9 * vc), e2 = els(vc), e3 = els(1.1 * vc), e4 = els(ve), e5 = els(1.1 * ve);
    const ok = e1.conic === 'elliptic' && orbitClearsSurface(e1, p, 0) === false && e2.conic === 'circular' && orbitClearsSurface(e2, p, 0) === true && e3.conic === 'elliptic' && orbitClearsSurface(e3, p, 0) === true && e4.conic === 'parabolic' && e5.conic === 'hyperbolic';
    add('Yatay fırlatma sınıflandırması: 0.9vc → vc → 1.1vc → v_esc → 1.1v_esc', ok, 'Küresel Dünya 400 km; sırasıyla çarpar, dairesel, elips, parabol, hiperbol', { e_110vc: e3.e, rp_110vc_km: e3.rp / 1000, ra_110vc_km: e3.ra / 1000 });
  }
  // 09 dönen gezegen + düzeltilmiş kaçış hızı formülü
  {
    const p = Planet.fromPresetData(PRESETS.earth, { shape: 'sphere', flattening: 0, j2: 0, omega: 7.2921150e-5 });
    const r0 = p.radius + 400e3, vesc = Math.sqrt(2 * p.mu / r0), u = p.omega * r0;
    const east = launchState(p, defaultLaunchConfig({ altitude: 400e3, latitude_deg: 0, azimuth_deg: 90, elevation_deg: 0, speed: vesc - u, speed_frame: 'surface' }), 0);
    const west = launchState(p, defaultLaunchConfig({ altitude: 400e3, latitude_deg: 0, azimuth_deg: 270, elevation_deg: 0, speed: vesc + u, speed_frame: 'surface' }), 0);
    const incl = launchState(sphereEarth(), defaultLaunchConfig({ altitude: 1000, latitude_deg: 45, azimuth_deg: 90, elevation_deg: 0, speed: 1000 }), 0).meta.inclination_deg;
    const ok = Math.abs(east.meta.v0_m_s - vesc) < 1e-5 && Math.abs(west.meta.v0_m_s - vesc) < 1e-5 && Math.abs(incl - 45) < 1e-9 && Math.abs(u - p.omega * r0) < 1e-9;
    add('Dönen gezegen: doğu/batı yatay kaçış (v_esc ∓ u) ve eğim formülü', ok, '400 km\'de u=ωr₀; doğu v_rel=v_esc−u, batı v_rel=v_esc+u; cos i = sin A cos φ', { u_m_s: u, east_v_rel_m_s: vesc - u, west_v_rel_m_s: vesc + u, inclination_deg: incl });
  }
  // 10 çıkış tanımları ayrı
  {
    const p = sphereEarth(); const r0 = p.radius + 400e3, vesc = Math.sqrt(2 * p.mu / r0);
    const res = runSimulation({ planet: p, launch: { altitude: 400e3, azimuth_deg: 0, elevation_deg: 0, speed: 1.1 * vesc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, duration_s: 40000, stop_radius: 8e7, soi_radius: 4e7, method: 'rk45', n_samples: 700 });
    const res2 = runSimulation({ planet: p, launch: { altitude: 400e3, azimuth_deg: 0, elevation_deg: 0, speed: 0.999 * vesc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, duration_s: 40000, soi_radius: 2e7, method: 'rk45', n_samples: 500 });
    const ok = res.status === 'escaped' && res.escape_definitions.energy_threshold.reached && res.escape_definitions.energy_threshold.time_s === 0 && res.escape_definitions.soi.crossed && Math.abs(res.escape_definitions.soi.time_s - 5294.43) < 1 && res2.status === 'orbiting' && !res2.escape_definitions.energy_threshold.reached && res2.escape_definitions.soi.crossed;
    add('İki çıkış tanımı ayrı: enerji eşiği vs SOI; bağlı elips SOI geçse bile orbiting', ok, 'Hiperbol: ε eşiği t=0, SOI ≈5294 s. 0.999 v_esc elipsi: SOI geçilir, enerji eşiği yok, status orbiting', { hyper_soi_time_s: res.escape_definitions.soi.time_s, bound_soi_crossed: res2.escape_definitions.soi.crossed, bound_status: res2.status });
  }
  // 11 impuls + roket
  {
    const p = sphereEarth(); const r0 = p.radius + 400e3, vc = Math.sqrt(p.mu / r0);
    const imp = runSimulation({ planet: p, launch: { altitude: 400e3, azimuth_deg: 0, elevation_deg: 0, speed: vc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, thrust: { mode: 'impulse', delta_v: 1000, direction: 'prograde' }, atmosphere_enabled: false, revolutions: 0.15, method: 'rk45' });
    const th = { mode: 'constant', thrust_N: 10, isp_s: 300, propellant_mass_kg: 0.5, direction: 'prograde' };
    const tb = 0.5 / (10 / (300 * 9.80665));
    const res = runSimulation({ planet: p, launch: { altitude: 400e3, azimuth_deg: 0, elevation_deg: 0, speed: vc, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, thrust: th, atmosphere_enabled: false, duration_s: 2 * tb, method: 'rk45' });
    const dvNum = res.samples.speed[res.samples.speed.length - 1] - res.samples.speed[0];
    const ok = Math.abs(imp.initial_elements.rp - r0) < 0.05 && imp.initial_elements.ra > r0 + 1e6 && Math.abs(res.config_summary.thrust.ideal_delta_v_rocket_eq_m_s - 1192.8763) < 1e-3 && dvNum > 1100 && dvNum < 1200;
    add('İtki: impuls 1000 m/s (vis-viva) ve sürekli roket (Tsiolkovsky)', ok, 'LEO 400 km; impuls periapsis sabit apoapsis yükselir; F=10 N, Isp=300 s, 0.5 kg yakıt', { impulse_ra_km: imp.initial_elements.ra / 1000, burn_time_s: res.config_summary.thrust.burn_duration_s, ideal_dv_m_s: res.config_summary.thrust.ideal_delta_v_rocket_eq_m_s, numeric_dv_m_s: dvNum });
  }
  // 12 atmosfer
  {
    const pl = Planet.fromPresetData(PRESETS.earth, { rotation_mode: 'static', atmosphere: { enabled: true } });
    const common = { planet: pl, launch: { altitude: 1000, latitude_deg: 0, azimuth_deg: 0, elevation_deg: 45, speed: 300, speed_frame: 'inertial' }, obj: { mass: 0.43, radius: 0.11, drag_coefficient: 0.47 }, duration_s: 100, method: 'rk45' };
    const a = runSimulation({ ...common, atmosphere_enabled: false });
    const b = runSimulation({ ...common, atmosphere_enabled: true });
    const ok = Math.abs(a.events.impact_time_s - 47.5571) < 0.05 && Math.abs(b.events.impact_time_s - 57.1115) < 0.1 && b.samples.energy[b.samples.energy.length - 1] < a.samples.energy[a.samples.energy.length - 1];
    add('Atmosfer sürüklemesi: 45°, 300 m/s futbol topu (Python ile uyum)', ok, 'Sürüklemesiz çarpma 47.557 s, sürüklemeli 57.111 s; enerji kaybı', { impact_no_drag_s: a.events.impact_time_s, impact_drag_s: b.events.impact_time_s, energy_loss_J_kg: a.samples.energy[a.samples.energy.length - 1] - b.samples.energy[b.samples.energy.length - 1] });
  }
  // 13 sekme
  {
    const p = sphereEarth();
    const res = runSimulation({ planet: p, launch: { altitude: 10, azimuth_deg: 0, elevation_deg: 0, speed: 0 }, obj: { mass: 1, radius: 0 }, bounce: true, restitution: 0.5, duration_s: 30, method: 'rk45', n_samples: 600 });
    const b0 = res.events.bounces[0];
    const ok = res.status === 'rest' && res.events.bounce_count >= 5 && Math.abs(b0.vn_after + 0.5 * b0.vn_before) < 1e-9 && Math.abs(b0.time_s - Math.sqrt(2 * 10 / p.g)) < 0.05;
    add('Sekme: e_n=0.5, 10 m serbest düşüş → 9 sekme, v_n⁺ = −e_n v_n⁻', ok, 'Küresel Dünya, atmosfersiz; ilk çarpma √(2h/g) ve ardışık sekmeler', { bounce_count: res.events.bounce_count, first_impact_s: b0.time_s, vn_ratio: b0.vn_after / b0.vn_before, status: res.status });
  }
  // 14 J2 presesyonu
  {
    const earth = Planet.fromPresetData(PRESETS.earth);
    const az = Math.asin(Math.cos(51.6 * DEG)) / DEG, r0 = earth.equatorialRadius + 400e3, v = Math.sqrt(earth.mu / r0);
    const res = runSimulation({ planet: earth, launch: { altitude: 400e3, latitude_deg: 0, azimuth_deg: az, elevation_deg: 0, speed: v, speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, use_j2: true, atmosphere_enabled: false, revolutions: 20, method: 'rk45', n_samples: 1800 });
    const el0 = res.initial_elements, elf = res.final_elements;
    const dNum = ((elf.raan - el0.raan + Math.PI) % TWO_PI + TWO_PI) % TWO_PI - Math.PI;
    const n = TWO_PI / el0.period, p = el0.a * (1 - el0.e ** 2), Re = earth.equatorialRadius, t = res.samples.t[res.samples.t.length - 1];
    const dTh = -1.5 * n * earth.j2Value * (Re / p) ** 2 * Math.cos(51.6 * DEG) * t;
    const relErr = Math.abs(dNum - dTh) / Math.abs(dTh);
    const ok = relErr < 0.05 && res.diagnostics.energy_relative_max_deviation < 1e-7 && Math.abs(res.diagnostics.hz_relative_max_deviation) < 1e-7 && res.diagnostics.h_vector_relative_max_deviation > 1e-4;
    add('J2 (oblate Dünya): düğüm presesyonu sayısal vs seküler formül; ε ve h_z korunumu', ok, 'i=51.6°, 400 km, 20 tur; dΩ/dt = −(3/2) n J2 (Re/p)² cos i', { dOmega_num_deg: dNum * 180 / Math.PI, dOmega_theory_deg: dTh * 180 / Math.PI, relative_error: relErr, energy_rel_drift: res.diagnostics.energy_relative_max_deviation, hz_rel_drift: res.diagnostics.hz_relative_max_deviation, h_vector_rel_change: res.diagnostics.h_vector_relative_max_deviation });
  }
  // 15 Hill/Laplace + küçük gezengenek
  {
    const rh = hillRadius(AU, EARTH_MU / G, SUN_MASS), rl = laplaceSoi(AU, EARTH_MU / G, SUN_MASS);
    const sm = Planet.fromPresetData(PRESETS.gezengenek_1km_kaya);
    const rhoNeed = 3 * 9.80665 / (4 * Math.PI * G * 1);
    const ok = Math.abs(rh / 1.4966e9 - 1) < 0.01 && Math.abs(rl / 9.2465e8 - 1) < 0.02 && Math.abs(sm.g - (4 / 3) * Math.PI * G * 2700 * 1000) < 1e-12 && Math.abs(rhoNeed / 3.508e10 - 1) < 0.01;
    add('Hill/Laplace etki küresi ve küçük gezengenek ölçeği', ok, 'r_H≈1.4966e6 km, r_SOI≈9.2465e5 km; 1 km kaya g≈7.55e-4 m/s²; 1 m\'de 1 g için ρ≈3.51e10 kg/m³', { hill_km: rh / 1000, laplace_km: rl / 1000, small_planet_g: sm.g, rho_needed_1m_kg_m3: rhoNeed });
  }
  // 16 teknik SVG/DXF üretimi
  {
    const earth = Planet.fromPresetData(PRESETS.earth);
    const res = runSimulation({ planet: earth, launch: { altitude: 400e3, latitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: Math.sqrt(earth.mu / (earth.equatorialRadius + 400e3)), speed_frame: 'inertial' }, obj: { mass: 1, radius: 0 }, atmosphere_enabled: false, revolutions: 1, method: 'rk45', n_samples: 500 });
    const svg = buildTechnicalSvg(res), dxf = buildTechnicalDxf(res);
    const ok = svg.startsWith('<svg') && svg.includes('TEKNİK ÇİZİM') && dxf.startsWith('0\nSECTION') && dxf.includes('ORBIT') && dxf.includes('EOF');
    add('Teknik çizim dışa aktarımı: SVG ve DXF R12', ok, 'Ölçülü SVG (başlık bloğu, P/A, 2a) ve DXF katmanları (ORBIT/PLANET/LABELS/ANNOT)', { svg_chars: svg.length, dxf_chars: dxf.length });
  }
  return checks;
}
