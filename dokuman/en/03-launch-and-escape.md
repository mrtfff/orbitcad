# 03 — Launch Geometry, Newton's Cannonball, Escape and Sphere of Influence

> **Scope:** Launching an object from a planet's surface/altitude with a chosen angle, azimuth and speed; how the orbit changes as speed increases (impact → ellipse → circle → ellipse → parabola → hyperbola); and the two distinct meanings of "leaving orbit" (energy threshold and SOI crossing). Surface-velocity corrections on a rotating planet are summarised here and detailed in chapters 01/06.
>
> **Related files:** Research notes `arastirma/04-firlatma-newton-topu.md`, `arastirma/05-kacis-hiperbolik-soi.md`; formulas `L01–L09`, `E01–E10`; code `launch.py`, `analysis.py`, `elements.py`, `kepler.py`, `simulate.py`.

## 3.1 Launch geometry and initial state

At latitude $\varphi$ and longitude $\lambda$, the local basis is

$$\hat u=(\cos\varphi\cos\lambda,\ \cos\varphi\sin\lambda,\ \sin\varphi)\ (\text{up}),\quad \hat e=(-\sin\lambda,\ \cos\lambda,\ 0)\ (\text{east}),\quad \hat n=(-\sin\varphi\cos\lambda,\ -\sin\varphi\sin\lambda,\ \cos\varphi)\ (\text{north}).$$

For an oblate planet, $\varphi$ is **geodetic latitude** and $\hat u$ is the ellipsoid normal; the surface point is $\vec r_s=(N\cos\varphi\cos\lambda,\ N\cos\varphi\sin\lambda,\ N(1-e_s^2)\sin\varphi)$ with $N=R_e/\sqrt{1-e_s^2\sin^2\varphi}$, $e_s^2=2f-f^2$.

**Parameters:**
- `altitude` $h$: height of the launch platform above the surface. With ball radius $r_{\rm top}$ the centre radius is $r_0=r_s+h+r_{\rm top}$ (+1 µm event-detection offset).
- `azimuth_deg` $A$: clockwise from north (0=N, 90=E, 180=S, 270=W).
- `elevation_deg` $\gamma$: angle above local horizontal (0=horizontal, 90=vertical, negative=downward).
- `speed` $v$: relative to the surface by default (`speed_frame="surface"`); use `"inertial"` for inertial speed.
- Direction unit vector: $\hat d=\cos\gamma(\sin A\,\hat e+\cos A\,\hat n)+\sin\gamma\,\hat u$.

**Inertial velocity on a rotating planet:**

$$\vec v_{\rm in}=\vec v_{\rm rel}+\vec\Omega\times\vec r_0,\qquad |\vec\Omega\times\vec r_0|=\Omega r_0\cos\varphi\quad(\text{sphere; at surface }u=\Omega R\cos\varphi).$$

Earth's equator: $u=\Omega R_e=465.101$ m/s. Eastward launch adds it, westward subtracts it. In the static model $\Omega=0$, so $v_{\rm in}=v_{\rm rel}$.

**Initial orbit elements (inertial velocity):**

$$h=r_0v_0\cos\gamma,\qquad \varepsilon=\frac{v_0^2}{2}-\frac{\mu}{r_0},\qquad e=\sqrt{1+\frac{2\varepsilon h^2}{\mu^2}},\qquad p=\frac{h^2}{\mu}.$$

Inclination from horizontal launch (sphere, no rotation / inertial velocity):

$$\boxed{\cos i=\sin A\cos\varphi}\qquad(\cos\gamma\ne0).$$

Examples: latitude 45°, eastward ($A=90^\circ$) → $i=45^\circ$; northward → $i=90^\circ$ (polar); equator eastward → $i=0$ (equatorial). With rotation the plane can shift; the tool computes the exact value through `launch_state → orbit_elements`.

## 3.2 Horizontal launch and Newton's cannonball

For horizontal launch ($\gamma=0$), let $x\equiv r_0v_0^2/\mu$:

- $v_0<v_c$: $e=1-x<1$; periapsis $r_p=r_0x/(2-x)$ (the launch point is apoapsis). If $r_p<R_{\rm eff}=R+r_{\rm top}$, the orbit intersects the surface → **impact**.
- $v_0=v_c=\sqrt{\mu/r_0}$: $e=0$, $r_p=r_a=r_0$ → **circular orbit** (grazes the surface in theory; in practice a mountain and no atmosphere are needed).
- $v_c<v_0<v_{\rm esc}$: $0<e<1$; launch point is **periapsis**, apoapsis $r_a=p/(1-e)>r_0$ → **ellipse** clearing the surface.
- $v_0=v_{\rm esc}=\sqrt{2\mu/r_0}$: $e=1$, $\varepsilon=0$ → **parabola**.
- $v_0>v_{\rm esc}$: $e>1$, $\varepsilon>0$ → **hyperbola**; $v_\infty=\sqrt{v_0^2-v_{\rm esc}^2}$.

**Grazing threshold (horizontal, sphere):**

$$\boxed{v_{\min}^2=\frac{2\mu}{r_0}\frac{R_{\rm eff}}{r_0+R_{\rm eff}}},\qquad r_0=R_{\rm eff}+h,\quad R_{\rm eff}=R+r_{\rm top}.$$

At $h=0$ (point object) $v_{\min}=v_c$: a ball thrown horizontally at the surface either hits immediately or grazes at exactly circular speed. At altitude, $v_{\min}<v_c$: at 400 km on Earth, $v_{\min}=7.5549$ km/s while $v_c=7.6726$ km/s. Thus a 7.6 km/s horizontal launch gives a surface-grazing ellipse, not a circle. For a given $r_0$ and $v_0$, the **lowest speed** that keeps periapsis above the surface is achieved by horizontal launch. The general inclination condition (replace $R$ by $R_{\rm eff}=R+r_{\rm top}$ for a finite ball) is

$$\cos^2\gamma\ \ge\ \frac{R\left[\,2\mu\left(1-\frac{R}{r_0}\right)+Rv_0^2\,\right]}{r_0^2v_0^2}.$$

At Earth 400 km, circular speed 7.6726 km/s allows $\gamma\in[-3.39^\circ,+3.39^\circ]$; escape speed 10.851 km/s allows $\gamma\in[-14.03^\circ,+14.03^\circ]$ (parabolic boundary). Vertical launch ($\gamma=90^\circ$) has $h=0$ and produces no orbit: it rises and falls if $v<v_{\rm esc}$, or escapes radially if $v>v_{\rm esc}$. From the surface ($r_0=R_{\rm eff}$) any $\gamma>0$ at $v_c$ impacts; only a perfectly horizontal throw reaches the orbit boundary.

**Historical context — Newton's cannonball.** In the *Principia* (1687) and *A Treatise of the System of the World* (1728), Newton considers a ball fired horizontally from a high mountain: the faster it is fired, the farther it lands, until the curvature of the Earth makes it fall around the planet forever. This thought experiment is the classic statement of "an orbit is continuous free fall" (see research note 04 for sources).

**Earth numerical thresholds (mean radius $R=6371.0$ km):**

| Altitude $h$ | $v_{\min}$ (grazing) | $v_c$ (circular) | $v_{\rm esc}$ | Circular period |
|---|---|---|---|---|
| 0 km | 7.910 km/s | 7.910 km/s | 11.186 km/s | 84.35 min |
| 100 km | 7.818 km/s | 7.848 km/s | 11.099 km/s | 86.34 min |
| 400 km | 7.555 km/s | 7.673 km/s | 10.851 km/s | 92.41 min |
| 20,200 km | 2.409 km/s | 3.873 km/s | 5.477 km/s | 718.4 min (≈11.97 h) |
| 35,786 km | 1.576 km/s | 3.075 km/s | 4.349 km/s | 1435.7 min (≈23.93 h) |

The geostationary orbit is defined more precisely with the equatorial radius and Earth's sidereal rotation period (23.9345 h); the last row uses the mean radius as an approximation.

