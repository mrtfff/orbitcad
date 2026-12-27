# 04 — Atmosfer, İtki ve Çarpışma/Sekme Modelleri

> **Kapsam:** Saf iki-cisim modeline eklenen üç opsiyonel fiziksel mekanizma: (1) üstel atmosfer ve sürükleme, (2) impuls veya sürekli itki + roket denklemi + Oberth etkisi, (3) yüzey çarpışması ve opsiyonel sekme. Her biri bağımsız açılıp kapatılabilir; birlikte kullanıldığında hareket denklemi sayısal entegre edilir (05. bölüm).
>
> **İlgili dosyalar:** `arastirma/08-atmosfer-suruklenme.md`, `arastirma/09-itti-roket-oberth.md`, `arastirma/10-carpisma-sekme.md`; formüller `A01–A08`, `P01–P07`, `B01–B07`; kod `forces.py`, `simulate.py`, `planet.py`.

## 4.1 Atmosfer ve sürükleme

### 4.1.1 Üstel atmosfer modeli

Hidrostatik denge ve ideal gaz:

$$\frac{dp}{dh}=-\rho g,\qquad p=\rho R_{\rm sp}T,\qquad H=\frac{R_{\rm sp}T}{g}=\frac{k_BT}{mg}.$$

Sabit $T$ ve $g$ varsayımıyla:

$$\boxed{\rho(h)=\rho_0e^{-h/H}\quad(0\le h\le h_{\rm top})},\qquad \rho(h)=0\quad(h>h_{\rm top}\text{ veya }h<0).$$

