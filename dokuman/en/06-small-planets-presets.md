# 06 — Small Planets, Physical Limits and Realistic Presets

> **Scope:** The physics behind "small planets/balls/spheres whose size and gravity we can adjust": the linked parameters $R, M, g, \rho$; orbital scales for small bodies; which parameter combinations are physically plausible; realistic planet/moon and small-planet presets; hydrostatic rounding, rotational breakup and mass–radius relations.
>
> **Related files:** Research notes `arastirma/12-kucuk-gezegenler-presetler.md`, `arastirma/01-gravitasyon-temelleri.md`; formulas `S01–S06`, `G05–G11`; code `planet.py`, `presets.py`; data via `python3 arac/hesapla.py presets --json`.

## 6.1 Linked parameters: R, M, g, ρ

Any two of the four quantities are independent; the other two are derived. Definitions:

- $R$: **volumetric mean radius** (radius for a sphere; $R=(R_e^2R_p)^{1/3}$ for an oblate planet).
- $M$: mass [kg].
- $g$: **gravitational surface acceleration** $g=GM/R^2$ [m/s²] (no centrifugal or J2 correction; this is the linked parameter).
- $\rho$: mean density $\rho=M/(\frac43\pi R^3)$ [kg/m³].

$$g=\frac{GM}{R^2}=\frac43\pi G\rho R,\qquad \rho=\frac{M}{\frac43\pi R^3},\qquad M=\frac{gR^2}{G}=\frac43\pi\rho R^3.$$

| Given pair | Derived |
|---|---|
| $R, M$ | $g=GM/R^2$, $\rho=3M/(4\pi R^3)$ |
| $R, g$ | $M=gR^2/G$, $\rho=3g/(4\pi GR)$ |
| $R, \rho$ | $M=\frac43\pi\rho R^3$, $g=\frac43\pi G\rho R$ |
| $M, \rho$ | $R=(3M/(4\pi\rho))^{1/3}$, $g=GM/R^2$ |
| $M, g$ | $R=\sqrt{GM/g}$, $\rho=3g/(4\pi GR)$ |
| $g, \rho$ | $R=3g/(4\pi G\rho)$, $M=gR^2/G=9g^3/(16\pi^2G^3\rho^2)$ |

**Scaling:** for fixed $R$, $g,\rho\propto M$; for fixed $\rho$, $g\propto R$, $M\propto R^3$; for fixed $g$, $R\propto1/\rho$, $M\propto1/\rho^2$. Shrinking a planet while keeping Earth-like gravity requires $\rho\propto1/R$.

**Validation:** verification control 02 reports a maximum relative round-trip error of $1.8\times10^{-15}$. For Earth: $R=6371.0$ km, $GM=3.986004418\times10^{14}$ m³/s², $M=GM/G=5.97221967\times10^{24}$ kg, $g=9.82025$ m/s², $\rho=5513.4$ kg/m³.

**Which radius?** Earth's mean radius is 6371.0 km, equatorial 6378.137 km, polar 6356.752 km; Jupiter's equatorial/mean ratio exceeds 2%. NASA escape-speed tables use mean radius for Earth/Moon/Mars and equatorial radius for Jupiter. The tool always reports which radius was used (`R_mean_m`, `escape_speed_surface`).

## 6.2 Small-planet scale

For a spherical uniform body:

$$g=\frac43\pi G\rho R,\qquad v_c(R)=\sqrt{\frac43\pi G\rho}\,R,\qquad v_{\rm esc}(R)=\sqrt2\,v_c=\sqrt{\frac83\pi G\rho}\,R.$$

At fixed $R,\rho$, speeds scale linearly with $R$; the circular period $T=\sqrt{3\pi/(G\rho)}$ depends only on density.

### 6.2.1 Small-planet table (tool presets)

