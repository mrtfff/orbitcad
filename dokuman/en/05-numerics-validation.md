# 05 — Numerical Methods, Event Detection and Validation

> **Scope:** Whenever pure two-body motion is perturbed (J2, atmosphere, thrust, bounce) the equations have no closed-form solution and require numerical integration plus event detection. This chapter documents the methods, tolerances, validation protocol and measured results.
>
> **Related files:** Research note `arastirma/11-sayisal-yontemler-dogrulama.md`; code `arac/orbit_tool/simulate.py`, `verify.py`, `arac/tests/`; report `arac/cikti/dogrulama-raporu.md`; formulas `N01–N06`.

## 5.1 State vector and first-order system

$$\vec y=\begin{pmatrix}\vec r\\ \vec v\end{pmatrix},\qquad \dot{\vec y}=\begin{pmatrix}\vec v\\ -\dfrac{\mu\vec r}{r^3}+\vec a_{J_2}+\vec a_D+\vec a_T\end{pmatrix}.$$

- $\vec a_{J_2}$: enabled only for an oblate planet with J2 (chapter 01).
- $\vec a_D$: exponential-atmosphere drag with $\vec v_{\rm rel}=\vec v-\vec\Omega\times\vec r$.
- $\vec a_T=\frac{F}{m(t)}\hat u$ for continuous thrust; an impulse is added to the initial velocity at $t=0$.
- Under continuous thrust $m(t)=m_0-\dot m t$ until propellant exhaustion; the state stays six-dimensional.

## 5.2 Methods in the tool

### 5.2.1 Classical RK4 (`method="rk4"`)

$$\vec k_1=f(t_n,\vec y_n),\quad \vec k_2=f(t_n+\tfrac h2,\vec y_n+\tfrac h2\vec k_1),\quad \vec k_3=f(t_n+\tfrac h2,\vec y_n+\tfrac h2\vec k_2),\quad \vec k_4=f(t_n+h,\vec y_n+h\vec k_3),$$
$$\vec y_{n+1}=\vec y_n+\frac h6(\vec k_1+2\vec k_2+2\vec k_3+\vec k_4).$$

Local error $O(h^5)$, global $O(h^4)$; halving $h$ reduces the error by about 16. Fixed step; event times are located by bisection on the step. Automatic step: $h=\min(10\,\mathrm{s},\,T_{\rm orb}/400,\,t_{\rm end}/4000)$ (minimum $10^{-6}$ s); hard limit 2 million steps. **Use:** method comparison, convergence tests, transparency. Not the default.

### 5.2.2 DOP853 (`method="dop853"`, default)

SciPy `solve_ivp`'s 8(5,3) Dormand–Prince embedded pair. An embedded lower-order solution estimates the error; the step is adapted to satisfy $\|\text{error}\|\le \mathrm{rtol}\|y\|+\mathrm{atol}$. Defaults: `rtol=1e-11`, `atol=1e-5 m` for positions, `atol=1e-8 m/s` for velocities. For long integrations use `rtol=1e-12`. DOP853 provides high order, dense output and event detection; it is used for all examples.

### 5.2.3 Analytic Kepler (`method="kepler"`)

Valid only for pure two-body motion (J2 off, atmosphere off, no continuous thrust; impulses allowed). Uses closed-form elliptic, parabolic and hyperbolic solutions (chapter 02); impacts are located by scanning clearance and bisecting in time. Bounce is not supported analytically. It is fast and serves as the reference solution.

### 5.2.4 `method="all"`

Runs DOP853, RK4 and (if admissible) analytic Kepler on the same initial state and reports position/velocity differences on a common time grid. With perturbations, the analytic comparison is skipped with an explicit message. This satisfies the user requirement that methods cross-validate each other.

### 5.2.5 Symplectic methods (literature; not implemented in the current tool)

For separable Hamiltonians $H=T(p)+V(q)$, velocity Verlet is

