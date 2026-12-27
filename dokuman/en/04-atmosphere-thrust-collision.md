# 04 — Atmosphere, Thrust and Collision/Bounce Models

> **Scope:** Three optional mechanisms added to the pure two-body model: (1) exponential atmosphere and drag, (2) impulse or continuous thrust, rocket equation and Oberth effect, (3) surface collision and optional bounce. Each can be toggled independently; when combined, the equation of motion is integrated numerically (chapter 05).
>
> **Related files:** Research notes `arastirma/08-atmosfer-suruklenme.md`, `arastirma/09-itti-roket-oberth.md`, `arastirma/10-carpisma-sekme.md`; formulas `A01–A08`, `P01–P07`, `B01–B07`; code `forces.py`, `simulate.py`, `planet.py`.

## 4.1 Atmosphere and drag

### 4.1.1 Exponential atmosphere

Hydrostatic equilibrium and ideal gas:

$$\frac{dp}{dh}=-\rho g,\qquad p=\rho R_{\rm sp}T,\qquad H=\frac{R_{\rm sp}T}{g}=\frac{k_BT}{mg}.$$

With constant $T$ and $g$:

$$\boxed{\rho(h)=\rho_0e^{-h/H}\quad(0\le h\le h_{\rm top})},\qquad \rho=0\ \text{otherwise}.$$

- $h$: radial altitude above the surface (`planet.altitude(r)`; radial difference for oblate planets).
- `Atmosphere` fields: `enabled`, `rho0` [kg/m³], `scale_height` $H$ [m], `top_altitude` $h_{\rm top}$ [m], `reference`.
- The atmosphere **co-rotates** with the planet: $\vec v_{\rm rel}=\vec v-\vec\Omega\times\vec r$ (no winds).

**Preset values (tool):**

| Body | $\rho_0$ (kg/m³) | $H$ (km) | $h_{\rm top}$ (km) | Note |
|---|---|---|---|---|
| Earth | 1.225 | 8.5 | 100 | sea-level troposphere approximation |
| Mars | 0.020 | 11.1 | 200 | very thin |
| Venus | 65 | 15.9 | 250 | very dense |
| Titan | 5.3 | 20.7 | 600 | thick nitrogen |
| Jupiter | 0.16 | 27 | 1000 | 1-bar level (rough) |
| Saturn | 0.19 | 59.5 | 1000 | 1-bar level (rough) |
| Uranus / Neptune | 0.10 / 0.13 | 27.7 / 27 | 1000 | approximate |

This is **not** the US Standard Atmosphere: no temperature layers, winds, or Mach/Re-dependent $C_D$. With the default Earth settings ($\rho_0=1.225$, $H=8.5$ km, $h_{\rm top}=100$ km) the error stays around 30% below 30 km; at 100 km it overestimates the real density by ~17×, and above 100 km it sets density to zero, so **a 400 km orbit shows no decay at all**. Real LEO lifetime/decay cannot be computed with these defaults; a layered USSA76-like profile or a user-supplied $\rho(h)$ is required. The model captures energy loss, deceleration and entry behaviour with two parameters; a layered table can be added later as a plug-in.

### 4.1.2 Drag force and acceleration

$$\vec F_D=-\frac12\rho C_DA\,|\vec v_{\rm rel}|\,\vec v_{\rm rel},\qquad \boxed{\vec a_D=-\frac{\rho C_DA}{2m}|\vec v_{\rm rel}|\,\vec v_{\rm rel}},$$

$$\beta=\frac{m}{C_DA}\ (\text{ballistic coefficient, kg/m}^2),\qquad \vec a_D=-\frac{\rho}{2\beta}|\vec v_{\rm rel}|\,\vec v_{\rm rel}.$$

$A$ is the cross-sectional area ($A=\pi r_{\rm top}^2$ for a sphere). For a football: $m=0.43$ kg, $r=0.11$ m → $A=0.0380$ m², $C_D=0.47$ → $\beta=24.07$ kg/m². Drag grows with $|\vec v_{\rm rel}|^2$ and always opposes relative velocity. $C_D$ is not constant: $24/\mathrm{Re}$ in the Stokes regime, a ~0.47 plateau for a smooth sphere (Re~10³–2×10⁵), a drag crisis near 0.1, ~1.0 supersonic, ~0.9 hypersonic and 1.5–3.0 in free-molecular flow; the tool uses one user-supplied constant value.

