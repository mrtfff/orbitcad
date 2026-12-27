# 05 — Sayısal Yöntemler, Olay Tespiti ve Doğrulama

> **Kapsam:** Saf iki-cisim dışındaki her senaryoda (J2, atmosfer, itki, sekme) hareket denklemi kapalı formda çözülemez; sayısal entegrasyon ve olay tespiti gerekir. Bu bölüm kullanılan yöntemleri, toleransları, doğrulama protokolünü ve ölçülen sonuçları anlatır.
>
> **İlgili dosyalar:** `arastirma/11-sayisal-yontemler-dogrulama.md` (araştırma notu), `arac/orbit_tool/simulate.py`, `verify.py`, `arac/tests/`, `arac/cikti/dogrulama-raporu.md`; formül kayıtları `N01–N06`.

## 5.1 Hareket denklemi ve durum vektörü

Birinci mertebe sistem:

$$\vec y=\begin{pmatrix}\vec r\\ \vec v\end{pmatrix},\qquad \dot{\vec y}=\begin{pmatrix}\vec v\\ -\dfrac{\mu\vec r}{r^3}+\vec a_{J_2}+\vec a_D+\vec a_T\end{pmatrix}.$$

- $\vec a_{J_2}$: oblate + J2 açıksa (01. bölüm).
- $\vec a_D$: üstel atmosfer açıksa, $\vec v_{\rm rel}=\vec v-\vec\Omega\times\vec r$ ile sürükleme.
- $\vec a_T$: sürekli itkide $\frac{F}{m(t)}\hat u$; impuls t=0'da hıza eklenir.
- Kütle sürekli itkide $m(t)=m_0-\dot m t$; yakıt bitince $m=m_{\rm dry}$ ve itki sıfır. Durum 6-boyutlu kalır (kütle zamana bağlı analitik).

## 5.2 Kullanılan yöntemler

### 5.2.1 Klasik RK4 (`method="rk4"`)

$$\vec k_1=f(t_n,\vec y_n),\quad \vec k_2=f(t_n+\tfrac h2,\vec y_n+\tfrac h2\vec k_1),\quad \vec k_3=f(t_n+\tfrac h2,\vec y_n+\tfrac h2\vec k_2),\quad \vec k_4=f(t_n+h,\vec y_n+h\vec k_3),$$
$$\vec y_{n+1}=\vec y_n+\frac h6(\vec k_1+2\vec k_2+2\vec k_3+\vec k_4).$$

Yerel hata $O(h^5)$, global $O(h^4)$; $h$ yarıya inince hata ~16 kat azalır. Sabit adım; olay anları ikiye bölme (bisection) ile bulunur. Otomatik adım: `rk4_dt` verilmezse $h=\min(10\ \mathrm{s},\ T_{\rm orb}/400,\ t_{\rm end}/4000)$ (en az $10^{-6}$ s); 2 milyon adım sınırı vardır. **Kullanım:** yöntem karşılaştırması, yakınsama testi, eğitim amaçlı şeffaflık. Varsayılan değildir.

### 5.2.2 DOP853 (`method="dop853"`, varsayılan)

SciPy `solve_ivp` içindeki 8(5,3) mertebeli Dormand–Prince gömülü çifti. Gömülü düşük mertebeli çözümle hata tahmini yapılır; adım, $\|hata\|\le \mathrm{rtol}\|y\|+\mathrm{atol}$ koşulunu sağlayacak şekilde adaptif ayarlanır. Varsayılanlar: `rtol=1e-11`, konum için `atol=1e-5 m`, hız için `atol=1e-8 m/s`. Uzun yörüngelerde `rtol=1e-12` önerilir. DOP853; yüksek mertebe, düşük hata, olay tespiti ve yoğun çıktı (dense output) sağlar; tüm örneklerde kullanılan yöntemdir.

### 5.2.3 Analitik Kepler (`method="kepler"`)

