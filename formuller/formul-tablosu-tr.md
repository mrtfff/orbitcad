# Formül Kayıtları / Formül Referansı (TR)

Bu dosya `formuller/formul_kayitlari.py` içindeki kayıtlardan otomatik üretilir. Toplam **114** formül.


## 1. Gravitasyon temelleri

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| G01 | Newton'un evrensel çekim yasası (vektörel) | `\vec F_{12} = -G\,\frac{m_1 m_2}{|\vec r_2-\vec r_1|^3}(\vec r_2-\vec r_1), \qquad \vec a_1 = -G\,\frac{m_2}{|\vec r_2-\vec r_1|^3}(\vec r_2-\vec r_1)` | G = 6.67430e-11 m³ kg⁻¹ s⁻² (CODATA 2022); m1, m2 [kg]; r [m] | planet.Planet.gravity_accel |
| G02 | Küresel kütlenin dışındaki çekim | `\vec g(\vec r) = -\frac{G M}{r^2}\,\hat r = -\frac{\mu}{r^2}\hat r, \qquad \Phi(r)=-\frac{\mu}{r}` | μ = GM [m³/s²]; r ≥ R; Φ sonsuzda 0 | planet.Planet.gravity_accel, potential |
| G03 | Kabuk teoremi — küre içi | `g(r) = -\frac{G\,m(r)}{r^2}\hat r,\qquad m(r)=4\pi\int_0^r \rho(r')\,r'^2\,dr';\qquad \rho=\text{sabit}\Rightarrow g(r)=-\frac{4}{3}\pi G\rho\,r` | r < R; m(r) içte kalan kütle; düzgün yoğunlukta ρ sabit | — |
| G04 | Düzgün küre içi potansiyel | `\Phi(r) = -\frac{GM}{2R^3}\left(3R^2-r^2\right)\quad (r\le R), \qquad \Phi(R)=-\frac{GM}{R}` | R [m]; r ≤ R; potansiyel R'de sürekli | — |
| G05 | Yüzey çekimi | `g=\frac{GM}{R^2}=\frac{4}{3}\pi G\rho R` | g [m/s²]; R [m]; ρ [kg/m³] | planet.Planet.g |
| G06 | Ortalama yoğunluk | `\rho=\frac{M}{\frac{4}{3}\pi R^3}` | ρ [kg/m³]; M [kg]; R [m] | planet.Planet.density |
| G07 | Dairesel hız | `v_c(r)=\sqrt{\frac{\mu}{r}}=\sqrt{\frac{GM}{r}}` | r ≥ R; μ = GM | constants.circular_speed_point |
| G08 | Kaçış hızı (noktasal) | `v_{\rm esc}(r)=\sqrt{\frac{2\mu}{r}}=\sqrt{\frac{2GM}{r}}; \qquad v_{\rm esc}(R)=\sqrt{2gR}` | r ≥ R; enerji kriteri ε ≥ 0 | planet.Planet.escape_speed |
| G09 | Kütleçekim bağlanma enerjisi | `U=-\frac{3GM^2}{5R}, \qquad |U|=\frac{3}{5}\frac{GM^2}{R}` | U [J]; düzgün yoğunluklu küre | — |
| G10 | Bağlantılı parametre dönüşümleri I | `R,g\Rightarrow M=\frac{gR^2}{G},\ \rho=\frac{3g}{4\pi G R}; \qquad R,\rho\Rightarrow M=\frac{4}{3}\pi\rho R^3,\ g=\frac{4}{3}\pi G\rho R` | R [m]; M [kg]; g [m/s²]; ρ [kg/m³]; G | planet.Planet.from_parameters, with_linked |
| G11 | Bağlantılı parametre dönüşümleri II | `M,\rho\Rightarrow R=\left(\frac{3M}{4\pi\rho}\right)^{1/3}; \qquad g,\rho\Rightarrow R=\frac{3g}{4\pi G\rho},\ M=\frac{gR^2}{G}=\frac{9g^3}{16\pi^2G^3\rho^2}` | R, M, g, ρ; G | planet.Planet.from_parameters |
| G12 | Küre içinde serbest düşme (SHM) | `\ddot r + \omega^2 r = 0,\quad \omega=\sqrt{\frac{4}{3}\pi G\rho}=\sqrt{\frac{GM}{R^3}};\qquad T=2\pi\sqrt{\frac{3}{4\pi G\rho}}=2\pi\sqrt{\frac{R^3}{GM}}` | r ≤ R; tünel içi; sürtünme yok | — |

