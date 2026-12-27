// Simülasyon motoru (JS portu): RK45 adaptif (Dormand–Prince), RK4, analitik Kepler, 'all'
// Python simulate.py ile aynı olay/çıktı sözleşmesini hedefler.
import {
  add, sub, scale, dot, cross, norm, normalize, clamp, TWO_PI, vdist,
} from './constants.js';
import { orbitElements, orbitClearsSurface, stateFromElements } from './elements.js';
import { propagateKepler, timeToRadius } from './kepler.js';
import { launchState, defaultLaunchConfig } from './launch.js';
import {
  defaultObject, defaultThrust, currentMass, crossSectionArea, thrustBurnDuration, thrustMassFlow,
  thrustExhaustVelocity, thrustIdealDeltaV, directionVector, totalAcceleration,
} from './forces.js';

const CLEARANCE_EPS = 1e-6;

// ---------------------------------------------------------------------------
// Konfigürasyon normalizasyonu
// ---------------------------------------------------------------------------
export function normalizeSimConfig(raw) {
  const planet = raw.planet;
  if (!planet) throw new Error('planet gerekli');
  let method = raw.method || 'rk45';
  if (method === 'dop853') method = 'rk45';
  if (!['rk45', 'rk4', 'kepler', 'all'].includes(method)) throw new Error('method: rk45 | rk4 | kepler | all');
  const cfg = {
    planet,
    launch: defaultLaunchConfig(raw.launch || {}),
    obj: defaultObject(raw.obj || {}),
    thrust: raw.thrust ? defaultThrust(raw.thrust) : null,
    bounce: !!raw.bounce,
    restitution: raw.restitution === undefined || raw.restitution === null ? 0.5 : Number(raw.restitution),
    friction: raw.friction === undefined || raw.friction === null ? 0 : Number(raw.friction),
    atmosphere_enabled: raw.atmosphere_enabled === undefined ? null : raw.atmosphere_enabled,
    use_j2: raw.use_j2 === undefined ? null : raw.use_j2,
    soi_radius: raw.soi_radius === undefined ? null : raw.soi_radius,
    duration_s: raw.duration_s === undefined || raw.duration_s === null || raw.duration_s === '' ? null : Number(raw.duration_s),
    revolutions: raw.revolutions === undefined || raw.revolutions === null ? 3 : Number(raw.revolutions),
    stop_radius: raw.stop_radius === undefined || raw.stop_radius === null || raw.stop_radius === '' ? null : Number(raw.stop_radius),
    max_bounces: raw.max_bounces === undefined ? 50 : Number(raw.max_bounces),
    rest_tolerance: raw.rest_tolerance === undefined ? 0.05 : Number(raw.rest_tolerance),
    method,
    rtol: raw.rtol === undefined ? 1e-11 : Number(raw.rtol),
    atol_pos: raw.atol_pos === undefined ? 1e-6 : Number(raw.atol_pos),
    atol_vel: raw.atol_vel === undefined ? 1e-9 : Number(raw.atol_vel),
    max_step: raw.max_step === undefined || raw.max_step === null || raw.max_step === '' ? null : Number(raw.max_step),
    rk4_dt: raw.rk4_dt === undefined || raw.rk4_dt === null || raw.rk4_dt === '' ? null : Number(raw.rk4_dt),
    n_samples: raw.n_samples === undefined ? 1200 : Number(raw.n_samples),
  };
  if (!(cfg.restitution >= 0 && cfg.restitution <= 1)) throw new Error('restitution [0,1] aralığında olmalı');
  if (cfg.friction < 0) throw new Error('friction negatif olamaz');
  if (!(cfg.revolutions > 0)) throw new Error('revolutions pozitif olmalı');
  if (cfg.n_samples < 10) cfg.n_samples = 10;
  if (cfg.n_samples > 12000) cfg.n_samples = 12000;
  return cfg;
}

const atmoOn = (cfg) => {
  const flag = cfg.atmosphere_enabled === null ? cfg.planet.atmosphere.enabled : !!cfg.atmosphere_enabled;
  return !!(flag && cfg.planet.atmosphere.enabled);
};
const j2On = (cfg) => {
  const flag = cfg.use_j2 === null ? cfg.planet.isOblate : !!cfg.use_j2;
  return !!(flag && cfg.planet.isOblate && cfg.planet.j2Value !== 0);
};
const thrustContinuous = (cfg) => !!(cfg.thrust && cfg.thrust.mode === 'constant' && cfg.thrust.thrust_N > 0 && cfg.thrust.propellant_mass_kg > 0);
const isPureKepler = (cfg) => !j2On(cfg) && !atmoOn(cfg) && !thrustContinuous(cfg);
const soiRadius = (cfg) => (cfg.soi_radius !== null && cfg.soi_radius !== undefined ? cfg.soi_radius : cfg.planet.soi_radius);

function energyOf(cfg, r, v) {
  const rn = norm(r);
  const phi = j2On(cfg) ? cfg.planet.potential(r) : -cfg.planet.mu / rn;
  return 0.5 * dot(v, v) + phi;
}
const clearanceOf = (cfg, r) => cfg.planet.altitude(r) - cfg.obj.radius;

function prepareInitial(cfg) {
  const { r0, v0, meta } = launchState(cfg.planet, cfg.launch, cfg.obj.radius);
  let r = [...r0], v = [...v0];
  const thr = cfg.thrust;
  if (thr && thr.mode === 'impulse' && thr.delta_v !== 0) {
    const u = directionVector(thr.direction, r, v, thr.fixed_vector);
    v = add(v, scale(u, thr.delta_v));
    meta.impulse_delta_v = thr.delta_v;
    meta.impulse_direction = thr.direction;
    meta.impulse_unit_vector = u;
    meta.v0_m_s = norm(v);
  }
  meta.initial_mass_kg = currentMass(cfg.obj, thr, 0);
  meta.dry_mass_kg = cfg.obj.mass;
  if (thrustContinuous(cfg) && thr) {
    meta.burn_duration_s = thrustBurnDuration(thr);
    meta.mass_flow_kg_s = thrustMassFlow(thr);
    meta.ideal_delta_v_rocket_eq_m_s = thrustIdealDeltaV(thr, cfg.obj.mass);
  }
  return { r0: r, v0: v, meta };
}