Yalnızca saf iki-cisimde (J2 kapalı, atmosfer kapalı, sürekli itki yok; impuls serbest) geçerlidir. Eliptik, parabolik, hiperbolik için kapalı formüller (02. bölüm) kullanılır; çarpışma, yörünge–yüzey kesişimi taranarak ikiye bölmeyle bulunur. Sekme analitik modda desteklenmez. Hızlıdır ve referans çözümdür.

### 5.2.4 `method="all"`

Aynı başlangıç koşulları için DOP853 + RK4 + (mümkünse) analitik Kepler çalıştırılır; ortak zaman ızgarasında konum/hız farkları raporlanır. Pertürbasyon varsa analitik karşılaştırma "atlandı — pertürbasyon aktif" mesajıyla skip edilir. Bu, kullanıcının "birbirlerini doğrulayabilmeleri" isteğini karşılar.

### 5.2.5 Semplektik yöntemler (literatür; bu araçta uygulanmadı)

Saf Hamiltonian sistemlerde (H=T(p)+V(q)) velocity Verlet:

$$\vec v_{n+1/2}=\vec v_n+\frac h2\vec a(\vec r_n),\quad \vec r_{n+1}=\vec r_n+h\vec v_{n+1/2},\quad \vec v_{n+1}=\vec v_{n+1/2}+\frac h2\vec a(\vec r_{n+1}).$$

Zaman-tersinir ve semplektiktir; enerji hatası sınırlı salınır ve uzun süreli yörüngelerde faz hatası daha iyi davranır. Sürükleme ve itki gibi hız-bağımlı kuvvetlerde standart form doğrudan uygulanamaz; J2 eklenebilir. Gelecek sürümde uzun süreli J2 entegrasyonu için opsiyon olarak düşünülmüştür.

## 5.3 Ölçekleme ve tolerans seçimi

- İç hesap SI'dır. Çok küçük gezengeneklerde (R ~ 1 km, $\mu\sim10^3$ m³/s²) konum $10^3$ m, hız ~1 m/s mertebesine iner; `atol` değerleri büyük kalırsa DOP853 gereğinden fazla adım atabilir veya hata yönetimi bozulabilir. Bu durumda `rtol/atol` düşürülmeli veya boyutsuzlaştırma yapılmalıdır ($\tilde r=r/R$, $\tilde t=t\sqrt{\mu/R^3}$, $\tilde v=v\sqrt{R/\mu}$).
- DOP853'te $y$ bileşenleri farklı ölçeklerde olduğundan `atol` vektör olarak verilir: `[atol_pos]*3 + [atol_vel]*3`.
- Uzun süreli (onlarca tur) entegrasyonda faz hatası $\propto t$ büyür; `rtol=1e-11` ile 20 tur LEO'da faz hatası 0.73 mm, enerji sapması $3.0\times10^{-11}$ ölçüldü.
- Atmosfer gibi sert (stiff) bölgelerde DOP853 adımı kendiliğinden küçültür; `max_step` sınırsızdır. Çok yoğun sürüklenmede adım sayısı artabilir. RK4'te otomatik adım, atmosfer açıksa sürükleme zaman ölçeği $\tau_D=2\beta/(\rho v_{\rm rel})$ dikkate alınarak $\le\tau_D/10$ ile sınırlanır; buna rağmen yoğun atmosferde `all` modundaki RK4 karşılaştırması bozulabilir, bu durumda `dop853` kullanılmalıdır (araştırma notu 08 → Python notları).

## 5.4 Olay tespiti

Her olay bir $g(t,\vec y)=0$ fonksiyonudur; DOP853 işaret değişimini yakalayıp kökü hassasça bulur (Brent yöntemi). Yön kısıtı (`direction=±1`) ve sonlandırma (`terminal`) kullanılır.