$$\vec v_{n+1/2}=\vec v_n+\frac h2\vec a(\vec r_n),\quad \vec r_{n+1}=\vec r_n+h\vec v_{n+1/2},\quad \vec v_{n+1}=\vec v_{n+1/2}+\frac h2\vec a(\vec r_{n+1}).$$

It is time-reversible and symplectic; the energy error stays bounded and long-term phase behaviour is improved for pure conservative orbits. Velocity-dependent drag and thrust do not fit the standard form; J2 does. It is a candidate for future long-term J2 integrations.

## 5.3 Scaling and tolerances

- Internal computation is in SI units. For small planets ($R\sim1$ km, $\mu\sim10^3$ m³/s²), positions are $\sim10^3$ m and velocities $\sim1$ m/s; tolerances must be adjusted or the system nondimensionalized: $\tilde r=r/R$, $\tilde t=t\sqrt{\mu/R^3}$, $\tilde v=v\sqrt{R/\mu}$.
- Because components have different magnitudes, `atol` is a vector: `[atol_pos]*3 + [atol_vel]*3`.
- Over many revolutions the phase error grows roughly linearly: with `rtol=1e-11`, 20 LEO revolutions gave a 0.73 mm phase error and $3.0\times10^{-11}$ relative energy deviation.
- In stiff atmospheric phases DOP853 shrinks the step automatically; `max_step` is unlimited. For RK4, when the atmosphere is enabled, the automatic step is limited to $\tau_D/10$ using the drag timescale $\tau_D=2\beta/(\rho v_{\rm rel})$; even so, RK4 comparisons in `all` mode can degrade in dense atmosphere — use `dop853` there (research note 08, Python notes).

## 5.4 Event detection

