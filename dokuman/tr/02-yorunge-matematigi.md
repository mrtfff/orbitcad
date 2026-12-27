# 02 — İki-Cisim Problemi, Kepler Hareketi ve Yörünge Elemanları

> **Kapsam:** Gezegen etrafında atılan bir nesnenin (topun) vakumdaki hareketi. Varsayım: saf iki-cisim Newton mekaniği (gezegen + top), noktasal kütleler, küresel gezegen, ışık hızı sonsuz. J2, atmosfer, itki, sekme ve üçüncü cisimler bu bölümde yoktur; onlar 04 ve 05. bölümlerdedir.
>
> **İlgili dosyalar:** Araştırma notları `arastirma/02-iki-cisim-yorunge-denkligi.md`, `arastirma/03-kepler-elemanlari-zaman.md`; formül kayıtları `formuller/formuller.json` (`T01–T13`, `K01–K12`); kod `arac/orbit_tool/elements.py`, `kepler.py`.

## 2.1 İki-cisim hareket denklemi

Kütleleri $m_1$ (gezegen, kütle merkezi $\vec R_1$) ve $m_2$ (top, $\vec R_2$) olan iki cismin birbirine uyguladığı çekim kuvveti:

$$\vec F_{12}=-G\frac{m_1m_2}{|\vec R_2-\vec R_1|^3}(\vec R_2-\vec R_1),\qquad \vec F_{21}=-\vec F_{12}.$$

Newton'un ikinci yasasından ($\ddot{\vec R}_1=\vec F_{12}/m_1$, $\ddot{\vec R}_2=\vec F_{21}/m_2$), bağıl konum $\vec r=\vec R_2-\vec R_1$ için:

$$\boxed{\ddot{\vec r}=-\frac{\mu}{r^3}\vec r},\qquad \mu=G(m_1+m_2),\qquad r=|\vec r|.$$

- Kütle merkezi çerçevesinde $\vec R_1=-(m_2/m_{12})\vec r$, $\vec R_2=(m_1/m_{12})\vec r$, $m_{12}=m_1+m_2$.
- İndirgenmiş kütle $m_{\rm red}=m_1m_2/(m_1+m_2)$; iki-cisim problemi, indirgenmiş kütleli tek bir cismin sabit merkez etrafındaki hareketine indirgenir.
- Gezegen etrafındaki bir top için $m_2\ll m_1$ olduğundan $\mu\approx Gm_1=GM_{\rm gezegen}$; pratikte hata $m_2/m_1$ mercedir. (Dünya + 1 kg top için $10^{-24}$.)
- Tek istisna: top kütlesi gezegeninkine yakınsa (ör. iki gezengenek) $\mu=G(m_1+m_2)$ kullanılmalı; aracımızda `Planet.mu = G*M_gezegen` alınır, top kütlesi yalnızca sürükleme/itki hesabında kullanılır.

### 2.1.1 Hareket integralleri

Merkezî kuvvet olduğu için $\vec r\times\ddot{\vec r}=0$; bu iki korunum yasası verir:

1. **Özgül açısal momentum** (sabit vektör):
$$\vec h=\vec r\times\vec v,\qquad \dot{\vec h}=\vec r\times\ddot{\vec r}=0,\qquad h=|\vec h|=r v\cos\gamma.$$
Burada $\gamma$ hızın yerel yatayla yaptığı açıdır (uçuş yolu açısı). $\vec h$'nin sabit yönü yörünge düzlemini belirler. Alan hızı sabittir: $dA/dt=h/2$ (Kepler'in ikinci yasası).

2. **Özgül mekanik enerji** (skaler sabit):
$$\varepsilon=\frac{v^2}{2}+\Phi(r)=\frac{v^2}{2}-\frac{\mu}{r},\qquad \dot\varepsilon=\vec v\cdot\left(\ddot{\vec r}+\frac{\mu\vec r}{r^3}\right)=0.$$
Kütleçekimi korunumlu olduğundan enerji sabittir; toplam enerji $E=m_2\varepsilon$'dir.