function autoStopAndDuration(cfg, r0, v0) {
  const mu = cfg.planet.mu;
  const els = orbitElements(r0, v0, mu);
  const rn0 = norm(r0);
  let stopR = cfg.stop_radius !== null && cfg.stop_radius !== undefined ? Number(cfg.stop_radius) : null;
  let stopActive = cfg.stop_radius !== null && cfg.stop_radius !== undefined;
  let note = '';
  if (!els.bound) {
    if (stopR === null) {
      const soi = soiRadius(cfg);
      stopR = soi !== null && soi !== undefined && soi > rn0 ? soi : 100 * cfg.planet.radius;
      if (stopR <= rn0) stopR = 100 * cfg.planet.radius;
    }
    stopActive = true;
  }
  if (cfg.duration_s !== null && cfg.duration_s !== undefined) {
    if (!(cfg.duration_s > 0)) throw new Error('duration_s pozitif olmalı');
    return { stopR, stopActive, tEnd: Number(cfg.duration_s), note };
  }
  if ((els.conic === 'elliptic' || els.conic === 'circular') && els.period !== null) {
    const tEnd = cfg.revolutions * els.period;
    note = `duration = revolutions * period = ${cfg.revolutions} * ${els.period.toPrecision(6)} s`;
    return { stopR, stopActive, tEnd, note };
  }
  const target = stopR !== null ? stopR : 100 * cfg.planet.radius;
  let tr = null;
  try { tr = timeToRadius(r0, v0, mu, target); } catch { tr = null; }
  if (tr === null || !Number.isFinite(tr)) {
    tr = 10 * Math.max(rn0 / Math.max(norm(v0), 1e-6), 1);
    note = 'time_to_radius failed; heuristic duration used';
  }
  const tEnd = tr * 1.05 + 1;
  note = (note ? note + '; ' : '') + `unbound orbit -> stop_radius=${target.toPrecision(6)} m, t_end=${tEnd.toPrecision(6)} s`;
  return { stopR, stopActive, tEnd, note };
}

function nudgeOut(cfg, r) {
  if (clearanceOf(cfg, r) < 1e-9) {
    const n = cfg.planet.isOblate ? cfg.planet.surfaceNormal(r) : normalize(r);
    return add(r, scale(n, CLEARANCE_EPS));
  }
  return [...r];
}

// Python _bounce_update portu
export function bounceUpdate(planet, rVec, vVec, obj, restitution, friction) {
  const r = [...rVec], v = [...vVec];
  const rn = norm(r), rhat = scale(r, 1 / rn);
  const rSurf = planet.surfaceRadiusDir(rhat);
  const rProj = scale(rhat, rSurf + obj.radius);
  const n = planet.surfaceNormal(rProj);
  const u = planet.surfaceVelocity(rProj);
  const vRel = sub(v, u);
  const vn = dot(vRel, n);
  if (vn >= 0) return { r: rProj, v, info: { applied: false, reason: 'outward velocity', vn } };
  const e = restitution;
  const jn = -(1 + e) * vn;
  const vnNew = vn + jn; // -e*vn
  const vt = sub(vRel, scale(n, vn));
  const vtMag = norm(vt);
  const dvt = friction > 0 ? Math.min(vtMag, friction * jn) : 0;
  const vtNew = vtMag > 1e-15 ? scale(vt, 1 - dvt / vtMag) : vt;
  const vRelNew = add(scale(n, vnNew), vtNew);
  const vNew = add(vRelNew, u);
  const relBefore = norm(vRel), relAfter = norm(vRelNew);
  const info = {
    applied: true, normal: n, surface_velocity: u,
    vn_before: vn, vn_after: vnNew, vt_before: vtMag, vt_after: norm(vtNew),
    normal_impulse_per_mass: jn, friction_impulse_per_mass: dvt,
    relative_speed_before: relBefore, relative_speed_after: relAfter,
    relative_energy_loss_per_mass: 0.5 * (relBefore ** 2 - relAfter ** 2),
  };
  return { r: rProj, v: vNew, info };
}

// ---------------------------------------------------------------------------
// RHS
// ---------------------------------------------------------------------------
function makeRhs(cfg) {
  const atmo = atmoOn(cfg), j2 = j2On(cfg);
  const { planet, obj, thrust } = cfg;
  return (t, y) => {
    const r = [y[0], y[1], y[2]], v = [y[3], y[4], y[5]];
    const a = totalAcceleration(planet, r, v, t, obj, thrust, atmo, j2);
    return [v[0], v[1], v[2], a[0], a[1], a[2]];
  };
}

// ---------------------------------------------------------------------------
// Dormand–Prince RK45 (5(4) gömülü, adaptif) — tek adım
// ---------------------------------------------------------------------------
const DP_C = [0, 1 / 5, 3 / 10, 4 / 5, 8 / 9, 1, 1];
const DP_A = [
  [],
  [1 / 5],
  [3 / 40, 9 / 40],
  [44 / 45, -56 / 15, 32 / 9],
  [19372 / 6561, -25360 / 2187, 64448 / 6561, -212 / 729],
  [9017 / 3168, -355 / 33, 46732 / 5247, 49 / 176, -5103 / 18656],
  [35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84],
];
const DP_B5 = [35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84, 0];
const DP_B4 = [5179 / 57600, 0, 7571 / 16695, 393 / 640, -92097 / 339200, 187 / 2100, 1 / 40];

function dpStep(f, t, y, h) {
  const n = y.length;
  const k = new Array(7);
  k[0] = f(t, y);
  for (let s = 1; s < 7; s++) {
    const ys = new Array(n);
    for (let i = 0; i < n; i++) {
      let sum = 0;
      for (let j = 0; j < s; j++) sum += DP_A[s][j] * k[j][i];
      ys[i] = y[i] + h * sum;
    }
    k[s] = f(t + DP_C[s] * h, ys);
  }
  const y5 = new Array(n), y4 = new Array(n);
  for (let i = 0; i < n; i++) {
    let s5 = 0, s4 = 0;
    for (let j = 0; j < 7; j++) { s5 += DP_B5[j] * k[j][i]; s4 += DP_B4[j] * k[j][i]; }
    y5[i] = y[i] + h * s5;
    y4[i] = y[i] + h * s4;
  }
  return { y5, y4, k };
}