Each event is a root $g(t,\vec y)=0$; DOP853 detects sign changes and locates the root accurately (Brent's method) with a direction constraint and terminal flag.

| Event | Function | Direction | Terminal | Notes |
|---|---|---|---|---|
| Surface impact | `clearance = planet.altitude(r) − r_top` | −1 | yes | Sphere: $|r|-R$; oblate: radial surface difference. A 1 µm initial clearance offset (`_CLEARANCE_EPS`) prevents a spurious root at $t=0$. |
| Energy threshold | $\varepsilon(\vec r,\vec v)$ incl. J2 | +1 | no | If initially $\varepsilon\ge0$, the time is set to 0. |
| SOI crossing | $|\vec r|-r_{\rm SOI}$ | +1 | no | Only if `soi_radius` is defined. |
| Stop radius | $r_{\rm stop}-|\vec r|$ | −1 | yes | Automatic for unbound orbits; or user `stop_radius`. |
| Fuel exhaustion | — | — | — | Analytic in time via `burn_duration()`; thrust vanishes afterwards. |

**Bounce loop (DOP853):** the terminal impact event stops the segment; the collision state is taken from `sol.y_events`, projected onto the surface, and updated by the impulse + Coulomb friction rule. If the post-impact normal speed is below `rest_tolerance` (0.05 m/s) or $e_n=0$, the body rests. Otherwise the position is nudged outward by 1 µm and integration restarts from the same time. Maximum `max_bounces=50`.

**Bounce update:**

$$\vec u=\vec\Omega\times\vec r,\quad \vec v_{\rm rel}=\vec v-\vec u,\quad v_n=\vec v_{\rm rel}\cdot\hat n,\quad \vec v_t=\vec v_{\rm rel}-v_n\hat n,$$
$$J_n=-(1+e_n)v_n,\quad v_n^+=-e_nv_n,\quad J_t=\min(|\vec v_t|,\mu_fJ_n),\quad \vec v_t^+=\vec v_t\left(1-\frac{J_t}{|\vec v_t|}\right),$$
$$\vec v^+=v_n^+\hat n+\vec v_t^++\vec u.$$

The model has no ball spin. Normal energy loss is $\frac12(1-e_n^2)v_n^2$ and friction loss is $\frac12(|\vec v_t|^2-|\vec v_t^+|^2)$. On a rotating surface the inertial energy change may differ from the relative loss because surface velocity $\vec u$ does work.

## 5.5 Conservation diagnostics

$$\delta_\varepsilon=\frac{\max_i|\varepsilon_i-\varepsilon_0|}{|\varepsilon_0|},\qquad \delta_h=\frac{\max_i\|\vec h_i-\vec h_0\|}{h_0},\qquad \delta_{h_z}=\frac{\max_i|h_{z,i}-h_{z,0}|}{|h_{z,0}|}.$$

| Model | $\delta_\varepsilon$ | $\delta_h$ | $\delta_{h_z}$ | Expected behaviour |
|---|---|---|---|---|
| Pure two-body | small | small | small | $\varepsilon$ and $\vec h$ constant |
| J2 (static, axisymmetric) | small | **grows** | small | $\varepsilon$ and $h_z$ conserved; $\vec h$ precesses |
| Atmospheric drag | changes (decreases) | changes | changes | energy and angular momentum loss |
| Continuous thrust | increases | changes | changes | work done; mass decreases |
| Bounce | jumps (decreases) | jumps | changes | impulse at impact |

The `diagnostics` dictionary reports these deviations, initial/final energy and $h$, and a model-dependent conservation note.

## 5.6 Validation protocol and results

`python3 arac/hesapla.py verify` runs 19 checks: **19/19 PASS** (≈1.8 s). Full measurements: `arac/cikti/dogrulama-raporu.md`.

| # | Check | Measured / result |
|---|---|---|
| 01 | Earth basic quantities | $g=9.82025$ m/s², $v_c=7.9098$ km/s, $v_{\rm esc}=11.1862$ km/s, $\rho=5513.4$ kg/m³ |
| 02 | Linked parameter conversions | max rel. error $1.8\times10^{-15}$ |
| 03 | State ↔ elements round-trip | elliptic/circular/hyperbolic $\le3.3\times10^{-15}$ |
| 04 | Circular orbit DOP853 vs Kepler (5 rev) | position $7.2\times10^{-5}$ m, velocity $7.9\times10^{-8}$ m/s, $\delta_\varepsilon=2.4\times10^{-12}$ |
| 05 | Parabolic/hyperbolic analytic vs numeric | position $<0.02$ m (4000 s); $v_\infty$ error $<10^{-6}$ m/s |
| 06 | RK4 fourth-order convergence | error ratio 17.7 (theory 16) |
| 07 | Rotating planet: $u$, inclination, east/west | $u=465.098$ m/s; $i=45^\circ$ at lat 45°, az 90°; east/west difference $2u$ |
| 08 | Horizontal launch classification | 0.9$v_c$ impacts; $v_c$ circular; 1.1$v_c$ ellipse; $v_{\rm esc}$ parabola; 1.1$v_{\rm esc}$ hyperbola |
| 09 | DOP853 20 LEO revolutions | phase error 0.73 mm; $\delta_\varepsilon=3.0\times10^{-11}$ |
| 10 | J2 nodal precession (i=51.6°, 400 km, 20 rev) | numeric $-6.432^\circ$, theory $-6.417^\circ$, rel. error 0.23%; $\delta_{h_z}=1.7\times10^{-11}$; $\delta_h=4.4\%$ |
| 11 | Effective surface gravity (Earth) | equator 9.780284, pole 9.832069 m/s² |
| 12 | Atmospheric drag | 54.6 kJ/kg energy loss in 100 s (oblique throw); lower final speed |
| 13 | Impulse (1000 m/s prograde, LEO) | $a=9373.6$ km, $r_a=11976.2$ km, periapsis fixed; vis-viva error $<10^{-12}$ |
| 14 | Continuous thrust (F=10 N, Isp=300 s, 0.5 kg) | $\dot m=3.399\times10^{-3}$ kg/s, $t_b=147.1$ s, ideal $\Delta v=1192.9$ m/s, numeric speed gain 1124.0 m/s |
| 15 | Bounce ($e_n=0.5$, 10 m) | 9 bounces, $v_n^+=-0.5v_n^-$ exact; comes to rest |
| 16 | Separate energy and SOI definitions | energy at $t=0$; SOI at $t=5294$ s (SOI 4e7 m); stop radius 8e7 m at $t=11922$ s |
| 17 | Hill/Laplace (Earth) | Hill 1.4966e6 km; Laplace 9.2465e5 km |
| 18 | Small planet | 1 km rock $g=7.55\times10^{-4}$ m/s²; Earth-$g$ at 1 m needs $\rho=3.51\times10^{10}$ kg/m³; at 1000 km needs 3.51e4 kg/m³ |
| 19 | `all` mode | Kepler vs DOP853 $<10^{-2}$ m; RK4 vs DOP853 max ~2.1 m (auto dt) |

**pytest:** 26 tests in `arac/tests/`, all passing (constants, elements, Kepler, simulation, J2, thrust, bounce, configuration, formula registry).

## 5.7 Validation philosophy and acceptance criteria

1. **Analytic reference:** wherever possible (pure two-body), DOP853 and RK4 are measured against closed-form Kepler solutions.
2. **Convergence:** halving the RK4 step reduces the error by ~16, confirming the fourth-order implementation.
3. **Conservation:** energy and angular-momentum deviations must match the expected model behaviour (with J2, $h_z$ is conserved while $\vec h$ precesses).
4. **Physical limits:** J2 precession against the secular formula; surface gravity against NASA values; rocket equation against Tsiolkovsky; bounce impulse against its definition.
5. **Independent methods:** DOP853, RK4 and Kepler must agree within tolerance on the same scenario.

**Suggested acceptance thresholds:** pure two-body DOP853–Kepler position difference $<1$ mm after one orbit; phase error $<1$ m after 20 orbits; relative energy drift $<10^{-9}$; J2 precession relative error $<5\%$; RK4 convergence ratio 12–20.

## 5.8 Limitations and recommendations

- **Many revolutions + strong J2:** use `rtol=1e-12` and smaller `atol`; a symplectic integrator may be more efficient.
- **Close periapsis:** velocity and acceleration peak; DOP853 reduces the step automatically. For very low periapsis with J2, consider limiting `max_step`.
- **Atmosphere:** the exponential model is single-layer and is not the US Standard Atmosphere. $C_D$ is constant (no Mach/Reynolds dependence). In very stiff drag, first check physical validity rather than only tightening tolerances.
- **Bounce:** no spin; ellipsoidal surface; offset surface is approximate. `rest_tolerance` absorbs numerical chatter.
- **Radial orbits:** no analytic Kepler; `all` skips the analytic comparison; numerics are used.
- **Grazing collisions:** event detection looks for sign changes; if the trajectory dips only a few metres below the surface and returns between two steps, the event can be missed (note 11: even a periapsis 5 m below the surface can be missed). For very shallow grazing scenarios, reduce `max_step` (`SimulationConfig.max_step`, JSON `max_step_s`, CLI `--max-step-s`; suggested $T/50$–$T/200$), increase duration/revolutions, or check orbital parameters (`rp` versus surface clearance) separately. The tool also reports `periapsis_clearance` and `orbit_clears_surface` pre-checks.
- **Always read diagnostics:** numerical results should be interpreted together with `diagnostics` and `comparisons`.

## 5.9 Selected references

- E. Hairer, C. Lubich, G. Wanner, *Geometric Numerical Integration*, 2nd ed., Springer, 2006.
- E. Hairer, S. P. Nørsett, G. Wanner, *Solving Ordinary Differential Equations I: Nonstiff Problems*, 2nd ed., Springer, 1993.
- W. H. Press et al., *Numerical Recipes*, 3rd ed., Cambridge University Press, 2007.
- SciPy `solve_ivp` documentation — https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4th ed., 2013.
- Detailed derivations and bibliography: `arastirma/11-sayisal-yontemler-dogrulama.md`.