| Body | $R$ | $\rho$ (kg/m³) | $M$ (kg) | $g$ (m/s²) | $v_c$ | $v_{\rm esc}$ | $T_{\min}$ (breakup) |
|---|---|---|---|---|---|---|---|
| Rock ball | 1 m | 2700 | $1.13\times10^4$ | $7.55\times10^{-7}$ | $8.69\times10^{-4}$ m/s | $1.23\times10^{-3}$ m/s | 2.01 h |
| Rock ball | 10 m | 2700 | $1.13\times10^7$ | $7.55\times10^{-6}$ | $8.69\times10^{-3}$ m/s | $1.23\times10^{-2}$ m/s | 2.01 h |
| Rock planet | 1 km | 2700 | $1.13\times10^{13}$ | $7.55\times10^{-4}$ | 0.869 m/s | 1.229 m/s | 2.01 h |
| Iron planet | 10 km | 7874 | $3.30\times10^{16}$ | $2.20\times10^{-2}$ | 14.84 m/s | 20.98 m/s | 1.18 h |
| Ice planet | 100 km | 917 | $3.84\times10^{18}$ | $2.56\times10^{-2}$ | 50.63 m/s | 71.61 m/s | 3.45 h |
| Rock planet | 1000 km | 2700 | $1.13\times10^{22}$ | 0.755 | 868.8 m/s | 1228.7 m/s | 2.01 h |

On a 1 km rock planet the orbital speed is 0.87 m/s; a human walking pace (~1.4 m/s) exceeds escape speed! On a 1000 km rock planet, $g=0.755$ m/s² (~46% of the Moon) and $v_{\rm esc}=1.23$ km/s.

**Density required for Earth-like $g=9.80665$ m/s²:**

$$\rho=\frac{3g}{4\pi GR}=3.508\times10^{10}\ \mathrm{kg/m^3}\cdot\frac{1\ \mathrm{m}}{R}.$$

| $R$ | Required $\rho$ | Comment |
|---|---|---|
| 1 m | $3.51\times10^{10}$ kg/m³ | ~1.55×10⁶ times osmium (22,590 kg/m³); ~35× a typical white dwarf (~10⁹ kg/m³) — physically impossible |
| 1 km | $3.51\times10^7$ kg/m³ | ~1550× osmium; impossible |
| 10 km | $3.51\times10^6$ kg/m³ | ~155× osmium; not even white-dwarf density (10⁹ kg/m³); impossible |
| 1000 km | $3.51\times10^4$ kg/m³ | ~1.55× osmium; impossible |
| 10,000 km | $3.51\times10^3$ kg/m³ | slightly denser than rock; theoretically possible (planet larger than Earth) |

**1-g limit with real matter:** with $\rho\le22{,}590$ kg/m³ (osmium) one needs $R\ge1553$ km; with rock ($\rho\approx2700$ kg/m³), $R\ge13{,}000$ km. A "small planet with Earth-like gravity" is impossible with ordinary matter.

