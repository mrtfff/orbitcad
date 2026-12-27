# 02 — Two-Body Problem, Keplerian Motion and Orbital Elements

> **Scope:** Motion of an object (a ball) launched around a planet in vacuum. Assumption: pure Newtonian two-body mechanics (planet + ball), point masses, spherical planet, infinite speed of light. J2, atmosphere, thrust, bounce and third bodies are excluded here; see chapters 04 and 05.
>
> **Related files:** Research notes `arastirma/02-iki-cisim-yorunge-denkligi.md`, `arastirma/03-kepler-elemanlari-zaman.md`; formula registry `formuller/formuller.json` (`T01–T13`, `K01–K12`); code `arac/orbit_tool/elements.py`, `kepler.py`.

## 2.1 The two-body equation of motion

For masses $m_1$ (planet) and $m_2$ (ball), the mutual gravitational force is

$$\vec F_{12}=-G\frac{m_1m_2}{|\vec R_2-\vec R_1|^3}(\vec R_2-\vec R_1),\qquad \vec F_{21}=-\vec F_{12}.$$

With $\vec r=\vec R_2-\vec R_1$ and $\mu=G(m_1+m_2)$, Newton's second law reduces to

$$\boxed{\ddot{\vec r}=-\frac{\mu}{r^3}\vec r}.$$

In the centre-of-mass frame $\vec R_1=-(m_2/m_{12})\vec r$, $\vec R_2=(m_1/m_{12})\vec r$, $m_{12}=m_1+m_2$. The reduced mass is $m_{\rm red}=m_1m_2/(m_1+m_2)$. For a ball around a planet $m_2\ll m_1$, so $\mu\approx GM_{\rm planet}$; the relative error is $m_2/m_1$ (about $10^{-24}$ for Earth and a 1 kg ball). Only when the two masses are comparable (e.g. two small planets) must $\mu=G(m_1+m_2)$ be kept. Our tool uses `Planet.mu = G*M_planet`; the object mass enters only drag and thrust.

### 2.1.1 Integrals of motion

Because the force is central, $\vec r\times\ddot{\vec r}=0$, giving two conservation laws and the eccentricity vector:

