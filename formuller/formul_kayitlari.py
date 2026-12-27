"""Formül kayıtları / Formula registry (tek kaynak → JSON + Markdown).

Her kayıt: id, category, name_tr, name_en, latex, variables, assumptions, code.
`code` alanı orbit_tool içindeki ilgili modül/fonksiyona işaret eder.
"""
from __future__ import annotations

import json
import os
from collections import OrderedDict

F = []


def add(cat, id_, tr, en, latex, variables, assumptions, code=""):
    F.append(
        OrderedDict(
            id=id_,
            category=cat,
            name_tr=tr,
            name_en=en,
            latex=latex,
            variables=variables,
            assumptions=assumptions,
            code=code,
        )
    )


# ============================================================================
# 1. GRAVİTASYON TEMELLERİ
# ============================================================================
C1 = "01-gravitasyon"
add(C1, "G01", "Newton'un evrensel çekim yasası (vektörel)", "Newton's law of universal gravitation (vector)",
    r"\vec F_{12} = -G\,\frac{m_1 m_2}{|\vec r_2-\vec r_1|^3}(\vec r_2-\vec r_1), \qquad \vec a_1 = -G\,\frac{m_2}{|\vec r_2-\vec r_1|^3}(\vec r_2-\vec r_1)",
    "G = 6.67430e-11 m³ kg⁻¹ s⁻² (CODATA 2022); m1, m2 [kg]; r [m]", "Nokta kütleler; vakum; anlık etki (Newton limiti).", "planet.Planet.gravity_accel")
add(C1, "G02", "Küresel kütlenin dışındaki çekim", "Field outside a spherically symmetric mass",
    r"\vec g(\vec r) = -\frac{G M}{r^2}\,\hat r = -\frac{\mu}{r^2}\hat r, \qquad \Phi(r)=-\frac{\mu}{r}",
    "μ = GM [m³/s²]; r ≥ R; \u03a6 sonsuzda 0", "Küresel simetrik yoğunluk; kabuk teoremi.", "planet.Planet.gravity_accel, potential")
add(C1, "G03", "Kabuk teoremi — küre içi", "Shell theorem — inside a sphere",
    r"g(r) = -\frac{G\,m(r)}{r^2}\hat r,\qquad m(r)=4\pi\int_0^r \rho(r')\,r'^2\,dr';\qquad \rho=\text{sabit}\Rightarrow g(r)=-\frac{4}{3}\pi G\rho\,r",
    "r < R; m(r) içte kalan kütle; düzgün yoğunlukta \u03c1 sabit", "Küresel simetrik yoğunluk dağılımı; dış kabukların içte alanı sıfır.", "—")
add(C1, "G04", "Düzgün küre içi potansiyel", "Potential inside a uniform sphere",
    r"\Phi(r) = -\frac{GM}{2R^3}\left(3R^2-r^2\right)\quad (r\le R), \qquad \Phi(R)=-\frac{GM}{R}",
    "R [m]; r ≤ R; potansiyel R'de sürekli", "Düzgün yoğunluk; sonsuzda \u03a6=0 referansıyla.", "—")
add(C1, "G05", "Yüzey çekimi", "Surface gravitational acceleration",
    r"g=\frac{GM}{R^2}=\frac{4}{3}\pi G\rho R",
    "g [m/s²]; R [m]; \u03c1 [kg/m³]", "Küresel gezegen; R hacim ortalaması; merkezkaç yok (gravitasyonel g).", "planet.Planet.g")
add(C1, "G06", "Ortalama yoğunluk", "Mean density",
    r"\rho=\frac{M}{\frac{4}{3}\pi R^3}",
    "\u03c1 [kg/m³]; M [kg]; R [m]", "Küresel hacim; ortalama yoğunluk.", "planet.Planet.density")
add(C1, "G07", "Dairesel hız", "Circular orbital speed",
    r"v_c(r)=\sqrt{\frac{\mu}{r}}=\sqrt{\frac{GM}{r}}",
    "r ≥ R; μ = GM", "Dairesel yörünge; iki-cisim; sadece merkezî kütle çekimi.", "constants.circular_speed_point")
add(C1, "G08", "Kaçış hızı (noktasal)", "Escape speed (point mass)",
    r"v_{\rm esc}(r)=\sqrt{\frac{2\mu}{r}}=\sqrt{\frac{2GM}{r}}; \qquad v_{\rm esc}(R)=\sqrt{2gR}",
    "r ≥ R; enerji kriteri \u03b5 ≥ 0", "İki-cisim; vakum; dönme yok; yüzeyde R (küre).", "planet.Planet.escape_speed")
add(C1, "G09", "Kütleçekim bağlanma enerjisi", "Gravitational binding energy",
    r"U=-\frac{3GM^2}{5R}, \qquad |U|=\frac{3}{5}\frac{GM^2}{R}",
    "U [J]; düzgün yoğunluklu küre", "Düzgün yoğunluk; kendi kütleçekimiyle bağlı küre.", "—")
add(C1, "G10", "Bağlantılı parametre dönüşümleri I", "Linked parameter conversions I",
    r"R,g\Rightarrow M=\frac{gR^2}{G},\ \rho=\frac{3g}{4\pi G R}; \qquad R,\rho\Rightarrow M=\frac{4}{3}\pi\rho R^3,\ g=\frac{4}{3}\pi G\rho R",
    "R [m]; M [kg]; g [m/s²]; \u03c1 [kg/m³]; G", "Küresel gezegen; g = GM/R².", "planet.Planet.from_parameters, with_linked")
add(C1, "G11", "Bağlantılı parametre dönüşümleri II", "Linked parameter conversions II",
    r"M,\rho\Rightarrow R=\left(\frac{3M}{4\pi\rho}\right)^{1/3}; \qquad g,\rho\Rightarrow R=\frac{3g}{4\pi G\rho},\ M=\frac{gR^2}{G}=\frac{9g^3}{16\pi^2G^3\rho^2}",
    "R, M, g, \u03c1; G", "Küresel model; dört nicelikten herhangi ikisi bağımsız.", "planet.Planet.from_parameters")
add(C1, "G12", "Küre içinde serbest düşme (SHM)", "Free fall through a uniform sphere",
    r"\ddot r + \omega^2 r = 0,\quad \omega=\sqrt{\frac{4}{3}\pi G\rho}=\sqrt{\frac{GM}{R^3}};\qquad T=2\pi\sqrt{\frac{3}{4\pi G\rho}}=2\pi\sqrt{\frac{R^3}{GM}}",
    "r ≤ R; tünel içi; sürtünme yok", "Düzgün yoğunluk; tünelin ihmal edilebilir kütlesi.", "—")

# ============================================================================
# 2. İKİ-CİSİM VE KONİKLER
# ============================================================================
C2 = "02-iki-cisim"
add(C2, "T01", "Bağıl iki-cisim hareket denklemi", "Relative two-body equation of motion",
    r"\ddot{\vec r}=-\frac{\mu}{r^3}\vec r,\qquad \mu=G(m_1+m_2),\qquad \vec r=\vec r_2-\vec r_1",
    "μ [m³/s²]; r [m]; m1, m2 [kg]", "Yalnız kütleçekimi; iki noktasal cisim; bağıl koordinatlar.", "kepler.propagate_kepler")
add(C2, "T02", "İndirgenmiş kütle", "Reduced mass",
    r"m_{\rm red}=\frac{m_1 m_2}{m_1+m_2},\qquad \vec r_1=\frac{m_2}{m_1+m_2}\vec r,\ \vec r_2=-\frac{m_1}{m_1+m_2}\vec r",
    "m_red [kg]; r bağıl konum", "İki-cisim; toplam momentum sıfır (kütle merkezi çerçevesi).", "—")
add(C2, "T03", "Özgül mekanik enerji", "Specific mechanical energy",
    r"\varepsilon=\frac{v^2}{2}-\frac{\mu}{r}=-\frac{\mu}{2a}\quad(\text{eliptik}),\qquad a=-\frac{\mu}{2\varepsilon}",
    "ε [J/kg]; a [m]; eliptikte a>0, hiperbolde a<0, parabolde a→∞", "İki-cisim; potansiyel sonsuzda 0; özgül (kütle başına).", "elements.specific_energy")
add(C2, "T04", "Özgül açısal momentum", "Specific angular momentum",
    r"\vec h=\vec r\times\vec v,\qquad h=|\vec h|=r v\cos\gamma,\qquad \frac{dA}{dt}=\frac{h}{2}",
    "h [m²/s]; γ uçuş yolu açısı (yerel yataydan); A alan", "İki-cisim; merkezî kuvvet → h korunur (sabit yön ve büyüklük).", "elements.angular_momentum")
