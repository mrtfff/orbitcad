// Gezegen modeli — arac/orbit_tool/planet.py'nin JS portu
import { G, DEG, TWO_PI, clamp, rotationPeriodFromRate, earthRadii, earthGravities, earthMasses } from './constants.js';
import { norm, dot } from './constants.js';

export function defaultAtmosphere(atm = {}) {
  return {
    enabled: !!atm.enabled,
    rho0: atm.rho0 ?? 1.225,
    scale_height: atm.scale_height ?? 8500,
    top_altitude: atm.top_altitude ?? 100000,
    reference: atm.reference || '',
  };
}

export class Planet {
  constructor(spec) {
    this.name = spec.name || 'Gezegen';
    this.mass = Number(spec.mass);
    this.radius = Number(spec.radius);
    this.omega = Number(spec.omega ?? 0);
    this.shape = (spec.shape || 'sphere').toLowerCase();
    this.flattening = Number(spec.flattening ?? 0);
    this.j2 = spec.j2 === null || spec.j2 === undefined ? null : Number(spec.j2);
    this.atmosphere = defaultAtmosphere(spec.atmosphere || {});
    this.soi_radius = spec.soi_radius === null || spec.soi_radius === undefined ? null : Number(spec.soi_radius);
    this.hill_radius_ref = spec.hill_radius_ref === null || spec.hill_radius_ref === undefined ? null : Number(spec.hill_radius_ref);
    this.description = spec.description || '';
    if (!(this.mass > 0) || !(this.radius > 0)) throw new Error('Kütle ve yarıçap pozitif olmalı');
    if (this.shape !== 'sphere' && this.shape !== 'oblate') throw new Error("shape 'sphere' veya 'oblate' olmalı");
    if (this.flattening < 0 || this.flattening >= 1) throw new Error('flattening 0 <= f < 1 aralığında olmalı');
    if (this.shape === 'sphere') {
      this.flattening = 0;
      if (this.j2 === null) this.j2 = 0;
    } else {
      if (this.flattening <= 0) throw new Error('oblate şekil için flattening > 0 gerekli');
      if (this.j2 === null) this.j2 = (2 * this.flattening - this.flattening ** 2) / 5;
    }
  }

  static fromParameters({ R, M, g, rho, ...rest }) {
    const given = {};
    if (R !== undefined && R !== null) given.R = Number(R);
    if (M !== undefined && M !== null) given.M = Number(M);
    if (g !== undefined && g !== null) given.g = Number(g);
    if (rho !== undefined && rho !== null) given.rho = Number(rho);
    const keys = Object.keys(given);
    if (keys.length !== 2) throw new Error("R, M, g, rho parametrelerinden tam olarak ikisi verilmeli");
    let Rm = given.R, Mm = given.M, gm = given.g, rhom = given.rho;
    const has = (k) => keys.includes(k);
    if (has('R') && has('M')) { /* direct */ }
    else if (has('R') && has('g')) Mm = gm * Rm ** 2 / G;
    else if (has('R') && has('rho')) Mm = rhom * (4 / 3) * Math.PI * Rm ** 3;
    else if (has('M') && has('rho')) Rm = Math.cbrt(3 * Mm / (4 * Math.PI * rhom));
    else if (has('M') && has('g')) Rm = Math.sqrt(G * Mm / gm);
    else if (has('g') && has('rho')) { Rm = 3 * gm / (4 * Math.PI * G * rhom); Mm = gm * Rm ** 2 / G; }
    else throw new Error('Beklenmeyen parametre kombinasyonu');
    const spec = { ...rest, mass: Mm, radius: Rm };
    return new Planet(spec);
  }

