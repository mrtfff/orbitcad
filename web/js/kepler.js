// Analitik iki-cisim yayılımı — kepler.py'nin JS portu
import { add, scale, dot, cross, norm, normalize, TWO_PI } from './constants.js';
import { orbitElements } from './elements.js';

export function solveKeplerElliptic(M, e, tol = 1e-14, maxIter = 100) {
  if (!(e >= 0 && e < 1)) throw new Error('Eliptik Kepler için 0 <= e < 1 gerekli');
  let Mmod = M % TWO_PI;
  if (Mmod < 0) Mmod += TWO_PI;
  let E;
  if (e < 0.8) E = Mmod + e * Math.sin(Mmod);
  else E = Mmod + 0.85 * e * (Math.sin(Mmod) >= 0 ? 1 : -1);
  let converged = false;
  for (let k = 0; k < maxIter; k++) {
    const s = Math.sin(E), c = Math.cos(E);
    const f = E - e * s - Mmod;
    const fp = 1 - e * c;
    if (Math.abs(fp) < 1e-15) break;
    const dE = -f / fp;
    E += dE;
    if (Math.abs(dE) < tol) { converged = true; break; }
  }
  if (!converged) {
    let lo = 0, hi = TWO_PI;
    for (let k = 0; k < 150; k++) {
      const mid = 0.5 * (lo + hi);
      if (mid - e * Math.sin(mid) < Mmod) lo = mid; else hi = mid;
    }
    E = 0.5 * (lo + hi);
  }
  return E;
}

export function solveKeplerHyperbolic(M, e, tol = 1e-14, maxIter = 100) {
  if (!(e > 1)) throw new Error('Hiperbolik Kepler için e > 1 gerekli');
  let H;
  if (Math.abs(M) < 1) H = Math.sign(M) * (6 * Math.abs(M) / e) ** (1 / 3);
  else H = Math.sign(M) * Math.asinh(Math.abs(M) / e);
  for (let k = 0; k < maxIter; k++) {
    const sh = Math.sinh(H), ch = Math.cosh(H);
    const f = e * sh - H - M;
    const fp = e * ch - 1;
    const dH = -f / fp;
    H += dH;
    if (Math.abs(dH) < tol * (1 + Math.abs(H))) break;
  }
  return H;
}

export function solveBarker(Mp, tol = 1e-14, maxIter = 100) {
  let D = Mp !== 0 ? Math.sign(Mp) * Math.cbrt(3 * Math.abs(Mp)) : 0;
  for (let k = 0; k < maxIter; k++) {
    const f = D + D ** 3 / 3 - Mp;
    const fp = 1 + D * D;
    const dD = -f / fp;
    D += dD;
    if (Math.abs(dD) < tol * (1 + Math.abs(D))) break;
  }
  return D;
}