add(C2, "T05", "Eksantriklik (Laplace–Runge–Lenz) vektörü", "Eccentricity (Laplace–Runge–Lenz) vector",
    r"\vec e=\frac{\vec v\times\vec h}{\mu}-\frac{\vec r}{r},\qquad e=|\vec e|,\qquad e^2=1+\frac{2\varepsilon h^2}{\mu^2}",
    "e boyutsuz; e vektörü periapsise doğru", "İki-cisim; μ = GM; e vektörü korunur.", "elements.eccentricity_vector")
add(C2, "T06", "Konik yörünge denklemi", "Conic orbit equation",
    r"r(\nu)=\frac{p}{1+e\cos\nu},\qquad p=\frac{h^2}{\mu}=a(1-e^2)",
    "r [m]; ν gerçek anomali; p [m] yarı-latus rektum; e eksantriklik", "İki-cisim; odak merkezde; periapsis ν=0.", "elements.orbit_elements")
add(C2, "T07", "Apsis yarıçapları", "Apsidal radii",
    r"r_p=\frac{p}{1+e},\qquad r_a=\frac{p}{1-e}\ \ (e<1);\qquad r_p=r_a=p\ \ (e=0)",
    "r_p periapsis; r_a apoapsis [m]", "Eliptik için r_a; hiperbol/parabolde r_a yok.", "elements.orbit_elements")
add(C2, "T08", "Vis-viva denklemi", "Vis-viva equation",
    r"v^2=\mu\left(\frac{2}{r}-\frac{1}{a}\right)=\mu\left(\frac{2}{r}-\frac{1}{a}\right);\qquad \text{parabol: } v^2=\frac{2\mu}{r}",
    "v [m/s]; a [m] (hiperbolde negatif)", "İki-cisim; enerji korunumu.", "elements.orbit_elements")
add(C2, "T09", "Hız bileşenleri ve uçuş yolu açısı", "Velocity components and flight-path angle",
    r"v_r=\frac{\mu}{h}e\sin\nu,\qquad v_t=\frac{\mu}{h}(1+e\cos\nu),\qquad \tan\gamma=\frac{v_r}{v_t}=\frac{e\sin\nu}{1+e\cos\nu}",
    "v_r radyal; v_t teğetsel; γ yerel yataydan yukarı", "İki-cisim; ν periapsisten.", "elements.orbit_elements")
add(C2, "T10", "Yörünge sınıflandırması", "Orbit classification",
    r"e=0\ \text{dairesel};\ 0<e<1\ \text{elips}\ (\varepsilon<0);\ e=1\ \text{parabol}\ (\varepsilon=0);\ e>1\ \text{hiperbol}\ (\varepsilon>0)",
    "e eksantriklik; ε özgül enerji", "İki-cisim; h≠0; radyal (h=0) ayrı ele alınır.", "elements.orbit_elements")
add(C2, "T11", "Durum vektöründen elemanlar", "State vector to elements",
    r"h=|\vec r\times\vec v|,\ \vec e=\frac{\vec v\times\vec h}{\mu}-\frac{\vec r}{r},\ a=-\frac{\mu}{2\varepsilon},\ p=\frac{h^2}{\mu};\ i=\arccos\frac{h_z}{h},\ \cos\Omega=\frac{\vec n\cdot\hat x}{n}",
    "n = ẑ × h; Ω düğüm açısı; i eğim; ω argüman; ν gerçek anomali", "İki-cisim; tekil durumlar e≈0 (ω,ν tanımsız), i≈0 (Ω tanımsız).", "elements.orbit_elements")
add(C2, "T12", "Perifokal çerçeveden inertial'e dönüşüm", "Perifocal to inertial rotation",
    r"\vec r_{\rm in}=R_3(\Omega)R_1(i)R_3(\omega)\,\vec r_{\rm pf},\qquad \vec r_{\rm pf}=r\,(\cos\nu,\sin\nu,0)",
    "R3, R1 dönme matrisleri; pf perifokal", "Klasik Euler açıları (3-1-3).", "elements.state_from_elements")
add(C2, "T13", "Lagrange f ve g fonksiyonları (kısa)", "Lagrange f and g functions (brief)",
    r"\vec r(t)=f\vec r_0+g\vec v_0,\qquad f=1-\frac{\chi^2}{r_0}C(z),\quad g=\Delta t-\frac{\chi^3}{\sqrt\mu}S(z),\quad z=\alpha\chi^2",
    "χ evrensel değişken; α=1/a; C,S Stumpff fonksiyonları", "İki-cisim; eliptik/parabolik/hiperbolik tek formülasyon.", "— (bu araçta anomalilerle)")

# ============================================================================
# 3. KEPLER / ANOMALİLER / ELEMANLAR
# ============================================================================
C3 = "03-kepler"
add(C3, "K01", "Kepler'in üçüncü yasası (Newton formu)", "Kepler's third law (Newtonian form)",
    r"T=2\pi\sqrt{\frac{a^3}{\mu}},\qquad n=\sqrt{\frac{\mu}{a^3}},\qquad nT=2\pi",
    "T [s] periyot; a [m] yarı büyük eksen; n [rad/s] ortalama hareket", "Eliptik; iki-cisim; μ=GM.", "kepler / elements.kepler_period, mean_motion")
add(C3, "K02", "Kepler denklemi (eliptik)", "Kepler's equation (elliptic)",
    r"M=E-e\sin E,\qquad M=M_0+n(t-t_0)",
    "M ortalama anomali; E eksantrik anomali [rad]; e<1", "Eliptik yörünge; M0=t0 anındaki ortalama anomali.", "kepler.solve_kepler_elliptic")
add(C3, "K03", "Anomali ilişkileri (eliptik)", "Anomaly relations (elliptic)",
    r"\tan\frac{\nu}{2}=\sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2},\qquad r=a(1-e\cos E),\qquad \cos\nu=\frac{\cos E-e}{1-e\cos E}",
    "ν gerçek; E eksantrik; r [m]; a [m]", "Eliptik; 0≤e<1; periapsis referansı.", "kepler.propagate_kepler")
add(C3, "K04", "Hiperbolik Kepler denklemi", "Hyperbolic Kepler's equation",
    r"M=e\sinh H-H,\qquad r=a_{\rm abs}(e\cosh H-1),\qquad a_{\rm abs}=\frac{\mu}{2\varepsilon}=\frac{p}{e^2-1};\quad \tan\frac{\nu}{2}=\sqrt{\frac{e+1}{e-1}}\tanh\frac{H}{2}",
    "H hiperbolik anomali; e>1; a_abs>0", "Hiperbolik yörünge; periapsis H=0.", "kepler.solve_kepler_hyperbolic")
add(C3, "K05", "Barker denklemi (parabolik)", "Barker's equation (parabolic)",
    r"M_p=D+\frac{D^3}{3},\qquad D=\tan\frac{\nu}{2},\qquad t-t_p=\frac{1}{2}\sqrt{\frac{p^3}{\mu}}\left(D+\frac{D^3}{3}\right)",
    "t_p periapsis zamanı; p [m]; D boyutsuz", "Parabolik; e=1; periapsis t_p.", "kepler.solve_barker")
add(C3, "K06", "Perifokal konum (eliptik)", "Perifocal position (elliptic)",
    r"x=a(\cos E-e),\qquad y=a\sqrt{1-e^2}\sin E,\qquad r=\sqrt{x^2+y^2}",
    "x,y perifokal [m]; E [rad]", "Eliptik; perifokal eksenler (x periapsis).", "kepler.propagate_kepler")
add(C3, "K07", "Çok turlu yayılım", "Multi-revolution propagation",
    r"M(t)=M_0+n(t-t_0),\quad M_{\rm mod}=M-2\pi\left\lfloor\frac{M}{2\pi}\right\rfloor,\quad t_{p,k}=t_p+kT",
    "k = 0,1,2,...; M_mod [0,2π); tur sayısı N=⌊(M-M0)/2π⌋", "Eliptik; iki-cisim; pertürbasyon yok.", "kepler.propagate_kepler, simulate._revolution_info")
add(C3, "K08", "Klasik elemanlardan durum", "State from classical elements",
    r"\vec r_{\rm pf}=\frac{p}{1+e\cos\nu}(\cos\nu,\sin\nu,0),\qquad \vec v_{\rm pf}=\sqrt{\frac{\mu}{p}}(-\sin\nu,e+\cos\nu,0)",
    "a,e,i,Ω,ω,ν; p=a(1-e²) (hiperbolde a<0)", "İki-cisim; perifokal çerçeve → inertial dönüşüm.", "elements.state_from_elements")