## 2. İki-cisim problemi ve konikler

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| T01 | Bağıl iki-cisim hareket denklemi | `\ddot{\vec r}=-\frac{\mu}{r^3}\vec r,\qquad \mu=G(m_1+m_2),\qquad \vec r=\vec r_2-\vec r_1` | μ [m³/s²]; r [m]; m1, m2 [kg] | kepler.propagate_kepler |
| T02 | İndirgenmiş kütle | `m_{\rm red}=\frac{m_1 m_2}{m_1+m_2},\qquad \vec r_1=\frac{m_2}{m_1+m_2}\vec r,\ \vec r_2=-\frac{m_1}{m_1+m_2}\vec r` | m_red [kg]; r bağıl konum | — |
| T03 | Özgül mekanik enerji | `\varepsilon=\frac{v^2}{2}-\frac{\mu}{r}=-\frac{\mu}{2a}\quad(\text{eliptik}),\qquad a=-\frac{\mu}{2\varepsilon}` | ε [J/kg]; a [m]; eliptikte a>0, hiperbolde a<0, parabolde a→∞ | elements.specific_energy |
| T04 | Özgül açısal momentum | `\vec h=\vec r\times\vec v,\qquad h=|\vec h|=r v\cos\gamma,\qquad \frac{dA}{dt}=\frac{h}{2}` | h [m²/s]; γ uçuş yolu açısı (yerel yataydan); A alan | elements.angular_momentum |
| T05 | Eksantriklik (Laplace–Runge–Lenz) vektörü | `\vec e=\frac{\vec v\times\vec h}{\mu}-\frac{\vec r}{r},\qquad e=|\vec e|,\qquad e^2=1+\frac{2\varepsilon h^2}{\mu^2}` | e boyutsuz; e vektörü periapsise doğru | elements.eccentricity_vector |
| T06 | Konik yörünge denklemi | `r(\nu)=\frac{p}{1+e\cos\nu},\qquad p=\frac{h^2}{\mu}=a(1-e^2)` | r [m]; ν gerçek anomali; p [m] yarı-latus rektum; e eksantriklik | elements.orbit_elements |
| T07 | Apsis yarıçapları | `r_p=\frac{p}{1+e},\qquad r_a=\frac{p}{1-e}\ \ (e<1);\qquad r_p=r_a=p\ \ (e=0)` | r_p periapsis; r_a apoapsis [m] | elements.orbit_elements |
| T08 | Vis-viva denklemi | `v^2=\mu\left(\frac{2}{r}-\frac{1}{a}\right)=\mu\left(\frac{2}{r}-\frac{1}{a}\right);\qquad \text{parabol: } v^2=\frac{2\mu}{r}` | v [m/s]; a [m] (hiperbolde negatif) | elements.orbit_elements |
| T09 | Hız bileşenleri ve uçuş yolu açısı | `v_r=\frac{\mu}{h}e\sin\nu,\qquad v_t=\frac{\mu}{h}(1+e\cos\nu),\qquad \tan\gamma=\frac{v_r}{v_t}=\frac{e\sin\nu}{1+e\cos\nu}` | v_r radyal; v_t teğetsel; γ yerel yataydan yukarı | elements.orbit_elements |
| T10 | Yörünge sınıflandırması | `e=0\ \text{dairesel};\ 0<e<1\ \text{elips}\ (\varepsilon<0);\ e=1\ \text{parabol}\ (\varepsilon=0);\ e>1\ \text{hiperbol}\ (\varepsilon>0)` | e eksantriklik; ε özgül enerji | elements.orbit_elements |
| T11 | Durum vektöründen elemanlar | `h=|\vec r\times\vec v|,\ \vec e=\frac{\vec v\times\vec h}{\mu}-\frac{\vec r}{r},\ a=-\frac{\mu}{2\varepsilon},\ p=\frac{h^2}{\mu};\ i=\arccos\frac{h_z}{h},\ \cos\Omega=\frac{\vec n\cdot\hat x}{n}` | n = ẑ × h; Ω düğüm açısı; i eğim; ω argüman; ν gerçek anomali | elements.orbit_elements |
| T12 | Perifokal çerçeveden inertial'e dönüşüm | `\vec r_{\rm in}=R_3(\Omega)R_1(i)R_3(\omega)\,\vec r_{\rm pf},\qquad \vec r_{\rm pf}=r\,(\cos\nu,\sin\nu,0)` | R3, R1 dönme matrisleri; pf perifokal | elements.state_from_elements |
| T13 | Lagrange f ve g fonksiyonları (kısa) | `\vec r(t)=f\vec r_0+g\vec v_0,\qquad f=1-\frac{\chi^2}{r_0}C(z),\quad g=\Delta t-\frac{\chi^3}{\sqrt\mu}S(z),\quad z=\alpha\chi^2` | χ evrensel değişken; α=1/a; C,S Stumpff fonksiyonları | — (bu araçta anomalilerle) |

## 3. Kepler yasaları, anomaliler ve elemanlar

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| K01 | Kepler'in üçüncü yasası (Newton formu) | `T=2\pi\sqrt{\frac{a^3}{\mu}},\qquad n=\sqrt{\frac{\mu}{a^3}},\qquad nT=2\pi` | T [s] periyot; a [m] yarı büyük eksen; n [rad/s] ortalama hareket | kepler / elements.kepler_period, mean_motion |
| K02 | Kepler denklemi (eliptik) | `M=E-e\sin E,\qquad M=M_0+n(t-t_0)` | M ortalama anomali; E eksantrik anomali [rad]; e<1 | kepler.solve_kepler_elliptic |
| K03 | Anomali ilişkileri (eliptik) | `\tan\frac{\nu}{2}=\sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2},\qquad r=a(1-e\cos E),\qquad \cos\nu=\frac{\cos E-e}{1-e\cos E}` | ν gerçek; E eksantrik; r [m]; a [m] | kepler.propagate_kepler |
| K04 | Hiperbolik Kepler denklemi | `M=e\sinh H-H,\qquad r=a_{\rm abs}(e\cosh H-1),\qquad a_{\rm abs}=\frac{\mu}{2\varepsilon}=\frac{p}{e^2-1};\quad \tan\frac{\nu}{2}=\sqrt{\frac{e+1}{e-1}}\tanh\frac{H}{2}` | H hiperbolik anomali; e>1; a_abs>0 | kepler.solve_kepler_hyperbolic |
| K05 | Barker denklemi (parabolik) | `M_p=D+\frac{D^3}{3},\qquad D=\tan\frac{\nu}{2},\qquad t-t_p=\frac{1}{2}\sqrt{\frac{p^3}{\mu}}\left(D+\frac{D^3}{3}\right)` | t_p periapsis zamanı; p [m]; D boyutsuz | kepler.solve_barker |
| K06 | Perifokal konum (eliptik) | `x=a(\cos E-e),\qquad y=a\sqrt{1-e^2}\sin E,\qquad r=\sqrt{x^2+y^2}` | x,y perifokal [m]; E [rad] | kepler.propagate_kepler |
| K07 | Çok turlu yayılım | `M(t)=M_0+n(t-t_0),\quad M_{\rm mod}=M-2\pi\left\lfloor\frac{M}{2\pi}\right\rfloor,\quad t_{p,k}=t_p+kT` | k = 0,1,2,...; M_mod [0,2π); tur sayısı N=⌊(M-M0)/2π⌋ | kepler.propagate_kepler, simulate._revolution_info |
| K08 | Klasik elemanlardan durum | `\vec r_{\rm pf}=\frac{p}{1+e\cos\nu}(\cos\nu,\sin\nu,0),\qquad \vec v_{\rm pf}=\sqrt{\frac{\mu}{p}}(-\sin\nu,e+\cos\nu,0)` | a,e,i,Ω,ω,ν; p=a(1-e²) (hiperbolde a<0) | elements.state_from_elements |
| K09 | Hiperbolik asimptot ve sapma açısı | `\nu_\infty=\arccos\left(-\frac{1}{e}\right),\qquad \delta=2\arcsin\frac{1}{e}=2\arctan\frac{\mu}{b v_\infty^2}` | ν∞ asimptot gerçek anomalisi; δ toplam sapma; b çarpışma parametresi | elements.orbit_elements (e), analitik |
| K10 | Hiperbolik artık hız (v∞) | `v_\infty=\sqrt{2\varepsilon}=\sqrt{v^2-\frac{2\mu}{r}}=\sqrt{v^2-v_{\rm esc}^2(r)}` | v∞ [m/s] sonsuzdaki hız; ε>0 | simulate._energy / analysis |
| K11 | Yörünge periyodu ve ortalama hareket | `T=\frac{2\pi}{n},\qquad n=\sqrt{\frac{\mu}{a^3}};\qquad \text{daire: } T=2\pi\sqrt{\frac{r^3}{\mu}}` | T [s]; n [rad/s]; a [m] | elements.kepler_period |
| K12 | Yarı-latus rektum ve enerji bağı | `p=\frac{h^2}{\mu}=a(1-e^2),\qquad \varepsilon=-\frac{\mu}{2a},\qquad h=\sqrt{\mu p}` | p [m]; h [m²/s]; ε [J/kg] | elements.orbit_elements |

