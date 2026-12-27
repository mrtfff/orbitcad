// Yörünge elemanları, enerji, açısal momentum — elements.py'nin JS portu
import {
  add, scale, dot, cross, norm, normalize, sub, addScaled, clamp, TWO_PI,
} from './constants.js';

const E_CIRCULAR_TOL = 1e-8;
const E_PARABOLIC_TOL = 1e-8;
const H_REL_TOL = 1e-12;

export function specificEnergy(r, v, mu = null, planet = null) {
  const vn2 = dot(v, v);
  if (planet) return 0.5 * vn2 + planet.potential(r);
  if (mu === null) throw new Error('mu veya planet verilmeli');
  return 0.5 * vn2 - mu / norm(r);
}
export function angularMomentum(r, v) { return cross(r, v); }

export function eccentricityVector(r, v, mu) {
  const rn = norm(r);
  const h = cross(r, v);
  return sub(scale(cross(v, h), 1 / mu), scale(r, 1 / rn));
}

export function keplerPeriod(a, mu) {
  if (a <= 0) throw new Error('Eliptik yörünge için a > 0 olmalı');
  return TWO_PI * Math.sqrt(a ** 3 / mu);
}
export function meanMotion(a, mu) {
  if (a <= 0) throw new Error('Eliptik yörünge için a > 0 olmalı');
  return Math.sqrt(mu / a ** 3);
}
export function hillRadius(a, m, M) { return a * (m / (3 * M)) ** (1 / 3); }
export function laplaceSoi(a, m, M) { return a * (m / M) ** 0.4; }
export function normAngle(x) { let a = x % TWO_PI; if (a < 0) a += TWO_PI; return a; }

/**
 * Durum vektöründen yörünge elemanları.
 * planet verilirse J2 potansiyeli enerjiye dahildir (Python orbit_elements ile aynı).
 */
export function orbitElements(r, v, mu = null, planet = null, eTol = 1e-9) {
  const muVal = planet ? planet.mu : mu;
  if (muVal === null || muVal === undefined) throw new Error('mu veya planet verilmeli');
  const rn = norm(r), vn = norm(v);
  if (rn <= 0) throw new Error('r=0 için yörünge elemanı tanımsız');
  const hvec = cross(r, v);
  const hn = norm(hvec);
  const energy = specificEnergy(r, v, muVal, planet);
  const radial = hn <= H_REL_TOL * rn * vn + 1e-30;
  let evec, e, p, rp, ra, a, aAbs, period, nm, inc, raan, argp, nu, gamma, conic, ehat, qhat, hhat, rpVec, raVec;
  if (radial) {
    evec = scale(normalize(r), -1);
    e = 1; p = 0; rp = 0; ra = null;
    a = Math.abs(energy) > 1e-14 * muVal / rn ? -muVal / (2 * energy) : Infinity;
    aAbs = Math.abs(a);
    ehat = evec; qhat = null; hhat = null;
    period = null; nm = null;
    inc = 0; raan = 0; argp = 0;
    nu = dot(v, r) >= 0 ? 0 : Math.PI;
    gamma = vn > 0 ? Math.sign(dot(v, r)) * Math.PI / 2 : 0;
    conic = 'radial';
    rpVec = null; raVec = null;
  } else {
    hhat = scale(hvec, 1 / hn);
    evec = sub(scale(cross(v, hvec), 1 / muVal), scale(r, 1 / rn));
    e = norm(evec);
    p = hn * hn / muVal;
    if (e < eTol) { conic = 'circular'; e = 0; }
    else if (e < 1 - eTol) conic = 'elliptic';
    else if (Math.abs(e - 1) <= eTol) conic = 'parabolic';
    else conic = 'hyperbolic';

    if (conic === 'circular') {
      rp = p; ra = p; a = p;
      period = TWO_PI * Math.sqrt(a ** 3 / muVal);
      nm = Math.sqrt(muVal / a ** 3);
    } else if (conic === 'elliptic') {
      a = p / (1 - e * e); rp = p / (1 + e); ra = p / (1 - e);
      period = TWO_PI * Math.sqrt(a ** 3 / muVal);
      nm = Math.sqrt(muVal / a ** 3);
    } else if (conic === 'parabolic') {
      a = Infinity; rp = 0.5 * p; ra = null; period = null; nm = null;
    } else {
      a = p / (1 - e * e); // negatif
      rp = p / (1 + e); ra = null; period = null; nm = null;
    }
    aAbs = Math.abs(a);
    ehat = e > eTol ? scale(evec, 1 / e) : normalize(r);
    qhat = normalize(cross(hhat, ehat));
    const rhat = scale(r, 1 / rn);
    nu = normAngle(Math.atan2(dot(rhat, qhat), dot(rhat, ehat)));
    inc = Math.acos(clamp(hhat[2], -1, 1));
    const nvec = cross([0, 0, 1], hvec);
    const nn = norm(nvec);
    let nhat = null;
    if (nn > 1e-12 * hn) {
      nhat = scale(nvec, 1 / nn);
      raan = normAngle(Math.atan2(nhat[1], nhat[0]));
      if (e > eTol) argp = normAngle(Math.atan2(dot(cross(nhat, ehat), hhat), dot(nhat, ehat)));
      else argp = 0;
    } else {
      raan = 0;
      if (e > eTol) argp = normAngle(Math.atan2(ehat[1], ehat[0]));
      else argp = 0;
    }
    const vr = dot(v, rhat), vt = hn / rn;
    gamma = Math.atan2(vr, vt);
    if (conic !== 'circular' && e > eTol) {
      rpVec = scale(ehat, rp);
      raVec = ra !== null ? scale(ehat, -ra) : null;
    } else {
      rpVec = [...r]; // dairesel: mevcut konum
      raVec = conic === 'circular' ? [...r] : null;
    }
  }
  const bound = energy < 0;
  const escapesEnergy = energy >= 0;
  const els = {
    mu: muVal, r: rn, v: vn, energy, h: hn, hVec: hvec, e, eVec: evec, a, aAbs, p, rp, ra,
    period, meanMotion: nm, i: inc, raan, argp, nu, flightPathAngle: gamma, conic, radial,
    bound, escapesEnergy, rpVec, raVec, periapsisClearance: null, ehat, qhat,
  };
  if (planet && !radial && rpVec) {
    els.periapsisClearance = norm(rpVec) - planet.surfaceRadiusDir(normalize(rpVec));
  }
  return els;
}

