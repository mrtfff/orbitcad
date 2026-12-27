// Fırlatma geometrisi — launch.py'nin JS portu
import { DEG, TWO_PI, add, scale, norm, dot, normalize, cross } from './constants.js';

const CLEARANCE_EPS = 1e-6;

export function defaultLaunchConfig(c = {}) {
  const cfg = {
    altitude: Number(c.altitude ?? 0),
    latitude_deg: Number(c.latitude_deg ?? 0),
    longitude_deg: Number(c.longitude_deg ?? 0),
    azimuth_deg: Number(c.azimuth_deg ?? 90),
    elevation_deg: Number(c.elevation_deg ?? 0),
    speed: Number(c.speed ?? 7800),
    speed_frame: c.speed_frame || 'surface',
  };
  validateLaunchConfig(cfg);
  return cfg;
}
export function validateLaunchConfig(c) {
  if (!(c.altitude >= 0)) throw new Error('altitude negatif olamaz');
  if (c.latitude_deg < -90 || c.latitude_deg > 90) throw new Error('latitude_deg [-90, 90] aralığında olmalı');
  if (c.elevation_deg < -90 || c.elevation_deg > 90) throw new Error('elevation_deg [-90, 90] aralığında olmalı');
  if (!(c.speed >= 0)) throw new Error('speed negatif olamaz');
  if (c.speed_frame !== 'surface' && c.speed_frame !== 'inertial') throw new Error("speed_frame 'surface' veya 'inertial' olmalı");
}

export function localFrame(latitudeDeg, longitudeDeg = 0) {
  const lat = latitudeDeg * DEG, lon = longitudeDeg * DEG;
  const cl = Math.cos(lat), sl = Math.sin(lat), co = Math.cos(lon), so = Math.sin(lon);
  const up = [cl * co, cl * so, sl];
  const east = [-so, co, 0];
  const north = [-sl * co, -sl * so, cl];
  return { up, east, north, lat, lon };
}

/** Fırlatma noktası ve yerel çerçeve: oblate'te jeodezik enlem, kürede jeosentrik. */
export function launchPoint(planet, latitudeDeg, longitudeDeg = 0) {
  const { up, east, north, lat, lon } = localFrame(latitudeDeg, longitudeDeg);
  let rSurf;
  if (!planet.isOblate) {
    rSurf = scale(up, planet.radius);
  } else {
    const re = planet.equatorialRadius;
    const e2 = 2 * planet.flattening - planet.flattening ** 2;
    const N = re / Math.sqrt(1 - e2 * Math.sin(lat) ** 2);
    rSurf = [N * Math.cos(lat) * Math.cos(lon), N * Math.cos(lat) * Math.sin(lon), N * (1 - e2) * Math.sin(lat)];
  }
  return { rSurf, up, east, north };
}

export function launchState(planet, launchIn, ballRadius = 0) {
  const launch = defaultLaunchConfig(launchIn);
  if (ballRadius < 0) throw new Error('ball_radius negatif olamaz');
  const { rSurf, up, east, north } = launchPoint(planet, launch.latitude_deg, launch.longitude_deg);
  const latRad = launch.latitude_deg * DEG;
  const gamma = launch.elevation_deg * DEG;
  const az = launch.azimuth_deg * DEG;
  const horiz = add(scale(east, Math.sin(az)), scale(north, Math.cos(az)));
  const dir = normalize(add(scale(horiz, Math.cos(gamma)), scale(up, Math.sin(gamma))));
  const r0 = add(rSurf, scale(up, launch.altitude + ballRadius + CLEARANCE_EPS));
  const vSurface = planet.surfaceVelocity(r0);
  const vRel = scale(dir, launch.speed);
  const v0 = launch.speed_frame === 'surface' ? add(vRel, vSurface) : [...vRel];
  let incl = null;
  if (Math.abs(Math.cos(gamma)) > 1e-12) {
    incl = Math.acos(Math.min(1, Math.max(-1, Math.sin(az) * Math.cos(latRad)))) / DEG;
  }
  const meta = {
    latitude_deg: launch.latitude_deg, longitude_deg: launch.longitude_deg,
    altitude_platform_m: launch.altitude, ball_radius_m: ballRadius,
    r_surface_m: norm(rSurf), r0_m: norm(r0),
    clearance0_m: planet.altitude(r0) - ballRadius,
    v_surface_m_s: norm(vSurface), v_surface_vector_m_s: vSurface,
    v_rel_m_s: norm(vRel), v0_m_s: norm(v0), speed_frame: launch.speed_frame,
    elevation_deg: launch.elevation_deg, azimuth_deg: launch.azimuth_deg,
    direction_vector: dir, inclination_deg: incl,
    equatorial_rotation_boost_m_s: planet.isRotating ? planet.omega * planet.equatorialRadius : 0,
  };
  return { r0, v0, meta };
}
