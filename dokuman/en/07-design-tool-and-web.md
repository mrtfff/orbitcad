# 07 — Design: Python Calculation Tool and the Upcoming Web Application

> **Scope:** Architecture built according to the user's decisions: Python calculation and graphics first, then the web app (Three.js and technical drawing as separate pages). This chapter explains how the tool is built and how the web app will be built; the physics is in chapters 01–06.
>
> **Related files:** `tasarim/00-MIMARI.md`, `arac/README.md`, `arac/orbit_tool/`, `arac/ornekler/`, `web/` (empty for now).

## 7.1 Requirements (user decisions)

| Topic | Decision |
|---|---|
| Order | Deep research + bilingual documentation first; then formulas + validation; design; prototype. Research, docs and the Python prototype are in place; the web app is the next step. |
| Language | TR + EN. Depth: derivations + tables + code. |
| Physics | Object launched around a planet; pure two-body Newton. J2 oblateness, rotating frame, optional atmosphere, impulse/continuous thrust, optional bounce are separate models. |
| Planet inputs | R, M, g, ρ fully linked; any two of the four are independent. |
| Shape/rotation | (A) static sphere, (B) rotating sphere, (C) rotating + oblate (J2), selectable separately. |
| Launch | Angle fully adjustable; surface or altitude; speed, mass, ball radius, latitude, azimuth, etc. |
| Collision | Impact + optional bounce (restitution, friction). |
| Escape | Two separate definitions: energy threshold ($\varepsilon\ge0$) and SOI crossing. |
| Methods | Analytic Kepler + DOP853 + RK4 + `all` (cross-validation). |
| Units/scale | SI + Earth multiples; realistic planets + small planets. |
| Web UI | Three.js and technical-drawing pages separate; selectable cameras; sliders + drag-launch + presets + save planet; filterable indicators; no audio/video; theme irrelevant. |
| Technology | Python first (computation + graphics), then web. |

## 7.2 Python core architecture

```
Input (JSON / CLI / Python API)
  └─► config_file.py → SimulationConfig
        ├─ planet.py     Planet, Atmosphere   (R↔M↔g↔ρ, shape, J2, surface, potential)
        ├─ launch.py     LaunchConfig → r0, v0 (ENU, geodetic/geocentric, rotating surface)
        ├─ forces.py     ObjectSpec, ThrustSpec, drag, thrust
        ├─ elements.py   state ↔ elements, surface clearance, Hill/Laplace
        ├─ kepler.py     analytic ellipse/parabola/hyperbola
        └─ simulate.py   DOP853 | RK4 | kepler | all; events; bounce
              ├─ analysis.py   horizontal-launch thresholds, summaries
              ├─ plots.py      PNG (2D, 3D, overview panels)
              └─ verify.py     19 checks + report
```

### 7.2.1 Main data structures

- `Planet`: `mass`, `radius` (volumetric mean R), `omega`, `shape` (`sphere`/`oblate`), `flattening`, `j2`, `atmosphere`, `soi_radius`, `hill_radius_ref`; derived `mu`, `g`, `density`, `equatorial_radius`, `polar_radius`, `rotation_mode`, surface/gravity/escape methods. `from_parameters(R, M, g, rho, ...)` requires exactly two values; `with_linked(...)` returns a new planet.
- `LaunchConfig`: `altitude` (platform height, m), `latitude_deg`, `longitude_deg`, `azimuth_deg` (clockwise from north), `elevation_deg` (above local horizontal), `speed`, `speed_frame` (`surface`/`inertial`).
- `ObjectSpec`: `mass`, `radius`, `drag_coefficient`, `area` (None → $\pi r^2$), `name`.
- `ThrustSpec`: `mode` (`impulse`/`constant`), `delta_v`, `direction` (`prograde`, `retrograde`, `radial_out`, `radial_in`, `tangential`, `fixed`), `fixed_vector`, `thrust_N`, `isp_s`, `propellant_mass_kg`, `max_duration_s`. With continuous thrust, `object.mass` is dry mass; initial mass = dry + propellant.
- `SimulationConfig`: above + `bounce`, `restitution`, `friction`, `atmosphere_enabled` (`None` → planet preset), `use_j2` (`None` → if oblate), `soi_radius`, `duration_s`, `revolutions` (auto duration), `stop_radius`, `max_bounces`, `rest_tolerance`, `method`, `rtol`, `atol_pos`, `atol_vel`, `rk4_dt`, `n_samples`.
- `SimulationResult`: `status`, `initial_state`, `planet_summary`, `config_summary`, `initial_elements`, `final_elements`, `escape_definitions`, `events`, `diagnostics`, `multi_revolution`, `samples`, `comparisons`, `messages`; `to_dict`, `save_json`, `save_csv`.