- $h$: yüzeyden radyal yükseklik (`planet.altitude(r)`; oblate'te radyal yüzey farkı).
- `Atmosphere` alanları: `enabled`, `rho0` [kg/m³], `scale_height` $H$ [m], `top_altitude` $h_{\rm top}$ [m], `reference`.
- Atmosfer **gezegenle birlikte döner**: bağıl hız $\vec v_{\rm rel}=\vec v-\vec\Omega\times\vec r$. Dönen gezegende hava kütlesi, rüzgârsız kabul edilir.

**Gerçekçi preset değerleri (araçta):**

| Cisim | $\rho_0$ (kg/m³) | $H$ (km) | $h_{\rm top}$ (km) | Not |
|---|---|---|---|---|
| Dünya | 1.225 | 8.5 | 100 | deniz seviyesi troposfer yaklaşımı |
| Mars | 0.020 | 11.1 | 200 | çok ince |
| Venüs | 65 | 15.9 | 250 | çok yoğun |
| Titan | 5.3 | 20.7 | 600 | kalın azot |
| Jüpiter | 0.16 | 27 | 1000 | 1 bar seviyesi (kaba) |
| Satürn | 0.19 | 59.5 | 1000 | 1 bar seviyesi (kaba) |
| Uranüs / Neptün | 0.10 / 0.13 | 27.7 / 27 | 1000 | yaklaşık |

Bu model **US Standard Atmosphere değildir**: tek ölçek yüksekliği, sıcaklık katmanları, rüzgâr, Mach/Re bağımlı $C_D$ yoktur. Varsayılan Dünya ayarlarıyla ($\rho_0=1.225$, $H=8.5$ km, $h_{\rm top}=100$ km) 30 km'ye kadar hata ~%30 mertebesinde kalır; 100 km'de gerçek yoğunluğu ~17 kat fazla verir ve 100 km üzerinde yoğunluğu sıfırladığı için **400 km'deki bir yörüngede bozunma hiç görülmez**. Gerçek LEO ömrü/bozunması bu varsayılan modelle hesaplanamaz; bunun için katmanlı USSA76 benzeri bir profil veya kullanıcı tanımlı $\rho(h)$ gerekir. Amaç: enerji kaybı, yavaşlama ve giriş davranışını iki parametreyle yakalamaktır; daha gerçekçi profil ileride katmanlı tablo olarak eklenebilir.

### 4.1.2 Sürükleme kuvveti ve ivmesi

$$\vec F_D=-\frac12\rho C_DA\,|\vec v_{\rm rel}|\,\vec v_{\rm rel},\qquad \boxed{\vec a_D=\frac{\vec F_D}{m}=-\frac{\rho C_DA}{2m}|\vec v_{\rm rel}|\,\vec v_{\rm rel}},$$

$$\beta=\frac{m}{C_DA}\quad(\text{balistik katsayı, kg/m}^2),\qquad \vec a_D=-\frac{\rho}{2\beta}|\vec v_{\rm rel}|\,\vec v_{\rm rel}.$$

- $A$ kesit alanıdır; küresel top için $A=\pi r_{\rm top}^2$ (nesne yarıçapı).
- Futbol topu: $m=0.43$ kg, $r=0.11$ m → $A=0.0380$ m², $C_D=0.47$ → $\beta=0.43/(0.47\cdot0.0380)=24.07$ kg/m².
- Sürükleme $|\vec v_{\rm rel}|^2$ ile büyür; yön her zaman bağıl hızın tersidir. $C_D$ sabit değildir: Stokes rejiminde $24/\mathrm{Re}$, düzgün küre platosunda ~0.47 (Re~10³–2×10⁵), krizde ~0.1, süpersonikte ~1.0, hipersonikte ~0.9, serbest molekül akışında 1.5–3.0; aracımız sabit bir kullanıcı değeri kullanır.

**Enerji kaybı (inertial çerçevede):**

$$\frac{d\varepsilon}{dt}=\vec v\cdot\vec a_D\le0\quad(\text{genellikle; dönen atmosferde } \vec v\ne\vec v_{\rm rel}).$$

Sürükleme enerjiyi azaltır; açısal momentumu da azaltır ($\dot{\vec h}=\vec r\times\vec a_D$). Bu yüzden sürüklemeli bir yörüngede tur başına periyot ve apoapsis küçülür.

### 4.1.3 Dairesel yörünge bozunması (yaklaşık)

Dairesel yörüngede $v\approx v_c=\sqrt{\mu/a}$ ve $\varepsilon=-\mu/(2a)$; $\dot\varepsilon=\frac{\mu}{2a^2}\dot a$. Sürüklemeyle $\dot\varepsilon\approx-\frac{\rho C_DA}{2m}v_c^3$ alınırsa:

$$\boxed{\frac{da}{dt}\approx-\frac{\rho(h)C_DA}{m}\sqrt{\mu a}}\quad(\text{atmosferle dönme ihmal edilirse veya eklendiğinde}).$$

İşaret ve büyüklük doğrudur; $C_DA/m$ sabitken yükseklik azaldıkça $\rho$ üstel arttığı için bozunma hızlanır. Üstel atmosferde ($h_0\gg H$) yörünge ömrü kaba olarak

$$t_{\rm ömür}\simeq\frac{H}{|\dot a_0|}=\frac{\beta H}{a_0\rho(h_0)v_0}$$

ile tahmin edilir; kesin değer için sayısal entegrasyon gerekir (sert atmosfer bölgesinde DOP853 adım küçültür). R8 notundaki USSA76 karşılaştırması: 400 km'de futbol topu için gerçek yoğunlukla ömür ~21 gün ($C_D\simeq2.2$, serbest molekül akışı) mertebesindedir; varsayılan 100 km kesmeli modelde ise $\rho=0$ olduğundan bozunma görülmez.

### 4.1.4 Yeniden giriş ve terminal hız

- Giriş açısı $\gamma=\arctan(v_r/v_t)<0$ (içe doğru); sürükleme gücü $\propto\rho v^3$ giriş ısınmasının niteliksel ölçüsüdür (tam ısı akısı modeli bu araçta yoktur).
- Terminal hız: $mg=\frac12\rho v_t^2C_DA\Rightarrow v_t=\sqrt{2mg/(\rho C_DA)}$ (sabit $\rho$, düşük Mach).
- Aracımızda giriş, yüzeye çarpma olayı (`impact`) ile biter; sekme açıksa çarpışma sonrası hız güncellenir (4.3).

### 4.1.5 Atmosferli senaryoda "kaçış" tanımı

Enerji kriteri $\varepsilon(\vec r,\vec v)\ge0$ anlık olarak izlenir. Sürükleme varken $\varepsilon$ yalnızca azalabilir (dönen atmosferde küçük istisnalar olabilir); bu nedenle atmosfer içinde başlayan bir cisim dışarı çıkana kadar yeterli enerjiye sahip olmalıdır. Atmosferin üstünde ($h>h_{\rm top}$) sürükleme sıfırdır; enerji orada korunur. `escape_definitions.energy_threshold` sürüklemeli senaryoda da çalışır; eğer $\varepsilon$ pozitifken sürükleme onu negatife çekerse zaman çizgisinde birden fazla geçiş olabilir (aracımız ilk geçişi raporlar; tanılama için $\varepsilon(t)$ örnekleri CSV'dedir).

### 4.1.6 Doğrulama örneği

Küresel Dünya, 1 km irtifa, 45°, 300 m/s, futbol topu ($m=0.43$ kg, $r=0.11$ m, $C_D=0.47$), 100 s: sürüklemesiz enerji $-62.510$ MJ/kg, sürüklemeli $-62.565$ MJ/kg → **54.6 kJ/kg kayıp**; sürüklemeli son hız daha düşük (doğrulama kontrol 12). Her iki senaryoda da 100 s içinde yüzeye çarpar.

## 4.2 İtki: impuls, roket denklemi, Oberth

### 4.2.1 İmpuls (anlık) itki

$$\vec v^+=\vec v^-+\Delta\vec v,\qquad \vec r^+=\vec r^-;\qquad \Delta\varepsilon=\vec v^-\cdot\Delta\vec v+\frac12|\Delta\vec v|^2.$$

- $\Delta\vec v$ hıza paralel (prograde) ise enerji kazancı maksimumdur: $\Delta\varepsilon=(v+\Delta v/2)\Delta v$ — **Oberth etkisi**: aynı $\Delta v$, yüksek hızda daha çok enerji kazandırır. Bu yüzden düşük periapsiste yapılan yanma, apoapsiste yapılandan daha verimlidir.
- Teğetsel impuls yörüngeyi döndürür: $\vec h'=\vec h+\vec r\times\Delta\vec v$; dairesel yörüngede prograde $\Delta v$ periapsisi sabit bırakıp apoapsisi yükseltir (vis-viva: $a=1/(2/r-v'^2/\mu)$).
- Dairesel yörüngeden kaçış: $\Delta v=(\sqrt2-1)v_c\approx0.4142v_c$ (400 km Dünya: 3.178 km/s).
- Aracımızda `ThrustSpec(mode="impulse", delta_v=..., direction=...)`: impuls $t=0$'da uygulanır; yön `prograde`, `retrograde`, `radial_out`, `radial_in`, `tangential`, `fixed`.