**Energy loss (inertial frame):** $d\varepsilon/dt=\vec v\cdot\vec a_D\le0$ (generally; in a rotating atmosphere $\vec v\ne\vec v_{\rm rel}$). Drag also reduces angular momentum ($\dot{\vec h}=\vec r\times\vec a_D$), so each revolution has a shorter period and lower apoapsis.

### 4.1.3 Approximate circular-orbit decay

With $v\approx v_c=\sqrt{\mu/a}$, $\varepsilon=-\mu/(2a)$ and $\dot\varepsilon\approx-\frac{\rho C_DA}{2m}v_c^3$:

$$\boxed{\frac{da}{dt}\approx-\frac{\rho(h)C_DA}{m}\sqrt{\mu a}}.$$

As altitude decreases, $\rho$ grows exponentially and decay accelerates. For an exponential atmosphere ($h_0\gg H$) a rough lifetime is

$$t_{\rm life}\simeq\frac{H}{|\dot a_0|}=\frac{\beta H}{a_0\rho(h_0)v_0};$$

accurate values require numerical integration (DOP853 shrinks steps automatically in the stiff region). USSA76 comparison from note 08: at 400 km a football has a lifetime of ~21 days ($C_D\simeq2.2$, free-molecular flow); with the default 100 km cut-off $\rho=0$ and no decay appears at all.

### 4.1.4 Re-entry and terminal velocity

- Entry flight-path angle $\gamma=\arctan(v_r/v_t)<0$; the drag power $\propto\rho v^3$ is a qualitative indicator of heating (no full heat-flux model is implemented).
- Terminal velocity: $mg=\frac12\rho v_t^2C_DA\Rightarrow v_t=\sqrt{2mg/(\rho C_DA)}$ (constant $\rho$, low Mach).
- In the tool, entry ends with the `impact` event; if bounce is enabled, the velocity is updated and integration restarts (§4.3).

### 4.1.5 Escape definition with atmosphere

The energy criterion $\varepsilon(\vec r,\vec v)\ge0$ is tracked instantaneously. With drag, $\varepsilon$ usually decreases; a body starting inside the atmosphere must retain enough energy until it exits; above $h_{\rm top}$ drag vanishes and energy is conserved. `escape_definitions.energy_threshold` also works for drag cases; if drag pulls a positive $\varepsilon$ back below zero, the time series can cross zero multiple times; the tool reports the first crossing, and the sampled $\varepsilon(t)$ in the CSV allows inspection.

### 4.1.6 Validation example

Spherical Earth, 1 km altitude, 45°, 300 m/s, football ($m=0.43$ kg, $r=0.11$ m, $C_D=0.47$), 100 s: no-drag final energy $-62.510$ MJ/kg, drag final energy $-62.565$ MJ/kg → **54.6 kJ/kg loss**; drag final speed is lower (verification check 12). Both impact within 100 s.

## 4.2 Thrust: impulse, rocket equation, Oberth

### 4.2.1 Impulse

$$\vec v^+=\vec v^-+\Delta\vec v,\qquad \vec r^+=\vec r^-;\qquad \Delta\varepsilon=\vec v^-\cdot\Delta\vec v+\frac12|\Delta\vec v|^2.$$

- Energy gain is maximal for $\Delta\vec v$ parallel to velocity (prograde): $\Delta\varepsilon=(v+\Delta v/2)\Delta v$ — the **Oberth effect**: the same $\Delta v$ adds more energy at higher speed, so burning at low periapsis is more efficient than at apoapsis.
- Tangential impulse changes the orbit: $\vec h'=\vec h+\vec r\times\Delta\vec v$; from a circular orbit a prograde $\Delta v$ keeps periapsis fixed and raises apoapsis (vis-viva: $a=1/(2/r-v'^2/\mu)$).
- Escape from circular orbit: $\Delta v=(\sqrt2-1)v_c\approx0.4142v_c$ (400 km Earth: 3.178 km/s).
- In the tool: `ThrustSpec(mode="impulse", delta_v=..., direction=...)` is applied at $t=0$; directions: `prograde`, `retrograde`, `radial_out`, `radial_in`, `tangential`, `fixed`.