1. **Specific angular momentum** (constant vector): $\vec h=\vec r\times\vec v$, $\dot{\vec h}=0$, $h=rv\cos\gamma$, where $\gamma$ is the flight-path angle above the local horizontal. The fixed direction of $\vec h$ defines the orbit plane; areal velocity is constant, $dA/dt=h/2$ (Kepler's second law).
2. **Specific mechanical energy** (constant scalar): $\varepsilon=v^2/2-\mu/r$, $\dot\varepsilon=0$. Total energy is $E=m_2\varepsilon$.
3. **Laplace–Runge–Lenz (eccentricity) vector**: $\vec e=(\vec v\times\vec h)/\mu-\vec r/r$, $d\vec e/dt=0$. It points to periapsis and its magnitude determines the conic type.

**Energy–eccentricity relation:**

$$e^2=1+\frac{2\varepsilon h^2}{\mu^2},\qquad \varepsilon=\frac{\mu}{2h^2}(e^2-1).$$

Hence $\varepsilon<0\Rightarrow e<1$ (bound ellipse/circle), $\varepsilon=0\Rightarrow e=1$ (parabola), $\varepsilon>0\Rightarrow e>1$ (hyperbola). The constants $\varepsilon$ and $\vec h$ fix the orbit completely.

## 2.2 Conic orbit equation

With $u=1/r$ and $h=r^2\dot\nu$, the Binet equation is

$$\frac{d^2u}{d\nu^2}+u=\frac{\mu}{h^2}\quad\Longrightarrow\quad u=\frac{\mu}{h^2}\big(1+e\cos(\nu-\omega)\big).$$

Choosing $\nu=0$ at periapsis:

$$\boxed{r(\nu)=\frac{p}{1+e\cos\nu}},\qquad \boxed{p=\frac{h^2}{\mu}}=a(1-e^2).$$

$p$ is the **semi-latus rectum**. Apsidal radii are $r_p=p/(1+e)$, $r_a=p/(1-e)$ ($e<1$); for an ellipse $a=(r_p+r_a)/2$, $b=a\sqrt{1-e^2}$, $c=ae$.

**Vis-viva equation** ($a=-\mu/(2\varepsilon)$):

$$\boxed{v^2=\mu\left(\frac{2}{r}-\frac{1}{a}\right)},\qquad \text{parabola: } v^2=\frac{2\mu}{r}.$$

**Velocity components and flight-path angle:**

$$v_r=\frac{\mu}{h}e\sin\nu,\qquad v_t=\frac{\mu}{h}(1+e\cos\nu),\qquad \tan\gamma=\frac{v_r}{v_t}=\frac{e\sin\nu}{1+e\cos\nu}.$$

Here $\gamma>0$ is outbound, $\gamma<0$ inbound; $\gamma=0$ is horizontal, $\pm90^\circ$ radial. `elements.orbit_elements` returns $\gamma=\operatorname{atan2}(v_r,v_t)$.

| Condition | $e$ | $\varepsilon$ | $a$ | Period | $r_p$ | $r_a$ |
|---|---|---|---|---|---|---|
| Circular | $0$ | $-\mu/(2r)$ | $r$ | $2\pi\sqrt{r^3/\mu}$ | $r$ | $r$ |
| Elliptic | $0<e<1$ | $<0$ | $>0$ | $2\pi\sqrt{a^3/\mu}$ | $p/(1+e)$ | $p/(1-e)$ |
| Parabolic | $1$ | $0$ | $\infty$ | none | $p/2$ | none |
| Hyperbolic | $>1$ | $>0$ | $<0$ | none | $p/(1+e)$ | none |
| Radial ($h=0$) | — | sign | — | none | $0$ | — |

## 2.3 State vector to orbital elements

Given $\vec r_0,\vec v_0,\mu$ (`elements.orbit_elements`):

$$\varepsilon=\frac{v_0^2}{2}-\frac{\mu}{r_0},\quad \vec h=\vec r_0\times\vec v_0,\quad \vec e=\frac{\vec v_0\times\vec h}{\mu}-\frac{\vec r_0}{r_0},\quad p=\frac{h^2}{\mu},\quad a=\frac{p}{1-e^2}=-\frac{\mu}{2\varepsilon},$$
$$r_p=\frac{p}{1+e},\qquad r_a=\frac{p}{1-e}\ (e<1).$$

**Angular elements (3D).** With $\vec n=\hat z\times\vec h$:

$$i=\arccos(h_z/h),\quad \Omega=\operatorname{atan2}(n_y,n_x),\quad \omega=\operatorname{atan2}\!\big((\hat n\times\hat e)\cdot\hat h/e,\ \hat n\cdot\hat e\big),\quad \nu=\operatorname{atan2}\!\big((\hat e\times\hat r)\cdot\hat h/e,\ \hat e\cdot\hat r\big).$$

Degenerate cases: $e\approx0$ ($\omega,\nu$ undefined; only $\omega+\nu$ is meaningful — the tool sets $\hat e=\hat r,\nu=0$); $i\approx0$ ($\Omega=0$); $h\approx0$ (radial launch, classified as `radial`).

**Elements to state (perifocal):**

$$\vec r_{\rm pf}=\frac{p}{1+e\cos\nu}\begin{pmatrix}\cos\nu\\\sin\nu\\0\end{pmatrix},\qquad \vec v_{\rm pf}=\sqrt{\frac{\mu}{p}}\begin{pmatrix}-\sin\nu\\e+\cos\nu\\0\end{pmatrix},$$

then rotate by $R_3(\Omega)R_1(i)R_3(\omega)$ (`state_from_elements`); for hyperbolas $a<0$ yields $p>0$. **Round-trip check:** verification control 03 reports maximum error $3.3\times10^{-15}$ for elliptic, circular and hyperbolic cases.

## 2.4 Kepler's laws, anomalies and time

Kepler's laws follow from the two-body solution: (1) orbits are conics with the planet at a focus; (2) equal areas in equal times ($h$ constant); (3) $T=2\pi\sqrt{a^3/\mu}$. The mean motion is $n=\sqrt{\mu/a^3}$, so $M(t)=M_0+n(t-t_0)$.

**Ellipse.** With eccentric anomaly $E$, $x=a(\cos E-e)$, $y=a\sqrt{1-e^2}\sin E$:

$$\boxed{M=E-e\sin E},\qquad r=a(1-e\cos E),\qquad \tan\frac{\nu}{2}=\sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2},$$
$$\cos\nu=\frac{\cos E-e}{1-e\cos E},\qquad \sin\nu=\frac{\sqrt{1-e^2}\sin E}{1-e\cos E}.$$