// ---------------------------------------------------------------------------
// Olay tespiti yardımcıları
// ---------------------------------------------------------------------------
function makeEvents(cfg, soi, stopR, stopActive) {
  const events = [
    { name: 'impact', g: (t, y) => clearanceOf(cfg, [y[0], y[1], y[2]]), direction: -1, terminal: true },
    { name: 'energy_zero', g: (t, y) => energyOf(cfg, [y[0], y[1], y[2]], [y[3], y[4], y[5]]), direction: 1, terminal: false },
  ];
  if (soi !== null && soi !== undefined) {
    events.push({ name: 'soi', g: (t, y) => norm([y[0], y[1], y[2]]) - soi, direction: 1, terminal: false });
  }
  if (stopActive && stopR !== null && stopR !== undefined) {
    events.push({ name: 'stop_radius', g: (t, y) => stopR - norm([y[0], y[1], y[2]]), direction: -1, terminal: true });
  }
  return events;
}
function triggered(ev, gOld, gNew) {
  if (ev.direction === -1) return gOld > 0 && gNew <= 0;
  if (ev.direction === 1) return gOld < 0 && gNew >= 0;
  return gOld !== 0 && gOld * gNew <= 0;
}
function bisectEvent(ev, oneStep, t0, y0, h) {
  // g(hSub) işaret değişimini [0,h] içinde ikiye bölerek bul
  let lo = 0, hi = h;
  const yLo = [...y0];
  const gLo = ev.g(t0, yLo);
  for (let k = 0; k < 70; k++) {
    const mid = 0.5 * (lo + hi);
    const yMid = oneStep(t0, y0, mid);
    const gMid = ev.g(t0 + mid, yMid);
    // lo tarafındaki işaret gLo'ya eşit kalsın
    if ((gLo > 0 && gMid > 0) || (gLo < 0 && gMid < 0) || gMid === 0) lo = mid;
    else hi = mid;
  }
  const hRoot = 0.5 * (lo + hi);
  const yRoot = oneStep(t0, y0, hRoot);
  return { t: t0 + hRoot, y: yRoot };
}