### 4.2.2 Rocket equation (Tsiolkovsky)

From momentum conservation (no gravity/drag, constant exhaust speed $v_e$):

$$\boxed{\Delta v=v_e\ln\frac{m_0}{m_1}=I_{\rm sp}g_0\ln\frac{m_0}{m_1}},\qquad v_e=I_{\rm sp}g_0,$$

$$\dot m=-\frac{F}{v_e}=-\frac{F}{I_{\rm sp}g_0},\qquad F=v_e|\dot m|,\qquad t_b=\frac{m_{\rm prop}}{|\dot m|}\ \text{(or } \texttt{max\_duration\_s}\text{)}.$$

- $I_{\rm sp}$ in seconds, $g_0=9.80665$ m/s²; chemical rockets ~300–450 s, ion thrusters ~3000 s.
- With continuous thrust, `object.mass` is **dry mass**; initial mass $m_0=m_{\rm dry}+m_{\rm prop}$; after burnout $m=m_{\rm dry}$ and thrust is zero.
- Ideal $\Delta v$ excludes gravity and drag losses; the actual speed gain is smaller.

### 4.2.3 Continuous-thrust equation of motion

$$\ddot{\vec r}=-\frac{\mu\vec r}{r^3}+\vec a_D+\frac{F}{m(t)}\hat u,\qquad m(t)=m_0-\dot m\,t\quad(0\le t\le t_b),\qquad \dot m=\frac{F}{v_e}.$$

- $\hat u$: `prograde`, `retrograde`, `radial_out`, `radial_in`, `tangential`, or `fixed`.
- **Gravity loss:** $\Delta v_{\rm loss}\approx\int_0^{t_b}g(t)\sin\gamma(t)\,dt$ (vertical component); steering loss is separate. At low thrust-to-weight ($T/W\lesssim1.5$) losses grow; the impulse model is the $t_b\to0$ limit.
- **Low-thrust spiral escape (approximate):** with very low constant tangential thrust from a circular orbit, $\Delta v_{\rm spiral}\approx v_c$ (neglecting gravity loss), duration $\approx v_c/a_T$; more expensive than the impulse escape (0.414$v_c$) because energy is added at low speed.

### 4.2.4 Numerical examples (verification 13–14)

- **Impulse:** 1000 m/s prograde at 400 km circular LEO → $a=9373.6$ km, $r_a=11976.2$ km, periapsis fixed at 6771 km; exact vis-viva agreement.
- **Continuous thrust:** $F=10$ N, $I_{\rm sp}=300$ s, propellant 0.5 kg, dry mass 1.0 kg, prograde from 400 km LEO: $\dot m=3.399\times10^{-3}$ kg/s, $t_b=147.10$ s, ideal $\Delta v=1192.88$ m/s, numerical speed gain 1124.0 m/s (gravity/steering loss ~69 m/s); energy increases, orbit rises.

### 4.2.5 Thrust and escape

- Most efficient impulsive escape: prograde burn at periapsis (Oberth).
- With continuous thrust the total $\Delta v$ is limited by the rocket equation; after burnout the object coasts and energy is conserved. The ideal $\Delta v$ for a target $v_\infty$ must include gravity losses.
- After burnout, integration continues with dry mass and zero thrust; energy and SOI events keep being monitored.

## 4.3 Collision and bounce

### 4.3.1 Collision condition

- Spherical planet: $|\vec r|\le R+r_{\rm top}$.
- Oblate planet: surface $x^2/R_e^2+y^2/R_p^2+z^2/R_p^2=1$; the tool detects collision with a radially offset surface ($|r|-r_s(\hat r)-r_{\rm top}=0$), accurate for small balls and approximate for large bodies.
- Event function `clearance = planet.altitude(r) − r_top`; a downward zero crossing is located by DOP853/RK4 root finding. A 1 µm initial offset prevents a spurious root at $t=0$.

