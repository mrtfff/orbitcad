// Senaryolar, gezegen tanımlayıcıları, JSON içe/dışa aktarma
import { PRESETS } from './presets-data.js';
import { Planet, defaultAtmosphere } from './planet.js';
import { G, DEG, TWO_PI, rotationRateFromPeriod } from './constants.js';

const LINK_KEYS = { R_m: 'R', M_kg: 'M', g_m_s2: 'g', rho_kg_m3: 'rho' };

/** UI/JSON gezegen tanımlayıcısından Planet üretir.
 *  {preset:'earth', ...overrides} veya {name, R_m, M_kg, rotation_mode, shape, flattening, j2, omega_rad_s, rotation_period_h, retrograde, atmosphere:{...}, soi_radius_m, hill_radius_ref_m}
 */
export function buildPlanet(desc) {
  const d = { ...desc };
  const linked = {};
  for (const [src, dst] of Object.entries(LINK_KEYS)) {
    if (d[src] !== undefined && d[src] !== null && d[src] !== '') {
      linked[dst] = Number(d[src]);
      delete d[src];
    }
  }
  const overrides = {};
  const passthrough = ['name', 'description', 'rotation_mode', 'rotation_period_h', 'retrograde', 'omega_rad_s', 'shape', 'flattening', 'j2', 'atmosphere'];
  for (const k of passthrough) if (d[k] !== undefined) overrides[k] = d[k];
  if (Object.keys(linked).length > 0) {
    if (Object.keys(linked).length !== 2) throw new Error('R_m, M_kg, g_m_s2, rho_kg_m3 değerlerinden tam olarak ikisi verilmeli');
    overrides.linked = linked;
  }
  if (d.soi_radius_m !== undefined) overrides.soi_radius = d.soi_radius_m;
  if (d.hill_radius_ref_m !== undefined) overrides.hill_radius_ref = d.hill_radius_ref_m;

  let baseData;
  if (d.preset) {
    const base = PRESETS[String(d.preset).toLowerCase()];
    if (!base) throw new Error('Bilinmeyen preset: ' + d.preset);
    baseData = base;
    if (overrides.omega_rad_s !== undefined) { overrides.omega = Number(overrides.omega_rad_s); delete overrides.omega_rad_s; }
    if (overrides.atmosphere) {
      const a = overrides.atmosphere;
      const norm = { ...a };
      if (norm.rho0_kg_m3 !== undefined) { norm.rho0 = norm.rho0_kg_m3; delete norm.rho0_kg_m3; }
      if (norm.scale_height_m !== undefined) { norm.scale_height = norm.scale_height_m; delete norm.scale_height_m; }
      if (norm.top_altitude_m !== undefined) { norm.top_altitude = norm.top_altitude_m; delete norm.top_altitude_m; }
      overrides.atmosphere = norm;
    }
    return Planet.fromPresetData(baseData, overrides);
  }

  // Özel gezegen: bağlantılı parametrelerden base kur, sonra mod/atmosfer uygula
  if (Object.keys(linked).length !== 2) throw new Error('Özel gezegen için R_m, M_kg, g_m_s2, rho_kg_m3 değerlerinden tam olarak ikisi gerekli');
  let omega = overrides.omega_rad_s !== undefined ? Number(overrides.omega_rad_s) : 0;
  if (overrides.omega_rad_s !== undefined) delete overrides.omega_rad_s;
  if (overrides.rotation_period_h !== undefined && overrides.rotation_period_h !== null) {
    const per = Number(overrides.rotation_period_h);
    const sign = overrides.retrograde || per < 0 ? -1 : 1;
    omega = sign * rotationRateFromPeriod(Math.abs(per) * 3600);
    delete overrides.rotation_period_h;
  }
  const atm = defaultAtmosphere({
    ...(overrides.atmosphere || {}),
    ...(overrides.atmosphere && overrides.atmosphere.enabled === undefined ? { enabled: !!overrides.atmosphere.enabled } : {}),
  });
  const base = Planet.fromParameters({
    ...linked, name: overrides.name || 'Özel Gezegen', omega,
    shape: overrides.shape || 'sphere', flattening: overrides.flattening || 0, j2: overrides.j2 ?? null,
    atmosphere: atm, soi_radius: overrides.soi_radius ?? null, hill_radius_ref: overrides.hill_radius_ref ?? null,
    description: overrides.description || 'Kullanıcı tanımlı gezegen',
  });
  // rotation_mode varsa fromPresetData ile uygula
  const customData = {
    name: base.name, mass: base.mass, radius: base.radius, omega: base.omega, shape: base.shape,
    flattening: base.flattening, j2: base.j2, atmosphere: { ...base.atmosphere },
    soi_radius: base.soi_radius, hill_radius_ref: base.hill_radius_ref, description: base.description,
  };
  if (overrides.rotation_mode) {
    const p2 = Planet.fromPresetData(customData, { rotation_mode: overrides.rotation_mode, rotation_period_h: overrides.rotation_period_h, retrograde: overrides.retrograde, j2: overrides.j2 });
    return p2;
  }
  return base;
}