### 4.2.2 Roket denklemi (Tsiolkovsky)

Momentum korunumundan (yerçekimi ve sürükleme yok, sabit egzoz hızı $v_e$):

$$\boxed{\Delta v=v_e\ln\frac{m_0}{m_1}=I_{\rm sp}g_0\ln\frac{m_0}{m_1}},\qquad v_e=I_{\rm sp}g_0,$$

$$\dot m=-\frac{F}{v_e}=-\frac{F}{I_{\rm sp}g_0},\qquad F=v_e|\dot m|,\qquad t_b=\frac{m_{\rm yakıt}}{|\dot m|}\ \text{(veya } \texttt{max\_duration\_s}\text{)}.$$

- $I_{\rm sp}$ saniye, $g_0=9.80665$ m/s² (standart); kimyasal roketler ~300–450 s, iyon iticiler ~3000 s mertebesi.
- Aracımızda sürekli itkide `object.mass` **kuru kütle**dir; başlangıç kütlesi $m_0=m_{\rm dry}+m_{\rm yakıt}$; yakıt bitince $m=m_{\rm dry}$, itki sıfır.
- İdeal $\Delta v$ yerçekimi ve sürükleme kayıplarını içermez; gerçek hız kazancı daha düşüktür (aşağıda).

### 4.2.3 Sürekli itkili hareket denklemi

$$\ddot{\vec r}=-\frac{\mu\vec r}{r^3}+\vec a_D+\frac{F}{m(t)}\hat u,\qquad m(t)=m_0-\dot m\,t\quad(0\le t\le t_b),\qquad \dot m=\frac{F}{v_e}.$$