**Conclusion:** the tool can mathematically produce Earth gravity for any $R>0$, but the UI/docs should flag such combinations as **physically unusual**. Realistic small-planet gravities are in the range $10^{-7}$–$1$ m/s² (densities 900–8000 kg/m³, $R\lesssim$ a few hundred km). Larger $g$ requires larger $R$ or exotic matter (neutron stars etc., outside this tool's "planet" scope).

### 6.2.2 Orbital scale

Because speeds are only m/s, launch speeds are small; radii are small, so periods are minutes to hours. Example `gezengenek_1km_kaya` (10 m altitude, $v=1.05v_c$): $r_0=1010$ m, $v_c=0.8645$ m/s, $v_{\rm esc}=1.2226$ m/s, $e=0.1025$, $a=1.125$ km, $r_a=1.241$ km, $T=143.9$ min. For a 1 m rock ball, the period is ~2 h and speeds are ~0.87 mm/s.

## 6.3 Hydrostatic equilibrium and rounding

A body becomes round when its self-gravity overcomes material strength. For uniform density, the central pressure scale is

$$P_c\sim\frac{3GM^2}{8\pi R^4}=\frac{2\pi}{3}G\rho^2R^2.$$

If $P_c\gtrsim\sigma_{\rm yield}$ the body is near hydrostatic equilibrium; if $P_c\ll\sigma_{\rm yield}$ it stays irregular. Rock strength is ~10–100 MPa, ice ~1–10 MPa; icy bodies therefore round at smaller radii than rocky ones. A literature "potato radius" scale: $R_{\rm pot}\approx240\ \mathrm{km}\,(\sigma_y/10\,\mathrm{MPa})^{1/2}(\rho/2.5\,\mathrm{g\,cm^{-3}})^{-1}$; observations show icy moons rounding above ~200 km and asteroids above ~300 km. Ceres ($R\approx470$ km, rock–ice) is very close to hydrostatic equilibrium ($f\approx0.075$); Vesta ($R\approx261$ km, rock) is not. Enceladus ($R\approx252$ km, ice, heated) is nearly round but slightly non-hydrostatic; evidence for Mimas ($R\approx198$ km) is mixed (shape not hydrostatic); Hygiea ($R\approx217$ km) is nearly as round as Ceres. Rough rule: icy bodies $R\gtrsim200$ km, rocky bodies $R\gtrsim300$–$450$ km (depends on thermal history, porosity and spin; not a sharp threshold).

All presets are **spheres** (or chosen oblates); for irregular bodies (Vesta, Psyche, asteroids) the sphere is an approximation. For tiny toy planets, shape is controlled by material strength; the spherical gravity/orbit model is a mathematical idealisation.

## 6.4 Rotational breakup and fastest spin

For a self-gravitating uniform body, effective gravity at the equator vanishes at

$$\Omega_{\max}=\sqrt{\frac{\mu}{R^3}}=\sqrt{\frac{4\pi G\rho}{3}},\qquad T_{\min}=\frac{2\pi}{\Omega_{\max}}=\sqrt{\frac{3\pi}{G\rho}}.$$

| $\rho$ (kg/m³) | Example | $T_{\min}$ |
|---|---|---|
| 917 | ice | 3.45 h |
| 1500 | regolith/asteroid | 2.70 h |
| 2700 | rock | 2.01 h |
| 5514 | Earth mean | 1.406 h (84.35 min) |
| 7874 | iron | 1.18 h |
| 22,590 | osmium | 0.694 h (41.7 min) |

Earth's actual rotation period (23.93 h) is far above the breakup limit. Rapidly rotating asteroids (periods of a few hours) can be held together by material strength; loose/fluid bodies cannot spin below $T_{\min}$. The Maclaurin spheroid relation between flattening and spin is given by formula O11 in chapter 01.

## 6.5 Mass–radius relations and the "planet" boundary

Constant density gives $M\propto R^3$, but real planet densities depend on composition and mass: rocky planets $\rho\approx3.9$–$5.5$ g/cm³; ice giants 1.3–1.6 g/cm³; gas giants 0.7–1.6 g/cm³. For gas giants, electron degeneracy and compression keep the radius nearly constant with mass; hydrogen/helium planets reach a maximum radius near ~2 $R_J$ (Fortney et al. 2007; Chen & Kipping 2017). Theoretical mass–radius relations: Valencia et al. (2006, 2007), Seager et al. (2007), Fortney et al. (2007), Chen & Kipping (2017). The brown-dwarf / star boundary: deuterium burning near ~13 $M_J$ (≈0.012 $M_\odot$), hydrogen burning near ~80 $M_J$ (≈0.075 $M_\odot$) (values vary with definition). The IAU planet definition applies to Solar System bodies; our "small planets" are mathematical spheres and the tool does not classify astrophysical objects.

**Suggested warning thresholds in the tool/UI:** $\rho<100$ or $\rho>23,000$ kg/m³ → "physically unusual density"; $R<200$ km → "may not be rounded by self-gravity (sphere assumption)"; $g>50$ m/s² → "exotic density"; $T_{\rm rot}<T_{\min}$ → "below rotational breakup limit". Warnings do not block calculations; they should be reported and shown in the UI.

## 6.6 Realistic presets (tool data)

Values are compiled from NASA Planetary Fact Sheets, JPL Solar System Dynamics, IERS/WGS 84 and IAU 2015 nominal constants (details: research note 12). Atmo = preset atmosphere enabled; SOI = Laplace sphere (relative to the Sun for planets, to the parent planet for moons).

| Key | Body | $R$ (km) | $M$ (kg) | $g=GM/R^2$ (m/s²) | $\rho$ (kg/m³) | $v_{\rm esc}$ (km/s) | $T_{\rm rot}$ (h) | $f$ / $J_2$ | Atmo | SOI (km) |
|---|---|---|---|---|---|---|---|---|---|---|
| `earth` | Earth | 6371.0 | $5.97222\times10^{24}$ | 9.8203 | 5513.4 | 11.186 | 23.9345 | 0.003353 / 1.0826e-3 | on | 924,647 |
| `moon` | Moon | 1737.4 | $7.346\times10^{22}$ | 1.6243 | 3344.0 | 2.376 | 655.72 | sphere | off | 66,184 |
| `mars` | Mars | 3389.5 | $6.4171\times10^{23}$ | 3.7280 | 3934.1 | 5.027 | 24.623 | 0.005889 / 1.9605e-3 | on | 577,234 |
| `mercury` | Mercury | 2439.7 | $3.3011\times10^{23}$ | 3.7016 | 5427.0 | 4.250 | 1407.5 | sphere | off | 112,411 |
| `venus` | Venus | 6051.8 | $4.8675\times10^{24}$ | 8.8704 | 5242.8 | 10.362 | 5833.3 (retro) | sphere | on | 616,287 |
| `jupiter` | Jupiter | 69911 | $1.898125\times10^{27}$ | 25.921 | 1326.2 | 60.203 | 9.925 | 0.06487 / 1.4697e-2 | on | 48.22e6 |
| `saturn` | Saturn | 58232 | $5.68317\times10^{26}$ | 11.186 | 687.1 | 36.095 | 10.656 | 0.09796 / 1.6298e-2 | on | 54.81e6 |
| `uranus` | Uranus | 25362 | $8.68099\times10^{25}$ | 9.008 | 1270.4 | 21.375 | 17.238 (retro) | 0.0229 / 3.343e-3 | on | 51.84e6 |
| `neptune` | Neptune | 24622 | $1.024092\times10^{26}$ | 11.275 | 1637.9 | 23.563 | 16.116 | 0.0171 / 3.408e-3 | on | 86.77e6 |
| `pluto` | Pluto | 1188.3 | $1.303\times10^{22}$ | 0.6159 | 1853.9 | 1.210 | 153.37 | sphere | off | 3.147e6 |
| `ceres` | Ceres | 469.7 | $9.38416\times10^{20}$ | 0.2839 | 2161.8 | 0.516 | 9.076 | sphere | off | 77,081 |
| `vesta` | Vesta | 261.4 | $2.5903\times10^{20}$ | 0.2530 | 3462.1 | 0.364 | 5.342 | sphere | off | 39,277 |
| `titan` | Titan | 2574.76 | $1.34525\times10^{23}$ | 1.3544 | 1881.5 | 2.641 | 382.7 | sphere | on | 26,743 |
| `ganymede` | Ganymede | 2631.2 | $1.4815\times10^{23}$ | 1.4282 | 1941.6 | 2.742 | 171.8 | sphere | off | 24,350 |
| `europa` | Europa | 1560.8 | $4.7998\times10^{22}$ | 1.3150 | 3013.6 | 2.026 | 85.23 | sphere | off | 9,726 |
| `enceladus` | Enceladus | 252.1 | $1.08027\times10^{20}$ | 0.1135 | 1610.0 | 0.239 | 32.89 | sphere | off | 488 |
| `mimas` | Mimas | 198.2 | $3.7509\times10^{19}$ | 0.0637 | 1150.1 | 0.159 | 22.62 | sphere | off | 249 |

Notes: (1) Earth's mass is computed as $M=GM_\oplus/G$ from the IERS 2010/WGS 84 $GM_\oplus=3.986004418\times10^{14}$ m³/s² and CODATA 2022 $G$ (the IAU 2015 nominal rounded value is 3.986004×10¹⁴), differing by 3 ppm from NASA's rounded $5.9722\times10^{24}$ kg. (2) Moon, Mercury, Venus, Pluto, Ceres, Vesta and moons are treated as spheres; Venus and Uranus rotate retrograde ($\omega<0$). (3) Jupiter's escape speed with mean radius is 60.20 km/s; with equatorial radius it is 59.53 km/s (NASA 59.5). (4) Gas-giant atmosphere parameters approximate the 1-bar level. (5) Equatorial/polar radii are derived via `Planet.equatorial_radius`, `polar_radius`.

Small-planet presets: `gezengenek_1m_kaya`, `gezengenek_10m_kaya`, `gezengenek_1km_kaya`, `gezengenek_10km_demir`, `gezengenek_100km_buz`, `gezengenek_1000km_kaya` (constant density, non-rotating spheres).

## 6.7 Related validation checks

- 01: Earth $g=9.82025$ m/s², $v_c=7.9098$ km/s, $v_{\rm esc}=11.1862$ km/s, $\rho=5513.4$ kg/m³.
- 02: linked conversions, max relative error $1.8\times10^{-15}$.
- 11: Earth effective surface gravity: equator 9.780284, pole 9.832069 m/s² (J2 + rotation).
- 17: Earth Hill 1.4966e6 km, Laplace 9.2465e5 km.
- 18: 1 km rock planet $g=7.5549\times10^{-4}$ m/s²; $g_\oplus$ at $R=1$ m needs $\rho=3.508\times10^{10}$ kg/m³; at $R=1000$ km needs $3.508\times10^4$ kg/m³ (above osmium).

## 6.8 Custom planet in Python and JSON

```python
from orbit_tool.planet import Planet, Atmosphere
p = Planet.from_parameters(name="Custom Rock", R=1_000_000.0, rho=2700.0, shape="sphere")
p2 = Planet.from_parameters(name="Custom", R=2_000_000.0, g=3.7, shape="sphere")
print(p.summary())
```

```json
{"planet": {"name": "Custom Rock", "R_m": 1000000.0, "rho_kg_m3": 2700.0,
            "rotation_mode": "static"},
 "launch": {"altitude": 10.0, "speed": 1.1, "speed_frame": "inertial"}}
```

In the web UI, the "Custom" tab will keep exactly two of the four fields (R, M, g, ρ) editable and fill the other two automatically, showing warnings from §6.5.

## 6.9 Selected references

- NASA Planetary Fact Sheets — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
- JPL Solar System Dynamics — https://ssd.jpl.nasa.gov/
- IAU 2015 Resolution B3 (nominal constants), arXiv:1510.07674 — https://arxiv.org/abs/1510.07674
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, 1999 — Hill/Laplace, Roche.
- S. Seager et al., "Mass–radius relationships for solid exoplanets", ApJ 669, 1279 (2007) — https://arxiv.org/abs/0707.2895
- D. Valencia, R. J. O'Connell, D. D. Sasselov, ApJ 665, 1413 (2007) — https://arxiv.org/abs/astro-ph/0610122
- J. J. Fortney, M. S. Marley, J. W. Barnes, ApJ 659, 1661 (2007) — https://arxiv.org/abs/astro-ph/0701038
- J. Chen, D. Kipping, ApJ 834, 17 (2017) — https://arxiv.org/abs/1603.08031
- Detailed note: `arastirma/12-kucuk-gezegenler-presetler.md`.