| Olay | Fonksiyon | Yön | Terminal | Not |
|---|---|---|---|---|
| Yüzeye çarpma | `clearance = planet.altitude(r) − r_top` | −1 (azalan) | evet | `planet.altitude` kürede $\lvert r\rvert-R$; oblate'te radyal yüzey farkı; `r_top` top yarıçapı. Başlangıçta 1 µm ofset (`_CLEARANCE_EPS`) ile t=0 sahte kökü önlenir. |
| Enerji eşiği | $\varepsilon(\vec r,\vec v)$ (J2 dahil) | +1 (bağlıdan bağsıza) | hayır | Başlangıçta $\varepsilon\ge0$ ise `t=0` atanır. |
| SOI geçişi | $\lvert\vec r\rvert-r_{\rm SOI}$ | +1 | hayır | `soi_radius` tanımlıysa. |
| Durdurma yarıçapı | $r_{\rm stop}-\lvert\vec r\rvert$ | −1 | evet | Bağlı olmayan yörüngede otomatik; veya kullanıcı `stop_radius`. |
| Yakıt bitişi | — | — | — | Kütle ve itki zamana bağlı analitik; `burn_duration()` ile hesaplanır. |

**Sekme döngüsü (DOP853):** Çarpışma terminal olayı ile durdurulur; çarpışma durumu `sol.y_events`'ten alınır. Yüzeye izdüşürülür, 《impuls + Coulomb sürtünme》 güncellemesi yapılır. Dinlenme eşiği (`rest_tolerance=0.05 m/s`, normal hız) altındaysa veya `e_n=0` ise durur; değilse konum dışa doğru 1 µm itilir ve entegrasyon aynı $t$'den yeniden başlar. En fazla `max_bounces=50`.

**Sekme güncellemesi:**

$$\vec u=\vec\Omega\times\vec r,\quad \vec v_{\rm rel}=\vec v-\vec u,\quad v_n=\vec v_{\rm rel}\cdot\hat n,\quad \vec v_t=\vec v_{\rm rel}-v_n\hat n,$$
$$J_n=-(1+e_n)v_n,\quad v_n^+=-e_nv_n,\quad J_t=\min(|\vec v_t|,\mu_fJ_n),\quad \vec v_t^+=\vec v_t\left(1-\frac{J_t}{|\vec v_t|}\right),$$
$$\vec v^+=v_n^+\hat n+\vec v_t^++\vec u.$$

Bu model topun dönüşünü (spin) içermez; normal yönde enerji kaybı $\frac12(1-e_n^2)v_n^2$ ve sürtünme kaybı $\frac12(|\vec v_t|^2-|\vec v_t^+|^2)$'dir. Dönen gezegende yüzey hızı $\vec u$ hesaba katıldığı için inertial enerji değişimi yüzeye göre kayıptan farklı olabilir.

## 5.5 Korunum tanılama ölçütleri

Simülasyon örnekleri üzerinden:

$$\delta_\varepsilon=\frac{\max_i|\varepsilon_i-\varepsilon_0|}{|\varepsilon_0|},\qquad \delta_h=\frac{\max_i\|\vec h_i-\vec h_0\|}{h_0},\qquad \delta_{h_z}=\frac{\max_i|h_{z,i}-h_{z,0}|}{|h_{z,0}|}.$$

| Model | $\delta_\varepsilon$ | $\delta_h$ | $\delta_{h_z}$ | Beklenti |
|---|---|---|---|---|
| Saf iki-cisim | küçük | küçük | küçük | $\varepsilon$, $\vec h$ vektörü sabit |
| J2 (statik, eksenel simetrik) | küçük | **büyür** | küçük | $\varepsilon$ ve $h_z$ korunur; $\vec h$ yönü presesyon yapar |
| Atmosfer sürüklemesi | değişir (azalır) | değişir | değişir | enerji ve açısal momentum kaybı |
| Sürekli itki | artar | değişir | değişir | iş yapılır; kütle azalır |
| Sekme | sıçrar (azalır) | sıçrar | değişir | çarpışmada impuls |

`diagnostics` alanı bu sapmaları, başlangıç/son enerji ve $h$ değerlerini, uygulanan modele göre "korunan nicelikler" notunu raporlar.

## 5.6 Doğrulama protokolü ve sonuçları

`python3 arac/hesapla.py verify` → 19 kontrol, **19/19 PASS** (≈1.8 s). Özet tablo (tam ölçümler `arac/cikti/dogrulama-raporu.md`):