Newton iteration $E_{k+1}=E_k-(E_k-e\sin E_k-M)/(1-e\cos E_k)$ after reducing $M$ to $[0,2\pi)$; starting guesses $E_0=M+e\sin M$ (small/moderate $e$) or $E_0=M+0.85e\,\mathrm{sign}(\sin M)$ (high $e$). Tolerance $10^{-14}$; tests include $e=0.999$, $M=5.9$.

**Hyperbola.** With $e>1$, $a_{\rm abs}=\mu/(2\varepsilon)=p/(e^2-1)$:

$$\boxed{M_h=e\sinh H-H},\qquad r=a_{\rm abs}(e\cosh H-1),$$
$$\tan\frac{\nu}{2}=\sqrt{\frac{e+1}{e-1}}\tanh\frac{H}{2},\qquad \cosh H=\frac{e+\cos\nu}{1+e\cos\nu}.$$

Practically, $H_0=2\operatorname{atanh}\!\big(\sqrt{\frac{e-1}{e+1}}\tan(\nu_0/2)\big)$, $M_{h0}=e\sinh H_0-H_0$, $M_h=M_{h0}+n_h(t-t_0)$, $n_h=\sqrt{\mu/a_{\rm abs}^3}$, solved by Newton. Asymptote $\nu_\infty=\arccos(-1/e)$, deflection $\delta=2\arcsin(1/e)$.

**Parabola.** With $D=\tan(\nu/2)$:

$$\boxed{t-t_p=\frac{1}{2}\sqrt{\frac{p^3}{\mu}}\left(D+\frac{D^3}{3}\right)},\qquad r=\frac p2(1+D^2),\qquad \nu=2\arctan D.$$

The cubic $D+D^3/3=M_p$ is solved by Newton (`solve_barker`).

**Position and velocity.** Define $\hat e=\vec e/e$ and $\hat q=\hat h\times\hat e$. In all three cases:

$$\vec r=r(\cos\nu\,\hat e+\sin\nu\,\hat q),\qquad \vec v=\frac{\mu}{h}\big(-\sin\nu\,\hat e+(e+\cos\nu)\,\hat q\big),$$

with $r=a(1-e\cos E)$, $r=a_{\rm abs}(e\cosh H-1)$ or $r=\frac p2(1+D^2)$. This is exactly what `kepler.propagate_kepler` uses; Lagrange $f,g$ functions via the universal variable are equivalent (research note 03 §6.2).

**Multi-revolution propagation.** Reduce $M_{\rm mod}=M-2\pi\lfloor M/(2\pi)\rfloor$; revolution count $N=\lfloor(M-M_0)/(2\pi)\rfloor$. Periapsis passages: $t_{p,k}=t_{p,0}+kT$ with $t_{p,0}=((2\pi-M_0)\bmod 2\pi)/n$; apoapsis: $t_{a,k}=t_{a,0}+kT$, $t_{a,0}=((\pi-M_0)\bmod 2\pi)/n$. The tool reports period, estimated revolutions, first apsis times and up to 500 passage times (`multi_revolution`); perturbed cases are flagged as osculating/approximate.

## 2.5 Numerical examples (Earth, mean radius)

$R=6371.0$ km, $GM=3.986004418\times10^{14}$ m³/s², $g=9.82025$ m/s², $\rho=5513.4$ kg/m³.