add(C3, "K09", "Hiperbolik asimptot ve sapma açısı", "Hyperbolic asymptote and deflection angle",
    r"\nu_\infty=\arccos\left(-\frac{1}{e}\right),\qquad \delta=2\arcsin\frac{1}{e}=2\arctan\frac{\mu}{b v_\infty^2}",
    "ν∞ asimptot gerçek anomalisi; δ toplam sapma; b çarpışma parametresi", "Hiperbolik; iki-cisim; hedef saçılması.", "elements.orbit_elements (e), analitik")
add(C3, "K10", "Hiperbolik artık hız (v∞)", "Hyperbolic excess velocity",
    r"v_\infty=\sqrt{2\varepsilon}=\sqrt{v^2-\frac{2\mu}{r}}=\sqrt{v^2-v_{\rm esc}^2(r)}",
    "v∞ [m/s] sonsuzdaki hız; ε>0", "Hiperbolik/parabolik; vakum; iki-cisim.", "simulate._energy / analysis")
add(C3, "K11", "Yörünge periyodu ve ortalama hareket", "Orbital period and mean motion",
    r"T=\frac{2\pi}{n},\qquad n=\sqrt{\frac{\mu}{a^3}};\qquad \text{daire: } T=2\pi\sqrt{\frac{r^3}{\mu}}",
    "T [s]; n [rad/s]; a [m]", "Eliptik/dairesel; iki-cisim.", "elements.kepler_period")
add(C3, "K12", "Yarı-latus rektum ve enerji bağı", "Semi-latus rectum and energy relation",
    r"p=\frac{h^2}{\mu}=a(1-e^2),\qquad \varepsilon=-\frac{\mu}{2a},\qquad h=\sqrt{\mu p}",
    "p [m]; h [m²/s]; ε [J/kg]", "İki-cisim; eliptikte a>0, hiperbolde a<0.", "elements.orbit_elements")

# ============================================================================
# 4. FIRLATMA
# ============================================================================
C4 = "04-firlatma"
add(C4, "L01", "Fırlatma hızı bileşenleri ve açısal momentum", "Launch velocity components and angular momentum",
    r"h=r_0 v_0\cos\gamma,\qquad \varepsilon=\frac{v_0^2}{2}-\frac{\mu}{r_0},\qquad \cos i=\sin A\cos\varphi\ \ (\text{yatay bileşen}; \text{küre})",
    "r0 başlangıç yarıçapı; v0 hız; γ ufka göre açı; A azimut (kuzeyden doğuya); φ enlem", "Küresel gezegen; yerel yatay; dönme yok (veya inertial hız).", "launch.launch_state")
add(C4, "L02", "Fırlatma noktası ve yerel çerçeve", "Launch point and local frame",
    r"\hat u=(\cos\varphi\cos\lambda,\cos\varphi\sin\lambda,\sin\varphi),\quad \hat e=(-\sin\lambda,\cos\lambda,0),\quad \hat n=(-\sin\varphi\cos\lambda,-\sin\varphi\sin\lambda,\cos\varphi)",
    "u yukarı; e doğu; n kuzey; φ enlem, λ boylam", "Küre; oblate için jeodezik enlem ve elipsoit normali kullanılır.", "launch.local_frame, launch_point")
add(C4, "L03", "Dönen yüzeyde fırlatma hızı", "Launch velocity on a rotating surface",
    r"\vec v_{\rm in}=\vec v_{\rm rel}+\vec\Omega\times\vec r_0,\qquad |\vec\Omega\times\vec r_0|=\Omega r_0\cos\varphi\ \ (\text{küre})",
    "v_rel yüzeye göre; Ω açısal hız; φ enlem", "Sabit Ω; küresel gezegen; dönen atmosfer aynı hızda.", "launch.launch_state, planet.surface_velocity")
add(C4, "L04", "Yatay fırlatmada yörüngeyi sıyırma eşiği", "Horizontal-launch grazing threshold",
    r"v_{\min}^2=\frac{2\mu}{r_0}\frac{R_{\rm eff}}{r_0+R_{\rm eff}},\qquad R_{\rm eff}=R+r_{\rm top};\quad \text{top nokta: } R_{\rm eff}=R \Rightarrow v_{\min}=v_c",
    "r0 = R_eff + h; h platform yüksekliği; v_min inertial hız", "Küresel gezegen; tam yatay (γ=0); iki-cisim; atmosfersiz.", "analysis.horizontal_orbit_thresholds")
add(C4, "L05", "Yatay fırlatma kritik hızları", "Horizontal-launch critical speeds",
    r"v_c(r_0)=\sqrt{\frac{\mu}{r_0}},\qquad v_{\rm esc}(r_0)=\sqrt{\frac{2\mu}{r_0}};\qquad v_c(R)=\sqrt{gR}\approx 7.91\ \mathrm{km/s},\quad v_{\rm esc}(R)=\sqrt{2gR}\approx 11.19\ \mathrm{km/s}\ \ (\text{Dünya, ortalama})",
    "r0 = R+h; Dünya için R_mean=6371 km, g=GM/R²≈9.8203 m/s²", "Küresel Dünya; yüzeyde; iki-cisim; dönme yok.", "analysis.horizontal_orbit_thresholds")
add(C4, "L06", "Newton'ın topu — hıza göre yörünge", "Newton's cannonball — orbit vs speed",
    r"v<v_{\min}\Rightarrow \text{çarpma};\quad v_{\min}\le v<v_c\Rightarrow \text{elips, } r_p\ge R_{\rm eff};\quad v=v_c\Rightarrow \text{dairesel};\quad v_c<v<v_{\rm esc}\Rightarrow \text{elips};\quad v=v_{\rm esc}\Rightarrow \text{parabol};\quad v>v_{\rm esc}\Rightarrow \text{hiperbol}",
    "Yatay atış; yükseklik h; hız v (inertial)", "Vakum; küresel gezegen; çarpışma yoksa; yalnızca iki-cisim.", "elements.orbit_elements + sweep")
add(C4, "L07", "Dönen gezegende doğuya/batıya/dikey etkin kaçış hızı", "Effective escape speed east/west/radial on a rotating planet",
    r"v_{\rm rel,east}^{\rm horiz}=v_{\rm esc,in}-u,\quad v_{\rm rel,west}^{\rm horiz}=v_{\rm esc,in}+u,\quad v_{\rm rel}^{\rm radial}=\sqrt{v_{\rm esc,in}^2-u^2};\qquad v_{\rm rel}(A)=\sqrt{v_{\rm esc,in}^2-u^2\cos^2A}-u\sin A,\quad u=\Omega r_0\cos\varphi",
    "u yüzey hızı; v_esc,in inertial kaçış hızı; A azimut (kuzeyden doğuya); yatay fırlatmada hız vektörü u ile aynı doğrultuda toplanır", "Küresel dönen gezegen; sabit Ω; yatay fırlatmada inertial hızın yönü ile u aynı hizada (doğu/batı); genel azimutta v_in²=v_rel²+u²+2v_rel u sinA.", "analysis.surface_launch_thresholds")
add(C4, "L08", "Düzlemsel atış menzili (kısa)", "Flat-ground projectile range (short)",
    r"R_{\rm flat}=\frac{v_0^2\sin 2\theta}{g},\qquad h_{\max}=\frac{v_0^2\sin^2\theta}{2g},\qquad t_{\rm ucus}=\frac{2v_0\sin\theta}{g}",
    "θ ufka göre açı; g sabit; düz zemin", "Düz Dünya; homojen g; sürükleme yok; küçük hız/menzil (v≪v_c, R≪R_gezegen).", "—")
add(C4, "L09", "Fırlatma yüksekliğine göre dairesel hız", "Circular speed vs launch altitude",
    r"v_c(h)=\sqrt{\frac{\mu}{R+h}}=v_c(R)\left(1+\frac{h}{R}\right)^{-1/2}\approx v_c(R)\left(1-\frac{h}{2R}\right)",
    "h [m]; R [m]; v_c(R) yüzey dairesel hızı", "Küre; h≪R yaklaşımı; iki-cisim.", "analysis.horizontal_orbit_thresholds")