**Surface circular/escape speeds for other bodies (mean R):**

| Body | $v_c(R)$ | $v_{\rm esc}(R)$ |
|---|---|---|
| Earth | 7.910 km/s | 11.186 km/s |
| Moon | 1.680 km/s | 2.375 km/s |
| Mars | 3.555 km/s | 5.027 km/s |
| Jupiter | 42.57 km/s | 60.20 km/s |
| Mercury | 3.01 km/s | 4.25 km/s |
| Saturn | 25.52 km/s | 36.10 km/s |
| Ceres | 0.365 km/s | 0.516 km/s |
| 1 km rock planet | 0.00061 km/s | 0.00086 km/s |

**Flat-ground approximation and its limit:**

$$R_{\rm flat}=\frac{v_0^2\sin2\gamma}{g},\qquad h_{\max}=\frac{v_0^2\sin^2\gamma}{2g},\qquad t_{\rm flight}=\frac{2v_0\sin\gamma}{g}.$$

First-order curvature correction ($v_0^2\cos^2\gamma\ll gR$): $s\approx R_{\rm flat}[1+v_0^2\cos^2\gamma/(gR)]$. Example: on Earth at 45° and 7 km/s, the flat formula gives 4990 km while the exact conic/Kepler range is 7287 km (46% difference). Valid only for $v\ll v_c$ and ranges $\ll R$. Near $v\sim v_c$ it fails completely (it predicts an unbounded range while the real orbit closes). The tool always uses the spherical/ellipsoidal model.

## 3.3 Escape: energy criterion and speeds

$$\boxed{v_{\rm esc}(r)=\sqrt{\frac{2\mu}{r}}=\sqrt2\,v_c(r)},\qquad v_{\rm esc}(R)=\sqrt{2gR}\ (\text{sphere, surface});$$

$v_{\rm esc}(r)$ depends only on $r$, not on launch direction (in vacuum, provided the body does not hit the surface). The energy criterion is

$$\varepsilon=\frac{v^2}{2}-\frac{\mu}{r}\ge0\iff v\ge v_{\rm esc}(r).$$

Direction determines the **shape**: purely radial escape ($h=0$) is a straight line; any tangential component gives a hyperbola. Even with $v\ge v_{\rm esc}$, an initially inward trajectory may first pass close to the planet; if $r_p$ lies below the surface it impacts.

On a rotating planet the criterion applies to the **inertial** speed. At the equator, for **horizontal** launches the inertial velocity adds the surface velocity $\vec u$ in the same direction (eastward $v_{\rm in}=u+v_{\rm rel}$, westward $v_{\rm in}=v_{\rm rel}-u$):

$$v_{\rm rel,east}^{\rm horiz}=v_{\rm esc,in}-u,\qquad v_{\rm rel,west}^{\rm horiz}=v_{\rm esc,in}+u,$$

while for a vertical/radial launch $\vec u$ is perpendicular to the velocity, so $v_{\rm rel}^{\rm radial}=\sqrt{v_{\rm esc,in}^2-u^2}$. For a general azimuth $A$ (from north through east), $v_{\rm in}^2=v_{\rm rel}^2+u^2+2v_{\rm rel}u\sin A$ and therefore

$$v_{\rm rel}(A)=\sqrt{v_{\rm esc,in}^2-u^2\cos^2A}-u\sin A.$$

**Warning:** the frequently repeated expression $\sqrt{v_{\rm esc,in}^2-u^2}-u$ is **wrong** for horizontal eastward launch. On Earth's equator with the spherical (no-J2) escape speed ($u=465.101$ m/s, $v_{\rm esc,in}=11.1799$ km/s at $R_e$): eastward horizontal 10.7148 km/s, westward 11.6450 km/s, radial 11.1702 km/s. (With the oblate + J2 potential, $v_{\rm esc,in}=11.18290$ km/s, giving eastward 10.7178 and westward 11.6480 km/s.) The east–west difference is exactly $2u=930.202$ m/s; relative to the static escape speed, eastward saves exactly $u=465.1$ m/s and westward costs exactly $u$. Similarly, the equatorial surface circular speed is 7.9054 km/s; relative to the surface, eastward is 7.4403 km/s and westward 8.3705 km/s.