### 7.2.2 Status and events

`status`: `impact`, `rest`, `escaped`, `orbiting`, `suborbital`, `time_end` (details in 05 §5.4). `escape_definitions` keeps the two definitions separate:

```json
"escape_definitions": {
  "energy_threshold": {"reached": true, "time_s": 0.0, "initial_energy_J_kg": 7256230.0},
  "soi": {"configured_radius_m": 40000000.0, "crossed": true, "time_s": 5888.75}
}
```

Example 03 (hyperbolic escape): energy threshold satisfied at $t=0$; SOI radius 40,000 km crossed at 5888.75 s; stop radius 80,000 km reached at 13685.7 s.

### 7.2.3 Automatic duration and stopping

- Bound elliptic: `duration = revolutions × period` (default 3; examples 1–20).
- Unbound (parabolic/hyperbolic/radial escape): `stop_radius = user value or planet.soi_radius or 100 R`; automatic end time is the analytic time to reach this radius × 1.05 (numeric quadrature for radial).
- User `duration_s` overrides; impact/bounce events may still stop earlier.
- A bound orbit intersecting the surface is stopped by the impact event.

## 7.3 CLI and JSON usage

```bash
python3 arac/hesapla.py presets
python3 arac/hesapla.py run --config arac/ornekler/02-dunya-yatay-firlatma-eliptik.json \
  --outdir arac/cikti/ornek-02 --prefix eliptik
python3 arac/hesapla.py run --preset earth --rotation-mode static \
  --altitude-km 400 --speed-kms 8.2 --azimuth-deg 0 --elevation-deg 0 \
  --speed-frame inertial --no-atmosphere --revolutions 2 --method all \
  --outdir arac/cikti/hizli --prefix deneme
python3 arac/hesapla.py sweep --preset earth --rotation-mode static --altitude-km 400 --n 120
python3 arac/hesapla.py verify
python3 -m pytest arac/tests -q
```

Example JSON:

```json
{
  "planet": {"preset": "earth", "rotation_mode": "static", "atmosphere": {"enabled": false}},
  "launch": {"altitude": 400000, "latitude_deg": 0, "azimuth_deg": 0,
             "elevation_deg": 0, "speed": 8200, "speed_frame": "inertial"},
  "object": {"name": "ball", "mass": 0.43, "radius": 0.11, "drag_coefficient": 0.47},
  "thrust": {"mode": "constant", "thrust_N": 10, "isp_s": 300,
             "propellant_mass_kg": 1.0, "direction": "prograde"},
  "atmosphere_enabled": false,
  "use_j2": false,
  "bounce": false, "restitution": 0.5, "friction": 0.0,
  "soi_radius_m": 40000000, "stop_radius_m": 80000000,
  "revolutions": 2, "duration_s": null,
  "method": "all", "rtol": 1e-11, "atol_pos_m": 1e-5, "atol_vel_m_s": 1e-8,
  "n_samples": 2500
}
```

Planet alternatives:

- `{"preset": "earth", "R_m": 6371000, "M_kg": 5.97222e24}`: replace two linked parameters.
- `{"preset": "mars", "rotation_period_h": 24.6229, "shape": "oblate", "flattening": 0.00589, "j2": 0.00196045}`.
- `{"name": "Custom", "R_m": 1000000, "rho_kg_m3": 2700, "rotation_mode": "static"}` (without a preset, exactly two parameters are required).
- `atmosphere`: `enabled`, `rho0`, `scale_height`, `top_altitude` (aliases `rho0_kg_m3`, `scale_height_m`, `top_altitude_m`).
- `rotation_mode`: `static` (non-rotating sphere), `rotating` (rotating sphere), `rotating_oblate` (rotating + oblate), `oblate_static` (testing).

## 7.4 Example scenarios

| # | File | Demonstrates | Method |
|---|---|---|---|
| 01 | `01-dunya-400km-dairesel.json` | 400 km circular LEO; DOP853–RK4–Kepler comparison | all |
| 02 | `02-dunya-yatay-firlatma-eliptik.json` | 8200 m/s horizontal launch → ellipse ($e=0.142$, $r_a=9016$ km) | all |
| 03 | `03-dunya-kacis-hiperbolik.json` | 11.5 km/s → hyperbola; energy threshold $t=0$, SOI 5889 s | dop853 |
| 04 | `04-dunya-atmosfer-sekme.json` | Football dropped from 10 m; drag + 10 bounces, rest | dop853 |
| 05 | `05-dunya-roket-surekli-itki.json` | 10 N / 300 s rocket from LEO; orbit rises | dop853 |
| 06 | `06-dunya-donen-oblate-j2.json` | Oblate Earth + J2, i=51.6°, 10 rev; nodal precession, $h_z$ conserved | dop853 |
| 07 | `07-ay-100km-dairesel.json` | 100 km lunar circular orbit | all |
| 08 | `08-gezengenek-1km-kaya.json` | 1 km rock planet; $\mu=754.8$ m³/s², $v_c=0.8645$ m/s | all |
| 09 | `09-dunya-egik-atis-suruklemeli.json` | 1 km, 45°, 2500 m/s with drag; impact at 60.4 s | dop853 |
| 10 | `10-dunya-donen-ekvator-dogus.json` | Rotating Earth, eastward 7800 m/s relative to surface → ellipse | dop853 |

Outputs are stored under `arac/cikti/ornek-*/` (JSON, CSV, PNG); the speed sweep is in `arac/cikti/ornek-sweep/`; the validation report is `arac/cikti/dogrulama-raporu.md`.

## 7.5 Web application design (implemented — 2026-12-27)

> **Status:** The design in this section is implemented under `web/`: pure JS ES modules (core in `web/js/`), a Three.js 0.188 3D viewport, a local KaTeX 0.16 formulas page, a 2D technical drawing page (SVG + PNG + DXF R12), and in-browser validation (16 checks). Everything runs offline (vendored files in `web/vendor/`).
> Run: `cd web && python3 -m http.server 8080` → `http://127.0.0.1:8080/`. Pages: `index.html` (3D), `teknik.html`, `formuller.html`, `dogrulama.html`.
> Tests: `cd web && node --test tests/core.test.mjs` (14 tests) and `python3 tests/e2e_web.py` (Playwright, 170 checks, real browser). Adaptive Dormand–Prince RK45 + RK4 + analytic Kepler comparison is used instead of DOP853. In the 3D view the planet surface rotates with the physical ω·t; the timeline's Tur and Göster [first]–[last] fields let multi-revolution orbits be viewed and played over a chosen revolution window (the full simulation is retained). Details in `web/README.md`.

### 7.5.1 Pages