## 4. Fırlatma geometrisi ve Newton'ın topu

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| L01 | Fırlatma hızı bileşenleri ve açısal momentum | `h=r_0 v_0\cos\gamma,\qquad \varepsilon=\frac{v_0^2}{2}-\frac{\mu}{r_0},\qquad \cos i=\sin A\cos\varphi\ \ (\text{yatay bileşen}; \text{küre})` | r0 başlangıç yarıçapı; v0 hız; γ ufka göre açı; A azimut (kuzeyden doğuya); φ enlem | launch.launch_state |
| L02 | Fırlatma noktası ve yerel çerçeve | `\hat u=(\cos\varphi\cos\lambda,\cos\varphi\sin\lambda,\sin\varphi),\quad \hat e=(-\sin\lambda,\cos\lambda,0),\quad \hat n=(-\sin\varphi\cos\lambda,-\sin\varphi\sin\lambda,\cos\varphi)` | u yukarı; e doğu; n kuzey; φ enlem, λ boylam | launch.local_frame, launch_point |
| L03 | Dönen yüzeyde fırlatma hızı | `\vec v_{\rm in}=\vec v_{\rm rel}+\vec\Omega\times\vec r_0,\qquad |\vec\Omega\times\vec r_0|=\Omega r_0\cos\varphi\ \ (\text{küre})` | v_rel yüzeye göre; Ω açısal hız; φ enlem | launch.launch_state, planet.surface_velocity |
| L04 | Yatay fırlatmada yörüngeyi sıyırma eşiği | `v_{\min}^2=\frac{2\mu}{r_0}\frac{R_{\rm eff}}{r_0+R_{\rm eff}},\qquad R_{\rm eff}=R+r_{\rm top};\quad \text{top nokta: } R_{\rm eff}=R \Rightarrow v_{\min}=v_c` | r0 = R_eff + h; h platform yüksekliği; v_min inertial hız | analysis.horizontal_orbit_thresholds |
| L05 | Yatay fırlatma kritik hızları | `v_c(r_0)=\sqrt{\frac{\mu}{r_0}},\qquad v_{\rm esc}(r_0)=\sqrt{\frac{2\mu}{r_0}};\qquad v_c(R)=\sqrt{gR}\approx 7.91\ \mathrm{km/s},\quad v_{\rm esc}(R)=\sqrt{2gR}\approx 11.19\ \mathrm{km/s}\ \ (\text{Dünya, ortalama})` | r0 = R+h; Dünya için R_mean=6371 km, g=GM/R²≈9.8203 m/s² | analysis.horizontal_orbit_thresholds |
| L06 | Newton'ın topu — hıza göre yörünge | `v<v_{\min}\Rightarrow \text{çarpma};\quad v_{\min}\le v<v_c\Rightarrow \text{elips, } r_p\ge R_{\rm eff};\quad v=v_c\Rightarrow \text{dairesel};\quad v_c<v<v_{\rm esc}\Rightarrow \text{elips};\quad v=v_{\rm esc}\Rightarrow \text{parabol};\quad v>v_{\rm esc}\Rightarrow \text{hiperbol}` | Yatay atış; yükseklik h; hız v (inertial) | elements.orbit_elements + sweep |
| L07 | Dönen gezegende doğuya/batıya/dikey etkin kaçış hızı | `v_{\rm rel,east}^{\rm horiz}=v_{\rm esc,in}-u,\quad v_{\rm rel,west}^{\rm horiz}=v_{\rm esc,in}+u,\quad v_{\rm rel}^{\rm radial}=\sqrt{v_{\rm esc,in}^2-u^2};\qquad v_{\rm rel}(A)=\sqrt{v_{\rm esc,in}^2-u^2\cos^2A}-u\sin A,\quad u=\Omega r_0\cos\varphi` | u yüzey hızı; v_esc,in inertial kaçış hızı; A azimut (kuzeyden doğuya); yatay fırlatmada hız vektörü u ile aynı doğrultuda toplanır | analysis.surface_launch_thresholds |
| L08 | Düzlemsel atış menzili (kısa) | `R_{\rm flat}=\frac{v_0^2\sin 2\theta}{g},\qquad h_{\max}=\frac{v_0^2\sin^2\theta}{2g},\qquad t_{\rm ucus}=\frac{2v_0\sin\theta}{g}` | θ ufka göre açı; g sabit; düz zemin | — |
| L09 | Fırlatma yüksekliğine göre dairesel hız | `v_c(h)=\sqrt{\frac{\mu}{R+h}}=v_c(R)\left(1+\frac{h}{R}\right)^{-1/2}\approx v_c(R)\left(1-\frac{h}{2R}\right)` | h [m]; R [m]; v_c(R) yüzey dairesel hızı | analysis.horizontal_orbit_thresholds |