/** Planet nesnesinden JSON/UI tanımlayıcısı üretir (senaryo kaydı için). */
export function planetDescriptorFromPlanet(p) {
  let rotationMode = p.rotationMode;
  const d = {
    name: p.name, R_m: p.radius, M_kg: p.mass,
    omega_rad_s: p.omega, shape: p.shape, flattening: p.flattening, j2: p.j2Value,
    atmosphere: { ...p.atmosphere }, soi_radius_m: p.soi_radius, hill_radius_ref_m: p.hill_radius_ref,
    description: p.description,
  };
  if (rotationMode === 'oblate_static') { d.rotation_mode = 'oblate_static'; d.omega_rad_s = 0; }
  else if (rotationMode === 'static') { d.shape = 'sphere'; d.flattening = 0; d.j2 = 0; }
  return d;
}

// ---------------------------------------------------------------------------
// Örnek senaryolar (Python arac/ornekler/01..10 portu + ek örnekler)
// ---------------------------------------------------------------------------
function presetBase(key, extra = {}) {
  const p = PRESETS[key];
  return { preset: key, ...extra };
}
function nodePlanet(key, over = {}) {
  return buildPlanet({ preset: key, ...over });
}
function circularSpeedAt(planetKey, altitudeM, over = {}) {
  const p = nodePlanet(planetKey, over);
  return Math.sqrt(p.mu / (p.radius + altitudeM));
}
function escapeSpeedAt(planetKey, altitudeM, over = {}) {
  const p = nodePlanet(planetKey, over);
  return Math.sqrt(2 * p.mu / (p.radius + altitudeM));
}

