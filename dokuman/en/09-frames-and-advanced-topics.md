# 09 — Time, Reference Frames, Ground Tracks and Advanced Beyond-Two-Body Topics

> **Scope:** Topics outside the core model (pure Newtonian two-body + optional J2/atmosphere/thrust/bounce) that a real orbit/CAD application needs: time scales and coordinate transformations, ground tracks/repeat orbits, CR3BP and Lagrange points, orbital manoeuvres, low thrust, gravity assists and order-of-magnitude estimates of omitted perturbations. Detailed derivations: `arastirma/14-zaman-cerceveleri-koordinatlar.md` and `arastirma/15-ileri-konular-iki-cisim-otesi.md`.
>
> **Status note:** formulas and numerical values in this chapter are cross-checked against `arastirma/14-...` and `arastirma/15-...`. The Python `orbit_tool` does not yet implement these advanced modes (CR3BP, Lambert, Hohmann, time conversions) — they are on the CAD/web roadmap.

## 9.1 Time scales

| Scale | Definition / relation | Use |
|---|---|---|
| **UTC** | Civil time, kept within 0.9 s of UT1 by leap seconds (TAI−UTC = 37 s since 2017-01-01; IERS Bulletin C 72, 6 July 2026: no leap second at the end of 2026; TT−UTC = 69.184 s) | Human/UI time, timestamps |
| **TAI** | International Atomic Time, continuous | Intermediate scale |
| **TT** | TT = TAI + 32.184 s; independent variable for geocentric orbit dynamics | Kepler/two-body propagation |
| **TDB** | TT + periodic correction ($\lesssim1.7$ ms); solar-system ephemerides | Planetary orbits |
| **UT1** | Defined by Earth's actual rotation; \|UT1−UTC\|<0.9 s | Earth rotation angle, ground track |
| **GMST / ERA** | Greenwich mean sidereal time / Earth rotation angle from UT1 | ECI ↔ ECEF |
| **GPS time** | TAI − 19 s; no leap seconds | GNSS |

**Julian date:** J2000.0 = JD 2451545.0 TT (1 Jan 2000 12:00 TT). Unix time (seconds since 1970-01-01 UTC) converts to JD through the UTC→TAI→TT chain using the leap-second table. For a simple two-body tool the choice of $t=0$ is arbitrary; real calendar time matters only for ground tracks, sun-synchronous orbits and observation/pass times.

**Earth rotation angle (ERA, rad):**

$$\theta_{\rm ERA}=2\pi\left(0.7790572732640+1.00273781191135448\,d\right),\qquad d=\mathrm{JD}_{\rm UT1}-2451545.0.$$

**GMST (IAU 1982 approximation, degrees):**

$$\mathrm{GMST}=280.46061837+360.98564736629\,d+0.000387933\,T^2-\frac{T^3}{38710000},\qquad T=\frac{\mathrm{JD}_{\rm UT1}-2451545.0}{36525}.$$

Earth's rotation rate is $\Omega_\oplus=7.2921150\times10^{-5}$ rad/s (sidereal day 86164.09 s; solar day 86400 s). On other planets a "day" is the planet's own rotation period; there are no leap seconds.

**Example epoch (27 December 2026 00:00 UTC):** JD 2461401.5, MJD 61401.0, Unix 1798329600 s; TAI = UTC+37 s, TT = UTC+69.184 s, UT1 ≈ UTC−0.1176 s (IERS prediction); ERA = 95.1476°, GMST ≈ 95.4934°; TDB−TT ≈ −0.23 ms; TCG−TT = 1.0993 s. Two-body integration should use TT (or TDB): integrating in UTC in 2026 introduces a 69 s offset = ~530 km along LEO. Ground tracks require UT1/ERA; mistaking UTC for UT1 costs ≤0.9 s (~0.42 km at the equator), mistaking UTC for TT costs 69 s (~32 km in longitude).

## 9.2 Reference frames and transformations