**Parabolic orbit (boundary).** $e=1$, $\varepsilon=0$, $a\to\infty$, $r_p=p/2$, $h=\sqrt{2\mu r_p}$, and Barker's equation

$$t-t_p=\frac12\sqrt{\frac{p^3}{\mu}}\left(D+\frac{D^3}{3}\right),\qquad D=\tan\frac{\nu}{2}.$$

A parabolic orbit reaches infinity with zero speed; the travel time is infinite, but in practice escape is declared at a finite radius.

**Hyperbolic orbit (excess speed).** $e>1$, $\varepsilon=\mu/(2|a|)>0$, $a<0$:

$$\boxed{v_\infty=\sqrt{2\varepsilon}=\sqrt{v_0^2-v_{\rm esc}^2(r_0)}},\qquad e=\sqrt{1+\frac{2\varepsilon h^2}{\mu^2}},\qquad r_p=\frac{p}{1+e}.$$

- $v_\infty$ is the **hyperbolic excess velocity** at infinity. Asymptote $\nu_\infty=\arccos(-1/e)$; total deflection $\delta=2\arcsin(1/e)$.
- Impact parameter $b=h/v_\infty=\sqrt{r_p^2(1+2\mu/(r_p v_\infty^2))}$; cross section $\sigma=\pi b^2$.

**Example (Earth, $r_p=7000$ km, $e=1.5$):** $a=-14000$ km, $p=17500$ km, $\varepsilon=14.236$ MJ/kg, $v_\infty=5.3359$ km/s, $\delta=83.62^\circ$.

**Impulse to escape from a circular orbit:** tangential prograde burn

$$\Delta v=(\sqrt2-1)v_c\approx0.4142\,v_c.$$

For Earth at 400 km, $v_c=7.6726$ km/s → $\Delta v=3.178$ km/s.

## 3.4 Sphere of influence: Hill and Laplace

In the pure two-body problem there is no finite "sphere of influence"; a third body (the Sun or a parent planet) motivates a practical boundary:

$$r_H\approx a\left(\frac{m}{3M}\right)^{1/3}\quad(\text{Hill sphere}),\qquad r_{\rm SOI}\approx a\left(\frac{m}{M}\right)^{2/5}\quad(\text{Laplace SOI}),$$

where $a$ is the planet's semimajor axis around the parent, $m$ the planet mass and $M$ the parent mass. Earth: $r_H\approx1.4966\times10^6$ km, $r_{\rm SOI}\approx9.2465\times10^5$ km; Mars: $r_{\rm SOI}\approx5.77\times10^5$ km; Moon around Earth: $r_{\rm SOI}\approx6.62\times10^4$ km.