export function propagateKepler(r0In, v0In, mu, t, planet = null) {
  const r0 = [...r0In], v0 = [...v0In];
  mu = Number(mu);
  const els = orbitElements(r0, v0, mu, null);
  if (els.radial) throw new Error('Radyal yörünge (h=0) için analitik Kepler yayılımı desteklenmiyor');
  const { ehat, qhat, e, p } = els;
  const info = { conic: els.conic, e, a: els.a, p };
  if (e < 1 - 1e-10) {
    let a = els.a;
    if (!Number.isFinite(a) || a <= 0) a = 0.5 * p / (1 - e * e);
    const n = Math.sqrt(mu / a ** 3);
    const rhat = normalize(r0);
    const nu0 = Math.atan2(dot(rhat, qhat), dot(rhat, ehat));
    const E0 = Math.atan2(Math.sqrt(Math.max(0, 1 - e * e)) * Math.sin(nu0), e + Math.cos(nu0));
    const M0 = E0 - e * Math.sin(E0);
    const Mun = M0 + n * t;
    const revs = Math.floor(Mun / TWO_PI);
    const M = Mun - revs * TWO_PI;
    const E = solveKeplerElliptic(M, e);
    const r = a * (1 - e * Math.cos(E));
    const nu = Math.atan2(Math.sqrt(Math.max(0, 1 - e * e)) * Math.sin(E), Math.cos(E) - e);
    const cn = Math.cos(nu), sn = Math.sin(nu);
    const rVec = scale(add(scale(ehat, cn), scale(qhat, sn)), r);
    const h = Math.sqrt(mu * p);
    const vVec = scale(add(scale(ehat, -sn), scale(qhat, e + cn)), mu / h);
    info.revolutions = revs; info.E = E; info.M = M; info.n = n; info.period = TWO_PI / n;
    return { r: rVec, v: vVec, info };
  }
  if (e > 1 + 1e-10) {
    const pVal = p;
    const aAbs = pVal / (e * e - 1);
    const nH = Math.sqrt(mu / aAbs ** 3);
    const rhat = normalize(r0);
    const nu0 = Math.atan2(dot(rhat, qhat), dot(rhat, ehat));
    const k = Math.sqrt((e - 1) / (e + 1));
    const th = Math.max(-1 + 1e-15, Math.min(1 - 1e-15, k * Math.tan(0.5 * nu0)));
    const H0 = 2 * Math.atanh(th);
    const M0 = e * Math.sinh(H0) - H0;
    const M = M0 + nH * t;
    const H = solveKeplerHyperbolic(M, e);
    const ch = Math.cosh(H), sh = Math.sinh(H);
    const r = aAbs * (e * ch - 1);
    const nu = Math.atan2(Math.sqrt(e * e - 1) * sh, e - ch);
    const cn = Math.cos(nu), sn = Math.sin(nu);
    const rVec = scale(add(scale(ehat, cn), scale(qhat, sn)), r);
    const h = Math.sqrt(mu * pVal);
    const vVec = scale(add(scale(ehat, -sn), scale(qhat, e + cn)), mu / h);
    info.revolutions = 0; info.H = H; info.M = M; info.aAbs = aAbs; info.nH = nH;
    return { r: rVec, v: vVec, info };
  }
  // Parabolik
  const pVal = p;
  const kappa = 0.5 * Math.sqrt(pVal ** 3 / mu);
  const rhat = normalize(r0);
  const nu0 = Math.atan2(dot(rhat, qhat), dot(rhat, ehat));
  const D0 = Math.tan(0.5 * nu0);
  const Mp0 = D0 + D0 ** 3 / 3;
  const Mp = Mp0 + t / kappa;
  const D = solveBarker(Mp);
  const nu = 2 * Math.atan(D);
  const r = 0.5 * pVal * (1 + D * D);
  const cn = Math.cos(nu), sn = Math.sin(nu);
  const rVec = scale(add(scale(ehat, cn), scale(qhat, sn)), r);
  const h = Math.sqrt(mu * pVal);
  const vVec = scale(add(scale(ehat, -sn), scale(qhat, 1 + cn)), mu / h);
  info.revolutions = 0; info.D = D; info.Mp = Mp; info.kappa = kappa;
  return { r: rVec, v: vVec, info };
}

export function propagateKeplerTimes(r0, v0, mu, times) {
  const rs = [], vs = [];
  for (const t of times) {
    const out = propagateKepler(r0, v0, mu, t);
    rs.push(out.r); vs.push(out.v);
  }
  return { rs, vs };
}

// Radyal (h=0) yörünge için hedef yarıçapa ulaşma süresi (Simpson integrali)
function radialTimeToRadius(r0, vr0, mu, target) {
  if (target <= r0) return 0;
  const energy = 0.5 * vr0 * vr0 - mu / r0;
  if (energy < 0) return null;
  const f = (r) => 1 / Math.sqrt(Math.max(2 * energy + 2 * mu / r, 1e-300));
  const n = 400;
  const h = (target - r0) / n;
  let s = f(r0) + f(target);
  for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(r0 + i * h);
  return (h / 3) * s;
}

/** Analitik Kepler ile hedef yarıçapa ulaşma süresi; ulaşılamıyorsa null. */
export function timeToRadius(r0, v0, mu, target, maxTime = 1e14) {
  const rn0 = norm(r0);
  if (target <= rn0) return 0;
  const els = orbitElements(r0, v0, mu);
  if (els.bound) {
    if (els.ra === null || els.ra < target) return null;
  }
  if (els.radial) {
    const rhat = normalize(r0);
    return radialTimeToRadius(rn0, dot(v0, rhat), mu, target);
  }
  const tScale = TWO_PI * Math.sqrt(rn0 ** 3 / mu);
  const vn = Math.max(norm(v0), 1e-9);
  let hi = Math.max(tScale, 10 * rn0 / vn, 1e-6);
  const reached = (t) => {
    try { return norm(propagateKepler(r0, v0, mu, t).r) >= target; } catch { return false; }
  };
  let ok = false;
  for (let k = 0; k < 80; k++) {
    if (reached(hi)) { ok = true; break; }
    hi *= 2;
    if (hi > maxTime) break;
  }
  if (!ok) return null;
  let lo = 0;
  for (let k = 0; k < 90; k++) {
    const mid = 0.5 * (lo + hi);
    if (reached(mid)) hi = mid; else lo = mid;
  }
  return 0.5 * (lo + hi);
}