  static fromPresetData(data, overrides = {}) {
    const baseSpec = {
      name: data.name, mass: data.mass, radius: data.radius, omega: data.omega ?? 0,
      shape: data.shape || 'sphere', flattening: data.flattening ?? 0, j2: data.j2 ?? null,
      atmosphere: defaultAtmosphere(data.atmosphere || {}), soi_radius: data.soi_radius ?? null,
      hill_radius_ref: data.hill_radius_ref ?? null, description: data.description || '',
    };
    let base = new Planet(baseSpec);
    const linked = overrides.linked;
    if (linked && Object.keys(linked).length === 2) {
      base = Planet.fromParameters({
        ...linked, name: base.name, omega: base.omega, shape: base.shape, flattening: base.flattening,
        j2: base.j2, atmosphere: { ...base.atmosphere }, soi_radius: base.soi_radius,
        hill_radius_ref: base.hill_radius_ref, description: base.description,
      });
    }
    const spec = {
      name: base.name, mass: base.mass, radius: base.radius, omega: base.omega, shape: base.shape,
      flattening: base.flattening, j2: base.j2, atmosphere: { ...base.atmosphere },
      soi_radius: base.soi_radius, hill_radius_ref: base.hill_radius_ref, description: base.description,
    };
    for (const k of ['name', 'omega', 'shape', 'flattening', 'soi_radius', 'hill_radius_ref', 'description']) {
      if (overrides[k] !== undefined && overrides[k] !== null) spec[k] = overrides[k];
    }
    if (overrides.j2 !== undefined) spec.j2 = overrides.j2;
    if (overrides.atmosphere) spec.atmosphere = { ...base.atmosphere, ...defaultAtmosphere({ ...base.atmosphere, ...overrides.atmosphere }) };
    // Eski değerlerden gelen j2'yi şekil değişince temizle
    const mode = overrides.rotation_mode;
    if (mode === 'static') { spec.omega = 0; spec.shape = 'sphere'; spec.flattening = 0; spec.j2 = 0; }
    else if (mode === 'rotating' || mode === 'rotating_sphere') { spec.shape = 'sphere'; spec.flattening = 0; spec.j2 = 0; }
    else if (mode === 'rotating_oblate' || mode === 'oblate') {
      spec.shape = 'oblate';
      if (overrides.j2 === undefined) spec.j2 = null; // f'den türet
    } else if (mode === 'oblate_static') {
      spec.shape = 'oblate'; spec.omega = 0;
      if (overrides.j2 === undefined) spec.j2 = null;
    } else if (mode && mode !== 'custom') {
      throw new Error('Bilinmeyen rotation_mode: ' + mode);
    }
    if (overrides.rotation_period_h !== undefined && overrides.rotation_period_h !== null) {
      const per = Number(overrides.rotation_period_h);
      const sign = overrides.retrograde || per < 0 ? -1 : 1;
      spec.omega = sign * (2 * Math.PI) / (Math.abs(per) * 3600);
    }
    if (overrides.retrograde) spec.omega = -Math.abs(spec.omega);
    return new Planet(spec);
  }

  get mu() { return G * this.mass; }
  get g() { return this.mu / this.radius ** 2; }
  get density() { return this.mass / ((4 / 3) * Math.PI * this.radius ** 3); }
  get volume() { return (4 / 3) * Math.PI * this.radius ** 3; }
  get isOblate() { return this.shape === 'oblate'; }
  get isRotating() { return Math.abs(this.omega) > 0; }
  get rotationMode() {
    if (!this.isRotating) return this.isOblate ? 'oblate_static' : 'static';
    return this.isOblate ? 'rotating_oblate' : 'rotating_sphere';
  }
  get rotationPeriod() { return rotationPeriodFromRate(this.omega); }
  get equatorialRadius() { return this.isOblate ? this.radius * (1 - this.flattening) ** (-1 / 3) : this.radius; }
  get polarRadius() { return this.isOblate ? this.equatorialRadius * (1 - this.flattening) : this.radius; }
  get j2Value() { return Number(this.j2 || 0); }