// ---------------------------------------------------------------------------
// Segment entegratörü: RK45 veya RK4; olaylarda durur/durdurur
// ---------------------------------------------------------------------------
function integrateSegment(mode, f, t0, y0, tEndIn, events, cfg) {
  const tEnd = tEndIn;
  let t = t0;
  let y = [...y0];
  const stepsT = [t0], stepsY = [[...y0]];
  const nonterminal = {};
  let terminal = null;
  let nSteps = 0;
  const maxSteps = mode === 'rk45' ? 400000 : 2000000;
  if (tEnd <= t0) return { tEnd: t, yEnd: y, terminal: null, nonterminal, stepsT, stepsY, reason: 'time_end' };
  let gPrev = events.map((ev) => ev.g(t, y));

  if (mode === 'rk45') {
    const atol = [cfg.atol_pos, cfg.atol_pos, cfg.atol_pos, cfg.atol_vel, cfg.atol_vel, cfg.atol_vel];
    const rtol = cfg.rtol;
    const maxStep = cfg.max_step !== null && cfg.max_step !== undefined ? cfg.max_step : Infinity;
    const rn0 = norm([y[0], y[1], y[2]]), vn0 = norm([y[3], y[4], y[5]]);
    let h = Math.min((tEnd - t0) / 25, Math.max(1e-6, 0.005 * rn0 / Math.max(vn0, 1e-9)));
    if (Number.isFinite(maxStep)) h = Math.min(h, maxStep);
    let sumSteps = 0;
    while (t < tEnd - 1e-15 * Math.max(1, Math.abs(tEnd))) {
      if (nSteps++ > maxSteps) throw new Error('RK45 maksimum adım sayısı aşıldı');
      h = Math.min(h, tEnd - t, Number.isFinite(maxStep) ? maxStep : Infinity);
      if (h <= 0) break;
      const { y5, y4 } = dpStep(f, t, y, h);
      let sumSq = 0;
      for (let i = 0; i < 6; i++) {
        const sc = atol[i] + rtol * Math.max(Math.abs(y[i]), Math.abs(y5[i]));
        const e = (y5[i] - y4[i]) / sc;
        sumSq += e * e;
      }
      const errNorm = Math.sqrt(sumSq / 6);
      if (errNorm <= 1 && Number.isFinite(errNorm)) {
        // kabul: olayları kontrol et
        const tNew = t + h;
        const gNew = events.map((ev) => ev.g(tNew, y5));
        const trig = [];
        for (let j = 0; j < events.length; j++) {
          if (triggered(events[j], gPrev[j], gNew[j])) trig.push(j);
        }
        let roots = null;
        if (trig.length > 0) {
          const oneStep = (tt, yy, hh) => dpStep(f, tt, yy, hh).y5;
          roots = {};
          for (const j of trig) roots[j] = bisectEvent(events[j], oneStep, t, y, h);
          // terminal olaylar arasından en erkeni
          let bestJ = -1, bestT = Infinity;
          for (const j of trig) {
            if (events[j].terminal && roots[j].t < bestT) { bestT = roots[j].t; bestJ = j; }
          }
          if (bestJ >= 0) {
            // Terminal: bu adımı kes
            for (const j of trig) {
              if (!events[j].terminal && roots[j].t <= bestT + 1e-12 * Math.max(1, Math.abs(bestT))) {
                if (nonterminal[events[j].name] === undefined) nonterminal[events[j].name] = roots[j];
              }
            }
            const r = roots[bestJ];
            if (r.t > stepsT[stepsT.length - 1]) { stepsT.push(r.t); stepsY.push(r.y); }
            terminal = { name: events[bestJ].name, t: r.t, y: r.y };
            t = r.t; y = r.y;
            return { tEnd: t, yEnd: y, terminal, nonterminal, stepsT, stepsY, reason: 'event' };
          } else {
            for (const j of trig) {
              if (nonterminal[events[j].name] === undefined) nonterminal[events[j].name] = roots[j];
            }
          }
        }
        // tam adımı kabul et
        t = tNew; y = y5;
        stepsT.push(t); stepsY.push([...y]);
        gPrev = gNew;
        const fac = errNorm === 0 ? 5 : Math.min(5, Math.max(0.2, 0.9 * errNorm ** (-0.2)));
        h *= fac;
        sumSteps++;
      } else {
        // reddet: adım küçült
        const fac = Number.isFinite(errNorm) ? Math.max(0.1, Math.min(0.5, 0.9 * errNorm ** (-0.2))) : 0.25;
        h *= fac;
        if (h < 1e-14 * Math.max(1, Math.abs(t))) throw new Error('RK45 adımı makine hassasiyetinin altına düştü');
      }
    }
    return { tEnd: t, yEnd: y, terminal, nonterminal, stepsT, stepsY, reason: 'time_end' };
  }

  // ----- RK4 sabit adım -----
  let dt = cfg.rk4_dt;
  if (dt === null || dt === undefined) dt = autoRk4Dt(cfg, y0, tEnd);
  if (!(dt > 0)) throw new Error('rk4_dt pozitif olmalı');
  const rk4Step = (tt, yy, hh) => {
    const k1 = f(tt, yy);
    const y2 = yy.map((v, i) => v + 0.5 * hh * k1[i]);
    const k2 = f(tt + 0.5 * hh, y2);
    const y3 = yy.map((v, i) => v + 0.5 * hh * k2[i]);
    const k3 = f(tt + 0.5 * hh, y3);
    const y4 = yy.map((v, i) => v + hh * k3[i]);
    const k4 = f(tt + hh, y4);
    return yy.map((v, i) => v + (hh / 6) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
  };
  if ((tEnd - t0) / dt > maxSteps) throw new Error(`RK4 adım sayısı çok fazla (${(tEnd / dt).toPrecision(3)}); rk4_dt büyütün`);
  while (t < tEnd - 1e-15 * Math.max(1, Math.abs(tEnd))) {
    if (nSteps++ > maxSteps) throw new Error('RK4 maksimum adım sayısı aşıldı');
    const h = Math.min(dt, tEnd - t);
    const yNew = rk4Step(t, y, h);
    const tNew = t + h;
    const gNew = events.map((ev) => ev.g(tNew, yNew));
    const trig = [];
    for (let j = 0; j < events.length; j++) if (triggered(events[j], gPrev[j], gNew[j])) trig.push(j);
    if (trig.length > 0) {
      const roots = {};
      for (const j of trig) roots[j] = bisectEvent(events[j], rk4Step, t, y, h);
      let bestJ = -1, bestT = Infinity;
      for (const j of trig) if (events[j].terminal && roots[j].t < bestT) { bestT = roots[j].t; bestJ = j; }
      if (bestJ >= 0) {
        for (const j of trig) {
          if (!events[j].terminal && roots[j].t <= bestT + 1e-12 * Math.max(1, Math.abs(bestT))) {
            if (nonterminal[events[j].name] === undefined) nonterminal[events[j].name] = roots[j];
          }
        }
        const r = roots[bestJ];
        if (r.t > stepsT[stepsT.length - 1]) { stepsT.push(r.t); stepsY.push(r.y); }
        terminal = { name: events[bestJ].name, t: r.t, y: r.y };
        t = r.t; y = r.y;
        return { tEnd: t, yEnd: y, terminal, nonterminal, stepsT, stepsY, reason: 'event', rk4_dt: dt, rk4_steps: stepsT.length - 1 };
      }
      for (const j of trig) if (nonterminal[events[j].name] === undefined) nonterminal[events[j].name] = roots[j];
    }
    t = tNew; y = yNew;
    stepsT.push(t); stepsY.push([...y]);
    gPrev = gNew;
  }
  return { tEnd: t, yEnd: y, terminal, nonterminal, stepsT, stepsY, reason: 'time_end', rk4_dt: dt, rk4_steps: stepsT.length - 1 };
}

function autoRk4Dt(cfg, y0, tEnd) {
  if (cfg.rk4_dt !== null && cfg.rk4_dt !== undefined) return cfg.rk4_dt;
  const r0 = [y0[0], y0[1], y0[2]], v0 = [y0[3], y0[4], y0[5]];
  const rn = norm(r0);
  const mu = cfg.planet.mu;
  const tOrb = TWO_PI * Math.sqrt(rn ** 3 / mu);
  const ts = [10, tOrb / 400];
  if (tEnd > 0) ts.push(tEnd / 4000);
  if (atmoOn(cfg)) {
    try {
      const h0 = cfg.planet.altitude(r0);
      const atm = cfg.planet.atmosphere;
      if (atm.enabled && h0 >= 0 && h0 <= atm.top_altitude) {
        const rho = atm.rho0 * Math.exp(-h0 / atm.scale_height);
        const area = crossSectionArea(cfg.obj);
        if (rho > 0 && area > 0 && cfg.obj.drag_coefficient > 0) {
          const beta = currentMass(cfg.obj, cfg.thrust, 0) / (cfg.obj.drag_coefficient * area);
          const vrel0 = norm(sub(v0, cfg.planet.surfaceVelocity(r0)));
          if (vrel0 > 0) ts.push((2 * beta / (rho * vrel0)) / 10);
        }
      }
    } catch { /* ignore */ }
  }
  return Math.max(Math.min(...ts), 1e-6);
}

// ---------------------------------------------------------------------------
// Örneklem ve tanılama
// ---------------------------------------------------------------------------
function buildSamples(cfg, tArr, yArr) {
  const n = tArr.length;
  const t = new Float64Array(n), r = [], v = [], rNorm = new Float64Array(n), speed = new Float64Array(n);
  const altitude = new Float64Array(n), clearance = new Float64Array(n), energy = new Float64Array(n);
  const h = new Float64Array(n), hz = new Float64Array(n), hv = [];
  for (let i = 0; i < n; i++) {
    const yy = yArr[i];
    const ri = [yy[0], yy[1], yy[2]], vi = [yy[3], yy[4], yy[5]];
    t[i] = tArr[i]; r.push(ri); v.push(vi);
    rNorm[i] = norm(ri); speed[i] = norm(vi);
    altitude[i] = cfg.planet.altitude(ri); clearance[i] = altitude[i] - cfg.obj.radius;
    energy[i] = energyOf(cfg, ri, vi);
    const hi = cross(ri, vi); hv.push(hi); h[i] = norm(hi); hz[i] = hi[2];
  }
  return { t, r, v, rNorm, speed, altitude, clearance, energy, h, hz, hVec: hv };
}

function diagnostics(cfg, samples) {
  const e = samples.energy, hv = samples.hVec, h = samples.h;
  const e0 = e[0], hv0 = hv[0], h0 = h[0], hz0 = hv0[2];
  let maxDE = 0, maxDhv = 0, maxDhz = 0;
  for (let i = 0; i < e.length; i++) {
    maxDE = Math.max(maxDE, Math.abs(e[i] - e0));
    maxDhv = Math.max(maxDhv, norm(sub(hv[i], hv0)));
    maxDhz = Math.max(maxDhz, Math.abs(hv[i][2] - hz0));
  }
  const pure = isPureKepler(cfg);
  let note;
  if (j2On(cfg)) note = 'J2: enerji ve h_z korunur; h vektörü korunmaz.';
  else if (atmoOn(cfg)) note = 'Atmosfer sürüklemesi: enerji ve açısal momentum korunmaz.';
  else if (thrustContinuous(cfg)) note = 'Sürekli itki: enerji ve açısal momentum korunmaz (kütle azalır).';
  else note = 'Saf iki-cisim: enerji ve h vektörü korunur.';
  return {
    energy_initial_J_kg: e0, energy_final_J_kg: e[e.length - 1], energy_change_J_kg: e[e.length - 1] - e0,
    h_initial_m2_s: h0, h_final_m2_s: h[h.length - 1], hz_initial_m2_s: hz0, hz_final_m2_s: hv[hv.length - 1][2],
    pure_kepler: pure,
    energy_relative_max_deviation: Math.abs(e0) > 1e-14 ? maxDE / Math.abs(e0) : maxDE,
    h_vector_relative_max_deviation: h0 > 1e-14 ? maxDhv / h0 : maxDhv,
    hz_relative_max_deviation: Math.abs(hz0) > 1e-14 * Math.max(h0, 1e-30) ? maxDhz / Math.abs(hz0) : null,
    conserved_quantities_note: note,
  };
}

function revolutionInfo(els, tEnd) {
  const out = { period_s: els.period, revolutions_estimated: null, periapsis_passage_times_s: [], apoapsis_passage_times_s: [] };
  if (els.period === null || (els.conic !== 'elliptic' && els.conic !== 'circular')) return out;
  const T = els.period, n = TWO_PI / T;
  out.revolutions_estimated = tEnd / T;
  let M0 = 0;
  if (els.e > 1e-12) {
    const E0 = Math.atan2(Math.sqrt(Math.max(0, 1 - els.e * els.e)) * Math.sin(els.nu), els.e + Math.cos(els.nu));
    M0 = ((E0 - els.e * Math.sin(E0)) % TWO_PI + TWO_PI) % TWO_PI;
  }
  let tPeri = (((TWO_PI - M0) % TWO_PI) + TWO_PI) % TWO_PI / n;
  if (tPeri < 1e-12 * T) tPeri = T;
  let tApo = (((Math.PI - M0) % TWO_PI) + TWO_PI) % TWO_PI / n;
  if (tApo < 1e-12 * T) tApo = Math.abs(M0 - Math.PI) < 1e-9 ? 0.5 * T : tApo;
  const per = [], apo = [];
  for (let k = 0; k < 500 && tPeri + k * T <= tEnd + 1e-9; k++) per.push(tPeri + k * T);
  for (let k = 0; k < 500 && tApo + k * T <= tEnd + 1e-9; k++) apo.push(tApo + k * T);
  out.periapsis_passage_times_s = per; out.apoapsis_passage_times_s = apo;
  out.first_periapsis_time_s = tPeri; out.first_apoapsis_time_s = tApo;
  return out;
}

// Ham kabul edilmiş adım noktalarını Hermite kübik interpolasyonuyla düzgün örnekleme
function resampleSegment(tRaw, yRaw, rhs, nSeg) {
  const m = tRaw.length;
  if (m <= 1) return { t: [tRaw[0]], y: [[...yRaw[0]]] };
  const t0 = tRaw[0], t1 = tRaw[m - 1];
  const fRaw = yRaw.map((yy, i) => rhs(tRaw[i], yy));
  const n = Math.max(2, nSeg);
  const ts = linspace(t0, t1, n);
  const ys = new Array(n);
  let j = 0;
  for (let k = 0; k < n; k++) {
    const tt = ts[k];
    while (j < m - 2 && tRaw[j + 1] < tt) j++;
    const ta = tRaw[j], tb = tRaw[j + 1];
    const h = tb - ta;
    if (h <= 0) { ys[k] = [...yRaw[j]]; continue; }
    const s = (tt - ta) / h;
    const s2 = s * s, s3 = s2 * s;
    const h00 = 2 * s3 - 3 * s2 + 1, h10 = s3 - 2 * s2 + s, h01 = -2 * s3 + 3 * s2, h11 = s3 - s2;
    const yy = new Array(6);
    for (let c = 0; c < 6; c++) yy[c] = h00 * yRaw[j][c] + h10 * h * fRaw[j][c] + h01 * yRaw[j + 1][c] + h11 * h * fRaw[j + 1][c];
    ys[k] = yy;
  }
  return { t: ts, y: ys };
}

// ---------------------------------------------------------------------------
// Sayısal motor (RK45 / RK4) — sekme döngüsü dahil
// ---------------------------------------------------------------------------
function runNumeric(cfg, mode) {
  const { r0, v0, meta } = prepareInitial(cfg);
  const { stopR, stopActive, tEnd, note } = autoStopAndDuration(cfg, r0, v0);
  const mu = cfg.planet.mu;
  const initEls = orbitElements(r0, v0, mu, j2On(cfg) ? cfg.planet : null);
  const soi = soiRadius(cfg);
  const events = makeEvents(cfg, soi, stopR, stopActive);
  const rhs = makeRhs(cfg);
  const r0n = norm(r0);
  let t = 0, y = [...r0, ...v0];
  const tList = [], yList = [];
  const impactTimes = [], bounces = [];
  let energyTime = energyOf(cfg, r0, v0) >= 0 ? 0 : null;
  let soiTime = soi !== null && soi !== undefined && r0n >= soi ? 0 : null;
  let stopTime = null;
  let endReason = 'time_end';
  let firstChunk = true;
  let rk4Info = {};
  const maxSegments = cfg.max_bounces + 2;
  for (let seg = 0; seg < maxSegments; seg++) {
    if (t >= tEnd - 1e-12) break;
    const res = integrateSegment(mode, rhs, t, y, tEnd, events, cfg);
    if (mode === 'rk4') rk4Info = { rk4_dt_s: res.rk4_dt, rk4_steps: (rk4Info.rk4_steps || 0) + (res.rk4_steps || 0) };
    // Ham adım noktalarını Hermite ile düzgün örnekleme (grafik/oynatma/karşılaştırma için)
    const st = res.stepsT, sy = res.stepsY;
    const durSeg = st.length > 1 ? st[st.length - 1] - st[0] : 0;
    if (durSeg > 0) {
      const nSeg = Math.max(8, Math.min(12000, Math.round(cfg.n_samples * durSeg / Math.max(tEnd, durSeg))));
      const sm = resampleSegment(st, sy, rhs, nSeg);
      if (firstChunk) { for (let i = 0; i < sm.t.length; i++) { tList.push(sm.t[i]); yList.push(sm.y[i]); } firstChunk = false; }
      else { for (let i = 1; i < sm.t.length; i++) { tList.push(sm.t[i]); yList.push(sm.y[i]); } }
    }
    // terminal olmayan olaylar
    if (res.nonterminal.energy_zero && energyTime === null) energyTime = res.nonterminal.energy_zero.t;
    if (res.nonterminal.soi && soiTime === null) soiTime = res.nonterminal.soi.t;
    if (res.terminal) {
      const name = res.terminal.name;
      const tEv = res.terminal.t, yEv = res.terminal.y;
      if (name === 'impact') {
        impactTimes.push(tEv);
        const rImp = [yEv[0], yEv[1], yEv[2]], vImp = [yEv[3], yEv[4], yEv[5]];
        if (!cfg.bounce) {
          endReason = 'impact'; t = tEv; y = yEv; break;
        }
        const bu = bounceUpdate(cfg.planet, rImp, vImp, cfg.obj, cfg.restitution, cfg.friction);
        const binfo = { ...bu.info, time_s: tEv, index: bounces.length, r_impact: bu.r, v_before: vImp, v_after: bu.v };
        bounces.push(binfo);
        if (!binfo.applied || Math.abs(binfo.vn_after) < cfg.rest_tolerance) {
          endReason = binfo.applied ? 'rest' : 'impact';
          t = tEv; y = [...bu.r, ...bu.v];
          break;
        }
        if (bounces.length >= cfg.max_bounces) {
          endReason = 'max_bounces'; t = tEv; y = [...bu.r, ...bu.v]; break;
        }
        t = tEv;
        y = [...nudgeOut(cfg, bu.r), ...bu.v];
        continue;
      }
      if (name === 'stop_radius') {
        stopTime = tEv; endReason = 'stop_radius'; t = tEv; y = yEv; break;
      }
      t = tEv; y = yEv; break;
    } else {
      t = res.tEnd; y = res.yEnd;
      if (res.reason === 'time_end') break;
    }
  }
  const samples = buildSamples(cfg, tList, yList);
  const finalEls = orbitElements([y[0], y[1], y[2]], [y[3], y[4], y[5]], mu, j2On(cfg) ? cfg.planet : null);
  const diag = diagnostics(cfg, samples);
  let status;
  if (endReason === 'impact') status = 'impact';
  else if (endReason === 'rest') status = 'rest';
  else if (finalEls.escapesEnergy || !finalEls.bound) status = 'escaped';
  else {
    const clears = orbitClearsSurface(finalEls, cfg.planet, cfg.obj.radius);
    status = clears === false ? 'suborbital' : 'orbiting';
  }
  const eventsOut = {
    impact_times_s: impactTimes, impact_time_s: impactTimes.length ? impactTimes[0] : null,
    bounces, bounce_count: bounces.filter((b) => b.applied).length,
    energy_zero_time_s: energyTime, soi_crossing_time_s: soiTime, stop_radius_time_s: stopTime,
    end_reason: endReason, ...rk4Info,
  };
  return {
    method: mode, status, initial_state: { r0_m: r0, v0_m_s: v0, meta }, planet_summary: cfg.planet.summary(),
    config_summary: configSummary(cfg, mode, stopR, stopActive, tEnd, note), initial_elements: initEls,
    final_elements: finalEls, escape_definitions: escapeDefinitions(cfg, eventsOut, initEls, soi),
    events: eventsOut, diagnostics: diag, multi_revolution: { ...revolutionInfo(initEls, samples.t[samples.t.length - 1]), approximate_for_perturbed: !isPureKepler(cfg) },
    samples, comparisons: null, messages: [], _cfg: cfg, _tEnd: tEnd, _stopR: stopR, _stopActive: stopActive,
  };
}

function configSummary(cfg, method, stopR, stopActive, tEnd, note) {
  const thr = cfg.thrust;
  let thrD = null;
  if (thr) {
    thrD = { ...thr };
    if (thr.mode === 'constant') {
      thrD.burn_duration_s = thrustBurnDuration(thr);
      thrD.mass_flow_kg_s = thrustMassFlow(thr);
      thrD.exhaust_velocity_m_s = thrustExhaustVelocity(thr);
      thrD.ideal_delta_v_rocket_eq_m_s = thrustIdealDeltaV(thr, cfg.obj.mass);
    }
  }
  return {
    method, planet: cfg.planet.summary(), launch: { ...cfg.launch }, object: { ...cfg.obj }, thrust: thrD,
    bounce: { enabled: cfg.bounce, restitution: cfg.restitution, friction: cfg.friction },
    atmosphere_enabled: atmoOn(cfg), use_j2: j2On(cfg), soi_radius_m: soiRadius(cfg),
    stop_radius_m: stopR, stop_active: stopActive, duration_s: tEnd, duration_note: note,
    revolutions_requested: cfg.revolutions,
    tolerances: { rtol: cfg.rtol, atol_pos: cfg.atol_pos, atol_vel: cfg.atol_vel, max_step: cfg.max_step, rk4_dt: cfg.rk4_dt },
  };
}
function escapeDefinitions(cfg, eventsOut, initEls, soi) {
  return {
    energy_threshold: {
      definition: 'v >= v_esc  <=>  specific_energy >= 0 (Phi(inf)=0)',
      reached: eventsOut.energy_zero_time_s !== null, time_s: eventsOut.energy_zero_time_s,
      initial_energy_J_kg: initEls.energy,
    },
    soi: {
      definition: 'r >= SOI radius (kullanici/preset tanimli)', configured_radius_m: soi,
      crossed: eventsOut.soi_crossing_time_s !== null, time_s: eventsOut.soi_crossing_time_s,
    },
  };
}

// ---------------------------------------------------------------------------
// Analitik Kepler motoru
// ---------------------------------------------------------------------------
function linspace(a, b, n) {
  const out = new Array(n);
  if (n === 1) { out[0] = a; return out; }
  for (let i = 0; i < n; i++) out[i] = a + (b - a) * i / (n - 1);
  return out;
}
function runKepler(cfg, prepared, auto) {
  if (!isPureKepler(cfg)) throw new Error('Analitik Kepler yalnızca saf iki-cisim (J2/sürükleme/sürekli itki yok) için geçerli');
  const { r0, v0, meta } = prepared;
  const { stopR, stopActive, tEnd, note } = auto;
  const mu = cfg.planet.mu;
  const els = orbitElements(r0, v0, mu);
  if (els.radial) throw new Error('Radyal yörünge için analitik Kepler desteklenmiyor');
  const n = Math.max(Math.floor(cfg.n_samples), 10);
  let ts = linspace(0, tEnd, n);
  let rs = [], vs = [];
  for (const tt of ts) { const o = propagateKepler(r0, v0, mu, tt); rs.push(o.r); vs.push(o.v); }
  const clear = rs.map((r) => clearanceOf(cfg, r));
  const impactTimes = [];
  let endReason = 'time_end';
  const firstBelow = clear.findIndex((c, i) => i > 0 && c <= 0);
  if (firstBelow > 0) {
    if (cfg.bounce) throw new Error('Sekme (bounce) analitik Kepler modunda desteklenmiyor; rk45/rk4 kullanın');
    let lo = ts[firstBelow - 1], hi = ts[firstBelow];
    for (let k = 0; k < 80; k++) {
      const mid = 0.5 * (lo + hi);
      const rMid = propagateKepler(r0, v0, mu, mid).r;
      if (clearanceOf(cfg, rMid) > 0) lo = mid; else hi = mid;
    }
    const tHit = 0.5 * (lo + hi);
    const hit = propagateKepler(r0, v0, mu, tHit);
    impactTimes.push(tHit); endReason = 'impact';
    const keep = ts.filter((tt) => tt < tHit);
    ts = [...keep, tHit];
    rs = [...rs.slice(0, keep.length), hit.r];
    vs = [...vs.slice(0, keep.length), hit.v];
  }
  let soiTime = null;
  const soi = soiRadius(cfg);
  const rNorms = rs.map((r) => norm(r));
  if (soi !== null && soi !== undefined) {
    if (rNorms[0] >= soi) soiTime = 0;
    else {
      const idx = rNorms.findIndex((r) => r >= soi);
      if (idx > 0) {
        let lo = ts[idx - 1], hi = ts[idx];
        for (let k = 0; k < 60; k++) {
          const mid = 0.5 * (lo + hi);
          if (norm(propagateKepler(r0, v0, mu, mid).r) < soi) lo = mid; else hi = mid;
        }
        soiTime = 0.5 * (lo + hi);
      }
    }
  }
  let stopTime = null;
  if (stopActive && stopR !== null && stopR !== undefined) {
    if (rNorms[0] >= stopR) stopTime = 0;
    else {
      const idx = rNorms.findIndex((r) => r >= stopR);
      if (idx > 0) {
        let lo = ts[idx - 1], hi = ts[idx];
        for (let k = 0; k < 60; k++) {
          const mid = 0.5 * (lo + hi);
          if (norm(propagateKepler(r0, v0, mu, mid).r) < stopR) lo = mid; else hi = mid;
        }
        stopTime = 0.5 * (lo + hi);
        const so = propagateKepler(r0, v0, mu, stopTime);
        ts = [...ts.slice(0, idx), stopTime];
        rs = [...rs.slice(0, idx), so.r];
        vs = [...vs.slice(0, idx), so.v];
        endReason = 'stop_radius';
      }
    }
  }
  const yArr = rs.map((r, i) => [...r, ...vs[i]]);
  const samples = buildSamples(cfg, ts, yArr);
  const finalEls = orbitElements(rs[rs.length - 1], vs[vs.length - 1], mu);
  const diag = diagnostics(cfg, samples);
  const energyTime = els.energy >= 0 ? 0 : null;
  const eventsOut = {
    impact_times_s: impactTimes, impact_time_s: impactTimes.length ? impactTimes[0] : null,
    bounces: [], bounce_count: 0, energy_zero_time_s: energyTime, soi_crossing_time_s: soiTime,
    stop_radius_time_s: stopTime, end_reason: endReason,
  };
  let status;
  if (endReason === 'impact') status = 'impact';
  else if (finalEls.escapesEnergy || !finalEls.bound) status = 'escaped';
  else status = orbitClearsSurface(finalEls, cfg.planet, cfg.obj.radius) === false ? 'suborbital' : 'orbiting';
  return {
    method: 'kepler', status, initial_state: { r0_m: r0, v0_m_s: v0, meta }, planet_summary: cfg.planet.summary(),
    config_summary: configSummary(cfg, 'kepler', stopR, stopActive, tEnd, note), initial_elements: els,
    final_elements: finalEls, escape_definitions: escapeDefinitions(cfg, eventsOut, els, soi), events: eventsOut,
    diagnostics: diag, multi_revolution: { ...revolutionInfo(els, ts[ts.length - 1]), approximate_for_perturbed: false },
    samples, comparisons: null, messages: [], _cfg: cfg, _tEnd: tEnd, _stopR: stopR, _stopActive: stopActive,
  };
}

// ---------------------------------------------------------------------------
// Karşılaştırma
// ---------------------------------------------------------------------------
// Kübik Hermite interpolasyonu: konum türevi = hız, hız türevi = merkezi fark ivme
function makeHermiteInterp(samples) {
  const ts = samples.t, rs = samples.r, vs = samples.v;
  const n = ts.length;
  const dv = new Array(n);
  for (let i = 0; i < n; i++) {
    const i0 = Math.max(0, i - 1), i1 = Math.min(n - 1, i + 1);
    const dt = ts[i1] - ts[i0];
    dv[i] = dt > 0 ? scale(sub(vs[i1], vs[i0]), 1 / dt) : [0, 0, 0];
  }
  function hermite(t, p, d) {
    if (t <= ts[0]) return [...p[0]];
    if (t >= ts[n - 1]) return [...p[n - 1]];
    let lo = 0, hi = n - 1;
    while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (ts[mid] <= t) lo = mid; else hi = mid; }
    const h = ts[hi] - ts[lo];
    const s = (t - ts[lo]) / h;
    const s2 = s * s, s3 = s2 * s;
    const h00 = 2 * s3 - 3 * s2 + 1, h10 = s3 - 2 * s2 + s, h01 = -2 * s3 + 3 * s2, h11 = s3 - s2;
    return [0, 1, 2].map((c) => h00 * p[lo][c] + h10 * h * d[lo][c] + h01 * p[hi][c] + h11 * h * d[hi][c]);
  }
  return (t) => ({ r: hermite(t, rs, vs), v: hermite(t, vs, dv) });
}
export function interpolateStateAt(samples, t) {
  // UI oynatma için hızlı lineer interpolasyon (örnekler zaten sık ve düzgün)
  const ts = samples.t;
  if (t <= ts[0]) return { r: [...samples.r[0]], v: [...samples.v[0]] };
  const T = ts[ts.length - 1];
  if (t >= T) return { r: [...samples.r[samples.r.length - 1]], v: [...samples.v[samples.v.length - 1]] };
  let lo = 0, hi = ts.length - 1;
  while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (ts[mid] <= t) lo = mid; else hi = mid; }
  const f = (t - ts[lo]) / (ts[hi] - ts[lo] || 1);
  return {
    r: add(scale(samples.r[lo], 1 - f), scale(samples.r[hi], f)),
    v: add(scale(samples.v[lo], 1 - f), scale(samples.v[hi], f)),
  };
}
function interpComparison(refSamples, cmpSamples) {
  const tA = refSamples.t, tB = cmpSamples.t;
  const tMin = Math.max(tA[0], tB[0]), tMax = Math.min(tA[tA.length - 1], tB[tB.length - 1]);
  if (tMax <= tMin) return { common_interval_s: [tMin, tMax], note: 'ortak zaman aralığı yok' };
  const interpB = makeHermiteInterp(cmpSamples);
  // Referans ızgarasını seyrelt (en fazla ~2000 nokta)
  const idxs = [];
  for (let i = 0; i < tA.length; i++) if (tA[i] >= tMin && tA[i] <= tMax) idxs.push(i);
  if (idxs.length < 2) return { common_interval_s: [tMin, tMax], note: 'ortak örnek yok' };
  const stride = Math.max(1, Math.floor(idxs.length / 2000));
  let n = 0, sum2R = 0, sum2V = 0, maxDR = 0, maxDV = 0, sumR = 0, sumV = 0, drLast = 0, dvLast = 0;
  for (let k = 0; k < idxs.length; k += stride) {
    const i = idxs[k], tt = tA[i];
    const b = interpB(tt);
    const dr = vdist(b.r, refSamples.r[i]), dv = vdist(b.v, refSamples.v[i]);
    maxDR = Math.max(maxDR, dr); maxDV = Math.max(maxDV, dv); sum2R += dr * dr; sum2V += dv * dv;
    sumR += norm(refSamples.r[i]); sumV += norm(refSamples.v[i]); n++; drLast = dr; dvLast = dv;
  }
  return {
    common_interval_s: [tMin, tMax], n_points: n,
    position_max_abs_diff_m: maxDR, position_rms_diff_m: Math.sqrt(sum2R / n),
    position_max_rel_diff: maxDR / Math.max(sumR / n, 1),
    velocity_max_abs_diff_m_s: maxDV, velocity_rms_diff_m_s: Math.sqrt(sum2V / n),
    velocity_max_rel_diff: maxDV / Math.max(sumV / n, 1e-9),
    final_position_diff_m: drLast, final_velocity_diff_m_s: dvLast,
  };
}