# ============================================================================
# 5. KAÇIŞ / SOI
# ============================================================================
C5 = "05-kacis-soi"
add(C5, "E01", "Enerji ile kaçış koşulu", "Escape condition by energy",
    r"\varepsilon=\frac{v^2}{2}-\frac{\mu}{r}\ge 0\iff v\ge v_{\rm esc}(r)=\sqrt{\frac{2\mu}{r}}",
    "ε [J/kg]; v inertial hız; r merkezden uzaklık", "İki-cisim; vakum; itki yok; potansiyel sonsuzda 0.", "simulate._energy, escape_definitions.energy_threshold")
add(C5, "E02", "Hiperbolik artık hız ve enerji", "Hyperbolic excess speed and energy",
    r"v_\infty^2=v^2-\frac{2\mu}{r}=2\varepsilon,\qquad \varepsilon=\frac{\mu}{2a_{\rm abs}}>0\ \ (a<0)",
    "v∞ [m/s]; v_∞∞=0 parabolde; a_abs=μ/(2ε)", "Hiperbolik; iki-cisim.", "kepler.propagate_kepler (hyperbolic)")
add(C5, "E03", "Hiperbolik parametreler", "Hyperbolic parameters",
    r"e=\sqrt{1+\frac{2\varepsilon h^2}{\mu^2}},\qquad r_p=\frac{p}{1+e},\qquad p=\frac{h^2}{\mu},\qquad a=-\frac{\mu}{2\varepsilon}",
    "e>1; rp periapsis; a negatif", "Hiperbolik; iki-cisim.", "elements.orbit_elements")
add(C5, "E04", "Sapma açısı ve çarpışma parametresi", "Deflection angle and impact parameter",
    r"\delta=2\arcsin\frac{1}{e}=2\arctan\frac{\mu}{b v_\infty^2},\qquad b=\frac{h}{v_\infty}=\sqrt{r_p^2\left(1+\frac{2\mu}{r_p v_\infty^2}\right)}",
    "b [m] asimptotik çarpışma parametresi; δ [rad]; rp [m]", "Hiperbolik; hedef sabit; iki-cisim; v∞>0.", "—")
add(C5, "E05", "Hiperbolik etki kesiti", "Hyperbolic cross section",
    r"\sigma=\pi b^2=\pi r_p^2\left(1+\frac{2\mu}{r_p v_\infty^2}\right)",
    "σ [m²]; rp hedef yarıçapı+nesne; v∞", "Hiperbolik; iki-cisim; noktasal hedef.", "—")
add(C5, "E06", "Hill küresi", "Hill sphere",
    r"r_H\approx a\left(\frac{m}{3M}\right)^{1/3}",
    "a gezegenin yıldız etrafındaki yarı büyük ekseni; m gezegen kütlesi; M yıldız kütlesi", "Dairesel restricted üç-cisim; m≪M; prograde/retrograd ayrımı ihmal.", "elements.hill_radius")
add(C5, "E07", "Laplace etki küresi (SOI)", "Laplace sphere of influence (SOI)",
    r"r_{\rm SOI}\approx a\left(\frac{m}{M}\right)^{2/5}",
    "a; m; M; r_SOI [m]", "Patched-conic yaklaşımı; m≪M; ampirik/analitik türetim.", "elements.laplace_soi")
add(C5, "E08", "SOI ve enerji eşiğinin farkı", "Difference between SOI and energy thresholds",
    r"\text{Kaçış (enerji): } \varepsilon\ge 0\ \text{anı};\qquad \text{Kaçış (SOI): } r\ge r_{\rm SOI}\ \text{anı};\qquad t_{\rm SOI}\ge t_{\varepsilon}\ \text{(tipik, dışa giden yörünge)}",
    "t_ε enerji sıfır geçiş zamanı; t_SOI SOI geçiş zamanı", "SOI tanımı referans yıldıza bağlıdır; iki-cisim probleminde keyfî yarıçaptır.", "simulate.escape_definitions")
add(C5, "E09", "Parabolik yörünge parametreleri", "Parabolic orbit parameters",
    r"e=1,\quad \varepsilon=0,\quad p=2r_p,\quad r=\frac{2r_p}{1+\cos\nu}=\frac{p}{2}(1+D^2),\quad D=\tan\frac{\nu}{2}",
    "rp periapsis; D Barker değişkeni", "Parabolik; iki-cisim; v=v_esc.", "kepler.propagate_kepler")
add(C5, "E10", "Düşük yörüngeden teğetsel impuls ile kaçış", "Escape from circular orbit by tangential impulse",
    r"\Delta v=( \sqrt{2}-1)v_c\approx 0.4142\,v_c;\qquad v_c=7.67\ \mathrm{km/s}\Rightarrow \Delta v\approx 3.18\ \mathrm{km/s}\ \ (\text{400 km})",
    "v_c dairesel yörünge hızı; impuls periapsiste prograde", "İki-cisim; anlık impuls; yörünge dairesel.", "forces.ThrustSpec(mode='impulse')")

# ============================================================================
# 6. DÖNEN GEZEGEN
# ============================================================================
C6 = "06-donen-gezegen"
add(C6, "R01", "Dönen çerçevede hareket denklemi", "Equation of motion in rotating frame",
    r"\ddot{\vec r}_{\rm rel}=-\frac{\mu}{r^3}\vec r-2\vec\Omega\times\dot{\vec r}_{\rm rel}-\vec\Omega\times(\vec\Omega\times\vec r),\qquad \vec\Omega=\Omega\hat z",
    "r_rel dönen çerçevede konum; Ω sabit", "Sabit açısal hızlı dönme; merkez sabit; küresel veya eksenel simetrik potansiyel.", "simulate (inertial entegrasyon; dönüşüm)")
add(C6, "R02", "Jacobi / dönen çerçeve enerjisi", "Jacobi / rotating-frame energy",
    r"E_{\rm rot}=\frac{1}{2}|\dot{\vec r}_{\rm rel}|^2-\frac{\mu}{r}-\frac{1}{2}\Omega^2 s^2=\text{sabit},\qquad s^2=x^2+y^2",
    "s dönme eksenine dik uzaklık; E_rot [J/kg]", "Sabit Ω; eksenel simetrik potansiyel; sürtünme/itki yok.", "—")
add(C6, "R03", "Etkin yüzey çekimi (dönen küre — ekvator)", "Effective surface gravity (rotating sphere — equator)",
    r"g_{\rm eff}=\frac{\mu}{R^2}-\Omega^2 R,\qquad g_{\rm eff}(\varphi)=\frac{\mu}{R^2}-\Omega^2R\cos^2\varphi\quad(\text{radyal bileşen})",
    "φ enlem; Ω; R; dönen küre", "Küre şekli korunur; yüzeyde durgun cisim; merkezkaç radyal bileşeni.", "planet.Planet.effective_gravity")
add(C6, "R04", "Dönme kırılma (breakup) hızı ve periyodu", "Rotational breakup speed and period",
    r"\Omega_{\max}=\sqrt{\frac{\mu}{R^3}}=\sqrt{\frac{4\pi G\rho}{3}},\qquad T_{\min}=\frac{2\pi}{\Omega_{\max}}=\sqrt{\frac{3\pi}{G\rho}}",
    "Ω_max [rad/s]; T_min [s]; ρ ortalama yoğunluk", "Kütleçekimiyle bağlı dönen küre; yüzeyde etkin çekim sıfır (ekvator).", "—")
add(C6, "R05", "Jeostasyoner yarıçap", "Geostationary radius",
    r"r_{\rm geo}=\left(\frac{\mu}{\Omega^2}\right)^{1/3},\qquad T_{\rm rot}=\frac{2\pi}{\Omega};\qquad \text{Dünya: } r_{\rm geo}\approx 42164\ \mathrm{km}\ (h\approx 35786\ \mathrm{km})",
    "μ; Ω gezegenin dönme açısal hızı", "Dairesel ekvatoral yörünge; dönme periyodu=gezegen periyodu; iki-cisim.", "—")
add(C6, "R06", "Dönen çerçevede serbest bırakma", "Release in rotating frame",
    r"\vec v_{\rm rel}(0)=-\vec\Omega\times\vec r_0\ \ (\text{yüzeyle birlikte dönen cisim});\qquad \vec a_{\rm Cor}=-2\vec\Omega\times\vec v_{\rm rel}",
    "r0 ekvatorda; yüzey hızı u=ΩR doğuya", "Dönen gezegen; inertial yörünge korunur; dönen çerçevede rozet şekli.", "launch.launch_state (speed=0, surface)")