| # | Kontrol | Ölçülen / sonuç |
|---|---|---|
| 01 | Dünya temel büyüklükler | $g=9.82025$ m/s², $v_c=7.9098$ km/s, $v_{\rm esc}=11.1862$ km/s, $\rho=5513.4$ kg/m³ |
| 02 | Bağlantılı parametre dönüşümleri | maks rel. hata $1.8\times10^{-15}$ |
| 03 | Durum ↔ eleman round-trip | eliptik/dairesel/hiperbolik $\le3.3\times10^{-15}$ |
| 04 | Dairesel yörünge DOP853 vs Kepler (5 tur) | konum $7.2\times10^{-5}$ m, hız $7.9\times10^{-8}$ m/s, $\delta_\varepsilon=2.4\times10^{-12}$ |
| 05 | Parabolik/hiperbolik analitik–sayısal | konum $<0.02$ m (4000 s); $v_\infty$ hatası $<10^{-6}$ m/s |
| 06 | RK4 4. mertebe yakınsama | hata oranı 17.7 (teorik 16) |
| 07 | Dönen gezegen: $u$, eğim, doğu/batı | $u=465.098$ m/s; $i=45^\circ$ (lat 45°, az 90°); doğu/batı farkı $2u$ |
| 08 | Yatay fırlatma sınıflandırması | 0.9$v_c$ çarpar; $v_c$ dairesel; 1.1$v_c$ elips; $v_{\rm esc}$ parabol; 1.1$v_{\rm esc}$ hiperbol |
| 09 | DOP853 20 tur LEO | faz hatası $0.73$ mm; $\delta_\varepsilon=3.0\times10^{-11}$ |
| 10 | J2 düğüm presesyonu (i=51.6°, 400 km, 20 tur) | sayısal $-6.432^\circ$, teori $-6.417^\circ$, rel. hata %0.23; $\delta_\varepsilon=3.3\times10^{-11}$; $\delta_{h_z}=1.7\times10^{-11}$; $\delta_h=4.4\%$ |
| 11 | Etkin yüzey çekimi (Dünya) | ekvator 9.780284, kutup 9.832069 m/s² |
| 12 | Atmosfer sürüklemesi | enerji kaybı 54.6 kJ/kg (100 s, eğik atış); sürüklemeli hız daha düşük |
| 13 | İmpuls (1000 m/s prograde, LEO) | $a=9373.6$ km, $r_a=11976.2$ km, $r_p$ sabit; vis-viva hatası $<10^{-12}$ |
| 14 | Sürekli itki (F=10 N, Isp=300 s, 0.5 kg) | $\dot m=3.399\times10^{-3}$ kg/s, $t_b=147.1$ s, ideal $\Delta v=1192.9$ m/s, sayısal hız kazancı 1124.0 m/s |
| 15 | Sekme ($e_n=0.5$, 10 m) | 9 sekme, $v_n^+=-0.5v_n^-$ tam; durma |
| 16 | Enerji ve SOI çıkış tanımları ayrı | enerji $t=0$; SOI $t=5294$ s (SOI 4e7 m); durdurma 8e7 m'de $t=11922$ s |
| 17 | Hill/Laplace (Dünya) | Hill 1.4966e6 km; Laplace 9.2465e5 km |
| 18 | Küçük gezengenek | 1 km kaya $g=7.55\times10^{-4}$ m/s²; 1 m'de $g_\oplus$ için $\rho=3.51\times10^{10}$ kg/m³; 1000 km'de $\rho=3.51\times10^4$ kg/m³ |
| 19 | `all` modu | Kepler vs DOP853 $<10^{-2}$ m; RK4 vs DOP853 max ~2.1 m (otomatik dt) |

**pytest:** `arac/tests/` 26 test, tümü geçer (sabitler, elemanlar, Kepler, simülasyon, J2, itki, sekme, konfigürasyon, formül kayıt bütünlüğü).

## 5.7 Doğrulama felsefesi ve kabul ölçütleri