## 5. Kaçış, hiperbolik yörünge ve etki küresi

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| E01 | Enerji ile kaçış koşulu | `\varepsilon=\frac{v^2}{2}-\frac{\mu}{r}\ge 0\iff v\ge v_{\rm esc}(r)=\sqrt{\frac{2\mu}{r}}` | ε [J/kg]; v inertial hız; r merkezden uzaklık | simulate._energy, escape_definitions.energy_threshold |
| E02 | Hiperbolik artık hız ve enerji | `v_\infty^2=v^2-\frac{2\mu}{r}=2\varepsilon,\qquad \varepsilon=\frac{\mu}{2a_{\rm abs}}>0\ \ (a<0)` | v∞ [m/s]; v_∞∞=0 parabolde; a_abs=μ/(2ε) | kepler.propagate_kepler (hyperbolic) |
| E03 | Hiperbolik parametreler | `e=\sqrt{1+\frac{2\varepsilon h^2}{\mu^2}},\qquad r_p=\frac{p}{1+e},\qquad p=\frac{h^2}{\mu},\qquad a=-\frac{\mu}{2\varepsilon}` | e>1; rp periapsis; a negatif | elements.orbit_elements |
| E04 | Sapma açısı ve çarpışma parametresi | `\delta=2\arcsin\frac{1}{e}=2\arctan\frac{\mu}{b v_\infty^2},\qquad b=\frac{h}{v_\infty}=\sqrt{r_p^2\left(1+\frac{2\mu}{r_p v_\infty^2}\right)}` | b [m] asimptotik çarpışma parametresi; δ [rad]; rp [m] | — |
| E05 | Hiperbolik etki kesiti | `\sigma=\pi b^2=\pi r_p^2\left(1+\frac{2\mu}{r_p v_\infty^2}\right)` | σ [m²]; rp hedef yarıçapı+nesne; v∞ | — |
| E06 | Hill küresi | `r_H\approx a\left(\frac{m}{3M}\right)^{1/3}` | a gezegenin yıldız etrafındaki yarı büyük ekseni; m gezegen kütlesi; M yıldız kütlesi | elements.hill_radius |
| E07 | Laplace etki küresi (SOI) | `r_{\rm SOI}\approx a\left(\frac{m}{M}\right)^{2/5}` | a; m; M; r_SOI [m] | elements.laplace_soi |
| E08 | SOI ve enerji eşiğinin farkı | `\text{Kaçış (enerji): } \varepsilon\ge 0\ \text{anı};\qquad \text{Kaçış (SOI): } r\ge r_{\rm SOI}\ \text{anı};\qquad t_{\rm SOI}\ge t_{\varepsilon}\ \text{(tipik, dışa giden yörünge)}` | t_ε enerji sıfır geçiş zamanı; t_SOI SOI geçiş zamanı | simulate.escape_definitions |
| E09 | Parabolik yörünge parametreleri | `e=1,\quad \varepsilon=0,\quad p=2r_p,\quad r=\frac{2r_p}{1+\cos\nu}=\frac{p}{2}(1+D^2),\quad D=\tan\frac{\nu}{2}` | rp periapsis; D Barker değişkeni | kepler.propagate_kepler |
| E10 | Düşük yörüngeden teğetsel impuls ile kaçış | `\Delta v=( \sqrt{2}-1)v_c\approx 0.4142\,v_c;\qquad v_c=7.67\ \mathrm{km/s}\Rightarrow \Delta v\approx 3.18\ \mathrm{km/s}\ \ (\text{400 km})` | v_c dairesel yörünge hızı; impuls periapsiste prograde | forces.ThrustSpec(mode='impulse') |

