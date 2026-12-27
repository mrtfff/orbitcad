# 01 — Planet Models: Gravitation, Linked Parameters, Rotation and Oblateness (J2)

> **Scope:** The three planet models used by the tool: **(A) static sphere** — non-rotating, spherical; **(B) rotating sphere** — rotates but keeps a spherical shape; **(C) rotating + oblate + J2** — equatorial bulge and second zonal harmonic. In every model $R, M, g, \rho$ are linked; conversion formulas, potentials, surface gravity, rotating frame, orbital precession and validation values are given.
>
> **Related files:** `arastirma/01-gravitasyon-temelleri.md`, `arastirma/06-donen-gezegen-cerceve.md`, `arastirma/07-basiklik-j2.md`; formulas `G01–G12`, `R01–R08`, `O01–O13`; code `planet.py`, `forces.py`, `simulate.py`.

## 1.1 Gravitation fundamentals

**Newton's law and superposition:**

$$\vec F_{12}=-G\frac{m_1m_2}{|\vec r_2-\vec r_1|^3}(\vec r_2-\vec r_1),\qquad \vec g(\vec r)=-\sum_i G\frac{m_i}{|\vec r-\vec r_i|^3}(\vec r-\vec r_i).$$

For a continuous distribution $\vec g=-G\int\rho(\vec r')(\vec r-\vec r')/|\vec r-\vec r'|^3\,d^3r'$. The field is conservative, $\vec g=-\nabla\Phi$, and $\nabla^2\Phi=4\pi G\rho$ (Poisson). $G=6.67430(15)\times10^{-11}$ m³ kg⁻¹ s⁻² (CODATA 2022). In planetary dynamics $\mu=GM$ is primary: Earth's IERS 2010 / WGS 84 best estimate is $GM_\oplus=3.986004418\times10^{14}$ m³/s² (the IAU 2015 Resolution B3 *nominal* rounded value is $3.986004\times10^{14}$; do not confuse the two). The tool uses `Planet.mu = G*M`; the Earth preset sets $M=GM_\oplus/G$. Newtonian limit: $v/c\ll1$, $|\Phi|/c^2\approx6.96\times10^{-10}$ at Earth's surface.