### 4.3.2 Contact kinematics

$$\vec u=\vec\Omega\times\vec r,\qquad \vec v_{\rm rel}=\vec v-\vec u,\qquad v_n=\vec v_{\rm rel}\cdot\hat n,\quad \vec v_t=\vec v_{\rm rel}-v_n\hat n.$$

$\hat n$ is the outward unit normal ($\hat r$ for a sphere; $\nabla F/|\nabla F|$ for an oblate surface). At impact $v_n<0$; $v_n\ge0$ means no contact/grazing.

### 4.3.3 Bounce update (impulse + Coulomb friction)

$$\boxed{J_n=-(1+e_n)v_n,\qquad v_n^+=-e_nv_n},\qquad 0\le e_n\le1,$$
$$\boxed{J_t=\min(|\vec v_t|,\ \mu_fJ_n),\qquad \vec v_t^+=\vec v_t\left(1-\frac{J_t}{|\vec v_t|}\right)},$$
$$\boxed{\vec v^+=v_n^+\hat n+\vec v_t^++\vec u,\qquad \vec r^+=\vec r_{\rm surface}}.$$

- $e_n=0$: perfectly inelastic normal collision; $e_n=1$: elastic in the normal direction.
- $\mu_f$: Coulomb friction coefficient; if $J_t=|\vec v_t|$ tangential velocity is cancelled (sticking), otherwise sliding friction applies.
- Relative energy loss: $\Delta\varepsilon_{\rm rel}=\frac12(1-e_n^2)v_n^2+\frac12(|\vec v_t|^2-|\vec v_t^+|^2)\ge0$. On a rotating planet the inertial energy can change differently because surface velocity $\vec u$ does work.
- **No spin:** the ball is treated as a point mass; angular momentum and rolling are not modelled. **Spin extension (note 10):** for a solid sphere $I=\alpha m r_{\rm top}^2$, $\alpha=\frac25$; the tangential contact velocity is $\vec w_t=\vec v_t-(\vec\omega\times(-r_{\rm top}\hat n))$; the effective tangential mass is $K_t=1+1/\alpha$ ($\frac72$ for a solid sphere). Under sliding, the friction impulse is at most $\mu_fJ_n$; the impulse that stops sliding is $\vec J_t^*=-\vec w_t/K_t$ (rolling starts if its magnitude is $\le\mu_fJ_n$). Angular velocity updates as $\vec\omega^+=\vec\omega^--\frac{1}{\alpha r_{\rm top}}\hat n\times\vec J_t$. The spinning model dissipates less energy in the same impact (e.g. at 20 m/s and 30°, 71.7 J/kg vs 137.7 J/kg without spin; note 10).
- **Rest criterion:** after a bounce, $|v_n^+|<0.05$ m/s (`rest_tolerance`) or $e_n=0$ → the body rests (`rest`). Otherwise the position is nudged outward by 1 µm and integration continues from the same $t$; maximum `max_bounces=50`.
- **Small bounces (flat-ground approximation):** $h\approx(v_n^+)^2/(2g)$, $\Delta t\approx2v_n^+/g$. Example: dropped from 10 m ($g=9.82$ m/s², $|v_n|=14.01$ m/s), $e_n=0.5$ → $v_n^+=7.01$ m/s, $h\approx2.50$ m, first bounce interval ≈1.43 s (measured 1.427 s in verification 15).

### 4.3.4 Bounce loop and numerics

1. A DOP853 segment is integrated until the terminal impact event.
2. The collision state is projected onto the surface; the bounce update is applied.
3. If the rest criterion holds → stop; otherwise a new segment starts from the same time with the new state.
4. In RK4 the impact time is located by bisection within the step and the same update is applied.
5. Analytic `kepler` mode does not support bounce (raises an error); in `all` mode analytic comparison is skipped when bounce is enabled.

