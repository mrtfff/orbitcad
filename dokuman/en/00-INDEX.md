# Orbital Physics and Calculation Tool — Documentation (English)

This folder is the English half of the bilingual documentation covering the orbit of an object launched around a planet, from first principles to research-level derivations. Turkish originals are in `dokuman/tr/`.

## Chapters

| # | File | Content |
|---|---|---|
| 01 | [01-planet-models.md](01-planet-models.md) | Gravitation fundamentals; R, M, g, ρ linkage; (A) static sphere, (B) rotating sphere, (C) rotating + oblate (J2) models; rotating frame; oblateness and J2; hydrostatic equilibrium. |
| 02 | [02-orbit-mathematics.md](02-orbit-mathematics.md) | Two-body problem; energy, angular momentum, eccentricity vector; conic equation; vis-viva; orbital elements; Kepler's equation, anomalies; ellipse/parabola/hyperbola; multi-revolution orbits. |
| 03 | [03-launch-and-escape.md](03-launch-and-escape.md) | Launch geometry (angle, azimuth, altitude, rotation); Newton's cannonball; critical speeds; escape speed; parabola/hyperbola; v∞; Hill/Laplace SOI; the two escape definitions; numerical tables. |
| 04 | [04-atmosphere-thrust-collision.md](04-atmosphere-thrust-collision.md) | Exponential atmosphere and drag; impulse, rocket equation, continuous thrust, Oberth effect; collision, restitution, friction, bounce; combined equation of motion. |
| 05 | [05-numerics-validation.md](05-numerics-validation.md) | RK4, DOP853, analytic Kepler, symplectic methods; event detection; conservation diagnostics; 19 validation checks and results. |
| 06 | [06-small-planets-presets.md](06-small-planets-presets.md) | Small-planet physics; density needed for Earth gravity; hydrostatic rounding; rotational breakup; mass–radius relations; realistic preset tables. |
| 07 | [07-design-tool-and-web.md](07-design-tool-and-web.md) | Python tool architecture, CLI/JSON usage, example scenarios; web app design (Three.js and technical drawing as separate pages, camera modes, filtering, saving planets). |
| 08 | [08-formula-reference-bibliography.md](08-formula-reference-bibliography.md) | 114-formula registry (ID, LaTeX, variables, assumptions, code mapping), symbol list, TR–EN glossary, consolidated bibliography. |
| 09 | [09-frames-and-advanced-topics.md](09-frames-and-advanced-topics.md) | Time scales, ECI/ECEF/ENU transformations, ground track, sun-synchronous/repeat orbits, CR3BP/Lagrange, Hohmann/bi-elliptic/Lambert, gravity assists, orders of magnitude of omitted effects. |

## Quick links

- Formula table: [`formuller/formul-tablosu-en.md`](../../formuller/formul-tablosu-en.md) · machine-readable: [`formuller/formuller.json`](../../formuller/formuller.json)
- Research notes (15 topics): [`arastirma/`](../../arastirma/) — 200–1,000+ lines each with URL references. Topics: 01–13 core orbital physics + tools; 14 time/frames/ground track; 15 beyond two-body and advanced topics.
- Python tool: [`arac/README.md`](../../arac/README.md); `python3 arac/hesapla.py --help`
- Web/CAD application (OrbitCAD): [`web/README.md`](../../web/README.md) — `cd web && python3 -m http.server 8080` → `http://127.0.0.1:8080/`
- Validation report: [`arac/cikti/dogrulama-raporu.md`](../../arac/cikti/dogrulama-raporu.md) (Turkish; values are language-independent)
- Design document: [`tasarim/00-MIMARI.md`](../../tasarim/00-MIMARI.md) (Turkish)
- Example JSON scenarios: [`arac/ornekler/`](../../arac/ornekler/)

## How to read

1. **Quick overview:** chapter 03 (Newton's cannonball, speed–orbit tables) → 06 (small planets) → 07 (using the tool).
2. **Derivations and formulas:** 01 → 02 → 03 → 04; assumptions and validity limits are stated in each chapter.
3. **Code and validation:** 05 → 07 → `formuller/formuller.json` → `arac/orbit_tool/` → `arac/tests/`.
4. **Research-level detail:** the corresponding file in `arastirma/` (e.g. `arastirma/07-basiklik-j2.md`; notes are in Turkish with English technical terms).

## Assumptions and scope

- **Physics:** Newtonian mechanics; pure two-body (planet + object); non-relativistic; relativity, tides, third bodies and the planet's own stellar orbit are out of scope (SOI is only reported as an event).
- **Planet:** sphere or oblate spheroid; static or rotating; zonal harmonics up to J2; uniform/axisymmetric model.
- **Object:** point mass + finite radius (for collision); no spin in bounce; mass may vary under thrust.
- **Atmosphere:** single-layer exponential model; no winds; constant $C_D$.
- **Numerics:** DOP853 default; RK4 for comparison; analytic Kepler for pure two-body.
- **Units:** SI internally; Earth multiples in reports (R⊕ = 6371.0 km, g⊕ = GM⊕/R⊕² ≈ 9.8203 m/s²).

## Version and date

- Documentation and tool version: 27 December 2026, `orbit_tool 0.1.0`.
- Source access date: 2026-12-27.
- Status: 15 research notes (completed in batches of four subagents), documentation chapters 01–09, 114 formulas, the Python calculation tool, the validation suite and the technical SVG + DXF R12 drawing are complete. Next: STEP/STL/3MF export and the web/CAD application (Three.js 3D viewport + 2D technical drawing).