3. **Laplace–Runge–Lenz (eksantriklik) vektörü** (sabit vektör):
$$\vec e=\frac{\vec v\times\vec h}{\mu}-\frac{\vec r}{r},\qquad \frac{d\vec e}{dt}=0.$$
$\vec e$ periapsise (en yakın noktaya) doğru bakar; büyüklüğü $e$ yörünge tipini belirler. Türetimi: $\vec h$ sabit olduğundan $\vec v\times\vec h=\vec v\times(\vec r\times\vec v)=v^2\vec r-(\vec r\cdot\vec v)\vec v$; türev alınıp $\ddot{\vec r}=-\mu\vec r/r^3$ kullanıldığında sıfır çıkar.

**Enerji–eksantriklik bağıntısı.** $\vec e$'nin tanımından ve $\vec v\times\vec h$ açılımından:

$$e^2=1+\frac{2\varepsilon h^2}{\mu^2},\qquad \varepsilon=\frac{\mu}{2h^2}(e^2-1).$$

Sonuç: $\varepsilon<0\Rightarrow e<1$ (bağlı, elips/daire); $\varepsilon=0\Rightarrow e=1$ (parabol); $\varepsilon>0\Rightarrow e>1$ (hiperbol). $\varepsilon$ ve $\vec h$'nin sabitliği yörüngeyi tamamen belirler (6 başlangıç koşuluna karşılık 6 integral: $\varepsilon$, $\vec h$ (3), $\vec e$ (3) ama aralarında 2 bağıntı vardır → 5 bağımsız + zaman başlangıcı).

## 2.2 Konik yörünge denkleminin türetilmesi

Kutupsal koordinatlarda $\vec r=r\hat r$; $\vec v=\dot r\hat r+r\dot\nu\hat\theta$; $h=r^2\dot\nu$. Binet dönüşümü $u=1/r$ ile:

$$\frac{d^2u}{d\nu^2}+u=\frac{\mu}{h^2}.$$

Genel çözüm $u=(\mu/h^2)(1+e\cos(\nu-\omega))$; periapsisi $\nu=0$ seçersek:

$$\boxed{r(\nu)=\frac{p}{1+e\cos\nu}},\qquad \boxed{p=\frac{h^2}{\mu}}=a(1-e^2).$$

$p$'ye **yarı-latus rektum (semi-latus rectum)** denir. $r(\nu)$ bir koniğin odak-merkezli kutupsal denklemidir: $e=0$ daire, $0<e<1$ elips, $e=1$ parabol, $e>1$ hiperbol. Apsis yarıçapları ($\nu=0,\pi$):

$$r_p=\frac{p}{1+e},\qquad r_a=\frac{p}{1-e}\ (e<1),$$

ve elips için $a=(r_p+r_a)/2$, $b=a\sqrt{1-e^2}$, $c=ae$; $p=a(1-e^2)=b^2/a$.

**Vis-viva (canlılık) denklemi.** $a=-\mu/(2\varepsilon)$ (eliptikte $a>0$; hiperbolde $a<0$) ve $p=h^2/\mu$ kullanılırsa:

$$\boxed{v^2=\mu\left(\frac{2}{r}-\frac{1}{a}\right)},\qquad \text{parabolde } v^2=\frac{2\mu}{r}.$$

**Hız bileşenleri ve uçuş yolu açısı.** $\vec v=\dot r\hat r+(h/r)\hat\theta$ ve $\dot r=(dr/d\nu)\dot\nu=(dr/d\nu)h/r^2$:

$$v_r=\frac{\mu}{h}e\sin\nu,\qquad v_t=\frac{\mu}{h}(1+e\cos\nu),\qquad \tan\gamma=\frac{v_r}{v_t}=\frac{e\sin\nu}{1+e\cos\nu}.$$

Not: $\gamma>0$ dışa (radyal hız pozitif), $\gamma<0$ içe doğru; tam yatayda $\gamma=0$, dikeyde $\gamma=\pm90^\circ$. Aracımızda `elements.orbit_elements` uçuş yolu açısını $\gamma=\operatorname{atan2}(v_r,v_t)$ ile verir.

**Yörünge sınıflandırması (özet):**

