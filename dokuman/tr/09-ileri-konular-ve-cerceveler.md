# 09 — Zaman, Referans Çerçeveleri, Yer İzi ve İki-Cisim Ötesi İleri Konular

> **Kapsam:** Aracın ana hesap modeli (saf iki-cisim Newton + opsiyonel J2/atmosfer/itki/sekme) dışında kalan, ancak gerçek bir yörünge/CAD yazılımı için gerekli olan konular: zaman ölçekleri ve koordinat dönüşümleri, yer izi/tekrar geçişli yörüngeler, CR3BP ve Lagrange noktaları, yörünge manevraları, düşük itki, yerçekimi yardımı ve ihmal edilen pertürbasyonların büyüklük mertebeleri. Ayrıntılı türetmeler: `arastirma/14-zaman-cerceveleri-koordinatlar.md` ve `arastirma/15-ileri-konular-iki-cisim-otesi.md`.
>
> **Durum notu:** Bu bölümdeki formüller ve sayısal değerler `arastirma/14-...` ve `arastirma/15-...` notlarıyla çaprazlanmıştır. Ana araç (Python `orbit_tool`) bu bölümdeki gelişmiş modları (CR3BP, Lambert, Hohmann, zaman dönüşümleri) henüz uygulamaz — bunlar CAD/web yol haritasındadır.

## 9.1 Zaman ölçekleri

| Ölçek | Tanım / ilişki | Kullanım |
|---|---|---|
| **UTC** | Sivil zaman; artık saniyelerle TAI'ye yaklaştırılır (2017-01-01'den beri TAI−UTC = 37 s; IERS Bulletin C 72, 6 Temmuz 2026: 2026 sonunda artık saniye yok; TT−UTC = 69.184 s) | İnsan/arayüz zamanı, dosya damgaları |
| **TAI** | Uluslararası atomik zaman; sürekli | Ara ölçek |
| **TT** | TT = TAI + 32.184 s; Dünya merkezli yörünge dinamiği için bağımsız değişken | Kepler/iki-cisim yayılımı |
| **TDB** | TT'ye periyodik düzeltme ($\lesssim1.7$ ms); güneş sistemi efemerisleri | Gezegen yörüngeleri |
| **UT1** | Dünya'nın gerçek dönüşüyle tanımlı; \|UT1−UTC\|<0.9 s | Dünya dönüş açısı, yer izi |
| **GMST / ERA** | UT1'den hesaplanan Greenwich ortalama yıldız zamanı / Dünya dönüş açısı | ECI ↔ ECEF |
| **GPS zamanı** | TAI − 19 s; artık saniye yok | GNSS |