- $\hat u$: `prograde` (hız yönü), `retrograde`, `radial_out`, `radial_in`, `tangential` (hızın yarıçapa dik bileşeni), `fixed` (sabit vektör).
- İtki sabit ($F$) ve $I_{\rm sp}$ sabittir; yön programı kullanıcı tarafından seçilir. Gerçek bir roketin kütle azaldıkça ivmesi artar ($F/m(t)$).
- **Yerçekimi kaybı:** $\Delta v_{\rm kayıp}\approx\int_0^{t_b}g(t)\sin\gamma(t)\,dt$ (dikey bileşen); yönlendirme kaybı ayrıdır. Düşük itki/ağırlık oranında ($T/W\lesssim1.5$) kayıp büyür; impuls modeli $t_b\to0$ limitidir.
- **Düşük itkili sarmal kaçış (yaklaşık):** çok düşük sabit teğetsel itkiyle dairesel yörüngeden kaçış için $\Delta v_{\rm spiral}\approx v_c$ (yerçekimi kaybı yok sayılırsa); süre $\approx v_c/a_T$ mertebesi. İmpuls kaçışının 0.414$v_c$'sine göre daha pahalıdır çünkü enerji düşük hızda verilir.

### 4.2.4 Sayısal örnek (doğrulama 13–14)

- **İmpuls:** 400 km dairesel LEO'da prograde 1000 m/s → $a=9373.6$ km, $r_a=11976.2$ km, $r_p=6771$ km sabit; vis-viva ile tam uyum.
- **Sürekli itki:** $F=10$ N, $I_{\rm sp}=300$ s, yakıt 0.5 kg, kuru kütle 1.0 kg, prograde, 400 km LEO'dan:
  - $\dot m=10/(300\cdot9.80665)=3.399\times10^{-3}$ kg/s;
  - $t_b=0.5/\dot m=147.10$ s;
  - ideal $\Delta v=300\cdot9.80665\cdot\ln(1.5)=1192.88$ m/s;
  - sayısal hız kazancı 1124.0 m/s (yerçekimi yön kaybı ~69 m/s); enerji artar, yörünge yükselir.

### 4.2.5 İtki ve kaçış

- İmpulsla en verimli kaçış periapsiste prograde yanmadır (Oberth).
- Sürekli itkide toplam $\Delta v$ roket denklemiyle sınırlıdır; yakıt bitince serbest uçuş başlar ve enerji korunur. Kaçış için gereken ideal $\Delta v$, hedef $v_\infty$ ve yerçekimi kaybına göre seçilir.
- Aracımızda sürekli itki bittiğinde entegrasyon durmaz; kütle kuru kütlede kalır ve itki terimi sıfır olur. Enerji eşiği ve SOI olayları izlenmeye devam eder.

## 4.3 Çarpışma ve sekme

### 4.3.1 Çarpışma koşulu

- Küresel gezegen: top merkezi $|\vec r|\le R+r_{\rm top}$ (top noktasal kütle, yarıçapı $r_{\rm top}$).
- Oblate gezegen: yüzey $\frac{x^2+y^2}{R_e^2}+\frac{z^2}{R_p^2}=1$; aracımızda çarpışma, radyal yönde $r_{\rm top}$ kadar ofsetlenmiş yüzeyle ($|r|-r_s(\hat r)-r_{\rm top}=0$) modellenir — küçük toplar için iyi, büyük cisimler için yaklaşık.
- Olay fonksiyonu `clearance = planet.altitude(r) − r_top`; sıfır geçişi (azalan yönde) DOP853/RK4 tarafından kök bulunarak bulunur. Başlangıçta 1 µm ofset, $t=0$ sahte kökünü önler.

### 4.3.2 Temas kinematiği

$$\vec u=\vec\Omega\times\vec r\quad(\text{yüzey hızı}),\qquad \vec v_{\rm rel}=\vec v-\vec u,\qquad v_n=\vec v_{\rm rel}\cdot\hat n,\quad \vec v_t=\vec v_{\rm rel}-v_n\hat n.$$

- $\hat n$ dış normaldir: kürede $\hat r$; oblate'te $\nabla F/|\nabla F|$, $F=x^2/R_e^2+y^2/R_p^2+z^2/R_p^2$ (yüzey normali).
- Çarpışmada $v_n<0$ (içe doğru). $v_n\ge0$ ise temas yok/ayrılma (sıyırma) sayılır.

### 4.3.3 Sekme güncellemesi (impuls + Coulomb sürtünme)

$$\boxed{J_n=-(1+e_n)v_n,\qquad v_n^+=-e_nv_n},\qquad 0\le e_n\le1,$$

$$\boxed{J_t=\min\left(|\vec v_t|,\ \mu_fJ_n\right),\qquad \vec v_t^+=\vec v_t\left(1-\frac{J_t}{|\vec v_t|}\right)},$$