function runSingle(cfg, mode) {
  if (mode === 'kepler') {
    const prepared = prepareInitial(cfg);
    const auto = autoStopAndDuration(cfg, prepared.r0, prepared.v0);
    return runKepler(cfg, prepared, auto);
  }
  return runNumeric(cfg, mode);
}

/** Ana giriş: tek yöntem veya 'all' (RK45 + RK4 + mümkünse Kepler karşılaştırmalı). */
export function runSimulation(rawCfg) {
  const cfg = normalizeSimConfig(rawCfg);
  if (cfg.method !== 'all') return runSingle(cfg, cfg.method);
  const base = runSingle(cfg, 'rk45');
  const comps = {};
  const messages = [];
  let rk4Res = null;
  try {
    rk4Res = runSingle({ ...cfg, method: 'rk4' }, 'rk4');
    comps.rk4_vs_rk45 = {
      ...interpComparison(base.samples, rk4Res.samples),
      rk4_dt_s: rk4Res.events.rk4_dt_s, rk4_steps: rk4Res.events.rk4_steps, rk4_end_reason: rk4Res.events.end_reason,
    };
  } catch (e) {
    comps.rk4_vs_rk45 = { skipped: true, reason: e.message };
    messages.push('RK4 karşılaştırması atlandı: ' + e.message);
  }
  if (isPureKepler(cfg) && !cfg.bounce) {
    try {
      const kRes = runSingle({ ...cfg, method: 'kepler' }, 'kepler');
      comps.kepler_vs_rk45 = {
        ...interpComparison(base.samples, kRes.samples),
        kepler_end_reason: kRes.events.end_reason, kepler_impact_time_s: kRes.events.impact_time_s,
      };
      if (rk4Res) comps.rk4_vs_kepler = interpComparison(kRes.samples, rk4Res.samples);
    } catch (e) {
      comps.kepler_vs_rk45 = { skipped: true, reason: e.message };
      messages.push('Analitik Kepler karşılaştırması atlandı: ' + e.message);
    }
  } else {
    comps.kepler_vs_rk45 = { skipped: true, reason: 'Pertürbasyon (J2 / atmosfer / sürekli itki / sekme) aktifken analitik Kepler geçerli değildir.' };
    messages.push('Analitik Kepler karşılaştırması: pertürbasyonlar nedeniyle atlandı.');
  }
  base.method = 'all';
  base.comparisons = comps;
  base.messages = messages;
  base.config_summary.method = 'all';
  return base;
}

export function prepareInitialState(rawCfg) {
  const cfg = normalizeSimConfig(rawCfg);
  return prepareInitial(cfg);
}