export function orbitClearsSurface(els, planet, ballRadius = 0, nSamples = 720) {
  if (els.radial) return null;
  if (els.e < 1 - E_PARABOLIC_TOL) {
    if (!els.ehat || !els.qhat) return null;
    let minC = Infinity;
    for (let i = 0; i < nSamples; i++) {
      const nu = (TWO_PI * i) / nSamples;
      const rs = els.p / (1 + els.e * Math.cos(nu));
      const d = add(scale(els.ehat, Math.cos(nu)), scale(els.qhat, Math.sin(nu)));
      const c = rs - planet.surfaceRadiusDir(d) - ballRadius;
      if (c < minC) minC = c;
    }
    return minC > -1e-6 * planet.radius;
  }
  if (els.rpVec) {
    if (els.rp <= planet.radius + ballRadius) return false;
    return norm(els.rpVec) - planet.surfaceRadiusDir(normalize(els.rpVec)) - ballRadius > 0;
  }
  return null;
}

// Aktif dönme matrisleri (3-1-3) — Python state_from_elements ile aynı
function rot3(th) { const c = Math.cos(th), s = Math.sin(th); return [[c, -s, 0], [s, c, 0], [0, 0, 1]]; }
function rot1(th) { const c = Math.cos(th), s = Math.sin(th); return [[1, 0, 0], [0, c, -s], [0, s, c]]; }
function matMul(A, B) {
  const C = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) for (let k = 0; k < 3; k++) C[i][j] += A[i][k] * B[k][j];
  return C;
}
function matVec(A, x) {
  return [A[0][0] * x[0] + A[0][1] * x[1] + A[0][2] * x[2],
          A[1][0] * x[0] + A[1][1] * x[1] + A[1][2] * x[2],
          A[2][0] * x[0] + A[2][1] * x[1] + A[2][2] * x[2]];
}
function perifocalToInertial(raan, inc, argp) {
  return matMul(matMul(rot3(raan), rot1(inc)), rot3(argp));
}

export function stateFromElements(a, e, i, raan, argp, nu, mu) {
  if (e >= 1 && a > 0) throw new Error('Hiperbolik yörünge için a negatif olmalı');
  if (!Number.isFinite(a)) throw new Error('Parabolik yörünge için state_from_parabolic kullanın');
  const p = a * (1 - e * e);
  if (!(p > 0)) throw new Error('p = a(1-e^2) pozitif olmalı');
  const rpf = scale([Math.cos(nu), Math.sin(nu), 0], p / (1 + e * Math.cos(nu)));
  const vpf = scale([-Math.sin(nu), e + Math.cos(nu), 0], Math.sqrt(mu / p));
  const Q = perifocalToInertial(raan, i, argp);
  return { r: matVec(Q, rpf), v: matVec(Q, vpf) };
}

export function stateFromParabolic(p, i, raan, argp, nu, mu) {
  const rpf = scale([Math.cos(nu), Math.sin(nu), 0], p / (1 + Math.cos(nu)));
  const vpf = scale([-Math.sin(nu), 1 + Math.cos(nu), 0], Math.sqrt(mu / p));
  const Q = perifocalToInertial(raan, i, argp);
  return { r: matVec(Q, rpf), v: matVec(Q, vpf) };
}

export function fmtFixed(x, n = 4) { return Number.isFinite(x) ? x.toFixed(n) : '—'; }
