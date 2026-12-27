// Top / malzeme şablonları — kütle, yarıçap, yoğunluk, C_D
// Sabit kütleli spor topları ve yoğunluktan kütle hesaplayan malzeme bilyeleri.

export const OBJECT_TEMPLATES = [
  // --- Spor topları (gerçek kütle/yarıçap) ---
  { id: 'football', group: 'Spor topları', name: 'Futbol topu (FIFA ölçü)', mass: 0.43, radius: 0.11, density: null, cd: 0.47, note: 'm≈0.43 kg, r≈0.11 m, C_D≈0.47' },
  { id: 'basketball', group: 'Spor topları', name: 'Basketbol topu', mass: 0.62, radius: 0.12, density: null, cd: 0.47, note: 'm≈0.62 kg, r≈0.12 m' },
  { id: 'volleyball', group: 'Spor topları', name: 'Voleybol topu', mass: 0.27, radius: 0.105, density: null, cd: 0.47, note: 'm≈0.27 kg, r≈0.105 m' },
  { id: 'tennis', group: 'Spor topları', name: 'Tenis topu', mass: 0.057, radius: 0.0335, density: null, cd: 0.55, note: 'm≈57 g, r≈3.35 cm' },
  { id: 'golf', group: 'Spor topları', name: 'Golf topu', mass: 0.0459, radius: 0.02135, density: null, cd: 0.25, note: 'm≈45.9 g, r≈2.14 cm (çukur yüzey C_D≈0.25)' },
  { id: 'baseball', group: 'Spor topları', name: 'Beyzbol topu', mass: 0.145, radius: 0.0365, density: null, cd: 0.35, note: 'm≈145 g, r≈3.65 cm' },
  { id: 'billiard', group: 'Spor topları', name: 'Bilardo topu', mass: 0.17, radius: 0.0286, density: null, cd: 0.47, note: 'm≈170 g, r≈2.86 cm' },
  { id: 'pingpong', group: 'Spor topları', name: 'Masa tenisi topu', mass: 0.0027, radius: 0.02, density: null, cd: 0.47, note: 'm≈2.7 g, r≈2.0 cm' },
  // --- Malzeme bilyeleri (yoğunluktan kütle) ---
  { id: 'foam', group: 'Malzeme bilyeleri', name: 'Strafor / köpük', mass: null, radius: 0.11, density: 30, cd: 0.47, note: 'ρ≈30 kg/m³' },
  { id: 'pine', group: 'Malzeme bilyeleri', name: 'Ahşap (çam)', mass: null, radius: 0.11, density: 500, cd: 0.47, note: 'ρ≈500 kg/m³' },
  { id: 'oak', group: 'Malzeme bilyeleri', name: 'Ahşap (meşe)', mass: null, radius: 0.11, density: 700, cd: 0.47, note: 'ρ≈700 kg/m³' },
  { id: 'ice', group: 'Malzeme bilyeleri', name: 'Buz', mass: null, radius: 0.11, density: 917, cd: 0.47, note: 'ρ≈917 kg/m³' },
  { id: 'plastic', group: 'Malzeme bilyeleri', name: 'Plastik (ABS)', mass: null, radius: 0.11, density: 1050, cd: 0.47, note: 'ρ≈1050 kg/m³' },
  { id: 'rubber', group: 'Malzeme bilyeleri', name: 'Kauçuk', mass: null, radius: 0.11, density: 1200, cd: 0.47, note: 'ρ≈1200 kg/m³' },
  { id: 'glass', group: 'Malzeme bilyeleri', name: 'Cam', mass: null, radius: 0.11, density: 2500, cd: 0.47, note: 'ρ≈2500 kg/m³' },
  { id: 'granite', group: 'Malzeme bilyeleri', name: 'Taş / granit', mass: null, radius: 0.11, density: 2700, cd: 0.47, note: 'ρ≈2700 kg/m³' },
  { id: 'aluminum', group: 'Malzeme bilyeleri', name: 'Alüminyum', mass: null, radius: 0.11, density: 2700, cd: 0.47, note: 'ρ≈2700 kg/m³' },
  { id: 'steel', group: 'Malzeme bilyeleri', name: 'Çelik / demir bilye', mass: null, radius: 0.11, density: 7874, cd: 0.47, note: 'ρ≈7874 kg/m³' },
  { id: 'lead', group: 'Malzeme bilyeleri', name: 'Kurşun bilye', mass: null, radius: 0.11, density: 11340, cd: 0.47, note: 'ρ≈11340 kg/m³' },
  { id: 'gold', group: 'Malzeme bilyeleri', name: 'Altın bilye', mass: null, radius: 0.11, density: 19300, cd: 0.47, note: 'ρ≈19300 kg/m³' },
  { id: 'osmium', group: 'Malzeme bilyeleri', name: 'Osmiyum bilye (en yoğun element)', mass: null, radius: 0.11, density: 22590, cd: 0.47, note: 'ρ≈22590 kg/m³' },
  { id: 'custom', group: 'Özel', name: 'Özel (kendi değerlerim)', mass: 0.43, radius: 0.11, density: null, cd: 0.47, note: 'Serbest kütle ve yarıçap' },
];

export function getTemplate(id) {
  return OBJECT_TEMPLATES.find((t) => t.id === id) || OBJECT_TEMPLATES[0];
}
export function templateForObject(obj) {
  // Tam eşleşme aranamazsa custom döndür
  const t = OBJECT_TEMPLATES.find((x) => {
    if (Math.abs((x.radius ?? 0) - obj.radius) > 1e-9) return false;
    if (x.mass !== null && x.mass !== undefined) return Math.abs(x.mass - obj.mass) < 1e-9 * Math.max(1, obj.mass);
    if (x.density) {
      const m = x.density * (4 / 3) * Math.PI * x.radius ** 3;
      return Math.abs(m - obj.mass) < 1e-6 * Math.max(1e-6, m);
    }
    return false;
  });
  return t || getTemplate('custom');
}
export function massFromDensity(density, radius) {
  return density * (4 / 3) * Math.PI * radius ** 3;
}
export function objectFromTemplate(id, radiusOverride = null) {
  const t = getTemplate(id);
  const radius = radiusOverride !== null && radiusOverride !== undefined ? Number(radiusOverride) : t.radius;
  let mass;
  if (t.density) mass = massFromDensity(t.density, radius);
  else if (t.mass !== null && t.mass !== undefined) mass = t.mass;
  else mass = 0.43;
  return {
    name: t.name, mass, radius, drag_coefficient: t.cd, area: null,
    _template: t.id, _density: t.density,
  };
}

/** m·g (ağırlık) [N]: g_eff yüzeyde (yerel enlem) veya varsayılan gravitasyonel g. */
export function objectWeightOnPlanet(mass, planet, latitudeDeg = null) {
  if (!planet) return mass * 9.80665;
  const g = latitudeDeg === null ? planet.g : planet.surfaceGravityEffective(latitudeDeg);
  return mass * g;
}
export function templateGroups() {
  const groups = new Map();
  for (const t of OBJECT_TEMPLATES) {
    if (!groups.has(t.group)) groups.set(t.group, []);
    groups.get(t.group).push(t);
  }
  return groups;
}