add(C6, "R07", "Dönen çerçevede düşen cismin doğuya sapması (kısa)", "Eastward deflection of a falling body (brief)",
    r"\Delta x_{\rm east}\approx \frac{1}{3}\Omega g\,t^3\cos\varphi=\frac{1}{3}\Omega\sqrt{\frac{8h^3}{g}}\cos\varphi",
    "h düşme yüksekliği; φ enlem; t düşme süresi", "Küçük yükseklik; sabit g; hava direnci yok; ilk mertebe Coriolis.", "—")
add(C6, "R08", "Dönen gezegende yüzey hızı", "Surface speed on a rotating planet",
    r"u(\varphi)=\Omega R\cos\varphi;\qquad u_{\rm ekvator}=\Omega R\approx 465.1\ \mathrm{m/s}\ (\text{Dünya})",
    "φ enlem; R; Ω", "Küre; katı cisim dönüşü; ekvatorda maksimum.", "planet.Planet.surface_velocity")

# ============================================================================
# 7. BASIKLIK / J2
# ============================================================================
C7 = "07-basiklik-j2"
add(C7, "O01", "Basık elipsoit geometrisi", "Oblate spheroid geometry",
    r"f=\frac{R_e-R_p}{R_e},\qquad e_s=\sqrt{1-\frac{R_p^2}{R_e^2}}=\sqrt{2f-f^2},\qquad R_v=(R_e^2R_p)^{1/3}=R_e(1-f)^{1/3}",
    "R_e ekvatoral; R_p kutupsal; f basıklık; e_s elipsoit eksantrikliği; R_v hacim yarıçapı", "Basık elipsoit; dönme ekseni z.", "planet.Planet.equatorial_radius, polar_radius")
add(C7, "O02", "J2 tanımı (düzgün elipsoit)", "J2 definition (uniform spheroid)",
    r"J_2=\frac{C-A}{MR_e^2};\qquad \text{düzgün yoğunluk: } J_2=\frac{R_e^2-R_p^2}{5R_e^2}=\frac{2f-f^2}{5}\approx\frac{2}{5}f",
    "C, A kutupsal/ekvatoral atalet momentleri; M kütle; R_e", "Düzgün yoğunluklu elipsoit; gerçek gezegenlerde J2 ayrıca ölçülür/verilir.", "planet.Planet.j2")
add(C7, "O03", "J2 potansiyeli ve Legendre polinomu", "J2 potential and Legendre polynomial",
    r"\Phi(r,\theta)=-\frac{\mu}{r}\left[1-J_2\left(\frac{R_e}{r}\right)^2P_2(\cos\theta)\right],\qquad P_2(x)=\frac{1}{2}(3x^2-1),\qquad \cos\theta=\frac{z}{r}",
    "θ kutup açısı (colatitude); P2 Legendre; J2 zonals", "Zonsal harmonik açılımı; eksenel simetrik; J2 terimiyle kesilmiş; ince kabuk dışı r≥R_e.", "planet.Planet.potential")
add(C7, "O04", "J2 ivme (küresel bileşenler)", "J2 acceleration (spherical components)",
    r"a_r=-\frac{\mu}{r^2}+3\frac{\mu J_2R_e^2}{r^4}P_2(\cos\theta),\qquad a_\theta=3\frac{\mu J_2R_e^2}{r^4}\sin\theta\cos\theta",
    "a_r radyal (dışa +); a_θ kutup açısı yönünde artan (güneye)", "J2 potansiyelinin gradyanı; θ kutup açısı.", "planet.Planet.gravity_accel")
add(C7, "O05", "J2 ivme (kartezyen)", "J2 acceleration (Cartesian)",
    r"\vec a_{J_2}=\frac{3}{2}\frac{J_2\mu R_e^2}{r^5}\begin{pmatrix}x(5z^2/r^2-1)\\ y(5z^2/r^2-1)\\ z(5z^2/r^2-3)\end{pmatrix},\qquad \vec a=-\frac{\mu\vec r}{r^3}+\vec a_{J_2}",
    "x,y,z [m]; r=|r|; J2; R_e", "J2 terimi; eksenel simetrik; dönme ekseni z.", "planet.Planet.gravity_accel, forces.total_acceleration")
add(C7, "O06", "Yüzeyde etkin çekim (oblate + dönme)", "Effective surface gravity (oblate + rotation)",
    r"\vec g_{\rm eff}(\vec r)=\vec g_{\rm grav}(\vec r)+\Omega^2(x,y,0);\qquad g_{\rm eff,ekvator}=\frac{\mu}{R_e^2}-\Omega^2R_e\ \ (\text{J2 düzeltmesiyle})",
    "r yüzeyde; Ω; J2 gravitasyonu oblate modelde dahil", "Dönen + basık gezegen; yüzeyde durgun; jeopotansiyel.", "planet.Planet.effective_gravity, surface_gravity_effective")
add(C7, "O07", "J2 seküler düğüm presesyonu", "J2 secular nodal precession",
    r"\dot\Omega=-\frac{3}{2}nJ_2\left(\frac{R_e}{p}\right)^2\cos i",
    "Ω düğüm açısı; n=√(μ/a³); p=a(1-e²); i eğim", "Ortalama eleman; J2 birinci mertebe; küçük J2; kısa periyotlu salınımlar ihmal.", "doğrulama: verify.py kontrol 10")
add(C7, "O08", "J2 seküler periapsis presesyonu", "J2 secular apsidal precession",
    r"\dot\omega=\frac{3}{4}nJ_2\left(\frac{R_e}{p}\right)^2\left(5\cos^2 i-1\right)",
    "ω periapsis argümanı; n; p; i", "Ortalama eleman; birinci mertebe J2.", "—")
add(C7, "O09", "Kritik eğim", "Critical inclination",
    r"\cos^2 i_c=\frac{1}{5}\Rightarrow i_c=\arccos\frac{1}{\sqrt5}\approx 63.435^\circ,\qquad \dot\omega=0",
    "i_c kritik eğim", "J2 birinci mertebe; ω presesyonu sıfır (donmuş yörünge eğilimi).", "—")
add(C7, "O10", "J2 ortalama hareket düzeltmesi", "J2 mean motion correction",
    r"\dot M=n\left[1+\frac{3}{4}J_2\left(\frac{R_e}{p}\right)^2\sqrt{1-e^2}\left(3\cos^2 i-1\right)\right]\quad(\text{birinci mertebe})",
    "M ortalama anomali; n; J2; p; e; i", "Ortalama eleman; birinci mertebe J2; işaret/katsayı kaynağa göre doğrulanmalı.", "—")
add(C7, "O11", "Maclaurin elipsoidi (düzgün dönen sıvı)", "Maclaurin spheroid (uniform rotating fluid)",
    r"\frac{\Omega^2}{\pi G\rho}=\frac{2\sqrt{1-e_s^2}}{e_s^3}\left[(3-2e_s^2)\arcsin e_s-3e_s\sqrt{1-e_s^2}\right]",
    "e_s elipsoit eksantrikliği; ρ; Ω; düzgün yoğunluklu homojen sıvı", "Hidrostatik denge; düzgün yoğunluk; eksenel dönme; viskoz olmayan akışkan varsayımı.", "—")
add(C7, "O12", "Oblate yüzeyde kaçış hızı", "Escape speed on an oblate surface",
    r"v_{\rm esc}(\vec r)=\sqrt{-2\Phi_{J_2}(\vec r)}=\sqrt{\frac{2\mu}{r}-\frac{2\mu J_2R_e^2}{r^3}P_2(\cos\theta)}",
    "r yüzey noktası; θ kutup açısı; J2 potansiyeli dahil", "İki-cisim + J2 potansiyeli; vakum; inertial hız.", "planet.Planet.escape_speed")
add(C7, "O13", "Oblate yüzey denklemi ve yarıçapı", "Oblate surface equation and radius",
    r"\frac{x^2+y^2}{R_e^2}+\frac{z^2}{R_p^2}=1,\qquad r_s(\theta)=\left(\frac{\sin^2\theta}{R_e^2}+\frac{\cos^2\theta}{R_p^2}\right)^{-1/2}",
    "θ kutup açısı; r_s yöndeki yüzey yarıçapı", "Basık elipsoit; merkez orijinde.", "planet.Planet.surface_radius_dir")