1. **Analitik referans:** Mümkün olan her yerde (saf iki-cisim) DOP853 ve RK4, kapalı form Kepler çözümüne karşı ölçülür.
2. **Yakınsama:** RK4'te $h$ yarıya indirilince hatanın ~16 kat azalması, kodun doğru mertebede olduğunu doğrular.
3. **Korunum:** Enerji ve açısal momentum sapmaları beklenen model davranışıyla uyumlu olmalı (J2'de $h_z$ korunur, $\vec h$ korunmaz).
4. **Fiziksel limitler:** J2 presesyonu seküler formülle; yüzey çekimi bilinen NASA değerleriyle; roket denklemi Tsiolkovsky ile; sekme impulsu tanımla karşılaştırılır.
5. **Bağımsız yöntem:** DOP853, RK4 ve Kepler'in aynı senaryoda örtüşmesi (tolerans dahilinde) beklenir.

**Kabul eşikleri (öneri):** saf iki-cisim 1 turda DOP853–Kepler konum farkı $<1$ mm; 20 turda faz hatası $<1$ m; enerji rel. sapma $<10^{-9}$; J2 presesyonu rel. hata $<\%5$; RK4 yakınsama oranı $12$–$20$.

## 5.8 Sınırlar ve öneriler

- **Çok turlu + güçlü J2:** 100+ tur için `rtol=1e-12` ve daha küçük `atol` gerekir; semplektik yöntem daha verimli olabilir.
- **Yakın geçiş (düşük periapsis):** Yörünge hızı ve ivme tepe yapar; DOP853 adımı küçültür; çok düşük periapsis + J2'de `max_step` sınırlaması düşünülebilir.
- **Atmosfer:** Üstel model tek katmanlıdır; gerçek US Standard Atmosphere değildir. Sürükleme katsayısı sabit alınır; Mach/Re bağımlılığı yoktur. Sert sürüklemede DOP853 yavaşlarsa `max_step` veya daha küçük `rtol` yerine önce fiziksel tutarlılık kontrol edilmelidir.
- **Sekme:** Spin yoktur; yüzey düzlemsel değil elipsoittir; ofset yüzey yaklaşıktır. Çok küçük sekmelerde `rest_tolerance` sayısal gürültüyü keser.
- **Radyal yörünge:** Analitik Kepler yoktur; `all` modunda Kepler karşılaştırması atlanır; sayısal entegrasyon kullanılır.
- **Teğet (grazing) çarpışmalar:** Olay tespiti işaret değişimi arar; yörünge yüzeyin yalnızca birkaç metre altına dalıp hemen çıkıyorsa iki örnek arasında işaret değişimi görülmeyebilir (R11 notu: periapsis yüzeyin 5 m altına dalan bir elipste bile olay kaçırılabilir). Çok sığ sıyıran senaryolarda `max_step` küçültülmeli (`SimulationConfig.max_step`, JSON `max_step_s`, CLI `--max-step-s`; öneri $T/50$–$T/200$), `duration/revolutions` artırılmalı veya yörünge parametreleri (`rp` ve yüzey karşılaştırması) ayrıca kontrol edilmelidir. Aracımız `periapsis_clearance` ve `orbit_clears_surface` ön-kontrollerini de raporlar.
- **Yakınsama raporlaması:** Sayısal sonuçlar her zaman `diagnostics` ve (varsa) `comparisons` ile birlikte okunmalıdır.

## 5.9 Kaynaklar (seçme)

- E. Hairer, C. Lubich, G. Wanner, *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations*, 2. baskı, Springer, 2006.
- E. Hairer, S. P. Nørsett, G. Wanner, *Solving Ordinary Differential Equations I: Nonstiff Problems*, 2. baskı, Springer, 1993.
- W. H. Press et al., *Numerical Recipes: The Art of Scientific Computing*, 3. baskı, Cambridge University Press, 2007.
- SciPy, `scipy.integrate.solve_ivp` belgeleri — https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, 2013 (sayısal yörünge yayılımı bölümleri).
- Ayrıntılı kaynakça ve türetmeler: `arastirma/11-sayisal-yontemler-dogrulama.md`.