| Koşul | $e$ | $\varepsilon$ | $a$ | Periyot | $r_p$ | $r_a$ |
|---|---|---|---|---|---|---|
| Dairesel | $0$ | $-\mu/(2r)$ | $r$ | $2\pi\sqrt{r^3/\mu}$ | $r$ | $r$ |
| Eliptik | $0<e<1$ | $<0$ | $>0$ | $2\pi\sqrt{a^3/\mu}$ | $p/(1+e)$ | $p/(1-e)$ |
| Parabolik | $1$ | $0$ | $\infty$ | yok | $p/2$ | yok |
| Hiperbolik | $>1$ | $>0$ | $<0$ | yok | $p/(1+e)$ | yok |
| Radyal ($h=0$) | — | işarete göre | — | yok | $0$ | — |

## 2.3 Durum vektöründen yörünge elemanları

Verilen $\vec r_0,\vec v_0$ ve $\mu$ için (`elements.orbit_elements`):

$$\varepsilon=\frac{v_0^2}{2}-\frac{\mu}{r_0},\quad \vec h=\vec r_0\times\vec v_0,\quad h=|\vec h|,\quad \vec e=\frac{\vec v_0\times\vec h}{\mu}-\frac{\vec r_0}{r_0},\quad e=|\vec e|,$$
$$p=\frac{h^2}{\mu},\quad a=\frac{p}{1-e^2}=-\frac{\mu}{2\varepsilon}\ (\varepsilon\ne0),\quad r_p=\frac{p}{1+e},\quad r_a=\frac{p}{1-e}\ (e<1).$$

**Açısal elemanlar (3B).** $\hat z=(0,0,1)$, düğüm çizgisi $\vec n=\hat z\times\vec h$:

$$i=\arccos\frac{h_z}{h},\qquad \Omega=\operatorname{atan2}(n_y,n_x),$$
$$\omega=\operatorname{atan2}\!\left(\frac{(\hat n\times\hat e)\cdot\hat h}{e},\ \hat n\cdot\hat e\right)\quad(e>0),\qquad \nu=\operatorname{atan2}\!\left(\frac{(\hat e\times\hat r)\cdot\hat h}{e},\ \hat e\cdot\hat r\right).$$

Tekil durumlar: $e\approx0$ → $\omega,\nu$ tanımsız (sadece $\omega+\nu$ anlamlı; araç $\hat e=\hat r$ alır, $\nu=0$); $i\approx0$ → düğüm çizgisi tanımsız ($\Omega=0$); $h\approx0$ (tam radyal atış) → $\vec h$ ve konik tanımı çöker, ayrı "radyal" sınıfı kullanılır.

**Ters yön — elemanlardan durum.** Perifokal çerçevede:

$$\vec r_{\rm pf}=\frac{p}{1+e\cos\nu}\begin{pmatrix}\cos\nu\\\sin\nu\\0\end{pmatrix},\qquad \vec v_{\rm pf}=\sqrt{\frac{\mu}{p}}\begin{pmatrix}-\sin\nu\\ e+\cos\nu\\0\end{pmatrix},$$

ve inertial çerçeveye $R_3(\Omega)R_1(i)R_3(\omega)$ dönüşümüyle geçilir (`elements.state_from_elements`). Hiperbolde $a<0$ verilir; $p=a(1-e^2)>0$ çıkar.

**Doğrulama (round-trip):** `arac/orbit_tool/verify.py` kontrol 03'te eliptik, dairesel ve hiperbolik örneklerde eleman → durum → eleman geri dönüş hatası $<3.3\times10^{-15}$ bulunmuştur.

## 2.4 Kepler yasaları, anomaliler ve zaman çözümü

### 2.4.1 Kepler yasaları (iki-cisimden)

1. **Yörünge:** $r=p/(1+e\cos\nu)$ → elips (bağlı yörüngede) ve odak gezegen merkezindedir.
2. **Alanlar:** $dA/dt=h/2$ sabit → eşit zamanda eşit alan (merkezî kuvvetin doğrudan sonucu).
3. **Periyot:** elips için $T=2\pi\sqrt{a^3/\mu}$, yani $T^2\propto a^3$.