# ============================================================================
# 8. ATMOSFER
# ============================================================================
C8 = "08-atmosfer"
add(C8, "A01", "Hidrostatik denge ve ölçek yüksekliği", "Hydrostatic equilibrium and scale height",
    r"\frac{dp}{dh}=-\rho g,\qquad p=\rho R_{\rm sp}T,\qquad H=\frac{R_{\rm sp}T}{g}=\frac{k_BT}{m g}",
    "p [Pa]; ρ [kg/m³]; h [m]; R_sp özgül gaz sabiti; T [K]; H [m]", "İdeal gaz; izotermal/yerel sabit g; hidrostatik denge.", "planet.Atmosphere")
add(C8, "A02", "Üstel atmosfer", "Exponential atmosphere",
    r"\rho(h)=\rho_0 e^{-h/H}\ \ (0\le h\le h_{\rm top}),\qquad p(h)=p_0e^{-h/H}",
    "ρ0 yüzey yoğunluğu; H ölçek yüksekliği; h_top kesme yüksekliği", "İzotermal; sabit g; tek katman; araç modeli.", "planet.Atmosphere.density")
add(C8, "A03", "Sürükleme kuvveti ve ivmesi", "Drag force and acceleration",
    r"\vec F_D=-\frac{1}{2}\rho C_D A\,|\vec v_{\rm rel}|\,\vec v_{\rm rel},\qquad \vec a_D=\frac{\vec F_D}{m}=-\frac{\rho C_DA}{2m}|\vec v_{\rm rel}|\,\vec v_{\rm rel},\qquad \vec v_{\rm rel}=\vec v-\vec\Omega\times\vec r",
    "C_D sürükleme katsayısı; A kesit alanı [m²]; m kütle [kg]; v_rel atmosfere göre hız (atmosfer gezegenle döner)", "Sürükleme kuvveti hızın karesiyle; türbülanslı akış (yüksek Re); top için C_D≈0.47 (Re~10⁴–10⁵); seyrek üst atmosferde geçerli değil.", "forces.drag_acceleration")
add(C8, "A04", "Balistik katsayı", "Ballistic coefficient",
    r"\beta=\frac{m}{C_DA},\qquad \vec a_D=-\frac{\rho}{2\beta}|\vec v_{\rm rel}|\,\vec v_{\rm rel}",
    "β [kg/m²]; m [kg]; C_D; A [m²]", "Tanım; β büyükse sürükleme etkisi az.", "forces.ObjectSpec.cross_section_area")
add(C8, "A05", "Sürüklemede enerji kaybı", "Energy loss due to drag",
    r"\frac{d\varepsilon}{dt}=\vec v\cdot\vec a_D=-\frac{\rho C_DA}{2m}|\vec v_{\rm rel}|^3\le 0",
    "ε [J/kg]; v inertial; v_rel; not: dönme varsa enerji inertial çerçevede tanımlı", "Sürükleme harekete zıt; sadece sürükleme varsa enerji azalır.", "simulate._energy (örneklerde tanılama)")
add(C8, "A06", "Dairesel yörünge yarıçap bozunması (yaklaşık)", "Approximate circular-orbit radius decay",
    r"\frac{da}{dt}\approx-\frac{\rho(h)\,C_DA}{m}\,\sqrt{\mu a}\,\Big|_{v_{\mathrm{rel}}\approx v_c}\quad\Rightarrow\quad \text{sabit }C_DA/m:\ \frac{da}{dt}=-\frac{\rho C_DA}{m}\sqrt{\mu a}",
    "a [m]; ρ(h) [kg/m³]; C_D A/m [m²/kg]; h=a-R", "Dairesel yörünge; atmosferle birlikte dönme ihmal (veya eklendi); yavaş bozunma; kısa süreli.", "—")
add(C8, "A07", "Terminal hız", "Terminal velocity",
    r"v_t=\sqrt{\frac{2mg}{\rho C_DA}}",
    "v_t [m/s]; m [kg]; g [m/s²]; ρ; C_D; A", "Sabit yoğunluk; a_D = g; düşük Mach; sürükleme katsayısı sabit.", "—")
add(C8, "A08", "Atmosferik giriş açısı (tanım)", "Atmospheric entry angle (definition)",
    r"\gamma=\arctan\frac{v_r}{v_t};\qquad \gamma<0\ \text{(içe doğru)};\qquad \dot\varepsilon_{\rm drag}\propto \rho v^3",
    "γ uçuş yolu açısı; v_r radyal, v_t teğetsel", "Tanım; giriş ısınmasının niteliksel ölçüsü ρv³ (tam ısı akısı modeli değil).", "elements.orbit_elements")

# ============================================================================
# 9. İTKİ
# ============================================================================
C9 = "09-itti"
add(C9, "P01", "İmpuls (anlık) hız değişimi", "Impulse velocity change",
    r"\vec v^+=\vec v^-+\Delta\vec v,\qquad \vec r^+=\vec r^-;\qquad \Delta\varepsilon=\vec v^-\cdot\Delta\vec v+\frac{1}{2}|\Delta\vec v|^2",
    "Δv [m/s] vektörü; + sonrası, − öncesi; ε özgül enerji", "Sonsuz kısa itki; yerçekimi/sürükleme etkisi ihmal (anlık).", "forces.ThrustSpec(mode='impulse'), simulate._prepare_initial")
add(C9, "P02", "Tsiolkovsky roket denklemi", "Tsiolkovsky rocket equation",
    r"\Delta v=v_e\ln\frac{m_0}{m_1}=I_{\rm sp}g_0\ln\frac{m_0}{m_1},\qquad v_e=I_{\rm sp}g_0",
    "v_e egzoz hızı [m/s]; I_sp özgül impuls [s]; m0 başlangıç, m1 son kütle [kg]; g0=9.80665 m/s²", "Yerçekimi/sürükleme yok; sabit I_sp; egzoz hızı sabit; tek kademe.", "forces.ThrustSpec.total_delta_v_ideal")
add(C9, "P03", "Kütle akışı ve itki", "Mass flow and thrust",
    r"\dot m=-\frac{F}{v_e}=-\frac{F}{I_{\rm sp}g_0},\qquad F=v_e|\dot m|,\qquad m(t)=m_0-\dot m\,t\ \ (0\le t\le t_b)",
    "F [N] itki; ṁ [kg/s]; t_b yanma süresi [s]; m0 = kuru kütle + yakıt", "Sabit itki ve I_sp; yakıt bitene kadar; yanma sonrası serbest uçuş.", "forces.current_mass, ThrustSpec.burn_duration")
add(C9, "P04", "Sürekli itkili hareket denklemi", "Equation of motion with continuous thrust",
    r"\ddot{\vec r}=-\frac{\mu}{r^3}\vec r+\vec a_D+\frac{F}{m(t)}\hat u,\qquad \dot m=-\frac{F}{v_e},\qquad \frac{F}{m(t)}=\frac{F}{m_0-\frac{F}{v_e}t}",
    "u itki yönü birim vektörü; F [N]; m(t); v_e", "Değişken kütle; sabit itki; yön programı (prograde vb.); atmosfer opsiyonel.", "forces.total_acceleration, simulate")
add(C9, "P05", "Yerçekimi kaybı (tanım)", "Gravity loss (definition)",
    r"\Delta v_{\rm kayip}=\int_0^{t_b} g(t)\sin\gamma(t)\,dt\ \ (\text{dikey bileşen});\qquad \Delta v_{\rm gercek}=\Delta v_{\rm ideal}-\Delta v_{\rm kayip}-\Delta v_{\rm surukleme}",
    "γ uçuş yolu açısı; t_b yanma süresi; ideal roket denklemi Δv'si", "Tanım; yönlendirme kaybı ayrı; düşük T/W'de büyük.", "—")
add(C9, "P06", "Oberth etkisi (enerji kazancı)", "Oberth effect (energy gain)",
    r"\Delta\varepsilon=\vec v\cdot\Delta\vec v+\frac{1}{2}|\Delta\vec v|^2,\qquad (\Delta\varepsilon)_{\max}=\left(v+\frac{\Delta v}{2}\right)\Delta v\ \text{prograde}",
    "v mevcut hız; Δv itki; ε özgül enerji", "Anlık impuls; itki hıza paralel; yüksek hızda aynı Δv daha çok enerji kazandırır.", "—")
add(C9, "P07", "Düşük itkili sarmal kaçış (yaklaşık)", "Low-thrust spiral escape (approximate)",
    r"\Delta v_{\rm spiral}\approx v_c\ \ (\text{çok düşük sabit teğetsel itki});\qquad \text{süre}\approx \frac{v_c}{a_T}\ \text{mertebesi}",
    "v_c dairesel hız; a_T teğetsel itki ivmesi", "Çok düşük itki; dairesel yörünge varsayımı korunur; yerçekimi kaybı ihmal.", "—")