**Verification (15):** spherical Earth, free fall from 10 m, $e_n=0.5$: 9 bounces then `rest`; every bounce satisfies $v_n^+=-0.5v_n^-$ to within $10^{-9}$.

## 4.4 Combined equation of motion and event ordering

$$\vec y=\begin{pmatrix}\vec r\\\vec v\end{pmatrix},\qquad \dot{\vec y}=\begin{pmatrix}\vec v\\ -\dfrac{\mu\vec r}{r^3}+\vec a_{J_2}+\vec a_D(\vec r,\vec v,t)+\vec a_T(\vec r,\vec v,t)\end{pmatrix}.$$

- $\vec a_D$: only if atmosphere enabled and planet atmosphere defined; uses current mass $m(t)$.
- $\vec a_T$: continuous thrust $F/m(t)$; impulses added to initial velocity; zero after burnout.
- Events: `impact` (terminal; bounce loop if enabled), `energy_zero`, `soi`, `stop_radius` (terminal). Multiple events can occur simultaneously and are reported separately.
- With drag + thrust, the energy diagnostic is informational only (not conserved).
- `atmosphere_enabled`, `use_j2`: `None` inherits the planet preset; explicit `false`/`true` overrides. To enable an atmosphere, the planet must have an atmosphere profile; if a preset has none, add a `planet.atmosphere` block in JSON.

## 4.5 Python mapping

| Model | Class / function | Key fields |
|---|---|---|
| Atmosphere | `planet.Atmosphere`, `forces.drag_acceleration` | `rho0`, `scale_height`, `top_altitude`; `C_D`, `area`, `mass` |
| Thrust | `forces.ThrustSpec`, `forces.thrust_acceleration`, `current_mass`, `direction_vector` | `mode`, `delta_v`, `thrust_N`, `isp_s`, `propellant_mass_kg`, `direction` |
| Impulse | `simulate._prepare_initial` | `delta_v` added to initial velocity |
| Collision/bounce | `simulate._bounce_update`, `_run_dop853`, `_run_rk4` | `bounce`, `restitution`, `friction`, `rest_tolerance`, `max_bounces` |
| Energy | `simulate._energy`, `elements.specific_energy` | J2, drag/thrust diagnostics |
| Validation | `verify.py` checks 12–15 | energy loss, impulse, rocket, bounce |

## 4.6 Common pitfalls and limitations

1. **Assuming the atmosphere is always on:** `atmosphere_enabled=true` is not enough; the planet's `Atmosphere.enabled` and parameters must be defined.
2. **Forgetting atmospheric rotation:** drag uses $\vec v-\vec\Omega\times\vec r$; applying it to inertial velocity gives wrong direction/magnitude.
3. **Constant $C_D$:** real $C_D$ depends on Mach/Re and departs from 0.47 supersonically; acceptable for qualitative results.
4. **Confusing rocket equation with continuous thrust:** Tsiolkovsky is ideal; gravity and steering losses reduce the actual speed gain (1192.9 → 1124.0 m/s in the example).
5. **No spin in bounce:** rolling energy and tangential conversion through rotation are ignored; differences grow for oblique impacts.
6. **Oblate surface offset:** the offset ellipsoid is approximate for large ball radii; fine for $r_{\rm top}\ll R_e$.
7. **Thrust + bounce + drag together:** each is tested individually; no dedicated combined validation exists, so check diagnostics and event order.

## 4.7 Selected references

- US Standard Atmosphere 1976 (NOAA/NASA/USAF) — https://ntrs.nasa.gov/citations/19770009539
- NASA Earth, Mars, Venus, Titan Fact Sheets — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4th ed., 2020 — atmospheric drag, rocket dynamics, orbital maneuvers.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4th ed., 2013.
- G. P. Sutton, O. Biblarz, *Rocket Propulsion Elements*, 9th ed., Wiley, 2016.
- OpenStax University Physics Vol. 1, §8 (momentum/collisions), §13.4 — https://openstax.org/books/university-physics-volume-1/
- Detailed notes: `arastirma/08-atmosfer-suruklenme.md`, `arastirma/09-itti-roket-oberth.md`, `arastirma/10-carpisma-sekme.md`.