**Julian tarihi:** J2000.0 = JD 2451545.0 TT (1 Ocak 2000 12:00 TT). Günlük kullanımda Unix zamanı (1970-01-01 UTC'den saniye) → JD dönüşümü yapılır; UTC→TAI→TT zinciri unutulmamalıdır (artık saniye tablosu). Basit bir iki-cisim aracında $t=0$ seçimi keyfîdir; gerçek takvim zamanı yalnızca yer izi, güneş-senkron ve gözlem/geçiş zamanları için gerekir.

**Dünya dönüş açısı (ERA, rad):**

$$\theta_{\rm ERA}=2\pi\left(0.7790572732640+1.00273781191135448\,d\right),\qquad d=\mathrm{JD}_{\rm UT1}-2451545.0.$$

**GMST (IAU 1982 yaklaşımı, derece):**

$$\mathrm{GMST}=280.46061837+360.98564736629\,d+0.000387933\,T^2-\frac{T^3}{38710000},\qquad T=\frac{\mathrm{JD}_{\rm UT1}-2451545.0}{36525}.$$

Dünya dönüş hızı $\Omega_\oplus=7.2921150\times10^{-5}$ rad/s (yıldızıl gün 86164.09 s; güneş günü 86400 s). Diğer gezegenlerde "gün" gezegenin kendi dönme periyodudur; artık saniye kavramı yoktur.

**Örnek epoch (27 Aralık 2026 00:00 UTC):** JD 2461401.5, MJD 61401.0, Unix 1798329600 s; TAI = UTC+37 s, TT = UTC+69.184 s, UT1 ≈ UTC−0.1176 s (IERS tahmini); ERA = 95.1476°, GMST ≈ 95.4934° (6s 21dk 58.4sn); TDB−TT ≈ −0.23 ms; TCG−TT = 1.0993 s (not 14). İki-cisim entegrasyonu TT (veya TDB) ile yapılmalıdır: UTC ile entegre etmek 2026'da 69 s kayma = LEO'da ~530 km yol hatası demektir; yer izi için UT1/ERA şarttır (UTC'yi UT1 sanmak ≤0.9 s = ekvatorda ~0.42 km; UTC'yi TT sanmak 69 s = ~32 km boylam hatası).

## 9.2 Referans çerçeveleri ve dönüşümler

| Çerçeve | Tanım | Kullanım |
|---|---|---|
| **ECI / J2000 / ICRF** | Dünyanın dönmediği, ekvatoral, atalet çerçevesi | Yörünge entegrasyonu, Kepler elemanları |
| **ECEF / ITRF** | Dünyayla birlikte dönen, yer sabit çerçeve | Yer istasyonu, yer izi, harita |
| **Perifokal** | $x$ periapsis, $z$ yörünge normali | Eleman ↔ durum dönüşümü |
| **ENU / NED** | Yerel doğu–kuzey–yukarı / kuzey–doğu–aşağı | Fırlatma geometrisi, gözlemci |
| **Jeodezik** | Elipsoit üzerinde enlem, boylam, elipsoidal yükseklik | Fırlatma noktası, harita (WGS84) |

**ECI → ECEF (yaklaşık, kutup hareketi ve presesyon/nütasyon ihmal):**

$$\vec r_{\rm ECEF}=R_3(\theta)\,\vec r_{\rm ECI},\qquad \vec v_{\rm ECEF}=R_3(\theta)\left(\vec v_{\rm ECI}-\vec\Omega_\oplus\times\vec r_{\rm ECI}\right),$$

$\theta$ = GAST (veya ERA; fark birkaç yay saniyesi). Ters dönüşüm $R_3(-\theta)$ ve $+\vec\Omega\times\vec r$.

**İhmal edilen presizyon/nütasyon/kutup hareketi büyüklükleri:** presizyon ≈50.29″/yıl; J2000'den 2026'ya 0.377° (LEO'da ~45 km, GEO'da ~277 km); nütasyon 17.2″ (LEO'da ~0.57 km); kutup hareketi ~0.3″ (~10 m). Aracımız ECI'yi "epoch'un ortalama ekinoksu" kabul edip yalnızca $R_3(\theta)$ kullanır; bu nedenle yüksek hassasiyetli LEO/GEO yörüngeleri veya TLE (TEME) ithali için tam IERS zinciri gerekir. Yerel/gezegen ölçeğinde kısa süreli gösterim için yaklaşım yeterlidir.

**ECEF → ENU (jeodezik enlem $\varphi$, boylam $\lambda$):**

$$\begin{pmatrix}E\\N\\U\end{pmatrix}=\begin{pmatrix}-\sin\lambda&\cos\lambda&0\\-\sin\varphi\cos\lambda&-\sin\varphi\sin\lambda&\cos\varphi\\\cos\varphi\cos\lambda&\cos\varphi\sin\lambda&\sin\varphi\end{pmatrix}\begin{pmatrix}x\\y\\z\end{pmatrix}.$$

**Jeodezik koordinatlar (elipsoit $R_e$, $e_s^2=2f-f^2$):**

$$N=\frac{R_e}{\sqrt{1-e_s^2\sin^2\varphi}},\qquad x=(N+h)\cos\varphi\cos\lambda,\quad y=(N+h)\cos\varphi\sin\lambda,\quad z=(N(1-e_s^2)+h)\sin\varphi.$$

Ters dönüşüm (ECEF → jeodezik) iteratif veya Bowring/kapalı yaklaşımlarla yapılır; irtifa $h$ elipsoidal yüksekliktir (jeoid/ortometrik yükseklikten farklıdır). Presizyonlu uydu işlerinde presesyon, nütasyon, kutup hareketi ve plaka hareketi (ITRF) eklenir; bu araçta ECI↔ECEF yalnızca yer izi/CAD görünümü için yaklaşık kullanılır.

## 9.3 Yer izi (ground track) ve tekrar geçişli yörüngeler

Dairesel/eliptik bir yörüngede argüman enlemi $u=\omega+\nu$; eğim $i$, çıkış düğümü boylamı $\Omega$ (inertial) için yer altı noktası:

$$\varphi_{\rm gc}=\arcsin(\sin i\sin u),\qquad \lambda_{\rm inertial}=\Omega+\operatorname{atan2}(\cos i\sin u,\ \cos u),$$

$$\lambda(t)=\lambda_{\rm inertial}-\theta_{\rm GAST}(t)\quad(\bmod\ 360^\circ).$$

- Yörünge düzlemi inertial uzayda sabitken Dünya döndüğü için yer izi her turda batıya kayar: $\Delta\lambda\approx-360^\circ\,T/T_{\rm sid}$ (Dünya 400 km LEO'da tur başına $\approx-23.2^\circ$; J2 düğüm presesyonuyla $\approx-23.5^\circ$; ISS ~15.56 tur/gün, ~92.56 dk).
- **Tekrar geçişli yörünge:** $D$ günde $k$ tur (veya $D$ güneş gününde $k$ tur; SSO'da gün güneş günüdür) → $T/T_{\rm sid}=D/k$; yörünge periyodu buna göre seçilir; J2 düğüm presesyonu eklendiğinde nodal periyot kullanılır. Örnekler: Landsat 233 tur/16 gün (J2'li çözüm ~699.6 km, Kepler ~705.3 km), Sentinel-2 143/10 (~786 km), Sentinel-1 175/12 (~693 km), GPS 2:1 (12 yıldızıl saat), Molniya 2:1, Tundra 1:1. **233 tur/16 gün ISS'in değil Landsat'ındır.**
- **Güneş-senkron yörünge:** $\dot\Omega=+360^\circ/365.2422\ {\rm gün}\approx+0.985647^\circ/{\rm gün}$ (doğuya); J2 formülünden retrograd eğim irtifaya göre: 400 km → 97.03°, 500 km → 97.40°, 700 km → 98.19°, 800 km → 98.60°, 1000 km → 99.48° (üst sınır ~5974 km civarı). Yerel güneş zamanı (LTAN/LTDN) sabit kalır.
- **Molniya/Tundra:** yüksek eksantriklikli 12/24 saatlik yörüngeler; kritik eğim ~63.4° ile apojit kuzey yarımkürede uzun süre kalır.
- **Jeostasyoner:** $r=r_{\rm geo}$, $i=0$, $e=0$ → yer izi tek nokta.

Aracın mevcut Python çekirdeği yer izini hesaplamaz; `launch` ve `elements` yerel enlem/boylam ve inertial durum sağlar. Web/CAD katmanında ECI→ECEF dönüşümü ile yer izi katmanı eklenecektir.

## 9.4 CR3BP ve Lagrange noktaları (kısa)

İki büyük kütle ($M_1\ge M_2$, kütle oranı $\mu_*=M_2/(M_1+M_2)$) dairesel yörüngede dönerken üçüncü küçük cismin hareketi, dönen çerçevede:

$$\ddot{\vec r}+2\vec\Omega\times\dot{\vec r}=-\nabla\Phi_{\rm eff},\qquad \Phi_{\rm eff}=-\frac{\mu_1}{r_1}-\frac{\mu_2}{r_2}-\frac12\Omega^2(x^2+y^2),$$

Jacobi integrali $C_J=2\Omega_{\rm eff}-v^2$ (veya $E_{\rm rot}$) korunur. Beş denge noktası:

- **L1, L2, L3 (doğrusal):** kararsız; L1/L2 ikincil kütleden yaklaşık $r_H$ mertebesi uzaklıkta ($\Delta\approx R_2(\mu_*/3)^{1/3}$ kaba); Sun–Earth L1/L2 Güneş'ten ~1.5 milyon km; JWST L2'de halo yörüngesinde.
- **L4, L5 (üçgen):** her iki kütleyle eşkenar üçgen; $\mu_*\lesssim0.03852$ için kararlı (Truva asteroitleri, Jüpiter L4/L5).
- Sıfır hız eğrileri (zero-velocity curves) Jacobi sabitiyle enerji bariyerlerini/geçiş koridorlarını belirler; Hill yaklaşımı ve SOI kavramı buradan türetilir.
- Dünya–Ay, Güneş–Dünya düşük enerjili transferler, halo/Lissajous yörüngeleri bu çerçevede incelenir.

Aracımız kullanıcı seçimiyle saf iki-cisim Newton kullanır; CR3BP ileri bir mod olarak yol haritasındadır (J2/atmosfer gibi opsiyonel olmalıdır, çünkü "saf 2-cisim" temel doğrulama modelidir).

## 9.5 Yörünge manevraları

**Hohmann transferi** (dairesel $r_1\to r_2$, ortak düzlem):

$$a_t=\frac{r_1+r_2}{2},\qquad \Delta v_1=\sqrt{\frac{\mu}{r_1}}\left(\sqrt{\frac{2r_2}{r_1+r_2}}-1\right),\qquad \Delta v_2=\sqrt{\frac{\mu}{r_2}}\left(1-\sqrt{\frac{2r_1}{r_1+r_2}}\right),$$

$$t_{\rm transfer}=\pi\sqrt{\frac{a_t^3}{\mu}}.$$

- Toplam $\Delta v=\Delta v_1+\Delta v_2$; iki dairesel yörünge arasında iki impulsli en düşük $\Delta v$ (çoğu oran için). 400 km LEO → jeostasyoner ($r_2=42164$ km) için $\Delta v_1=2.3975$, $\Delta v_2=1.4565$, toplam $\Delta v=3.8540$ km/s; transfer süresi 5.291 saat (not 15).
- **Bi-elliptik transfer:** çok büyük yarıçap oranlarında ($r_2/r_1\gtrsim11.94$; düzlem değişimiyle $\sim15.58$) Hohmann'dan daha düşük $\Delta v$; üç impuls, çok daha uzun süre.
- **Düzlem değiştirme:** hız $v$'de eğim değişimi $\Delta i$ için $\Delta v=2v\sin(\Delta i/2)$; düşük hızda (apoapsis) yapmak daha ucuzdur; Hohmann'ın ikinci impulsuyla birleştirilebilir.
- **Fazlama (phasing) ve randevu:** hedefin önde/geride olmasına göre birkaç turda yaklaşma; Lambert problemi: verilen $\vec r_1,\vec r_2$ ve uçuş süresi $\Delta t$ için transfer yörüngesini bulma (evrensel değişkenler, çok turlu Lambert; yörünge transferi, fırlatma pencereleri, balistik yakalama).
- **Düşük itkili sarmal:** sürekli teğetsel itkiyle $a_T\ll g$ için yarıçap yavaş büyür; kaçış için $\Delta v\approx v_c$ (impuls kaçışının 0.414$v_c$'sine göre daha pahalı, ama düşük itkiyle mümkün).

## 9.6 Yerçekimi yardımı (gravity assist)

Gezegen etrafında yakın geçiş, gezegenin kendi çerçevesinde hız büyüklüğünü korur ($v_\infty$ aynı kalır) ama $v_\infty$ vektörünü hiperbolik sapma açısı kadar döndürür:

$$\delta=2\arcsin\frac{1}{e}=2\arctan\frac{\mu}{b v_\infty^2};$$

Güneş merkezli çerçevede hız değişimi $\Delta\vec v=\vec v_{\infty,\rm out}-\vec v_{\infty,\rm in}$; enerji kazancı $\Delta E=\vec V_{\rm planet}\cdot\Delta\vec v$ (gezegen hızına göre). Maksimum kazanç $\lesssim2V_{\rm planet}$ mertebesi; Voyager, Cassini, New Horizons, Parker Solar Probe gibi görevlerde kullanılır. Oberth etkisi ve düşük periapsis burada da belirleyicidir.

## 9.7 İhmal edilen etkilerin büyüklük mertebeleri

| Etki | Ölçek / formül | Nerede önemli? |
|---|---|---|
| **J2** | $\lvert\vec a_{J2}\rvert/\lvert\vec a_{\rm nokta}\rvert\sim\frac32J_2(R_e/r)^2$ | LEO'da ~10⁻³; düğüm presesyonu ~5°/gün (400 km); aracımızda opsiyonel |
| **J4, J6, tesseral** | $(R_e/r)^4$ vb.; J4 ~10⁻⁶–10⁻⁵ g | Yüksek hassasiyetli LEO yörüngeleri (GRACE, SWOT, altimetre) |
| **Üçüncü cisim (Güneş/Ay)** | Gelgit ivmesi $\sim\mu_3 r/d^3$ | LEO'da küçük; GEO ve ötesinde, ay transferlerinde, uzun ömürlü yörüngelerde belirgin |
| **Güneş radyasyon basıncı (SRP)** | 1 AU'da radyasyon basıncı $F_\odot/c\approx1361/2.998\times10^8\approx4.54\times10^{-6}$ N/m²; $a_{\rm SRP}\approx(4.5\times10^{-6}\ {\rm N/m^2})(A/m)$ (soğuran; yansıtıcıda ×2); $A/m=0.01$ m²/kg için ~4.5×10⁻⁸ m/s² | Küçük uydular, güneş yelkenleri, toz/asteroit parçacıkları |
| **Atmosfer sürüklemesi** | $\rho(h)$'a bağlı; LEO'da yörünge bozunması | LEO; aracımızda opsiyonel (üstel model) |
| **Gelgit (tidal)** | Gelgit ivmesi $\sim2\mu R_{\rm uydu}/d^3$; Roche limiti | Yakın uydular, halkalar, küçük cisimlerin parçalanması |
| **Relativistik düzeltmeler** | Merkür perihelion 43″/yüzyıl; Dünya uydularında yıllık birkaç mm–cm; $GM/(c^2r)\sim10^{-9}$ | Yüksek hassasiyetli jeodezi, Merkür, nötron yıldızı/karadelik sistemleri |
| **Yarkovsky / YORP** | Termal ışıma kuvveti; km asteroitlerde yörünge sürüklenmesi ~10⁻⁴ AU/Myr mertebesi | Asteroit dinamikleri, uzun zaman ölçekleri |

**Sayısal çıpalar (not 15):** 400 km LEO'da $\lvert\vec a_{J_2}\rvert\approx1.25\times10^{-2}$ m/s²; Ay gelgit ivmesi $1.17\times10^{-6}$, Güneş gelgiti $5.37\times10^{-7}$ m/s² (J2 bunların ~10⁴ katı); $A/m=0.02$ m²/kg için SRP ivmesi $9.1\times10^{-8}$ m/s²; $GM_\oplus/(c^2R_\oplus)=6.95\times10^{-10}$; GPS saat düzeltmesi ~38 µs/gün; Merkür perihelion kayması 42.98″/yüzyıl; Bennu Yarkovsky sürüklenmesi ~−285 m/yıl; Dünya–Ay akışkan Roche limiti ~18.400 km. Bu sayılar, hangi rejimde hangi etkinin ihmal edilebileceğini göstermek için kullanılabilir.

Bu etkilerin ayrıntılı türetmeleri, katsayıları ve kaynakları `arastirma/15-ileri-konular-iki-cisim-otesi.md` notundadır. Aracın "saf 2-cisim" temel modeli bilinçli olarak bu etkileri dışarıda bırakır; J2, atmosfer ve itki zaten opsiyonel olarak modellenmiştir. CR3BP, J4/tesseral, SRP ve zaman/çerçeve dönüşümleri CAD/web sürümü için planlanan genişletmelerdir.

## 9.8 Kaynaklar (seçme)

- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, 2013 — zaman ölçekleri, çerçeveler, yer izi, manevralar.
- O. Montenbruck, E. Gill, *Satellite Orbits: Models, Methods and Applications*, Springer, 2000.
- IERS Conventions 2010 — https://iers-conventions.obspm.fr/
- USNO Earth Orientation / Time — https://www.usno.navy.mil/USNO/earth-orientation
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, 2020 — Hohmann, düzlem değiştirme, Lambert, yerçekimi yardımı.
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, 1999 — CR3BP, Hill, gelgit, Roche.
- W. Koon, M. Lo, J. Marsden, S. Ross, *Dynamical Systems, the Three-Body Problem and Space Mission Design*, 2. baskı, 2011 — https://www.cds.caltech.edu/~marsden/books/Dynamical_Systems.pdf
- NASA JPL — *Basics of Space Flight* — https://science.nasa.gov/learn/basics-of-space-flight/
- Ayrıntılı notlar: `arastirma/14-zaman-cerceveleri-koordinatlar.md`, `arastirma/15-ileri-konular-iki-cisim-otesi.md`.