## 6. Dönen gezegen ve dönen çerçeve

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| R01 | Dönen çerçevede hareket denklemi | `\ddot{\vec r}_{\rm rel}=-\frac{\mu}{r^3}\vec r-2\vec\Omega\times\dot{\vec r}_{\rm rel}-\vec\Omega\times(\vec\Omega\times\vec r),\qquad \vec\Omega=\Omega\hat z` | r_rel dönen çerçevede konum; Ω sabit | simulate (inertial entegrasyon; dönüşüm) |
| R02 | Jacobi / dönen çerçeve enerjisi | `E_{\rm rot}=\frac{1}{2}|\dot{\vec r}_{\rm rel}|^2-\frac{\mu}{r}-\frac{1}{2}\Omega^2 s^2=\text{sabit},\qquad s^2=x^2+y^2` | s dönme eksenine dik uzaklık; E_rot [J/kg] | — |
| R03 | Etkin yüzey çekimi (dönen küre — ekvator) | `g_{\rm eff}=\frac{\mu}{R^2}-\Omega^2 R,\qquad g_{\rm eff}(\varphi)=\frac{\mu}{R^2}-\Omega^2R\cos^2\varphi\quad(\text{radyal bileşen})` | φ enlem; Ω; R; dönen küre | planet.Planet.effective_gravity |
| R04 | Dönme kırılma (breakup) hızı ve periyodu | `\Omega_{\max}=\sqrt{\frac{\mu}{R^3}}=\sqrt{\frac{4\pi G\rho}{3}},\qquad T_{\min}=\frac{2\pi}{\Omega_{\max}}=\sqrt{\frac{3\pi}{G\rho}}` | Ω_max [rad/s]; T_min [s]; ρ ortalama yoğunluk | — |
| R05 | Jeostasyoner yarıçap | `r_{\rm geo}=\left(\frac{\mu}{\Omega^2}\right)^{1/3},\qquad T_{\rm rot}=\frac{2\pi}{\Omega};\qquad \text{Dünya: } r_{\rm geo}\approx 42164\ \mathrm{km}\ (h\approx 35786\ \mathrm{km})` | μ; Ω gezegenin dönme açısal hızı | — |
| R06 | Dönen çerçevede serbest bırakma | `\vec v_{\rm rel}(0)=-\vec\Omega\times\vec r_0\ \ (\text{yüzeyle birlikte dönen cisim});\qquad \vec a_{\rm Cor}=-2\vec\Omega\times\vec v_{\rm rel}` | r0 ekvatorda; yüzey hızı u=ΩR doğuya | launch.launch_state (speed=0, surface) |
| R07 | Dönen çerçevede düşen cismin doğuya sapması (kısa) | `\Delta x_{\rm east}\approx \frac{1}{3}\Omega g\,t^3\cos\varphi=\frac{1}{3}\Omega\sqrt{\frac{8h^3}{g}}\cos\varphi` | h düşme yüksekliği; φ enlem; t düşme süresi | — |
| R08 | Dönen gezegende yüzey hızı | `u(\varphi)=\Omega R\cos\varphi;\qquad u_{\rm ekvator}=\Omega R\approx 465.1\ \mathrm{m/s}\ (\text{Dünya})` | φ enlem; R; Ω | planet.Planet.surface_velocity |

## 7. Basıklık (oblateness) ve J2

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| O01 | Basık elipsoit geometrisi | `f=\frac{R_e-R_p}{R_e},\qquad e_s=\sqrt{1-\frac{R_p^2}{R_e^2}}=\sqrt{2f-f^2},\qquad R_v=(R_e^2R_p)^{1/3}=R_e(1-f)^{1/3}` | R_e ekvatoral; R_p kutupsal; f basıklık; e_s elipsoit eksantrikliği; R_v hacim yarıçapı | planet.Planet.equatorial_radius, polar_radius |
| O02 | J2 tanımı (düzgün elipsoit) | `J_2=\frac{C-A}{MR_e^2};\qquad \text{düzgün yoğunluk: } J_2=\frac{R_e^2-R_p^2}{5R_e^2}=\frac{2f-f^2}{5}\approx\frac{2}{5}f` | C, A kutupsal/ekvatoral atalet momentleri; M kütle; R_e | planet.Planet.j2 |
| O03 | J2 potansiyeli ve Legendre polinomu | `\Phi(r,\theta)=-\frac{\mu}{r}\left[1-J_2\left(\frac{R_e}{r}\right)^2P_2(\cos\theta)\right],\qquad P_2(x)=\frac{1}{2}(3x^2-1),\qquad \cos\theta=\frac{z}{r}` | θ kutup açısı (colatitude); P2 Legendre; J2 zonals | planet.Planet.potential |
| O04 | J2 ivme (küresel bileşenler) | `a_r=-\frac{\mu}{r^2}+3\frac{\mu J_2R_e^2}{r^4}P_2(\cos\theta),\qquad a_\theta=3\frac{\mu J_2R_e^2}{r^4}\sin\theta\cos\theta` | a_r radyal (dışa +); a_θ kutup açısı yönünde artan (güneye) | planet.Planet.gravity_accel |
| O05 | J2 ivme (kartezyen) | `\vec a_{J_2}=\frac{3}{2}\frac{J_2\mu R_e^2}{r^5}\begin{pmatrix}x(5z^2/r^2-1)\\ y(5z^2/r^2-1)\\ z(5z^2/r^2-3)\end{pmatrix},\qquad \vec a=-\frac{\mu\vec r}{r^3}+\vec a_{J_2}` | x,y,z [m]; r=|r|; J2; R_e | planet.Planet.gravity_accel, forces.total_acceleration |
| O06 | Yüzeyde etkin çekim (oblate + dönme) | `\vec g_{\rm eff}(\vec r)=\vec g_{\rm grav}(\vec r)+\Omega^2(x,y,0);\qquad g_{\rm eff,ekvator}=\frac{\mu}{R_e^2}-\Omega^2R_e\ \ (\text{J2 düzeltmesiyle})` | r yüzeyde; Ω; J2 gravitasyonu oblate modelde dahil | planet.Planet.effective_gravity, surface_gravity_effective |
| O07 | J2 seküler düğüm presesyonu | `\dot\Omega=-\frac{3}{2}nJ_2\left(\frac{R_e}{p}\right)^2\cos i` | Ω düğüm açısı; n=√(μ/a³); p=a(1-e²); i eğim | doğrulama: verify.py kontrol 10 |
| O08 | J2 seküler periapsis presesyonu | `\dot\omega=\frac{3}{4}nJ_2\left(\frac{R_e}{p}\right)^2\left(5\cos^2 i-1\right)` | ω periapsis argümanı; n; p; i | — |
| O09 | Kritik eğim | `\cos^2 i_c=\frac{1}{5}\Rightarrow i_c=\arccos\frac{1}{\sqrt5}\approx 63.435^\circ,\qquad \dot\omega=0` | i_c kritik eğim | — |
| O10 | J2 ortalama hareket düzeltmesi | `\dot M=n\left[1+\frac{3}{4}J_2\left(\frac{R_e}{p}\right)^2\sqrt{1-e^2}\left(3\cos^2 i-1\right)\right]\quad(\text{birinci mertebe})` | M ortalama anomali; n; J2; p; e; i | — |
| O11 | Maclaurin elipsoidi (düzgün dönen sıvı) | `\frac{\Omega^2}{\pi G\rho}=\frac{2\sqrt{1-e_s^2}}{e_s^3}\left[(3-2e_s^2)\arcsin e_s-3e_s\sqrt{1-e_s^2}\right]` | e_s elipsoit eksantrikliği; ρ; Ω; düzgün yoğunluklu homojen sıvı | — |
| O12 | Oblate yüzeyde kaçış hızı | `v_{\rm esc}(\vec r)=\sqrt{-2\Phi_{J_2}(\vec r)}=\sqrt{\frac{2\mu}{r}-\frac{2\mu J_2R_e^2}{r^3}P_2(\cos\theta)}` | r yüzey noktası; θ kutup açısı; J2 potansiyeli dahil | planet.Planet.escape_speed |
| O13 | Oblate yüzey denklemi ve yarıçapı | `\frac{x^2+y^2}{R_e^2}+\frac{z^2}{R_p^2}=1,\qquad r_s(\theta)=\left(\frac{\sin^2\theta}{R_e^2}+\frac{\cos^2\theta}{R_p^2}\right)^{-1/2}` | θ kutup açısı; r_s yöndeki yüzey yarıçapı | planet.Planet.surface_radius_dir |