### 2.4.2 Ortalama hareket ve ortalama anomali

$$n=\sqrt{\frac{\mu}{a^3}},\qquad T=\frac{2\pi}{n},\qquad M(t)=M_0+n(t-t_0).$$

$M_0$, $t_0$ anındaki ortalama anomalidir; periapsis geçişinde $M=0$ (veya $2\pi k$).

### 2.4.3 Elips: eksantrik anomali $E$

$E$, elipsin çevrel çemberindeki açıdır: $x=a(\cos E-e)$, $y=a\sqrt{1-e^2}\sin E$. Bağıntılar:

$$\boxed{M=E-e\sin E}\qquad\text{(Kepler denklemi)},$$

$$r=a(1-e\cos E),\qquad \tan\frac{\nu}{2}=\sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2},\qquad \cos\nu=\frac{\cos E-e}{1-e\cos E},\qquad \sin\nu=\frac{\sqrt{1-e^2}\sin E}{1-e\cos E}.$$

Ters yön: $\cos E=(e+\cos\nu)/(1+e\cos\nu)$, $\sin E=\sqrt{1-e^2}\sin\nu/(1+e\cos\nu)$; $E_0=\operatorname{atan2}(\sqrt{1-e^2}\sin\nu_0,\ e+\cos\nu_0)$.

**Çözücü:** $f(E)=E-e\sin E-M=0$, $f'=1-e\cos E$. Newton adımı $E_{k+1}=E_k-f/f'$; başlangıç $E_0=M+e\sin M$ (küçük/orta $e$), yüksek $e$ için $E_0=M+0.85e\,\mathrm{sign}(\sin M)$. $M$ önce $[0,2\pi)$'e indirgenir. `solve_kepler_elliptic` toleransı $10^{-14}$; test edilen $e=0.999$, $M=5.9$ dahil tüm durumlarda hata $<10^{-11}$.

### 2.4.4 Hiperbol: hiperbolik anomali $H$

$e>1$, $a_{\rm abs}=-a=\mu/(2\varepsilon)=p/(e^2-1)>0$ için:

$$\boxed{M_h=e\sinh H-H},\qquad r=a_{\rm abs}(e\cosh H-1),$$

$$\tan\frac{\nu}{2}=\sqrt{\frac{e+1}{e-1}}\tanh\frac{H}{2},\qquad \cosh H=\frac{e+\cos\nu}{1+e\cos\nu}\quad (|\nu|<\nu_\infty),\qquad \sinh H=\frac{\sqrt{e^2-1}\sin\nu}{1+e\cos\nu}.$$

Daha güvenli kurulum: $\nu_0$'dan $H_0=2\operatorname{atanh}\!\left(\sqrt{\frac{e-1}{e+1}}\tan\frac{\nu_0}{2}\right)$, $M_{h0}=e\sinh H_0-H_0$, sonra $M_h=M_{h0}+n_h(t-t_0)$ with $n_h=\sqrt{\mu/a_{\rm abs}^3}$. Çözücü: $H_{k+1}=H_k-(e\sinh H_k-H_k-M_h)/(e\cosh H_k-1)$.

Asimptot gerçek anomalisi $\nu_\infty=\arccos(-1/e)$; toplam sapma açısı $\delta=2\arcsin(1/e)$ (iki-cisim saçılması; 05. bölüm).

### 2.4.5 Parabol: Barker denklemi

$e=1$, $p=2r_p$, $D=\tan(\nu/2)$:

$$\boxed{t-t_p=\frac{1}{2}\sqrt{\frac{p^3}{\mu}}\left(D+\frac{D^3}{3}\right)},\qquad r=\frac{p}{2}(1+D^2),\qquad \nu=2\arctan D.$$

$D+D^3/3=M_p$ kübik denklemi Newton ile çözülür ($D_0=\operatorname{cbrt}(3M_p)$); kapalı Cardano çözümü de vardır. `solve_barker` testi: tüm $M_p$ için hata $<10^{-12}$.

### 2.4.6 Konum ve hız (anomalilerden)