  surfaceRadiusDir(u) {
    const n = norm(u) || 1;
    const x = u[0] / n, y = u[1] / n, z = u[2] / n;
    if (!this.isOblate) return this.radius;
    const re = this.equatorialRadius, rp = this.polarRadius;
    return 1 / Math.sqrt((x * x + y * y) / (re * re) + (z * z) / (rp * rp));
  }
  surfaceRadiusLat(latRad) {
    if (!this.isOblate) return this.radius;
    const re = this.equatorialRadius, rp = this.polarRadius;
    const c = Math.cos(latRad), s = Math.sin(latRad);
    return 1 / Math.sqrt(c * c / (re * re) + s * s / (rp * rp));
  }
  altitude(r) {
    const rn = norm(r);
    if (rn === 0) return 0;
    return rn - this.surfaceRadiusDir([r[0] / rn, r[1] / rn, r[2] / rn]);
  }
  surfaceNormal(r) {
    const rn = norm(r);
    if (!this.isOblate) return [r[0] / rn, r[1] / rn, r[2] / rn];
    const re = this.equatorialRadius, rp = this.polarRadius;
    const n = [r[0] / (re * re), r[1] / (re * re), r[2] / (rp * rp)];
    const nn = norm(n);
    return [n[0] / nn, n[1] / nn, n[2] / nn];
  }
  surfaceVelocity(r) {
    return [-this.omega * r[1], this.omega * r[0], 0];
  }
  potential(r) {
    const rn = norm(r);
    if (rn === 0) throw new Error('r=0 potansiyel tekili');
    let phi = -this.mu / rn;
    if (this.isOblate && this.j2Value !== 0) {
      const re = this.equatorialRadius;
      const cosTh = r[2] / rn;
      const p2 = 0.5 * (3 * cosTh * cosTh - 1);
      phi += this.mu * this.j2Value * re * re * p2 / rn ** 3;
    }
    return phi;
  }
  gravityAccel(r) {
    const rn = norm(r);
    if (rn === 0) throw new Error('r=0 çekim tekili');
    const mu = this.mu;
    const a = [-mu * r[0] / rn ** 3, -mu * r[1] / rn ** 3, -mu * r[2] / rn ** 3];
    if (this.isOblate && this.j2Value !== 0) {
      const re = this.equatorialRadius;
      const z2 = (r[2] / rn) ** 2;
      const fac = 1.5 * this.j2Value * mu * re * re / rn ** 5;
      a[0] += fac * r[0] * (5 * z2 - 1);
      a[1] += fac * r[1] * (5 * z2 - 1);
      a[2] += fac * r[2] * (5 * z2 - 3);
    }
    return a;
  }
  centrifugalAccel(r) {
    const w2 = this.omega * this.omega;
    return [w2 * r[0], w2 * r[1], 0];
  }
  effectiveGravity(r) {
    const a = this.gravityAccel(r), c = this.centrifugalAccel(r);
    return [a[0] + c[0], a[1] + c[1], a[2] + c[2]];
  }
  escapeSpeed(r) {
    const phi = this.potential(r);
    return phi >= 0 ? 0 : Math.sqrt(-2 * phi);
  }
  escapeSpeedSurface(latDeg = 0) {
    const lat = latDeg * DEG;
    const up = [Math.cos(lat), 0, Math.sin(lat)];
    return this.escapeSpeed(up.map((v) => v * this.surfaceRadiusDir(up)));
  }
  circularSpeed(radius) { return Math.sqrt(this.mu / radius); }
  surfaceGravityEffective(latDeg = 0) {
    const lat = latDeg * DEG;
    const up = [Math.cos(lat), 0, Math.sin(lat)];
    const r = up.map((v) => v * this.surfaceRadiusDir(up));
    return norm(this.effectiveGravity(r));
  }
  summary() {
    const per = this.rotationPeriod;
    const out = {
      name: this.name, shape: this.shape, rotation_mode: this.rotationMode,
      R_mean_m: this.radius, R_mean_earth: earthRadii(this.radius),
      R_equatorial_m: this.equatorialRadius, R_polar_m: this.polarRadius,
      mass_kg: this.mass, mass_earth: earthMasses(this.mass), mu_m3_s2: this.mu,
      g_gravitational_m_s2: this.g, g_gravitational_earth: earthGravities(this.g),
      density_kg_m3: this.density, density_g_cm3: this.density / 1000,
      escape_speed_mean_m_s: Math.sqrt(2 * this.mu / this.radius),
      circular_speed_mean_m_s: Math.sqrt(this.mu / this.radius),
      omega_rad_s: this.omega,
      rotation_period_s: Number.isFinite(per) ? per : null,
      rotation_period_h: Number.isFinite(per) ? per / 3600 : null,
      flattening: this.flattening, j2: this.j2Value,
      soi_radius_m: this.soi_radius, hill_radius_ref_m: this.hill_radius_ref,
      atmosphere: { ...this.atmosphere },
    };
    if (this.isRotating) {
      out.equatorial_effective_gravity_surface_m_s2 = this.surfaceGravityEffective(0);
      out.polar_effective_gravity_surface_m_s2 = this.surfaceGravityEffective(90);
    }
    if (this.isOblate) {
      out.escape_speed_surface_equator_m_s = this.escapeSpeedSurface(0);
      out.escape_speed_surface_pole_m_s = this.escapeSpeedSurface(90);
    }
    return out;
  }
}