## 8. Atmosfer ve sürükleme

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| A01 | Hidrostatik denge ve ölçek yüksekliği | `\frac{dp}{dh}=-\rho g,\qquad p=\rho R_{\rm sp}T,\qquad H=\frac{R_{\rm sp}T}{g}=\frac{k_BT}{m g}` | p [Pa]; ρ [kg/m³]; h [m]; R_sp özgül gaz sabiti; T [K]; H [m] | planet.Atmosphere |
| A02 | Üstel atmosfer | `\rho(h)=\rho_0 e^{-h/H}\ \ (0\le h\le h_{\rm top}),\qquad p(h)=p_0e^{-h/H}` | ρ0 yüzey yoğunluğu; H ölçek yüksekliği; h_top kesme yüksekliği | planet.Atmosphere.density |
| A03 | Sürükleme kuvveti ve ivmesi | `\vec F_D=-\frac{1}{2}\rho C_D A\,|\vec v_{\rm rel}|\,\vec v_{\rm rel},\qquad \vec a_D=\frac{\vec F_D}{m}=-\frac{\rho C_DA}{2m}|\vec v_{\rm rel}|\,\vec v_{\rm rel},\qquad \vec v_{\rm rel}=\vec v-\vec\Omega\times\vec r` | C_D sürükleme katsayısı; A kesit alanı [m²]; m kütle [kg]; v_rel atmosfere göre hız (atmosfer gezegenle döner) | forces.drag_acceleration |
| A04 | Balistik katsayı | `\beta=\frac{m}{C_DA},\qquad \vec a_D=-\frac{\rho}{2\beta}|\vec v_{\rm rel}|\,\vec v_{\rm rel}` | β [kg/m²]; m [kg]; C_D; A [m²] | forces.ObjectSpec.cross_section_area |
| A05 | Sürüklemede enerji kaybı | `\frac{d\varepsilon}{dt}=\vec v\cdot\vec a_D=-\frac{\rho C_DA}{2m}|\vec v_{\rm rel}|^3\le 0` | ε [J/kg]; v inertial; v_rel; not: dönme varsa enerji inertial çerçevede tanımlı | simulate._energy (örneklerde tanılama) |
| A06 | Dairesel yörünge yarıçap bozunması (yaklaşık) | `\frac{da}{dt}\approx-\frac{\rho(h)\,C_DA}{m}\,\sqrt{\mu a}\,\Big|_{v_{\mathrm{rel}}\approx v_c}\quad\Rightarrow\quad \text{sabit }C_DA/m:\ \frac{da}{dt}=-\frac{\rho C_DA}{m}\sqrt{\mu a}` | a [m]; ρ(h) [kg/m³]; C_D A/m [m²/kg]; h=a-R | — |
| A07 | Terminal hız | `v_t=\sqrt{\frac{2mg}{\rho C_DA}}` | v_t [m/s]; m [kg]; g [m/s²]; ρ; C_D; A | — |
| A08 | Atmosferik giriş açısı (tanım) | `\gamma=\arctan\frac{v_r}{v_t};\qquad \gamma<0\ \text{(içe doğru)};\qquad \dot\varepsilon_{\rm drag}\propto \rho v^3` | γ uçuş yolu açısı; v_r radyal, v_t teğetsel | elements.orbit_elements |