| Frame | Definition | Use |
|---|---|---|
| **ECI / J2000 / ICRF** | Non-rotating, equatorial inertial frame | Orbit integration, Kepler elements |
| **ECEF / ITRF** | Earth-fixed, co-rotating frame | Ground stations, ground track, maps |
| **Perifocal** | $x$ toward periapsis, $z$ along orbit normal | Elements ↔ state conversion |
| **ENU / NED** | Local east–north–up / north–east–down | Launch geometry, observer |
| **Geodetic** | Latitude, longitude, ellipsoidal height on an ellipsoid | Launch site, maps (WGS84) |

**ECI → ECEF (approximate; polar motion and precession/nutation neglected):**

$$\vec r_{\rm ECEF}=R_3(\theta)\,\vec r_{\rm ECI},\qquad \vec v_{\rm ECEF}=R_3(\theta)\left(\vec v_{\rm ECI}-\vec\Omega_\oplus\times\vec r_{\rm ECI}\right),$$

with $\theta$ = GAST (or ERA; difference a few arcseconds). The reverse uses $R_3(-\theta)$ and $+\vec\Omega\times\vec r$.

**Omitted precession/nutation/polar-motion magnitudes:** precession ≈50.29″/yr → 0.377° since J2000 (≈45 km in LEO, ≈277 km in GEO); nutation 17.2″ (≈0.57 km in LEO); polar motion ≈0.3″ (≈10 m). The tool treats ECI as the mean equinox of date and applies only $R_3(\theta)$; high-precision LEO/GEO work or TLE (TEME) import needs the full IERS chain. For local/planetary-scale short displays the approximation is adequate.

**ECEF → ENU (geodetic latitude $\varphi$, longitude $\lambda$):**

$$\begin{pmatrix}E\\N\\U\end{pmatrix}=\begin{pmatrix}-\sin\lambda&\cos\lambda&0\\-\sin\varphi\cos\lambda&-\sin\varphi\sin\lambda&\cos\varphi\\\cos\varphi\cos\lambda&\cos\varphi\sin\lambda&\sin\varphi\end{pmatrix}\begin{pmatrix}x\\y\\z\end{pmatrix}.$$

**Geodetic coordinates ($R_e$, $e_s^2=2f-f^2$):**

$$N=\frac{R_e}{\sqrt{1-e_s^2\sin^2\varphi}},\qquad x=(N+h)\cos\varphi\cos\lambda,\quad y=(N+h)\cos\varphi\sin\lambda,\quad z=(N(1-e_s^2)+h)\sin\varphi.$$

The inverse (ECEF → geodetic) is iterative or uses Bowring/closed-form approximations; $h$ is ellipsoidal height (geoid/orthometric height differs). High-precision satellite work adds precession, nutation, polar motion and ITRF plate motion; this tool uses ECI↔ECEF only approximately for the future ground-track/CAD view.

## 9.3 Ground track and repeat orbits

For a circular/elliptic orbit with argument of latitude $u=\omega+\nu$, inclination $i$ and inertial RAAN $\Omega$:

$$\varphi_{\rm gc}=\arcsin(\sin i\sin u),\qquad \lambda_{\rm inertial}=\Omega+\operatorname{atan2}(\cos i\sin u,\ \cos u),$$

$$\lambda(t)=\lambda_{\rm inertial}-\theta_{\rm GAST}(t)\quad(\bmod\ 360^\circ).$$

- The orbit plane is fixed in inertial space while Earth rotates, so the ground track shifts west by $\Delta\lambda\approx-360^\circ T/T_{\rm sid}$ per orbit (Earth 400 km LEO: ≈−23.2°/orbit, ≈−23.5° with J2; ISS ≈15.56 orbits/day, ~92.56 min).
- **Repeat ground track:** $k$ revolutions in $D$ days (solar days for SSO) → $T/T_{\rm sid}=D/k$ (nodal period with J2). Examples: Landsat 233/16 (J2 solution ~699.6 km, Kepler 705.3 km), Sentinel-2 143/10 (~786 km), Sentinel-1 175/12 (~693 km), GPS 2:1 (12 sidereal hours), Molniya 2:1, Tundra 1:1. **233 orbits/16 days belongs to Landsat, not ISS.**
- **Sun-synchronous:** $\dot\Omega=+360^\circ/365.2422\ {\rm day}\approx+0.985647^\circ/{\rm day}$ (eastward); the J2 formula gives retrograde inclinations by altitude: 400 km → 97.03°, 500 km → 97.40°, 700 km → 98.19°, 800 km → 98.60°, 1000 km → 99.48° (upper limit around 5974 km). Local solar time (LTAN/LTDN) stays constant.
- **Molniya/Tundra:** high-eccentricity 12/24-hour orbits near the critical inclination ~63.4°, keeping apogee over the northern hemisphere for long periods.
- **Geostationary:** $r=r_{\rm geo}$, $i=0$, $e=0$ → the ground track is a single point.