**Shell theorem.** For spherical symmetry:
- Outside ($r\ge R$): $\vec g=-\frac{Gm(r)}{r^2}\hat r$, $\Phi(r)=-\frac{Gm(r)}{r}-\int_r^\infty4\pi G\rho(r')r'\,dr'$; for vacuum outside, $\Phi=-GM/r$.
- Inside ($r<R$): only enclosed mass pulls, $\vec g(r)=-\frac{Gm(r)}{r^2}\hat r$, $m(r)=4\pi\int_0^r\rho r'^2dr'$; outer shells contribute zero field but a constant (non-zero) potential.
- Uniform sphere: $\vec g=-\frac{GM}{R^3}\vec r$, $\Phi(r)=-\frac{GM}{2R^3}(3R^2-r^2)$; $\Phi(R)=-GM/R$.
- Inside a thin shell: $\vec g=0$, $\Phi=-GM_{\rm shell}/R_{\rm shell}$.
- Escape from radius $r$ inside: $v_{\rm esc}^2(r)=-2\Phi(r)=\frac{GM}{R^3}(3R^2-r^2)$ for a uniform sphere; at the centre it is $\sqrt{3/2}\approx1.2247$ times the surface value.
- **Tunnel / free fall inside:** $\ddot r+\omega^2r=0$, $\omega=\sqrt{GM/R^3}=\sqrt{\frac43\pi G\rho}$, $T_{\rm shm}=\sqrt{3\pi/(G\rho)}$ (84.35 min for Earth; one-way 42.17 min).

**Binding energy:** $U=-\frac{3GM^2}{5R}$ for a uniform sphere (Dünya: $2.24\times10^{32}$ J; real Earth with PREM profile is larger).

## 1.2 Linked parameters: R, M, g, ρ

| Symbol | Meaning | Unit |
|---|---|---|
| $R$ | volumetric mean radius ($R=(R_e^2R_p)^{1/3}$ for oblate) | m |
| $M$ | mass | kg |
| $g$ | gravitational surface acceleration $GM/R^2$ (no centrifugal/J2) | m/s² |
| $\rho$ | mean density $M/(\frac43\pi R^3)$ | kg/m³ |

$$g=\frac{GM}{R^2}=\frac43\pi G\rho R,\qquad \rho=\frac{3M}{4\pi R^3},\qquad M=\frac{gR^2}{G}=\frac43\pi\rho R^3.$$

| Given | Derived |
|---|---|
| $R,M$ | $g=GM/R^2$, $\rho=3M/(4\pi R^3)$ |
| $R,g$ | $M=gR^2/G$, $\rho=3g/(4\pi GR)$ |
| $R,\rho$ | $M=\frac43\pi\rho R^3$, $g=\frac43\pi G\rho R$ |
| $M,\rho$ | $R=(3M/(4\pi\rho))^{1/3}$, $g=GM/R^2$ |
| $M,g$ | $R=\sqrt{GM/g}$, $\rho=3g/(4\pi GR)$ |
| $g,\rho$ | $R=3g/(4\pi G\rho)$, $M=gR^2/G=9g^3/(16\pi^2G^3\rho^2)$ |

**Earth values (tool):** $R=6371.0$ km, $GM=3.986004418\times10^{14}$ m³/s², $M=5.97221967\times10^{24}$ kg, $g=9.82025$ m/s², $\rho=5513.4$ kg/m³, $\omega=7.2921150\times10^{-5}$ rad/s, $R_e=6378.136$ km, $R_p=6356.752$ km, $f=1/298.257223563$, $J_2=1.08262668\times10^{-3}$; effective surface gravity (J2 + rotation): equator 9.780284, pole 9.832069 m/s².

**Two definitions of g:** (1) the linked parameter $g=GM/R^2$ (gravitational, spherical, mean $R$); (2) the **effective** surface gravity including J2 and centrifugal acceleration (varies with latitude; equator/pole difference). The tool reports both (`g_gravitational_m_s2`, `equatorial_effective_gravity_surface_m_s2`, `polar_effective_gravity_surface_m_s2`). In the UI the meaning of "surface gravity" must be explicit; Python `from_parameters(g=...)` uses gravitational $g$.

## 1.3 Model A — static sphere

$\Omega=0$, $f=0$, $J_2=0$; $\vec g=-\mu\vec r/r^3$, $\Phi=-\mu/r$; surface $r=R$; $v_c=\sqrt{\mu/r}$, $v_{\rm esc}=\sqrt{2\mu/r}$; at the surface $v_c=\sqrt{gR}$, $v_{\rm esc}=\sqrt{2gR}$. This is the simplest reference model, identical to the analytic Kepler solution; used for "all" validation and teaching examples. Code: `rotation_mode="static"` or `Planet(shape="sphere", omega=0.0)`.

## 1.4 Model B — rotating sphere (shape stays spherical)

The planet rotates with constant $\vec\Omega=\Omega\hat z$ (Ω signed; negative for retrograde Venus/Uranus). Shape remains a sphere; rotation adds surface velocity, a rotating frame and centrifugal effects, but no oblateness.

**Rotating-frame equation of motion:**

$$\ddot{\vec r}_{\rm rel}=-\frac{\mu}{r^3}\vec r-2\vec\Omega\times\dot{\vec r}_{\rm rel}-\vec\Omega\times(\vec\Omega\times\vec r).$$

The Coriolis term is $-2\vec\Omega\times\vec v_{\rm rel}$; centrifugal acceleration is $+\Omega^2(x,y,0)$. The Jacobi-like rotating-frame energy $E_{\rm rot}=\frac12|\vec v_{\rm rel}|^2-\mu/r-\frac12\Omega^2s^2$ is conserved ($s^2=x^2+y^2$); with inertial quantities $E_{\rm rot}=E_{\rm in}-\Omega h_z$. In the inertial frame $\varepsilon$ and $\vec h$ are separately conserved (the spherical potential adds no independent information to Jacobi, but it is a good numerical check); the tool integrates in the inertial frame.

**Surface speed and effective gravity:**

$$u(\varphi)=\Omega R\cos\varphi,\qquad u_{\rm equator}=\Omega R\approx465.1\ \mathrm{m/s}\ (\text{Earth}),$$
$$g_{\rm eff,radial}(\varphi)=\frac{\mu}{R^2}-\Omega^2R\cos^2\varphi,\qquad g_{\rm eff,equator}=\frac{\mu}{R^2}-\Omega^2R.$$

At Earth's equator $\Omega^2R_e=0.03392$ m/s², 0.346% of $g$; zero at the poles. With $R=R_{\rm mean}$ model B gives $g_{\rm eff,equator}=9.82025-0.03388=9.78637$ m/s²; with $R=R_e$ it gives 9.7644 m/s². The remaining ~0.016 m/s² to the real 9.780284 m/s² comes from oblateness (J2), which is why model C is needed.

**Rotation limits and geostationary orbit:**

$$\Omega_{\max}=\sqrt{\frac{\mu}{R^3}}=\sqrt{\frac{4\pi G\rho}{3}},\qquad T_{\min}=\sqrt{\frac{3\pi}{G\rho}};\qquad r_{\rm geo}=\left(\frac{\mu}{\Omega^2}\right)^{1/3}.$$

Earth: $T_{\min}=1.406$ h (84.35 min), actual rotation 23.93 h; $r_{\rm geo}=42164$ km (altitude 35,786 km). Mars areostationary radius ~20,428 km (altitude ~17,032 km).

**Rotating-frame observations:** an object resting on the ground moves inertially at $u=\Omega R\cos\varphi$ (Earth's equator: 465 m/s, far below the 7.9 km/s circular speed), so if released it falls suborbitally. A dropped body deflects slightly east: $\Delta x\approx\frac13\Omega g t^3\cos\varphi$ (~2 cm from 100 m on Earth); a body thrown vertically lands slightly west ($\Delta x\approx\frac43\Omega v_0^3/g^2$ scale). An eastward-moving body becomes slightly lighter via the Eötvös effect ($2\Omega v\cos\varphi$ reduction of vertical acceleration). A circular/elliptic inertial orbit appears as a rosette in the rotating frame, and the ground track shifts each revolution. Launching relative to the surface gives $\vec v_{\rm in}=\vec v_{\rm rel}+\vec\Omega\times\vec r_0$; eastward launch adds speed (chapter 03).

## 1.5 Model C — rotating + oblate + J2

**Geometry:**

$$f=\frac{R_e-R_p}{R_e},\qquad e_s=\sqrt{2f-f^2},\qquad R=(R_e^2R_p)^{1/3}=R_e(1-f)^{1/3},$$
$$R_e=R(1-f)^{-1/3},\qquad R_p=R_e(1-f),\qquad r_s(\theta)=\left(\frac{\sin^2\theta}{R_e^2}+\frac{\cos^2\theta}{R_p^2}\right)^{-1/2},$$

where $\theta$ is colatitude ($\cos\theta=z/r$). Surface: $x^2/R_e^2+y^2/R_p^2+z^2/R_p^2=1$; outward normal $\propto(x/R_e^2,y/R_e^2,z/R_p^2)$. Geodetic latitude $\varphi$ and geocentric latitude $\varphi'$ differ: $\tan\varphi'=(1-e_s^2)\tan\varphi$.

**J2 definition:**

$$J_2=\frac{C-A}{MR_e^2};\qquad \text{uniform-density spheroid: } J_2=\frac{R_e^2-R_p^2}{5R_e^2}=\frac{2f-f^2}{5}\approx\frac25f.$$

Real planets concentrate mass toward the centre, so $J_2/f$ differs: Earth $f=0.0033528$, $J_2=1.08262668\times10^{-3}$ ($\approx0.3229f$ vs 0.4f for a uniform spheroid). Presets provide measured $J_2$ and $f$ separately; if only $f$ is supplied, the uniform-spheroid approximation is used.

**J2 potential and acceleration:**

$$\Phi(r,\theta)=-\frac{\mu}{r}\left[1-J_2\left(\frac{R_e}{r}\right)^2P_2(\cos\theta)\right],\qquad P_2(x)=\frac12(3x^2-1),$$
$$a_r=-\frac{\mu}{r^2}+3\frac{\mu J_2R_e^2}{r^4}P_2(\cos\theta),\qquad a_\theta=3\frac{\mu J_2R_e^2}{r^4}\sin\theta\cos\theta,$$
$$\vec a_{J_2}=\frac32\frac{J_2\mu R_e^2}{r^5}\begin{pmatrix}x(5z^2/r^2-1)\\ y(5z^2/r^2-1)\\ z(5z^2/r^2-3)\end{pmatrix}.$$

At the equator the J2 term adds an inward $-\frac32J_2\mu R_e^2/r^4$ (the bulge pulls harder); at the poles it adds an outward $+3J_2\mu R_e^2/r^4$ (weaker pull). Because $\Phi_{J_2}$ is static and axisymmetric, **energy $\varepsilon$ and $h_z$ are conserved**, while the vector $\vec h$ is not (it precesses). Verification 10: $\delta_\varepsilon=3.3\times10^{-11}$, $\delta_{h_z}=1.7\times10^{-11}$, $\delta_h=4.4\%$.

**Effective gravity on the oblate Earth (m/s²):**

| Contribution | Equator | Pole |
|---|---|---|
| Point-mass $GM/r^2$ (at $r=R_e$ / $R_p$ on the oblate surface) | 9.798288 | 9.864323 |
| J2 correction | +0.015912 | −0.032254 |
| Centrifugal (equator only, $\Omega^2R_e$) | −0.033916 | 0 |
| **Total** | **9.780284** | **9.832069** |

A "sphere + rotation" model gives 9.764 at the equator; the oblateness correction (+0.016 m/s²) is about half as large as the rotation effect and cannot be ignored. The tool's oblate model gives 9.780284 / 9.832069 (NASA 9.780 / 9.832).

**Secular J2 effects (first order, mean elements):** with $n=\sqrt{\mu/a^3}$, $p=a(1-e^2)$:

$$\dot\Omega=-\frac32 nJ_2\left(\frac{R_e}{p}\right)^2\cos i,\qquad \dot\omega=\frac34 nJ_2\left(\frac{R_e}{p}\right)^2\left(5\cos^2 i-1\right),\qquad \dot i\approx0.$$

Critical inclination: $\cos^2 i_c=1/5\Rightarrow i_c=63.435^\circ$ ($\dot\omega=0$, frozen-orbit tendency). Sun-synchronous orbit: choose inclination so that $\dot\Omega=+2\pi/365.2422$ day⁻¹ (retrograde, $i\gtrsim98^\circ$). Earth 400 km, $i=51.6^\circ$: over 20 revolutions (≈1.2 days) numeric $\Delta\Omega=-6.432^\circ$ vs secular formula $-6.417^\circ$ (0.23% error, verification 10). Precession rates fall as $a^{-7/2}$; they matter mainly at low altitude. Escape speed on an oblate planet is $v_{\rm esc}(\vec r)=\sqrt{-2\Phi_{J_2}(\vec r)}$, position-dependent. The **Maclaurin spheroid** relation is

$$\frac{\Omega^2}{\pi G\rho}=\frac{2\sqrt{1-e_s^2}}{e_s^3}\left[(3-2e_s^2)\arcsin e_s-3e_s\sqrt{1-e_s^2}\right];$$

for small $e_s$, $f\approx\frac54q$ with $q=\Omega^2R^3/(GM)$ (Earth: $q=0.00346$, $\frac54q=0.00433>f=0.00335$; Earth is not perfectly fluid). In the tool $f$ and $J_2$ are independent inputs.

**Oblate launch, surface and escape:** launch point at geodetic latitude and ellipsoid normal: $\vec r_s=(N\cos\varphi\cos\lambda,\ N\cos\varphi\sin\lambda,\ N(1-e_s^2)\sin\varphi)$, $N=R_e/\sqrt{1-e_s^2\sin^2\varphi}$, up $\hat u=(\cos\varphi\cos\lambda,\cos\varphi\sin\lambda,\sin\varphi)$. Platform altitude is along the normal; centre $\vec r_0=\vec r_s+(h+r_{\rm top})\hat u$ (+1 µm). Collision uses radial clearance `planet.altitude(r) − r_top`; at the surface both definitions coincide. Because the angle between normal and radial is $O(f)$, the difference aloft is $O(h f^2)$: at Earth 400 km and 45° latitude the radial clearance exceeds the platform altitude by only ~2.1 m (~0 at equator/poles). Escape speed uses the J2 potential; for Earth's oblate model it is 11.18290 km/s at the equator and 11.19256 km/s at the pole (deviations of +3.0/−6.1 m/s, 0.03–0.06%, from the 11.1862 km/s point-mass mean value; reported in `escape_speed_surface_equator_m_s`, `..._pole_m_s`). At 400 km the J2 effect on escape speed is negligible, but energy must always include $\Phi_{J_2}$; otherwise an artificial drift of order 0.1% appears. J2 acceleration is added when `use_j2` is true (`None` → automatic for oblate). Rotation modes: `rotating_oblate`, `rotating_sphere`/`rotating`, `static`, `oblate_static`.

## 1.6 Comparison of the three models

| Feature | A: static sphere | B: rotating sphere | C: rotating + oblate + J2 |
|---|---|---|---|
| Shape | sphere $R$ | sphere $R$ | spheroid $R_e,R_p$; $R=(R_e^2R_p)^{1/3}$ |
| Rotation | 0 | $\ne0$ | $\ne0$ (or 0 for oblate_static) |
| Gravity | $-\mu\vec r/r^3$ | $-\mu\vec r/r^3$ | $-\mu\vec r/r^3+\vec a_{J_2}$ |
| Potential | $-\mu/r$ | $-\mu/r$ | $-\mu/r[1-J_2(R_e/r)^2P_2(\cos\theta)]$ |
| Surface | sphere | sphere | ellipsoid; geodetic/geocentric distinction |
| Surface speed | 0 | $\Omega R\cos\varphi$ | $\Omega\times$ellipsoid point |
| Effective $g$ | $GM/R^2$ | $GM/R^2-\Omega^2R\cos^2\varphi$ | J2 + centrifugal (equator/pole difference) |
| Conserved | $\varepsilon,\vec h$ | $\varepsilon,\vec h$ (inertial) | $\varepsilon,h_z$; $\vec h$ precesses |
| Escape speed | $\sqrt{2\mu/r}$ | $\sqrt{2\mu/r}$ (inertial) | $\sqrt{-2\Phi_{J_2}(\vec r)}$ |
| Analytic Kepler | yes | yes (inertial) | no (J2 perturbation; numeric) |
| Use | basics/validation | rotation effects, east/west launch | realistic Earth/Mars/Jupiter, precession |

## 1.7 Validation and Python mapping

| Check | Measured |
|---|---|
| 01 Earth basics | $g=9.82025$ m/s², $v_c=7.9098$ km/s, $v_{\rm esc}=11.1862$ km/s, $\rho=5513.4$ kg/m³ |
| 02 Linked parameters | max rel. error $1.8\times10^{-15}$ |
| 07 Rotating planet | $u=465.098$ m/s; $\cos i=\sin A\cos\varphi$; east/west difference $2u$ |
| 10 J2 precession | numeric vs secular rel. error 0.23%; $\varepsilon,h_z$ conservation |
| 11 Effective surface gravity | equator 9.780284, pole 9.832069 m/s² |

| Task | Code |
|---|---|
| Build planet from two parameters | `Planet.from_parameters(R=..., M=..., g=..., rho=..., shape=..., flattening=..., j2=..., omega=...)` |
| Change linked parameters | `planet.with_linked(R=..., g=...)` |
| Surface/altitude/normal | `planet.surface_radius_dir`, `planet.altitude`, `planet.surface_normal` |
| Gravity/potential | `planet.gravity_accel`, `planet.potential`, `planet.effective_gravity` |
| Rotating-sphere properties | `planet.surface_velocity`, `planet.escape_speed` |
| Mode selection | `rotation_mode`: `static` / `rotating` / `rotating_oblate` / `oblate_static`; `SimulationConfig.use_j2` |

## 1.8 Model limitations

- **Spherical symmetry:** models A/B and the non-J2 parts assume spherical symmetry; irregular bodies (asteroids, small planets) deviate.
- **Truncated at J2:** only $J_2$ is kept; $J_4$, $J_6$, tesseral harmonics, third bodies, tides and relativistic corrections are absent. High-precision satellite orbits (e.g. SWOT, GRACE) need more harmonics.
- **Rigid rotation:** $\Omega$ is constant, the planet is rigid; no tidal slowing, precession/nutation or seasonal mass transport.
- **Radial altitude:** collisions use radial surface clearance; launch points use geodetic latitude and surface normal; the two coincide at the surface and differ by a small $O(fh)$ term aloft. The UI must state which altitude definition is used.
- **Definition of g:** the linked parameter is gravitational $GM/R^2$; effective surface gravity is reported separately.

## 1.9 Selected references

- NIST CODATA 2022: G — https://physics.nist.gov/cgi-bin/cuu/Value?bg ; $g_n$ — https://physics.nist.gov/cgi-bin/cuu/Value?gn
- NASA Planetary Fact Sheets — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
- IAU 2015 Resolution B3, arXiv:1510.07674 — https://arxiv.org/abs/1510.07674
- OpenStax University Physics Vol. 1, ch. 13 — https://openstax.org/books/university-physics-volume-1/pages/13-1-newtons-law-of-universal-gravitation
- J. Bovy, *Dynamics and Astrophysics of Galaxies* §2.1–2.4 — https://galaxiesbook.org/chapters/I-01.-Gravitation_1-Matter-and-the-gravitational-field.html
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4th ed., 2020.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4th ed., 2013.
- O. Montenbruck, E. Gill, *Satellite Orbits*, Springer, 2000.
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, 1999.
- Detailed notes: `arastirma/01-gravitasyon-temelleri.md`, `arastirma/06-donen-gezegen-cerceve.md`, `arastirma/07-basiklik-j2.md`.