## 9. İtki, roket denklemi ve Oberth etkisi

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| P01 | İmpuls (anlık) hız değişimi | `\vec v^+=\vec v^-+\Delta\vec v,\qquad \vec r^+=\vec r^-;\qquad \Delta\varepsilon=\vec v^-\cdot\Delta\vec v+\frac{1}{2}|\Delta\vec v|^2` | Δv [m/s] vektörü; + sonrası, − öncesi; ε özgül enerji | forces.ThrustSpec(mode='impulse'), simulate._prepare_initial |
| P02 | Tsiolkovsky roket denklemi | `\Delta v=v_e\ln\frac{m_0}{m_1}=I_{\rm sp}g_0\ln\frac{m_0}{m_1},\qquad v_e=I_{\rm sp}g_0` | v_e egzoz hızı [m/s]; I_sp özgül impuls [s]; m0 başlangıç, m1 son kütle [kg]; g0=9.80665 m/s² | forces.ThrustSpec.total_delta_v_ideal |
| P03 | Kütle akışı ve itki | `\dot m=-\frac{F}{v_e}=-\frac{F}{I_{\rm sp}g_0},\qquad F=v_e|\dot m|,\qquad m(t)=m_0-\dot m\,t\ \ (0\le t\le t_b)` | F [N] itki; ṁ [kg/s]; t_b yanma süresi [s]; m0 = kuru kütle + yakıt | forces.current_mass, ThrustSpec.burn_duration |
| P04 | Sürekli itkili hareket denklemi | `\ddot{\vec r}=-\frac{\mu}{r^3}\vec r+\vec a_D+\frac{F}{m(t)}\hat u,\qquad \dot m=-\frac{F}{v_e},\qquad \frac{F}{m(t)}=\frac{F}{m_0-\frac{F}{v_e}t}` | u itki yönü birim vektörü; F [N]; m(t); v_e | forces.total_acceleration, simulate |
| P05 | Yerçekimi kaybı (tanım) | `\Delta v_{\rm kayip}=\int_0^{t_b} g(t)\sin\gamma(t)\,dt\ \ (\text{dikey bileşen});\qquad \Delta v_{\rm gercek}=\Delta v_{\rm ideal}-\Delta v_{\rm kayip}-\Delta v_{\rm surukleme}` | γ uçuş yolu açısı; t_b yanma süresi; ideal roket denklemi Δv'si | — |
| P06 | Oberth etkisi (enerji kazancı) | `\Delta\varepsilon=\vec v\cdot\Delta\vec v+\frac{1}{2}|\Delta\vec v|^2,\qquad (\Delta\varepsilon)_{\max}=\left(v+\frac{\Delta v}{2}\right)\Delta v\ \text{prograde}` | v mevcut hız; Δv itki; ε özgül enerji | — |
| P07 | Düşük itkili sarmal kaçış (yaklaşık) | `\Delta v_{\rm spiral}\approx v_c\ \ (\text{çok düşük sabit teğetsel itki});\qquad \text{süre}\approx \frac{v_c}{a_T}\ \text{mertebesi}` | v_c dairesel hız; a_T teğetsel itki ivmesi | — |

## 10. Çarpışma ve sekme

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| B01 | Yüzeyle çarpışma koşulu | `\text{Küre: } |\vec r|\le R+r_{\rm top};\qquad \text{Oblate: } \frac{x^2+y^2}{(R_e+r_{\rm top})^2}+\frac{z^2}{(R_p+r_{\rm top})^2}\le 1\ \ (\text{yaklaşık ofset})` | r top merkezi; r_top top yarıçapı; R_e, R_p | planet.Planet.altitude, simulate._clearance |
| B02 | Temas hızı ayrıştırması | `\vec u=\vec\Omega\times\vec r,\qquad \vec v_{\rm rel}=\vec v-\vec u,\qquad v_n=\vec v_{\rm rel}\cdot\hat n,\qquad \vec v_t=\vec v_{\rm rel}-v_n\hat n` | n dış normal (küre: r̂; oblate: ∇F/|∇F|); u yüzey hızı; v_n<0 içe doğru | simulate._bounce_update, planet.surface_normal |
| B03 | Sekme — normal impuls | `J_n=-(1+e_n)v_n,\qquad v_n^+=-e_n v_n^-\qquad (0\le e_n\le 1)` | e_n restitüsyon katsayısı; J_n birim kütle başına normal impuls; v_n<0 | simulate._bounce_update |
| B04 | Sekme — teğetsel sürtünme (Coulomb) | `J_t=\min\left(|\vec v_t|,\ \mu_f J_n\right),\qquad \vec v_t^+=\vec v_t\left(1-\frac{J_t}{|\vec v_t|}\right)` | μ_f sürtünme katsayısı; J_t birim kütle başına teğetsel impuls; |v_t| kayma hızı | simulate._bounce_update |
| B05 | Sekmede enerji kaybı | `\Delta\varepsilon_{\rm rel}=\frac{1}{2}\left(|\vec v_{\rm rel}^-|^2-|\vec v_{\rm rel}^+|^2\right)=\frac{1}{2}(1-e_n^2)v_n^2+\frac{1}{2}\left(|\vec v_t|^2-|\vec v_t^+|^2\right)\ge 0` | Δε_rel [J/kg] yüzeye göre bağıl enerji kaybı; dönen yüzeyde inertial enerji farklı olabilir | simulate._bounce_update (relative_energy_loss_per_mass) |
| B06 | Sekme sonrası hız | `\vec v^+=\vec v_{\rm rel}^++\vec u=(v_n^+\hat n+\vec v_t^+)+\vec u,\qquad \vec r^+=\vec r_{\rm yuzey}` | u yüzey hızı; + sonrası; r_yuzey izdüşüm noktası | simulate._bounce_update |
| B07 | Küçük sekme yüksekliği (düz zemin yaklaşımı) | `h_{\rm sekme}\approx\frac{(v_n^+)^2}{2g},\qquad \Delta t_{\rm sekme}\approx\frac{2v_n^+}{g}` | v_n^+ dışa doğru normal hız; g yerel çekim | — |