| Case | Input | Result |
|---|---|---|
| Circular LEO | $r_0=R+400$ km | $v_c=7.672599$ km/s, $T=5544.855$ s $=92.414$ min, $h=5.1951\times10^{10}$ m²/s, $\varepsilon=-29.4344$ MJ/kg |
| Elliptic | $a=10000$ km, $e=0.3$ | $r_p=7000$ km, $r_a=13000$ km, $T=165.867$ min, $v_p=8.6038$ km/s, $v_a=4.6328$ km/s |
| Hyperbolic | $r_p=7000$ km, $e=1.5$ | $a=-14000$ km, $p=17500$ km, $v_\infty=5.3359$ km/s, $\delta=83.62^\circ$ |
| Parabolic | $r_p=7000$ km | $v_p=10.6717$ km/s, $h=74.702\times10^9$ m²/s, $r(1000\,s)=10090.7$ km |

These values were generated with `elements.orbit_elements` and `kepler.propagate_kepler`. Verification controls 04–05 compare against DOP853: position difference $7.2\times10^{-5}$ m after 5 orbits; parabolic/hyperbolic agreement below 0.02 m over 4000 s.

## 2.6 Python implementation and validation

| Task | Function | Note |
|---|---|---|
| State → elements | `elements.orbit_elements` | J2 potential included in energy if `planet` given; radians |
| Elements → state | `elements.state_from_elements`, `state_from_parabolic` | $a<0$ for hyperbola; $p$ for parabola |
| Analytic propagation | `kepler.propagate_kepler`, `propagate_kepler_times` | Raises for radial ($h=0$); use numerics |
| Kepler solvers | `solve_kepler_elliptic`, `solve_kepler_hyperbolic`, `solve_barker` | Tolerance $10^{-14}$; high-$e$ tests |
| Surface clearance | `elements.orbit_clears_surface` | Full-orbit sampling for ellipses; ellipsoid surface for oblate planets |

**Tests:** `test_elements_kepler.py` covers round-trip, energy/vis-viva/$h$ identities, solver accuracy ($e=0.999$), exact return after one period ($<10^{-10}$ relative), parabolic and hyperbolic propagation, radial error. **Verification suite:** control 03 (round-trip), 04 (DOP853 vs Kepler over 5 orbits: $7.2\times10^{-5}$ m, $7.9\times10^{-8}$ m/s; energy deviation $2.4\times10^{-12}$), 05 (parabolic/hyperbolic agreement $<0.02$ m over 4000 s), 06 (RK4 convergence ratio 17.7 ≈ 16), 09 (20-orbit DOP853 phase error 0.73 mm).

## 2.7 Common pitfalls

1. **Degrees vs radians:** all internal functions use radians; CLI/UI accept degrees and convert.
2. **Sign of $a$ for hyperbolas:** $a<0$, $p=a(1-e^2)>0$; do not use $r=a(1-e\cos E)$ without switching to $a_{\rm abs}$.
3. **Not reducing $M$ to $[0,2\pi)$:** large $M$ slows Newton convergence; keep revolution count separately.
4. **Near-parabolic $e\approx1$:** $1-e^2$ and $1/(1-e)$ blow up; classify with `e_tol` and use Barker or universal variables.
5. **Radial launch ($h=0$):** conic elements are undefined; the tool returns `radial` and analytical propagation is refused.
6. **Forgetting J2 in energy:** when J2 is enabled, $\varepsilon=\frac12v^2+\Phi_{J_2}(\vec r)$; otherwise an artificial drift appears.
7. **Equating escape with speed only:** $v\ge v_{\rm esc}(r)$ is the energy criterion; impact and SOI crossing are separate definitions (chapter 05).
8. **Treating osculating elements as constant:** with J2, drag or thrust, `initial_elements` and `final_elements` are instantaneous only.

## 2.8 Selected references

Full list: `dokuman/en/08-formula-reference-bibliography.md` and research note 03 §11.

- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4th ed., Butterworth–Heinemann, 2020.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4th ed., Microcosm Press, 2013.
- R. H. Battin, *An Introduction to the Mathematics and Methods of Astrodynamics*, AIAA, 1999.
- R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, 2nd ed., Dover, 2020.
- MIT OCW 16.346 Astrodynamics, Lecture 3 (Barker & Kepler equations), https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/
- B. Weber, *Orbital Mechanics & Astrodynamics* (open course notes), https://orbital-mechanics.space/
- NASA Science, *Orbits and Kepler's Laws*, https://science.nasa.gov/solar-system/orbits-and-keplers-laws/