export function getExamples() {
  const earthStatic = { rotation_mode: 'static', atmosphere: { enabled: false } };
  const vc400 = circularSpeedAt('earth', 400e3, earthStatic);
  const ve400 = escapeSpeedAt('earth', 400e3, earthStatic);
  const moonVc = circularSpeedAt('moon', 100e3);
  const smallVc = circularSpeedAt('gezengenek_1km_kaya', 10);
  const earth = nodePlanet('earth');
  const rGeo = earth.mu / earth.omega ** 2;
  const vGeo = Math.sqrt(earth.mu / (earth.equatorialRadius + 400e3));
  const az51 = Math.asin(Math.cos(51.6 * DEG)) / DEG;

  const ex = [
    {
      id: '01-dunya-400km-dairesel', name: 'Dünya • 400 km dairesel LEO', group: 'Dünya',
      desc: 'Sabit küre Dünya, 400 km irtifada dairesel yörünge; RK45 + RK4 + Kepler karşılaştırması.',
      config: {
        planet: presetBase('earth', earthStatic),
        launch: { altitude: 400e3, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: vc400, speed_frame: 'inertial' },
        obj: { name: 'Nokta test nesnesi', mass: 1, radius: 0, drag_coefficient: 0.47 },
        atmosphere_enabled: false, revolutions: 2, method: 'all', n_samples: 1200,
      },
    },
    {
      id: '02-dunya-yatay-firlatma-eliptik', name: 'Dünya • 8.2 km/s yatay → elips', group: 'Dünya',
      desc: '400 km\'den yatay 8.2 km/s: periapsis 6771 km, apoapsis 9016 km, e≈0.142.',
      config: {
        planet: presetBase('earth', earthStatic),
        launch: { altitude: 400e3, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: 8200, speed_frame: 'inertial' },
        obj: { name: 'Nokta test nesnesi', mass: 1, radius: 0, drag_coefficient: 0.47 },
        atmosphere_enabled: false, revolutions: 2, method: 'all', n_samples: 1200,
      },
    },
    {
      id: '03-dunya-kacis-hiperbolik', name: 'Dünya • 11.5 km/s → hiperbolik kaçış', group: 'Dünya',
      desc: 'Enerji eşiği t=0, SOI 40.000 km\'de ~5294 s\'de geçilir; durdurma 80.000 km.',
      config: {
        planet: presetBase('earth', earthStatic),
        launch: { altitude: 400e3, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: 11500, speed_frame: 'inertial' },
        obj: { name: 'Nokta test nesnesi', mass: 1, radius: 0, drag_coefficient: 0.47 },
        atmosphere_enabled: false, stop_radius: 80e6, soi_radius: 40e6, method: 'rk45', n_samples: 1400,
      },
    },
    {
      id: '04-dunya-atmosfer-sekme', name: 'Dünya • futbol topu düşüşü + sekme + sürükleme', group: 'Dünya',
      desc: 'Dönen oblate Dünya, 10 m\'den futbol topu; sürükleme + 10 sekme, rest.',
      config: {
        planet: presetBase('earth', { atmosphere: { enabled: true } }),
        launch: { altitude: 10, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 90, elevation_deg: 0, speed: 0, speed_frame: 'surface' },
        obj: { name: 'Futbol topu', mass: 0.43, radius: 0.11, drag_coefficient: 0.47 },
        atmosphere_enabled: true, bounce: true, restitution: 0.55, friction: 0.3, duration_s: 25, method: 'rk45', n_samples: 1200,
      },
    },
    {
      id: '05-dunya-roket-surekli-itki', name: 'Dünya • sürekli itki (10 N roket)', group: 'Dünya',
      desc: 'LEO 400 km\'den 10 N, Isp 300 s, 1 kg yakıtlı roket; yörünge yükselir.',
      config: {
        planet: presetBase('earth', earthStatic),
        launch: { altitude: 400e3, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: vc400, speed_frame: 'inertial' },
        obj: { name: 'Roket (kuru kütle)', mass: 1, radius: 0, drag_coefficient: 0.47 },
        thrust: { mode: 'constant', thrust_N: 10, isp_s: 300, propellant_mass_kg: 1, direction: 'prograde' },
        atmosphere_enabled: false, duration_s: 600, method: 'rk45', n_samples: 1200,
      },
    },
    {
      id: '06-dunya-donen-oblate-j2', name: 'Dünya • dönen + basık (J2), 51.6°', group: 'Dünya',
      desc: '400 km, i=51.6°: düğüm presesyonu ~−5°/gün; enerji ve h_z korunur, h vektörü döner.',
      config: {
        planet: presetBase('earth', { atmosphere: { enabled: false } }),
        launch: { altitude: 400e3, latitude_deg: 0, longitude_deg: 0, azimuth_deg: az51, elevation_deg: 0, speed: vGeo, speed_frame: 'inertial' },
        obj: { name: 'Nokta test nesnesi', mass: 1, radius: 0, drag_coefficient: 0.47 },
        use_j2: true, atmosphere_enabled: false, revolutions: 10, method: 'rk45', n_samples: 2000,
      },
    },
    {
      id: '07-ay-100km-dairesel', name: 'Ay • 100 km dairesel', group: 'Diğer gezegenler',
      desc: 'Ay etrafında 100 km dairesel yörünge; Kepler + RK4 + RK45 karşılaştırması.',
      config: {
        planet: presetBase('moon', { atmosphere: { enabled: false } }),
        launch: { altitude: 100e3, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: moonVc, speed_frame: 'inertial' },
        obj: { name: 'Nokta test nesnesi', mass: 1, radius: 0, drag_coefficient: 0.47 },
        atmosphere_enabled: false, revolutions: 2, method: 'all', n_samples: 1200,
      },
    },
    {
      id: '08-gezengenek-1km-kaya', name: 'Küçük gezengenek • 1 km kaya', group: 'Küçük gezegenler',
      desc: 'R=1 km, ρ=2700 kg/m³; v_c≈0.869 m/s, v_esc≈1.229 m/s. 10 m irtifadan 1.05 v_c.',
      config: {
        planet: presetBase('gezengenek_1km_kaya'),
        launch: { altitude: 10, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 0, elevation_deg: 0, speed: 1.05 * smallVc, speed_frame: 'inertial' },
        obj: { name: 'Nokta test nesnesi', mass: 1, radius: 0, drag_coefficient: 0.47 },
        atmosphere_enabled: false, revolutions: 2, method: 'all', n_samples: 1200,
      },
    },
    {
      id: '09-dunya-egik-atis-suruklemeli', name: 'Dünya • 45° eğik atış, sürüklemeli', group: 'Dünya',
      desc: '1 km irtifa, 45°, 2.5 km/s, futbol topu; sürükleme ile yörünge yüzeye çarpar.',
      config: {
        planet: presetBase('earth', { rotation_mode: 'static', atmosphere: { enabled: true } }),
        launch: { altitude: 1000, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 90, elevation_deg: 45, speed: 2500, speed_frame: 'inertial' },
        obj: { name: 'Futbol topu', mass: 0.43, radius: 0.11, drag_coefficient: 0.47 },
        atmosphere_enabled: true, duration_s: 600, method: 'rk45', n_samples: 1200,
      },
    },
    {
      id: '10-dunya-donen-ekvator-dogus', name: 'Dünya • dönen gezegen, ekvatordan doğuya', group: 'Dünya',
      desc: 'Yüzeye göre 7.8 km/s doğuya: inertial 8.265 km/s → elips; dönme avantajı +465 m/s.',
      config: {
        planet: presetBase('earth', { atmosphere: { enabled: false } }),
        launch: { altitude: 0, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 90, elevation_deg: 0, speed: 7800, speed_frame: 'surface' },
        obj: { name: 'Futbol topu', mass: 0.43, radius: 0.11, drag_coefficient: 0.47 },
        atmosphere_enabled: false, revolutions: 1, method: 'rk45', n_samples: 1000,
      },
    },
    {
      id: '11-ahsa-bilye-kacis', name: 'Dünya • çelik bilye — düşük irtifa yörüngesi', group: 'Dünya',
      desc: '400 km\'de çelik bilye (ρ=7874 kg/m³, r=5 cm), dairesel hız; kütle/yoğunluk gösterimi.',
      config: {
        planet: presetBase('earth', earthStatic),
        launch: { altitude: 400e3, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 45, elevation_deg: 0, speed: vc400, speed_frame: 'inertial' },
        obj: { name: 'Çelik bilye', mass: 7874 * (4 / 3) * Math.PI * 0.05 ** 3, radius: 0.05, drag_coefficient: 0.47 },
        atmosphere_enabled: false, revolutions: 1, method: 'all', n_samples: 900,
      },
    },
    {
      id: '12-mars-yatay-firlatma', name: 'Mars • yatay fırlatma (vc+250 m/s)', group: 'Diğer gezegenler',
      desc: 'Mars\'tan yatay fırlatma: ince atmosfer, düşük çekim; elips yörünge.',
      config: {
        planet: presetBase('mars', { atmosphere: { enabled: false } }),
        launch: { altitude: 100e3, latitude_deg: 0, longitude_deg: 0, azimuth_deg: 90, elevation_deg: 0, speed: circularSpeedAt('mars', 100e3) + 250, speed_frame: 'inertial' },
        obj: { name: 'Futbol topu', mass: 0.43, radius: 0.11, drag_coefficient: 0.47 },
        atmosphere_enabled: false, revolutions: 1, method: 'all', n_samples: 900,
      },
    },
  ];
  return ex;
}

export function getExample(id) {
  return getExamples().find((e) => e.id === id) || null;
}

/** Basit doğrulama: senaryo nesnesini config'e çevirir (planet henüz Planet değilse kurar). */
export function materializeScenario(scenario) {
  const c = scenario.config || scenario;
  const planet = c.planet instanceof Planet ? c.planet : buildPlanet(c.planet);
  const cfg = { ...c, planet };
  delete cfg.planet_desc;
  return cfg;
}

export function scenarioToJSON(scenario) {
  const c = scenario.config || scenario;
  const planet = c.planet instanceof Planet ? planetDescriptorFromPlanet(c.planet) : c.planet;
  return { version: 1, name: scenario.name || 'Senaryo', description: scenario.desc || '', config: { ...c, planet } };
}
