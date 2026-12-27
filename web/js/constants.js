// Fiziksel sabitler ve vektör yardımcıları (JS portu / Python constants.py ile uyumlu)
export const G = 6.67430e-11;
export const G0 = 9.80665;
export const EARTH_MU = 3.986004418e14; // IERS 2010 / WGS 84 (IAU 2015 nominal yuvarlanmış 3.986004e14)
export const EARTH_MASS = EARTH_MU / G;
export const EARTH_MEAN_RADIUS = 6.3710e6;
export const EARTH_EQUATORIAL_RADIUS = 6.378137e6;
export const EARTH_POLAR_RADIUS = 6.356752314245e6;
export const EARTH_FLATTENING = 1 / 298.257223563;
export const EARTH_OMEGA = 7.2921150e-5;
export const EARTH_J2 = 1.08262668e-3;
export const SUN_MU = 1.32712440018e20;
export const SUN_MASS = SUN_MU / G;
export const AU = 1.495978707e11;
export const DAY = 86400;
export const SIDEREAL_DAY = 86164.0905;
export const DEG = Math.PI / 180;
export const RAD2DEG = 180 / Math.PI;
export const TWO_PI = 2 * Math.PI;
export const DENSITY_ICE = 917;
export const DENSITY_REGOLITH = 1500;
export const DENSITY_ROCK = 2700;
export const DENSITY_IRON = 7874;
export const DENSITY_OSMIUM = 22590;

// --- vektör yardımcıları (küçük diziler) ---
export const v3 = (x = 0, y = 0, z = 0) => [x, y, z];
export const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
export const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
export const scale = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
export const addScaled = (a, b, s) => [a[0] + b[0] * s, a[1] + b[1] * s, a[2] + b[2] * s];
export const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
export const cross = (a, b) => [
  a[1] * b[2] - a[2] * b[1],
  a[2] * b[0] - a[0] * b[2],
  a[0] * b[1] - a[1] * b[0],
];
export const norm = (a) => Math.hypot(a[0], a[1], a[2]);
export const normalize = (a) => {
  const n = norm(a);
  return n > 0 ? [a[0] / n, a[1] / n, a[2] / n] : [0, 0, 0];
};
export const vdist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
export const rotationRateFromPeriod = (periodS) => (periodS > 0 ? TWO_PI / periodS : 0);
export const rotationPeriodFromRate = (omega) => (omega === 0 ? Infinity : TWO_PI / Math.abs(omega));
export const earthRadii = (x) => x / EARTH_MEAN_RADIUS;
export const earthGravities = (x) => x / (EARTH_MU / (EARTH_MEAN_RADIUS ** 2));
export const earthMasses = (x) => x / EARTH_MASS;