The current Python core does not compute ground tracks; `launch`/`elements` provide local latitude/longitude and inertial state. A ground-track layer using ECI→ECEF is planned for the web/CAD stage.

## 9.4 CR3BP and Lagrange points (brief)

Two primaries $M_1\ge M_2$ in circular orbit (mass ratio $\mu_*=M_2/(M_1+M_2)$); in the rotating frame a small third body obeys

$$\ddot{\vec r}+2\vec\Omega\times\dot{\vec r}=-\nabla\Phi_{\rm eff},\qquad \Phi_{\rm eff}=-\frac{\mu_1}{r_1}-\frac{\mu_2}{r_2}-\frac12\Omega^2(x^2+y^2),$$

with the Jacobi integral $C_J=2\Omega_{\rm eff}-v^2$ conserved. The five equilibrium points: **L1, L2, L3** are collinear and unstable; L1/L2 lie roughly $R_2(\mu_*/3)^{1/3}$ from the secondary (Hill scale); Sun–Earth L1/L2 are ~1.5 million km from Earth; JWST orbits L2 in a halo orbit. **L4, L5** form equilateral triangles and are stable for $\mu_*\lesssim0.03852$ (Trojans at Jupiter's L4/L5). Zero-velocity curves from the Jacobi constant define energy barriers and transit corridors; the Hill approximation and SOI concept derive from this picture. Low-energy transfers, halo and Lissajous orbits are studied in this framework. Our tool uses pure two-body motion by user choice; CR3BP is a future optional mode.

## 9.5 Orbital manoeuvres

**Hohmann transfer** (coplanar circular $r_1\to r_2$):

$$a_t=\frac{r_1+r_2}{2},\qquad \Delta v_1=\sqrt{\frac{\mu}{r_1}}\left(\sqrt{\frac{2r_2}{r_1+r_2}}-1\right),\qquad \Delta v_2=\sqrt{\frac{\mu}{r_2}}\left(1-\sqrt{\frac{2r_1}{r_1+r_2}}\right),\qquad t_{\rm tr}=\pi\sqrt{\frac{a_t^3}{\mu}}.$$

For most radius ratios it is the minimum-Δv two-impulse transfer between circular orbits; for 400 km LEO → geostationary ($r_2=42164$ km), $\Delta v_1=2.3975$, $\Delta v_2=1.4565$, total $\Delta v=3.8540$ km/s and transfer time 5.291 h (note 15). **Bi-elliptic transfer** uses three impulses and is cheaper for very large ratios ($r_2/r_1\gtrsim11.94$; ≈15.58 with a plane change), at the cost of a much longer time. **Plane change** at speed $v$ by $\Delta i$: $\Delta v=2v\sin(\Delta i/2)$; cheapest at low speed (apoapsis) and combinable with the second Hohmann burn. **Phasing/rendezvous:** target lead/lag and approach over several revolutions. **Lambert's problem:** given $\vec r_1,\vec r_2$ and time of flight $\Delta t$, find the connecting orbit (universal variables; multiple-revolution solutions); used for transfers, launch windows and ballistic capture. **Low-thrust spiral:** continuous tangential thrust $a_T\ll g$ slowly raises the orbit; escape needs $\Delta v\approx v_c$, more expensive than the impulsive 0.414$v_c$ but feasible with low thrust.

## 9.6 Gravity assist

A close flyby preserves the planet-relative speed magnitude ($v_\infty$ unchanged in the planet frame) but rotates the $v_\infty$ vector by the hyperbolic deflection

$$\delta=2\arcsin\frac{1}{e}=2\arctan\frac{\mu}{b v_\infty^2}.$$

In the heliocentric frame $\Delta\vec v=\vec v_{\infty,\rm out}-\vec v_{\infty,\rm in}$; energy gain $\Delta E=\vec V_{\rm planet}\cdot\Delta\vec v$ (maximum of order $2V_{\rm planet}$). Used by Voyager, Cassini, New Horizons and Parker Solar Probe; the Oberth effect and low periapsis are central.

## 9.7 Order of magnitude of omitted effects

| Effect | Scale / formula | Where it matters |
|---|---|---|
| **J2** | $\lvert\vec a_{J2}\rvert/\lvert\vec a_{\rm point}\rvert\sim\frac32J_2(R_e/r)^2$ | LEO ~10⁻³; nodal precession ~5°/day at 400 km; optional in this tool |
| **J4, J6, tesseral** | $(R_e/r)^4$ etc.; J4 ~10⁻⁶–10⁻⁵ of gravity | High-precision LEO (GRACE, SWOT, altimetry) |
| **Third body (Sun/Moon)** | Tidal acceleration $\sim\mu_3 r/d^3$ | Small in LEO; matters at GEO, lunar transfers, long-lived orbits |
| **Solar radiation pressure (SRP)** | At 1 AU radiation pressure $F_\odot/c\approx1361/2.998\times10^8\approx4.54\times10^{-6}$ N/m²; $a_{\rm SRP}\approx(4.5\times10^{-6}\ {\rm N/m^2})(A/m)$ (absorbing; ×2 reflecting); ~4.5×10⁻⁸ m/s² for $A/m=0.01$ m²/kg | Small satellites, solar sails, dust/asteroid grains |
| **Atmospheric drag** | Depends on $\rho(h)$; orbit decay in LEO | LEO; optional in this tool (exponential model) |
| **Tides** | Tidal acceleration $\sim2\mu R_{\rm moon}/d^3$; Roche limit | Close moons, rings, disruption of small bodies |
| **Relativistic corrections** | Mercury perihelion 43″/century; mm–cm/year level in Earth satellite timing; $GM/(c^2r)\sim10^{-9}$ | High-precision geodesy, Mercury, neutron-star/black-hole systems |
| **Yarkovsky / YORP** | Thermal recoil; km-asteroid drift ~10⁻⁴ AU/Myr scale | Asteroid dynamics, long time scales |

**Numerical anchors (note 15):** at 400 km LEO, $\lvert\vec a_{J_2}\rvert\approx1.25\times10^{-2}$ m/s²; lunar tidal acceleration $1.17\times10^{-6}$, solar tide $5.37\times10^{-7}$ m/s² (J2 is ~10⁴ times larger); for $A/m=0.02$ m²/kg, SRP acceleration is $9.1\times10^{-8}$ m/s²; $GM_\oplus/(c^2R_\oplus)=6.95\times10^{-10}$; GPS clock correction ~38 µs/day; Mercury perihelion advance 42.98″/century; Bennu Yarkovsky drift ~−285 m/yr; Earth–Moon fluid Roche limit ~18,400 km. These numbers help decide which effect is negligible in which regime.

Detailed derivations, coefficients and references are in `arastirma/15-ileri-konular-iki-cisim-otesi.md`. The tool's "pure two-body" model deliberately excludes these; J2, atmosphere and thrust are already optional. CR3BP, J4/tesseral, SRP and time/frame transformations are planned extensions for the CAD/web version.

## 9.8 Selected references

- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4th ed., 2013 — time scales, frames, ground tracks, manoeuvres.
- O. Montenbruck, E. Gill, *Satellite Orbits: Models, Methods and Applications*, Springer, 2000.
- IERS Conventions 2010 — https://iers-conventions.obspm.fr/
- USNO Earth Orientation / Time — https://www.usno.navy.mil/USNO/earth-orientation
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4th ed., 2020.
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, 1999.
- W. Koon, M. Lo, J. Marsden, S. Ross, *Dynamical Systems, the Three-Body Problem and Space Mission Design*, 2nd ed., 2011 — https://www.cds.caltech.edu/~marsden/books/Dynamical_Systems.pdf
- NASA JPL — *Basics of Space Flight* — https://science.nasa.gov/learn/basics-of-space-flight/
- Detailed notes: `arastirma/14-zaman-cerceveleri-koordinatlar.md`, `arastirma/15-ileri-konular-iki-cisim-otesi.md`.