$$\boxed{\vec v^+=v_n^+\hat n+\vec v_t^++\vec u,\qquad \vec r^+=\vec r_{\rm yüzey}}.$$

- $e_n=0$: tamamen esnek olmayan çarpışma (normal hız sıfır; yüzeyde kalır). $e_n=1$: normal yönde elastik; teğetsel sürtünme yoksa hız aynen yansır.
- $\mu_f$: Coulomb sürtünme katsayısı; $J_t=|\vec v_t|$ ise teğetsel hız sıfırlanır (yapışma/kaymama); aksi halde kayma sürtünmesi uygulanır.
- Enerji kaybı (yüzeye göre bağıl): $\Delta\varepsilon_{\rm rel}=\frac12(1-e_n^2)v_n^2+\frac12(|\vec v_t|^2-|\vec v_t^+|^2)\ge0$. Dönen gezegende inertial enerji, yüzey hızı $\vec u$ iş yaptığı için farklı değişebilir.
- **Spin (dönme) yoktur:** top noktasal kütle gibi modellenir; gerçek topun açısal momentumu ve yuvarlanması bu sürümde yoktur. **Spinli genişletme (not 10):** katı küre için $I=\alpha m r_{\rm top}^2$, $\alpha=\frac25$; temas noktasındaki teğetsel hız $\vec w_t=\vec v_t-(\vec\omega\times(-r_{\rm top}\hat n))$; teğetsel etkin kütle $K_t=1+1/\alpha$ (katı kürede $\frac72$). Kayma varsa maksimum sürtünme impulsu $\mu_fJ_n$; kaymayı durduran impuls $\vec J_t^*=-\vec w_t/K_t$ (büyüklüğü $\le\mu_fJ_n$ ise yuvarlanma başlar). Açısal hız $\vec\omega^+=\vec\omega^--\frac{1}{\alpha r_{\rm top}}\hat n\times\vec J_t$. Spinli model aynı çarpışmada daha az enerji kaybı verir (ör. 20 m/s, 30° çarpışmada spinsiz 137.7 J/kg'a karşı spinli 71.7 J/kg; not 10).
- **Dinlenme ölçütü:** sekme sonrası $|v_n^+|<0.05$ m/s (`rest_tolerance`) veya $e_n=0$ ise cisim yüzeyde durur (`rest`). Aksi halde konum 1 µm dışa itilir ve entegrasyon aynı $t$'den devam eder; en fazla `max_bounces=50`.
- **Küçük sekmeler (düz zemin yaklaşımı):** $h_{\rm sekme}\approx(v_n^+)^2/(2g)$, $\Delta t\approx2v_n^+/g$. Örn. 10 m'den düşen cisim ($g=9.82$ m/s², çarpmadan önce $|v_n|=14.01$ m/s), $e_n=0.5$ → $v_n^+=7.01$ m/s, $h\approx2.50$ m, ilk sekme aralığı $\approx1.43$ s (doğrulama 15'te ölçülen 1.427 s).

### 4.3.4 Sekme döngüsü ve sayısal yönetim

1. DOP853 segmenti çarpışma terminal olayına kadar entegre edilir.
2. Çarpışma durumu yüzeye izdüşürülür; sekme güncellemesi yapılır.
3. Dinlenme koşulu → dur; değilse yeni durumla aynı $t$'den yeni segment başlar.
4. RK4'te çarpışma anı adım içinde ikiye bölmeyle bulunur, aynı güncelleme uygulanır.
5. Analitik `kepler` yönteminde sekme desteklenmez (hata verir); `all` modunda sekme açıksa analitik karşılaştırma atlanır.

**Doğrulama (15):** Küresel Dünya, 10 m'den serbest düşüş, $e_n=0.5$: 9 sekme sonunda `rest`; her sekmede $v_n^+=-0.5v_n^-$ tam olarak sağlanır (hata $<10^{-9}$).

## 4.4 Birleşik hareket denklemi ve olay sırası

$$\vec y=\begin{pmatrix}\vec r\\\vec v\end{pmatrix},\qquad \dot{\vec y}=\begin{pmatrix}\vec v\\ -\dfrac{\mu\vec r}{r^3}+\vec a_{J_2}+\vec a_D(\vec r,\vec v,t)+\vec a_T(\vec r,\vec v,t)\end{pmatrix}.$$