# ============================================================================
# 10. ÇARPIŞMA / SEKME
# ============================================================================
C10 = "10-carpisma"
add(C10, "B01", "Yüzeyle çarpışma koşulu", "Surface collision condition",
    r"\text{Küre: } |\vec r|\le R+r_{\rm top};\qquad \text{Oblate: } \frac{x^2+y^2}{(R_e+r_{\rm top})^2}+\frac{z^2}{(R_p+r_{\rm top})^2}\le 1\ \ (\text{yaklaşık ofset})",
    "r top merkezi; r_top top yarıçapı; R_e, R_p", "Top noktasal kütle; yüzey geometrisi; oblate ofseti yaklaşıktır.", "planet.Planet.altitude, simulate._clearance")
add(C10, "B02", "Temas hızı ayrıştırması", "Contact velocity decomposition",
    r"\vec u=\vec\Omega\times\vec r,\qquad \vec v_{\rm rel}=\vec v-\vec u,\qquad v_n=\vec v_{\rm rel}\cdot\hat n,\qquad \vec v_t=\vec v_{\rm rel}-v_n\hat n",
    "n dış normal (küre: r̂; oblate: ∇F/|∇F|); u yüzey hızı; v_n<0 içe doğru", "Çarpışma anı; dönen yüzey; n yüzey normali.", "simulate._bounce_update, planet.surface_normal")
add(C10, "B03", "Sekme — normal impuls", "Bounce — normal impulse",
    r"J_n=-(1+e_n)v_n,\qquad v_n^+=-e_n v_n^-\qquad (0\le e_n\le 1)",
    "e_n restitüsyon katsayısı; J_n birim kütle başına normal impuls; v_n<0", "Anlık çarpışma; noktasal kütle (spin yok); yüzey hareketli; normal yön.", "simulate._bounce_update")
add(C10, "B04", "Sekme — teğetsel sürtünme (Coulomb)", "Bounce — tangential friction (Coulomb)",
    r"J_t=\min\left(|\vec v_t|,\ \mu_f J_n\right),\qquad \vec v_t^+=\vec v_t\left(1-\frac{J_t}{|\vec v_t|}\right)",
    "μ_f sürtünme katsayısı; J_t birim kütle başına teğetsel impuls; |v_t| kayma hızı", "Kuru Coulomb sürtünmesi; statik/kayma ayrımı basitleştirilmiş; spin yok.", "simulate._bounce_update")
add(C10, "B05", "Sekmede enerji kaybı", "Energy loss in a bounce",
    r"\Delta\varepsilon_{\rm rel}=\frac{1}{2}\left(|\vec v_{\rm rel}^-|^2-|\vec v_{\rm rel}^+|^2\right)=\frac{1}{2}(1-e_n^2)v_n^2+\frac{1}{2}\left(|\vec v_t|^2-|\vec v_t^+|^2\right)\ge 0",
    "Δε_rel [J/kg] yüzeye göre bağıl enerji kaybı; dönen yüzeyde inertial enerji farklı olabilir", "Anlık çarpışma; yüzey kütlesi sonsuz (hızı değişmez); e_n≤1.", "simulate._bounce_update (relative_energy_loss_per_mass)")
add(C10, "B06", "Sekme sonrası hız", "Post-bounce velocity",
    r"\vec v^+=\vec v_{\rm rel}^++\vec u=(v_n^+\hat n+\vec v_t^+)+\vec u,\qquad \vec r^+=\vec r_{\rm yuzey}",
    "u yüzey hızı; + sonrası; r_yuzey izdüşüm noktası", "Anlık çarpışma; topun yüzeye gömülmediği varsayımı; konum korunur.", "simulate._bounce_update")
add(C10, "B07", "Küçük sekme yüksekliği (düz zemin yaklaşımı)", "Small bounce height (flat-ground approximation)",
    r"h_{\rm sekme}\approx\frac{(v_n^+)^2}{2g},\qquad \Delta t_{\rm sekme}\approx\frac{2v_n^+}{g}",
    "v_n^+ dışa doğru normal hız; g yerel çekim", "Düz zemin; sabit g; sürükleme yok; h≪R; düşey hareket baskın.", "—")

# ============================================================================
# 11. SAYISAL
# ============================================================================
C11 = "11-sayisal"
add(C11, "N01", "Birinci mertebe sistem", "First-order system",
    r"\vec y=\begin{pmatrix}\vec r\\ \vec v\end{pmatrix},\qquad \dot{\vec y}=\begin{pmatrix}\vec v\\ -\mu\vec r/r^3+\vec a_{\rm ek}(\vec r,\vec v,t)\end{pmatrix}",
    "y 6-boyutlu durum; a_ek: J2, sürükleme, itki", "Newton mekaniği; noktasal nesne; ek kuvvetler toplanabilir.", "simulate._run_dop853 (rhs)")
add(C11, "N02", "Klasik RK4", "Classical RK4",
    r"\vec y_{n+1}=\vec y_n+\frac{h}{6}(\vec k_1+2\vec k_2+2\vec k_3+\vec k_4),\quad \vec k_1=f(t_n,\vec y_n),\ \vec k_2=f(t_n+\tfrac h2,\vec y_n+\tfrac h2\vec k_1),\ \vec k_3=f(t_n+\tfrac h2,\vec y_n+\tfrac h2\vec k_2),\ \vec k_4=f(t_n+h,\vec y_n+h\vec k_3)",
    "h adım boyu; yerel hata O(h⁵), global O(h⁴)", "Sabit adım; düzgün f; sert problemlerde küçük h gerekir.", "simulate._rk4_step, _run_rk4")
add(C11, "N03", "DOP853 / RK45 (gömülü adaptif)", "DOP853 / RK45 (embedded adaptive)",
    r"\text{8(5,3) mertebe Dormand–Prince çifti};\quad \|\text{hata}\|\le \text{rtol}\|y\|+\text{atol};\quad h_{\rm yeni}=h\left(\frac{\text{tol}}{\text{err}}\right)^{1/(p+1)}",
    "rtol bağıl; atol mutlak tolerans; p yöntem mertebesi", "Adaptif adım; yumuşak çözümlerde verimli; olay tespiti ayrık kök bulma.", "simulate._run_dop853 (scipy solve_ivp DOP853)")
add(C11, "N04", "Velocity Verlet (semplektik)", "Velocity Verlet (symplectic)",
    r"\vec v_{n+1/2}=\vec v_n+\frac{h}{2}\vec a(\vec r_n,t_n),\quad \vec r_{n+1}=\vec r_n+h\vec v_{n+1/2},\quad \vec v_{n+1}=\vec v_{n+1/2}+\frac{h}{2}\vec a(\vec r_{n+1},t_{n+1})",
    "h; a(r,t) yalnızca konum ve zamana bağlı (H=T(p)+V(q))", "Semplektik; zaman-tersinir; uzun süreli enerji salınımı sınırlı; sürükleme/itki (hız-bağımlı) için doğrudan uygun değil.", "— (gelecek sürüm)")
add(C11, "N05", "Korunum tanılama ölçütleri", "Conservation diagnostics metrics",
    r"\delta_\varepsilon=\frac{\max_i|\varepsilon_i-\varepsilon_0|}{|\varepsilon_0|},\qquad \delta_h=\frac{\max_i\|\vec h_i-\vec h_0\|}{h_0},\qquad \delta_{h_z}=\frac{\max_i|h_{z,i}-h_{z,0}|}{|h_{z,0}|}",
    "ε [J/kg]; h [m²/s]; h_z [m²/s]", "Saf iki-cisim: δ_ε, δ_h küçük; J2: δ_ε, δ_hz küçük, δ_h büyür; sürükleme/itki: ε değişir.", "simulate._diagnostics")
add(C11, "N06", "Boyutsuzlaştırma", "Nondimensionalization",
    r"\tilde r=\frac{r}{R},\quad \tilde t=t\sqrt{\frac{\mu}{R^3}},\quad \tilde v=v\sqrt{\frac{R}{\mu}};\qquad \tilde{\ddot r}=-\frac{\tilde r}{\tilde r^3}+\dots",
    "R referans uzunluk; μ; boyutsuz değişkenler", "Sayısal kondisyon ve tolerans ölçekleme; aynı fizik.", "— (SI iç hesap; küçük cisimlerde dikkat)")

