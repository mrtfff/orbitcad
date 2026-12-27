// Kuvvetler: J2 dahil kütleçekimi, atmosfer sürüklemesi, itki — forces.py'nin JS portu
import { G0, add, sub, scale, dot, norm, normalize, addScaled } from './constants.js';

export function defaultObject(o = {}) {
  const obj = {
    mass: Number(o.mass ?? 0.43),
    radius: Number(o.radius ?? 0.11),
    drag_coefficient: Number(o.drag_coefficient ?? 0.47),
    area: o.area === null || o.area === undefined ? null : Number(o.area),
    name: o.name || 'top',
  };
  if (!(obj.mass > 0)) throw new Error('Nesne kütlesi pozitif olmalı');
  if (obj.radius < 0) throw new Error('Nesne yarıçapı negatif olamaz');
  if (obj.drag_coefficient < 0) throw new Error('C_D negatif olamaz');
  return obj;
}
export function crossSectionArea(obj) {
  return obj.area === null || obj.area === undefined ? Math.PI * obj.radius ** 2 : Number(obj.area);
}

export function defaultThrust(t) {
  if (!t) return null;
  const thr = {
    mode: t.mode || 'impulse',
    delta_v: Number(t.delta_v ?? 0),
    direction: t.direction || 'prograde',
    fixed_vector: t.fixed_vector ? [...t.fixed_vector] : [0, 1, 0],
    thrust_N: Number(t.thrust_N ?? 0),
    isp_s: Number(t.isp_s ?? 300),
    propellant_mass_kg: Number(t.propellant_mass_kg ?? 0),
    max_duration_s: t.max_duration_s === null || t.max_duration_s === undefined ? null : Number(t.max_duration_s),
  };
  if (thr.mode !== 'impulse' && thr.mode !== 'constant') throw new Error("thrust mode 'impulse' veya 'constant' olmalı");
  const dirs = ['prograde', 'retrograde', 'radial_out', 'radial_in', 'tangential', 'fixed'];
  if (!dirs.includes(thr.direction)) throw new Error('Geçersiz itki yönü');
  if (thr.mode === 'constant') {
    if (thr.thrust_N < 0 || !(thr.isp_s > 0)) throw new Error('Sabit itkide thrust_N >= 0 ve isp_s > 0 gerekli');
    if (thr.propellant_mass_kg < 0) throw new Error('Yakıt kütlesi negatif olamaz');
  }
  return thr;
}
export function thrustExhaustVelocity(thr) { return thr.isp_s * G0; }
export function thrustMassFlow(thr) {
  if (!thr || thr.mode !== 'constant' || thr.thrust_N <= 0) return 0;
  return thr.thrust_N / thrustExhaustVelocity(thr);
}
export function thrustBurnDuration(thr) {
  if (!thr || thr.mode !== 'constant' || thr.thrust_N <= 0 || thr.propellant_mass_kg <= 0) return 0;
  const tf = thr.propellant_mass_kg / thrustMassFlow(thr);
  return thr.max_duration_s !== null ? Math.min(tf, thr.max_duration_s) : tf;
}
export function thrustIdealDeltaV(thr, dryMassKg) {
  if (!thr) return 0;
  if (thr.mode === 'impulse') return Math.abs(thr.delta_v);
  if (thr.thrust_N <= 0 || thr.propellant_mass_kg <= 0 || dryMassKg <= 0) return 0;
  return thrustExhaustVelocity(thr) * Math.log((dryMassKg + thr.propellant_mass_kg) / dryMassKg);
}

export function directionVector(direction, r, v, fixedVector = [0, 1, 0]) {
  const rhat = normalize(r);
  const vn = norm(v);
  if (direction === 'prograde' && vn > 0) return scale(v, 1 / vn);
  if (direction === 'retrograde' && vn > 0) return scale(v, -1 / vn);
  if (direction === 'radial_out') return rhat;
  if (direction === 'radial_in') return scale(rhat, -1);
  if (direction === 'tangential') {
    const vt = sub(v, scale(rhat, dot(v, rhat)));
    const n = norm(vt);
    return n > 0 ? scale(vt, 1 / n) : rhat;
  }
  if (direction === 'fixed') {
    const f = normalize(fixedVector);
    if (norm(f) === 0) throw new Error('fixed_vector sıfır olamaz');
    return f;
  }
  return rhat;
}

export function currentMass(obj, thrust, t) {
  if (!thrust || thrust.mode !== 'constant' || thrust.thrust_N <= 0 || thrust.propellant_mass_kg <= 0) return obj.mass;
  const tb = thrustBurnDuration(thrust);
  if (t <= 0) return obj.mass + thrust.propellant_mass_kg;
  if (t >= tb) {
    const used = Math.min(thrustMassFlow(thrust) * tb, thrust.propellant_mass_kg);
    return obj.mass + thrust.propellant_mass_kg - used;
  }
  return obj.mass + thrust.propellant_mass_kg - thrustMassFlow(thrust) * t;
}

export function dragAcceleration(planet, r, v, mass, obj, atmosphereEnabled = true) {
  if (!atmosphereEnabled || !planet.atmosphere.enabled || mass <= 0) return [0, 0, 0];
  const alt = planet.altitude(r);
  const atm = planet.atmosphere;
  if (!atm.enabled || alt < 0 || alt > atm.top_altitude) return [0, 0, 0];
  const rho = atm.rho0 * Math.exp(-alt / atm.scale_height);
  if (rho <= 0) return [0, 0, 0];
  const vRel = sub(v, planet.surfaceVelocity(r));
  const speedRel = norm(vRel);
  if (speedRel === 0) return [0, 0, 0];
  const k = -0.5 * rho * obj.drag_coefficient * crossSectionArea(obj) / mass * speedRel;
  return scale(vRel, k);
}

export function thrustAcceleration(planet, r, v, t, obj, thrust) {
  if (!thrust || thrust.mode !== 'constant' || thrust.thrust_N <= 0 || thrust.propellant_mass_kg <= 0) return [0, 0, 0];
  const tb = thrustBurnDuration(thrust);
  if (t < 0 || t >= tb) return [0, 0, 0];
  const m = currentMass(obj, thrust, t);
  if (m <= 0) return [0, 0, 0];
  const u = directionVector(thrust.direction, r, v, thrust.fixed_vector);
  return scale(u, thrust.thrust_N / m);
}

/** Toplam ivme: kütleçekimi + J2 (useJ2) + sürükleme + itki */
export function totalAcceleration(planet, r, v, t, obj, thrust, atmosphereEnabled = false, useJ2 = true) {
  const rn = norm(r);
  const mu = planet.mu;
  const a = [-mu * r[0] / rn ** 3, -mu * r[1] / rn ** 3, -mu * r[2] / rn ** 3];
  if (useJ2 && planet.isOblate && planet.j2Value !== 0) {
    const re = planet.equatorialRadius;
    const z2 = (r[2] / rn) ** 2;
    const fac = 1.5 * planet.j2Value * mu * re * re / rn ** 5;
    a[0] += fac * r[0] * (5 * z2 - 1);
    a[1] += fac * r[1] * (5 * z2 - 1);
    a[2] += fac * r[2] * (5 * z2 - 3);
  }
  const m = currentMass(obj, thrust, t);
  const d = dragAcceleration(planet, r, v, m, obj, atmosphereEnabled);
  const th = thrustAcceleration(planet, r, v, t, obj, thrust);
  a[0] += d[0] + th[0]; a[1] += d[1] + th[1]; a[2] += d[2] + th[2];
  return a;
}