- $\vec a_D$: atmosfer açıksa ve $m(t)$ güncel kütle ise.
- $\vec a_T$: sürekli itkide $F/m(t)$; impuls başlangıç hızına eklenir; yakıt bitince sıfır.
- Olaylar: `impact` (terminal; sekme açıksa döngü), `energy_zero` (enerji eşiği), `soi` (r−r_SOI), `stop_radius` (terminal). Aynı anda birden fazla olay tetiklenebilir (ör. enerji sıfırı ve SOI); araç her birini ayrı listeler.
- Sürükleme + itki birlikteyse enerji tanılama yalnızca bilgi amaçlıdır (korunum yoktur).
- `atmosphere_enabled`, `use_j2`: `None` bırakılırsa gezegen preset'inden gelir; açıkça `false`/`true` verilerek ezilebilir. Atmosfer açmak için gezegenin bir atmosfer profili tanımlı olmalıdır (`Atmosphere(enabled=True, rho0=..., scale_height=...)`); preset'te atmosfer yoksa JSON'da `planet.atmosphere` bloğu ile eklenir.

## 4.5 Python eşlemesi

| Model | Sınıf / fonksiyon | Ana alanlar |
|---|---|---|
| Atmosfer | `planet.Atmosphere`, `forces.drag_acceleration` | `rho0`, `scale_height`, `top_altitude`; `C_D`, `area`, `mass` |
| İtki | `forces.ThrustSpec`, `forces.thrust_acceleration`, `current_mass`, `direction_vector` | `mode`, `delta_v`, `thrust_N`, `isp_s`, `propellant_mass_kg`, `direction` |
| İmpuls | `simulate._prepare_initial` | `delta_v` başlangıç hızına eklenir |
| Çarpışma/sekme | `simulate._bounce_update`, `_run_dop853`, `_run_rk4` | `bounce`, `restitution`, `friction`, `rest_tolerance`, `max_bounces` |
| Enerji | `simulate._energy`, `elements.specific_energy` | J2 ve sürükleme/itki tanılaması |
| Doğrulama | `verify.py` kontroller 12–15 | enerji kaybı, impuls, roket, sekme |

## 4.6 Sık hatalar / sınırlar

1. **Atmosferi her yerde açık sanmak:** `atmosphere_enabled=true` tek başına yetmez; gezegenin `Atmosphere.enabled` ve parametreleri tanımlı olmalıdır.
2. **Dönen atmosferi unutmak:** sürükleme göreli hıza $\vec v-\vec\Omega\times\vec r$ uygulanır; inertial hıza uygulamak yanlış yön/büyüklük verir.
3. **Sabit $C_D$:** gerçek $C_D$ Mach/Re'ye bağlıdır; süpersonik rejimde 0.47'den sapar. Niteliksel sonuçlar için kabul edilebilir.
4. **Roket denklemini sürekli itkiyle karıştırmak:** Tsiolkovsky ideal $\Delta v$'dir; yerçekimi kaybı ve yönlendirme kaybı gerçek hız kazancını azaltır (örnekte 1192.9 → 1124.0 m/s).
5. **Sekmede spin yok:** yuvarlanan topun dönme enerjisi ve teğetsel hızda dönüşümü hesaba katılmaz; çok eğik çarpmalarda fark büyür.
6. **Oblate yüzey ofseti:** büyük top yarıçaplarında ofset elipsoidi tam değildir; $r_{\rm top}\ll R_e$ için iyidir.
7. **İtki + sekme + sürükleme birlikte:** her biri test edilmiştir ancak üçünün aynı anda olduğu özel bir doğrulama yoktur; enerji/itki tanılaması ve olay sırası kontrol edilmelidir.

## 4.7 Kaynaklar (seçme)

- US Standard Atmosphere 1976 (NOAA/NASA/USAF) — https://ntrs.nasa.gov/citations/19770009539
- NASA Earth, Mars, Venus, Titan Fact Sheets — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, 2020 — atmospheric drag, rocket dynamics, orbital maneuvers.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, 2013.
- G. P. Sutton, O. Biblarz, *Rocket Propulsion Elements*, 9. baskı, Wiley, 2016.
- OpenStax University Physics Vol. 1, §8 (momentum/collisions), §13.4 — https://openstax.org/books/university-physics-volume-1/
- Ayrıntılı notlar: `arastirma/08-atmosfer-suruklenme.md`, `arastirma/09-itti-roket-oberth.md`, `arastirma/10-carpisma-sekme.md`.