| Page | Content |
|---|---|
| **3D Simulation** (`/`) | Three.js: planet (sphere/oblate, axis, equator), orbit trail (tube/line), ball, velocity vector, local orbit plane; left parameter panel; bottom telemetry panel (filterable cards); time bar and play/pause; event markers (impact, $\varepsilon=0$, SOI); camera selector. |
| **Technical Drawing** (`/teknik`) | Canvas 2D/SVG: orbit-plane projection, scale bar, periapsis/apoapsis markers, velocity/position vectors, parameter box, altitude–time, speed–time, $\varepsilon/h$–time charts, multi-revolution trace; PNG/SVG export. |
| **Formulas** (`/formuller`) | Searchable TR/EN formula cards generated from `formuller.json`, symbols, assumptions, code mapping. |
| **Validation** (`/dogrulama`) | Cards for the 19 checks and comparison charts; "run again" using the JS core. |

### 7.5.2 Shared controls

1. **Planet:** preset dropdown + "Custom"; two independent fields among R, M, g, ρ, the other two automatic; mode (static sphere / rotating sphere / rotating+oblate); Ω as period or rad/s; f, J2; atmosphere toggle and $\rho_0, H, h_{\rm top}$; SOI. Warnings such as "density is unphysical for this R and g" and "J2 only applies in oblate mode".
2. **Launch:** latitude, longitude, azimuth, elevation, platform height, speed and `speed_frame`; mass, ball radius, $C_D$; optional drag-to-launch (direction arrow + speed slider).
3. **Thrust:** none / impulse ($\Delta v$, direction) / continuous ($F$, $I_{sp}$, propellant, duration, direction).
4. **Bounce:** on/off, $e_n$, $\mu_f$.
5. **Solver:** method (`kepler`/`dop853`/`rk4`/`all`), revolutions or duration, SOI/stop radius, advanced tolerances.
6. **Save planet:** user presets in `localStorage` (`orbit_tool.planets.v1`); JSON import/export; 19 built-in presets.

### 7.5.3 Indicator filtering

Every quantity is a "metric card" and the user chooses which to see: basics (speed, altitude, class), orbit elements ($a,e,i,\Omega,\omega,\nu,r_p,r_a,T$), energy ($\varepsilon$, $v_\infty$), momentum ($h$, $h_z$), thresholds ($v_c$, $v_{\rm esc}$, $v_{\min}$), events, diagnostics ($\delta_\varepsilon$, $\delta_h$, $\delta_{h_z}$), method comparisons. The selection is stored in `localStorage`.

### 7.5.4 Camera modes

- **Fixed to planet:** camera looks at the centre; the ball recedes as the orbit grows.
- **Follow ball:** camera centred on the ball; the planet remains in the background.
- **Auto-frame:** distance smoothly adapts (log-scale smoothing) to fit planet + orbit at all scales.
- **Free:** orbit/pan/zoom (OrbitControls).
- **Technical drawing scales:** full orbit / planet-centred / ball-centred; scale bar in km and R⊕.

### 7.5.5 Web computation core and performance

- Port Python logic to JS modules: `planet.js`, `elements.js`, `kepler.js`, `forces.js`, `simulate.js` (initially adaptive RK45 or fixed RK4 with step bisection instead of DOP853; a DOP853 port can follow).
- Physics is precomputed (e.g. 2,000–10,000 samples) and then played back with `requestAnimationFrame`: stable 60 fps, scrubbing and multi-revolution consistency. For long durations, offer "1/200 of orbital period per step".
- The JS core is tested automatically against Python `all` benchmarks (relative position difference $<10^{-6}$, including J2 and Kepler cases).
- Three.js: `Line2`/`LineMaterial`, `OrbitControls`, `InstancedMesh` for multi-revolution traces, logarithmic depth for large scale ratios, sphere or oblate ellipsoid scaled with the real flattening (not exaggerated).

### 7.5.6 Accessibility and quality

Keyboard access to all controls; colour-blind-safe palette; explicit units on numeric fields; TR+EN error messages; mobile drawer for parameters and touch launch; unit tests for pure functions and Playwright tests for page load, example scenario and PNG export.

### 7.5.7 CAD layer (user extension)

User note (2026-12-27): "we need a real kind of CAD software". The final product is therefore planned not only as a simulation but as a **CAD-class tool for orbit design**:

- **Parametric model:** planet (R, M, g, ρ, f, J2, Ω), launch (latitude, longitude, altitude, azimuth, elevation, speed) and orbital elements as design variables; linked parameters derived automatically.
- **3D viewport:** Three.js/Babylon; standard views, layers (orbit, vectors, ground track, grid, labels, dimensions), section plane, measurement tools.
- **2D technical drawing:** scaled projection, periapsis/apoapsis/focus, dimensions ($r_p, r_a, a, b, e, T$, angles), cursor coordinates; SVG/PNG/PDF/DXF export.
- **Export:** orbit curve as STEP/DXF/glTF; planet sphere/ellipsoid as STEP/STL/3MF/OBJ/glTF (Python `build123d`/FreeCAD headless, fast mesh `sculta`).
- **First implementation:** `arac/orbit_tool/cad_export.py` → `export_technical_svg` and `export_dxf`; `run` now writes `{prefix}_teknik.svg` and `{prefix}_teknik.dxf` for every scenario (scale bar, P/A markers, 2a dimension, title block; DXF R12 layers ORBIT/PLANET/LABELS/ANNOT, metres; FreeCAD headless import verified with 1502 objects). STEP/STL/3MF and the web CAD viewport remain on the roadmap.

## 7.6 Roadmap and current status

| Stage | Status |
|---|---|
| Research notes (15 topics, subagents in batches of 4) | Done (15,482 lines) |
| Formula registry (114 formulas) + Markdown tables | Done |
| Python core + CLI + graphics + 10 examples | Done |
| Validation suite (19/19) + pytest (26) | Done |
| Python technical SVG + DXF drawing (`cad_export.py`, `{prefix}_teknik.svg`, `.dxf`) | Done (first CAD release) |
| Bilingual documentation (01–09) | Done |
| Web/CAD: JS core port (RK45/RK4/Kepler, events, diagnostics) + Three.js 3D viewport | Done (`web/js/`, `web/index.html`) |
| Web/CAD: planet/object/thrust/bounce forms, drag-to-launch, camera, layers, metrics, localStorage, JSON/PNG/GLB | Done (`web/js/app3d.js`, `viewer3d.js`) |
| Web/CAD: 2D technical drawing page (layers, SVG/PNG/DXF) + formulas (KaTeX) + validation pages | Done (`teknik.html`, `formuller.html`, `dogrulama.html`) |
| Web/CAD tests: Node unit (14) + Playwright E2E (170 checks) | Done (`web/tests/`) |
| Web/CAD extra CAD features: STEP/STL/3MF export, measurement tools, advanced dimensioning, PDF | Next |
| Python CAD export: STEP/STL/3MF + advanced dimensioned drawing | Next |
| User testing, accessibility, performance | Later |

## 7.7 Design decision log

- **Why a separate `kepler` method?** The user asked that methods cross-validate each other; the analytic solution is an independent reference. It is explicitly reported as inapplicable when perturbations are active.
- **Why volumetric mean R?** For Earth, $R_{\rm mean}=6371$ km gives $g=9.8203$ m/s² consistent with NASA mean values; in the oblate model $R_e=R(1-f)^{-1/3}$ yields the equatorial radius. Real-planet presets use NASA mass and radius data; $g$ is derived from this definition, while equatorial/polar effective $g$ is computed separately with J2 and centrifugal acceleration.
- **Why two definitions of g?** `g = GM/R²` (gravitational, linked parameter) differs from the effective surface $g$ including J2 + rotation. Earth: gravitational mean 9.82025, effective equator 9.780284, effective pole 9.832069 m/s². Both are reported.
- **Why an exponential atmosphere?** The user asked for an optional on/off atmosphere; one scale height captures the physics (energy loss, deceleration). A US Standard Atmosphere can be added as a plug-in later.
- **Why no spin in bounce?** First version uses normal impulse + Coulomb friction; ball rotation/rolling is reserved for a later version.
- **Why Python first?** User priority: Python computation and graphics first, web second. The Python core also serves as the test oracle for the JS port.