Perifokal birim vektörler $\hat e=\vec e/e$ (periapsis yönü), $\hat q=\hat h\times\hat e$ ($\hat e$'den 90° ileri). Her üç rejimde:

$$\vec r=r(\cos\nu\,\hat e+\sin\nu\,\hat q),\qquad \vec v=\frac{\mu}{h}\big(-\sin\nu\,\hat e+(e+\cos\nu)\,\hat q\big).$$

Elips için $r=a(1-e\cos E)$; hiperbol için $r=a_{\rm abs}(e\cosh H-1)$; parabol için $r=\frac p2(1+D^2)$. Bu, `kepler.propagate_kepler`'in kullandığı formdur. Lagrange $f,g$ fonksiyonları (evrensel değişken $\chi$) aynı dönüşümü tek formülasyonla verir; araştırma notu 03 §6.2'de ayrıntılıdır.

### 2.4.7 Çok turlu yörünge ve tekrar geçişler

Eliptik yörüngede $M(t)=M_0+n(t-t_0)$; $M$'yi $[0,2\pi)$'e indirgemek için

$$M_{\rm mod}=M-2\pi\left\lfloor\frac{M}{2\pi}\right\rfloor,\qquad N=\left\lfloor\frac{M-M_0}{2\pi}\right\rfloor\ \text{(tur sayısı)}.$$

- Periapsis geçişleri: $t_{p,k}=t_{p,0}+kT$, $k=0,1,2,\ldots$; $t_{p,0}=((2\pi-M_0)\bmod 2\pi)/n$ (ilk geçiş).
- Apoapsis geçişleri: $t_{a,k}=t_{a,0}+kT$, $t_{a,0}=((\pi-M_0)\bmod 2\pi)/n$.
- Aynı noktadan (aynı $\nu$) geçiş her $T$'de tekrarlanır; gezegen yüzeyi dönüyorsa yer izi (ground track) her turda kayar (06. bölüm).
- Aracımız `multi_revolution` alanında periyot, tahmini tur sayısı, ilk periapsis/apoapsis zamanı ve (en fazla 500) geçiş zamanını raporlar. Pertürbasyon (J2, sürükleme, itki) varsa bu değerler "osculating/approximately" olarak işaretlenir.

## 2.5 Sayısal örnekler (Dünya, ortalama yarıçap)

Parametreler: $R=6371.0$ km, $GM=3.986004418\times10^{14}$ m³/s², $g=GM/R^2=9.82025$ m/s², $\rho=5513.4$ kg/m³.

| Örnek | Girdi | Sonuç |
|---|---|---|
| Dairesel LEO | $r_0=R+400$ km | $v_c=7.672599$ km/s, $T=5544.855$ s $=92.414$ dk, $h=5.1951\times10^{10}$ m²/s, $\varepsilon=-29.4344$ MJ/kg |
| Eliptik | $a=10000$ km, $e=0.3$ | $r_p=7000$ km, $r_a=13000$ km, $T=165.867$ dk, $v_p=8.6038$ km/s, $v_a=4.6328$ km/s, $\varepsilon=-19.9300$ MJ/kg |
| Hiperbolik | $r_p=7000$ km, $e=1.5$ | $a=-14000$ km, $p=17500$ km, $v_\infty=\sqrt{2\varepsilon}=5.3359$ km/s, $\delta=83.62^\circ$ |
| Parabolik | $r_p=7000$ km | $v_p=v_{\rm esc}=10.6717$ km/s, $h=74.702\times10^9$ m²/s, $t=1000$ s sonra $r=10090.7$ km |

Bu değerler `elements.orbit_elements` / `kepler.propagate_kepler` ile üretilmiştir; `arac/cikti/dogrulama-raporu.md` kontrol 04–05'te DOP853 ile karşılaştırma yer alır (5 turda konum farkı $7.2\times10^{-5}$ m).

## 2.6 Python uygulaması ve doğrulama

| İş | Fonksiyon | Not |
|---|---|---|
| Durum → eleman | `elements.orbit_elements` | `planet` verilirse J2 potansiyeli enerjiye dahil; açılar radyan |
| Eleman → durum | `elements.state_from_elements`, `state_from_parabolic` | Hiperbolde $a<0$; parabolde $p$ |
| Analitik yayılım | `kepler.propagate_kepler`, `propagate_kepler_times` | Radyal ($h=0$) için hata verir; sayısal kullanılmalı |
| Kepler çözücüleri | `solve_kepler_elliptic`, `solve_kepler_hyperbolic`, `solve_barker` | Tolerans $10^{-14}$; yüksek $e$ testleri mevcut |
| Yüzeyi sıyırma | `elements.orbit_clears_surface` | Eliptik tam tur örneklemesi; oblate için elipsoit yüzeyi |

**Testler (`pytest`):** `test_elements_kepler.py`: eleman round-trip, enerji/vis-viva/h bağıntıları, Kepler çözücü doğruluğu ($e=0.999$), bir periyot sonra aynı konum ($<10^{-10}$ rel.), parabolik ve hiperbolik yayılım, radyal hata. **Doğrulama paketi:** kontrol 03 (round-trip), 04 (DOP853 vs Kepler: 5 turda $7.2\times10^{-5}$ m, $7.9\times10^{-8}$ m/s; enerji sapması $2.4\times10^{-12}$), 05 (parabolik/hiperbolik analitik–sayısal uyum $<0.02$ m, 4000 s), 06 (RK4 yakınsama oranı 17.7 ≈ 16), 09 (20 tur DOP853 faz hatası 0.73 mm).

## 2.7 Sık yapılan hatalar

1. **Derece/radyan karışıklığı:** Tüm iç fonksiyonlar radyan; arayüz/CLI girdileri derece cinsindendir ve dönüştürülür.
2. **Hiperbolde $a$ işareti:** $a<0$; $p=a(1-e^2)$ pozitif çıkar. $a_{\rm abs}$ kullanılmadan $r=a(1-e\cos E)$ yazmak işaret hatasına yol açar.
3. **$M$'yi $[0,2\pi)$'e indirmemek:** Çok turlu yayılımda büyük $M$ Newton'u yavaşlatır; $M_{\rm mod}$ ve tur sayısı ayrı tutulmalı.
4. **$e\approx1$ (parabolik) civarı:** $1-e^2$ ve $1/(1-e)$ patlar; `e_tol` ile parabol/eliptik/hiperbol ayrımı yapılmalı, Barker veya evrensel değişken kullanılmalı.
5. **Radyal atış ($h=0$):** Konik elemanlar tanımsız; yörünge düzlemi yoktur. Aracımız "radial" sınıfı döndürür; analitik yayılım yerine sayısal entegrasyon kullanılır.
6. **Enerjiye J2 eklemeyi unutmak:** J2 potansiyeli varsa $\varepsilon=\frac12v^2+\Phi_{J_2}(\vec r)$, yoksa yapay enerji kayması görülür. `simulate._energy` `use_j2` bayrağına göre seçer.
7. **"Kaçış" için sadece hıza bakmak:** $v\ge v_{\rm esc}(r)$ enerji kriteridir; yüzeye çarpma ve SOI ayrı tanımlardır (05. bölüm).
8. **Osculating elemanları sabit sanmak:** J2/atmosfer/itki varken elemanlar zamanla değişir; `initial_elements`/`final_elements` yalnızca o anki osculating değerlerdir.

## 2.8 Kaynaklar (seçme)

Tam liste `dokuman/tr/08-formul-referansi-ve-kaynakca.md` ve `arastirma/03-kepler-elemanlari-zaman.md` §11'dedir. Öne çıkanlar:

- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, Butterworth–Heinemann, 2020.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, Microcosm Press, 2013.
- R. H. Battin, *An Introduction to the Mathematics and Methods of Astrodynamics*, AIAA, 1999.
- R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, 2. baskı, Dover, 2020.
- MIT OCW 16.346 Astrodynamics, Lecture 3 (Barker & Kepler denklemleri), https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/
- B. Weber, *Orbital Mechanics & Astrodynamics* (açık ders notu), https://orbital-mechanics.space/
- NASA Science, *Orbits and Kepler's Laws*, https://science.nasa.gov/solar-system/orbits-and-keplers-laws/