## 11. Sayısal yöntemler ve doğrulama

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| N01 | Birinci mertebe sistem | `\vec y=\begin{pmatrix}\vec r\\ \vec v\end{pmatrix},\qquad \dot{\vec y}=\begin{pmatrix}\vec v\\ -\mu\vec r/r^3+\vec a_{\rm ek}(\vec r,\vec v,t)\end{pmatrix}` | y 6-boyutlu durum; a_ek: J2, sürükleme, itki | simulate._run_dop853 (rhs) |
| N02 | Klasik RK4 | `\vec y_{n+1}=\vec y_n+\frac{h}{6}(\vec k_1+2\vec k_2+2\vec k_3+\vec k_4),\quad \vec k_1=f(t_n,\vec y_n),\ \vec k_2=f(t_n+\tfrac h2,\vec y_n+\tfrac h2\vec k_1),\ \vec k_3=f(t_n+\tfrac h2,\vec y_n+\tfrac h2\vec k_2),\ \vec k_4=f(t_n+h,\vec y_n+h\vec k_3)` | h adım boyu; yerel hata O(h⁵), global O(h⁴) | simulate._rk4_step, _run_rk4 |
| N03 | DOP853 / RK45 (gömülü adaptif) | `\text{8(5,3) mertebe Dormand–Prince çifti};\quad \|\text{hata}\|\le \text{rtol}\|y\|+\text{atol};\quad h_{\rm yeni}=h\left(\frac{\text{tol}}{\text{err}}\right)^{1/(p+1)}` | rtol bağıl; atol mutlak tolerans; p yöntem mertebesi | simulate._run_dop853 (scipy solve_ivp DOP853) |
| N04 | Velocity Verlet (semplektik) | `\vec v_{n+1/2}=\vec v_n+\frac{h}{2}\vec a(\vec r_n,t_n),\quad \vec r_{n+1}=\vec r_n+h\vec v_{n+1/2},\quad \vec v_{n+1}=\vec v_{n+1/2}+\frac{h}{2}\vec a(\vec r_{n+1},t_{n+1})` | h; a(r,t) yalnızca konum ve zamana bağlı (H=T(p)+V(q)) | — (gelecek sürüm) |
| N05 | Korunum tanılama ölçütleri | `\delta_\varepsilon=\frac{\max_i|\varepsilon_i-\varepsilon_0|}{|\varepsilon_0|},\qquad \delta_h=\frac{\max_i\|\vec h_i-\vec h_0\|}{h_0},\qquad \delta_{h_z}=\frac{\max_i|h_{z,i}-h_{z,0}|}{|h_{z,0}|}` | ε [J/kg]; h [m²/s]; h_z [m²/s] | simulate._diagnostics |
| N06 | Boyutsuzlaştırma | `\tilde r=\frac{r}{R},\quad \tilde t=t\sqrt{\frac{\mu}{R^3}},\quad \tilde v=v\sqrt{\frac{R}{\mu}};\qquad \tilde{\ddot r}=-\frac{\tilde r}{\tilde r^3}+\dots` | R referans uzunluk; μ; boyutsuz değişkenler | — (SI iç hesap; küçük cisimlerde dikkat) |

## 12. Küçük gezegenler ve ölçek

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| S01 | Küçük kürede yüzey çekimi (yoğunlukla) | `g=\frac{4}{3}\pi G\rho R;\qquad v_{\rm esc}=\sqrt{\frac{8}{3}\pi G\rho}\,R;\qquad v_c=\sqrt{\frac{4}{3}\pi G\rho}\,R` | R [m]; ρ [kg/m³]; g [m/s²] | planet.Planet.from_parameters, presets |
| S02 | Belirli g için gereken yoğunluk | `\rho=\frac{3g}{4\pi G R}` | g istenen yüzey çekimi; R [m]; ρ [kg/m³] | verify.py kontrol 18 |
| S03 | Küçük cisimde dönme kırılması | `T_{\min}=\sqrt{\frac{3\pi}{G\rho}};\qquad \rho=3000\ \mathrm{kg/m^3}\Rightarrow T_{\min}\approx 2.4\ \mathrm{h}` | T_min [s]; ρ [kg/m³]; G | — |
| S04 | Kütle–yarıçap–yoğunluk | `M=\frac{4}{3}\pi\rho R^3\iff R=\left(\frac{3M}{4\pi\rho}\right)^{1/3}` | M [kg]; R [m]; ρ [kg/m³] | planet.Planet.from_parameters |
| S05 | Hidrostatik denge için kütleçekim basıncı (merkez, kaba) | `P_c\sim \frac{3GM^2}{8\pi R^4}\quad(\text{düzgün yoğunluk mertebesi});\qquad \text{yuvarlaklaşma: } P_c\gtrsim \sigma_{\rm akma}` | P_c [Pa]; σ_akma malzeme akma dayanımı [Pa] | — |
| S06 | Roche limiti (kısa) | `d_{\rm Roche}\approx 2.44\,R_{\rm ana}\left(\frac{\rho_{\rm ana}}{\rho_{\rm uydu}}\right)^{1/3}\quad(\text{sıvı uydu; dairesel})` | R_ana ana cisim yarıçapı; ρ yoğunluklar; d merkezler arası uzaklık | — |

## 13. Birim ve yardımcı dönüşümler

| ID | Formül | LaTeX | Değişkenler / Varsayımlar | Kod |
|---|---|---|---|---|
| U01 | Dünya katı birimleri | `\tilde R=R/R_\oplus,\quad \tilde M=M/M_\oplus,\quad \tilde g=g/g_\oplus,\quad \tilde v=v/\sqrt{g_\oplus R_\oplus};\qquad R_\oplus=6371.0\ \mathrm{km},\ g_\oplus=GM_\oplus/R_\oplus^2\approx 9.8203\ \mathrm{m/s^2}` | R⊕ ortalama yarıçap; g⊕ ortalama yüzey çekimi (GM/R²); 1 km/s=1000 m/s | constants.earth_radii, earth_gravities |
| U02 | Açı ve zaman dönüşümleri | `1^\circ=\pi/180\ \mathrm{rad};\quad 1\ \mathrm{gün}=86400\ \mathrm{s};\quad \omega=\frac{2\pi}{T_{\rm rot}}` | T_rot [s] yıldızıl dönme periyodu; ω [rad/s] | constants.rotation_rate_from_period |
| U03 | Yörünge hızı ↔ periyot (dairesel) | `v_c=\frac{2\pi r}{T}=\sqrt{\frac{\mu}{r}},\qquad T=2\pi\sqrt{\frac{r^3}{\mu}}` | r [m]; T [s]; μ | elements.kepler_period, constants.circular_speed_point |