# ============================================================================
# 12. KÜÇÜK GEZEGENEKLER
# ============================================================================
C12 = "12-kucuk-gezegenler"
add(C12, "S01", "Küçük kürede yüzey çekimi (yoğunlukla)", "Surface gravity of a small sphere (by density)",
    r"g=\frac{4}{3}\pi G\rho R;\qquad v_{\rm esc}=\sqrt{\frac{8}{3}\pi G\rho}\,R;\qquad v_c=\sqrt{\frac{4}{3}\pi G\rho}\,R",
    "R [m]; ρ [kg/m³]; g [m/s²]", "Düzgün yoğunluklu küre; kendi kütleçekimi; malzeme dayanımı hesaba katılmaz.", "planet.Planet.from_parameters, presets")
add(C12, "S02", "Belirli g için gereken yoğunluk", "Density required for a given g",
    r"\rho=\frac{3g}{4\pi G R}",
    "g istenen yüzey çekimi; R [m]; ρ [kg/m³]", "Küre; düzgün yoğunluk; örn. R=1 m, g=9.80665 → ρ≈3.51×10¹⁰ kg/m³ (fiziksel olarak ulaşılamaz).", "verify.py kontrol 18")
add(C12, "S03", "Küçük cisimde dönme kırılması", "Rotational breakup of a small body",
    r"T_{\min}=\sqrt{\frac{3\pi}{G\rho}};\qquad \rho=3000\ \mathrm{kg/m^3}\Rightarrow T_{\min}\approx 2.4\ \mathrm{h}",
    "T_min [s]; ρ [kg/m³]; G", "Düzgün yoğunluklu, kendi kütleçekimiyle bağlı, akışkan/gevşek cisim; malzeme dayanımı ihmal.", "—")
add(C12, "S04", "Kütle–yarıçap–yoğunluk", "Mass–radius–density",
    r"M=\frac{4}{3}\pi\rho R^3\iff R=\left(\frac{3M}{4\pi\rho}\right)^{1/3}",
    "M [kg]; R [m]; ρ [kg/m³]", "Küre; ortalama yoğunluk; gerçek gezegenlerde ρ kütle/kompozisyona bağlı değişir.", "planet.Planet.from_parameters")
add(C12, "S05", "Hidrostatik denge için kütleçekim basıncı (merkez, kaba)", "Central gravitational pressure (rough)",
    r"P_c\sim \frac{3GM^2}{8\pi R^4}\quad(\text{düzgün yoğunluk mertebesi});\qquad \text{yuvarlaklaşma: } P_c\gtrsim \sigma_{\rm akma}",
    "P_c [Pa]; σ_akma malzeme akma dayanımı [Pa]", "Mertebe tahmini; hidrostatik denge; sıcaklık/basınç ilişkisi hesaba katılmaz.", "—")
add(C12, "S06", "Roche limiti (kısa)", "Roche limit (brief)",
    r"d_{\rm Roche}\approx 2.44\,R_{\rm ana}\left(\frac{\rho_{\rm ana}}{\rho_{\rm uydu}}\right)^{1/3}\quad(\text{sıvı uydu; dairesel})",
    "R_ana ana cisim yarıçapı; ρ yoğunluklar; d merkezler arası uzaklık", "Sıvı/gevşek uydu; dairesel yörünge; katı uydu daha yakında durabilir.", "—")

# ============================================================================
# 13. YARDIMCI / DÖNÜŞÜM
# ============================================================================
C13 = "13-donusumler"
add(C13, "U01", "Dünya katı birimleri", "Earth-multiple units",
    r"\tilde R=R/R_\oplus,\quad \tilde M=M/M_\oplus,\quad \tilde g=g/g_\oplus,\quad \tilde v=v/\sqrt{g_\oplus R_\oplus};\qquad R_\oplus=6371.0\ \mathrm{km},\ g_\oplus=GM_\oplus/R_\oplus^2\approx 9.8203\ \mathrm{m/s^2}",
    "R⊕ ortalama yarıçap; g⊕ ortalama yüzey çekimi (GM/R²); 1 km/s=1000 m/s", "Dünya referansı; IERS 2010/WGS 84 GM⊕=3.986004418e14 m³/s² (IAU 2015 nominal yuvarlanmış 3.986004e14); G CODATA 2022.", "constants.earth_radii, earth_gravities")
add(C13, "U02", "Açı ve zaman dönüşümleri", "Angle and time conversions",
    r"1^\circ=\pi/180\ \mathrm{rad};\quad 1\ \mathrm{gün}=86400\ \mathrm{s};\quad \omega=\frac{2\pi}{T_{\rm rot}}",
    "T_rot [s] yıldızıl dönme periyodu; ω [rad/s]", "Tanım; dönme periyodu ile açısal hız.", "constants.rotation_rate_from_period")
add(C13, "U03", "Yörünge hızı ↔ periyot (dairesel)", "Orbital speed ↔ period (circular)",
    r"v_c=\frac{2\pi r}{T}=\sqrt{\frac{\mu}{r}},\qquad T=2\pi\sqrt{\frac{r^3}{\mu}}",
    "r [m]; T [s]; μ", "Dairesel yörünge; iki-cisim.", "elements.kepler_period, constants.circular_speed_point")


def build_tables():
    cats_tr = {
        "01-gravitasyon": "1. Gravitasyon temelleri",
        "02-iki-cisim": "2. İki-cisim problemi ve konikler",
        "03-kepler": "3. Kepler yasaları, anomaliler ve elemanlar",
        "04-firlatma": "4. Fırlatma geometrisi ve Newton'ın topu",
        "05-kacis-soi": "5. Kaçış, hiperbolik yörünge ve etki küresi",
        "06-donen-gezegen": "6. Dönen gezegen ve dönen çerçeve",
        "07-basiklik-j2": "7. Basıklık (oblateness) ve J2",
        "08-atmosfer": "8. Atmosfer ve sürükleme",
        "09-itti": "9. İtki, roket denklemi ve Oberth etkisi",
        "10-carpisma": "10. Çarpışma ve sekme",
        "11-sayisal": "11. Sayısal yöntemler ve doğrulama",
        "12-kucuk-gezegenler": "12. Küçük gezegenler ve ölçek",
        "13-donusumler": "13. Birim ve yardımcı dönüşümler",
    }
    cats_en = {
        "01-gravitasyon": "1. Gravitation fundamentals",
        "02-iki-cisim": "2. Two-body problem and conics",
        "03-kepler": "3. Kepler's laws, anomalies and elements",
        "04-firlatma": "4. Launch geometry and Newton's cannonball",
        "05-kacis-soi": "5. Escape, hyperbolic orbits and sphere of influence",
        "06-donen-gezegen": "6. Rotating planet and rotating frame",
        "07-basiklik-j2": "7. Oblateness and J2",
        "08-atmosfer": "8. Atmosphere and drag",
        "09-itti": "9. Thrust, rocket equation and Oberth effect",
        "10-carpisma": "10. Collision and bounce",
        "11-sayisal": "11. Numerical methods and validation",
        "12-kucuk-gezegenler": "12. Small planets and scale",
        "13-donusumler": "13. Units and helper conversions",
    }
    for lang, cats, title, cols in [
        ("tr", cats_tr, "# Formül Kayıtları / Formül Referansı (TR)", ["ID", "Formül", "LaTeX", "Değişkenler / Varsayımlar", "Kod"]),
        ("en", cats_en, "# Formula Registry / Formula Reference (EN)", ["ID", "Formula", "LaTeX", "Variables / Assumptions", "Code"]),
    ]:
        lines = [title, "", "Bu dosya `formuller/formul_kayitlari.py` içindeki kayıtlardan otomatik üretilir. Toplam **%d** formül." % len(F), ""]
        current = None
        for f in F:
            if f["category"] != current:
                current = f["category"]
                lines += ["", f"## {cats[current]}", "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
            name = f["name_tr"] if lang == "tr" else f["name_en"]
            var = f["variables"] if lang == "tr" else f["variables"]
            # İngilizce tabloda assumptions aynı kalır (teknik notlar TR); bu bilinçli
            lines.append(f"| {f['id']} | {name} | `{f['latex']}` | {var} | {f['code']} |")
        lines.append("")
        with open(os.path.join(os.path.dirname(__file__), f"formul-tablosu-{lang}.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
    with open(os.path.join(os.path.dirname(__file__), "formuller.json"), "w", encoding="utf-8") as fh:
        json.dump({"count": len(F), "formulas": F}, fh, ensure_ascii=False, indent=2)
    print(f"Toplam {len(F)} formül; formuller.json ve Markdown tabloları yazıldı.")


if __name__ == "__main__":
    build_tables()