- **Patched conics:** escape from a planet is a planet-centred hyperbola up to the SOI, then a parent-centred conic beyond it. Our tool uses the SOI only as an **event/reporting** radius; the force model remains a single planet-centred two-body model (the user's "pure two-body Newton" choice).
- A starless small planet has no SOI; if the user supplies `soi_radius`, it is used; otherwise only the energy definition applies.
- **Two definitions reported separately:** energy threshold ($\varepsilon\ge0$) and SOI crossing ($r\ge r_{\rm SOI}$). A bound, very eccentric orbit can cross an arbitrary SOI and return; an unbound object is energy-escaped long before reaching the SOI. The tool stores `escape_definitions.energy_threshold` and `escape_definitions.soi` with separate times. `status="escaped"` is assigned only when the energy criterion holds ($\varepsilon\ge0$, no impact); crossing the SOI alone does not turn a bound orbit into "escaped" (e.g. a $v=0.999v_{\rm esc}$ ellipse can cross the SOI while remaining bound).

## 3.5 Summary: how does an object leave orbit?

1. **Increase horizontal speed near the surface:** $v<v_{\min}$ impacts; $v_{\min}\le v<v_c$ surface-grazing ellipse; $v=v_c$ circular; $v_c<v<v_{\rm esc}$ ellipse with launch point at periapsis and rising apoapsis.
2. **Escape threshold:** $v=v_{\rm esc}(r_0)=\sqrt{2\mu/r_0}$ → parabola, $\varepsilon=0$; the object no longer returns (in vacuum) and $v_\infty=0$.
3. **Hyperbolic excess:** $v>v_{\rm esc}$ → hyperbola; $v_\infty=\sqrt{v^2-v_{\rm esc}^2}$. The energy threshold is exceeded immediately, while the SOI (if defined) is crossed later.
4. **Rotation bonus:** Earth's equatorial eastward launch provides 465 m/s for free; effective escape speed is ~930 m/s lower eastward than westward (relative launch speeds).
5. **Oblateness (J2):** surface gravity is larger at the poles and smaller at the equator (Earth: 9.832 vs 9.780 m/s²); escape speed varies slightly with surface position and J2 potential; J2 also precesses the orbital plane slowly (chapter 01/06).
6. **Atmosphere:** drag removes energy ($\dot\varepsilon<0$); escaping from low altitude needs more speed/thrust. The tool tracks the instantaneous $\varepsilon\ge0$ even with drag; $\varepsilon$ can fall back below zero.
7. **Thrust:** impulses or continuous thrust add energy; rocket-equation Δv (chapter 04) and the Oberth effect (thrust near periapsis is more energy-efficient for the same Δv).

## 3.6 Worked example: horizontal launches from 400 km (Earth, sphere, no rotation)

$r_0=6771$ km, $v_{\rm esc}=10.8507$ km/s.

| $v_0$ | Result | $e$ | $r_p$ | $r_a$ | Note |
|---|---|---|---|---|---|
| 7.00 km/s | impacts | 0.1676 | 4826.8 km | > $r_0$ | orbit intersects surface |
| 7.5549 km/s | grazing ellipse | 0.0304 | 6371.0 km | 6771.0 km | $v_{\min}$; $r_p=R$ |
| 7.6726 km/s | circular | 0 | 6771 km | 6771 km | $T=92.41$ min |
| 8.20 km/s | ellipse | 0.1422 | 6771 km | 9015.9 km | $T=116.32$ min |
| 10.8507 km/s | parabola | 1 | 6771 km | ∞ | $v_\infty=0$ |
| 11.50 km/s | hyperbola | 1.2465 | 6771 km | ∞ | $v_\infty=3.8095$ km/s; SOI 40,000 km at $t=5888.75$ s |

`python3 arac/hesapla.py sweep ...` produces the full 120-speed curve as `sweep.csv` and `sweep.png` (see `arac/cikti/ornek-sweep/`).

## 3.7 Python mapping

| Task | Function / command |
|---|---|
| Initial state | `launch.launch_state(planet, LaunchConfig, ball_radius)` |
| Horizontal thresholds | `analysis.horizontal_orbit_thresholds(planet, altitude, ball_radius)` |
| Rotating east/west | `analysis.surface_launch_thresholds(planet, altitude, latitude_deg, ball_radius)` |
| Classification | `elements.orbit_elements`, `elements.orbit_clears_surface` |
| Escape/SOI | `SimulationResult.escape_definitions`, `events` |
| Speed sweep | `python3 arac/hesapla.py sweep ...` |
| Validation | `verify.py` checks 07, 08, 16, 17 |

## 3.8 Selected references

- Isaac Newton, *Principia* (1687); *A Treatise of the System of the World* (1728) — Newton's cannonball.
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4th ed., 2020.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4th ed., 2013 — SOI, patched conics, launch.
- R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, 2nd ed., 2020.
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, Cambridge University Press, 1999 — Hill/Laplace.
- NASA Planetary Fact Sheets — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
- Full bibliography: `arastirma/04-firlatma-newton-topu.md`, `arastirma/05-kacis-hiperbolik-soi.md`, and chapter 08.
