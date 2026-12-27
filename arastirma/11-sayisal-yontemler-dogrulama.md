# 11 — Sayısal Entegrasyon Yöntemleri, Olay Tespiti ve Analitik–Sayısal Doğrulama

> Araştırma notu · proje: gezegen etrafında atılan cismin yörüngesi
> Tarih: 2026-12-27 · Tüm URL'ler 2026-12-27'de okundu; erişilemeyenler kaynakçada işaretli
> Bağımlı notlar: 02 (iki-cisim), 03 (Kepler), 05 (kaçış/SOI), 07 (J2), 08 (atmosfer), 09 (itki), 10 (çarpışma)
>
> Kapsam: hareket denkleminin birinci mertebe sisteme çevrilmesi ve ölçekleme; Euler / RK4 / RK45 /
> DOP853; `solve_ivp` toleransları (`rtol`, `atol`, `max_step`); sert (stiff) problemler; semplektik
> yöntemler (velocity Verlet, Yoshida 4); korunum kontrolleri (enerji, açısal momentum, eksantriklik
> vektörü, faz); olay tespiti ve `events` (çarpışma, kaçış, SOI, atmosfer, yakıt); evrensel değişkenli
> analitik Kepler referansı; doğrulama protokolü ve pytest önerileri.
>
> **Kısa cevap:** Proje için varsayılan entegratör **`solve_ivp(method="DOP853")`, boyutsuz değişkenler,
> `rtol=1e-10…1e-12`, `atol` vektörel (veya boyutsuzda skaler `1e-12`)** olmalı; çarpışma yüzeyi
> `terminal=True, direction=-1` olayı ile bulunup **yeniden başlatılmalı**; teğet (grazing) olaylar
> işaret değiştirmediği için kaçırılır (ölçtüm: periapsi yüzeyin **5 m altına** dalan bir elipste bile
> 0 olay) — ayrıca `max_step`/dense çıktı ile `g` minimumu izlenmeli. **RK4 sadece eğitim/karşılaştırma
> için**: dairesel 7000 km yörüngede N=100 adım/tur ile 100 turda açı hatası 8.3e-3 rad, enerji kaybı
> 1.7e-5 (tur başına 1.7e-7, h⁵ ölçekli); 1000 turda 1.7e-4. **Velocity Verlet/Yoshida 4** uzun
> entegrasyonda enerjiyi sınırlı salınımda tutar (1000 turda Verlet max 3.9e-6, Yoshida 2.6e-10) ama
> **faz hatası birikir** (Verlet dairesel: tur başına −82.68/N² rad); dolayısıyla `e≠0` ve uzun süre
> için semplektik, konum doğruluğu gereken kısa/orta süre için adaptif DOP853 daha ucuz: 10 turda
> 1e-9 bağıl konum hatası DOP853 ile **2570 RHS değerlendirmesi**, RK4 ile ~64 000. Hız-bağımlı
> kuvvet (sürükleme, itki) varsa Verlet semplektik değildir; DOP853/RK45 kullanılmalı.

---

## 0. Bir bakışta

- **Denklem:** $\ddot{\mathbf r}=-\mu\,\mathbf r/r^3+\mathbf a_{\rm ek}$; durum $\mathbf y=[\mathbf r;\mathbf v]$
  (6 bileşen; düzlemsel testte 4). $\mathbf a_{\rm ek}$: sürükleme (08), itki (09), $J_2$ (07).
  Jeosantrik $J_2$ ivmesi konuma bağlıdır (muhafazakâr) → Verlet'te sorun çıkarmaz; sürükleme
  $\mathbf v_{\rm rel}=\mathbf v-\boldsymbol\Omega\times\mathbf r$'ye, itki $\hat{\mathbf v}$'e bağlıdır
  (hız-bağımlı) → semplektik değil [6].
- **Ölçekleme:** $L=r_0$ (veya $R$), $T=\sqrt{L^3/\mu}$, $V=\sqrt{\mu/L}=L/T$. O zaman $\tilde v_c=1$,
  $\tilde T=2\pi$, $\tilde\varepsilon=-1/2$, $\tilde h=1$ ve denklem
  $\tilde{\mathbf r}''=-\tilde{\mathbf r}/\tilde r^3+\tilde{\mathbf a}_{\rm ek}$ olur. Sayısal
  değerler ~1 mertebesine iner; tolerans ve `atol` yorumu netleşir [1].
- **Ölçeklemenin önemi (ölçüldü):** boyutsuz sistemde `rtol=1e-12` + **skaler** `atol=1e-6` →
  100 turda konum hatası **6.5e-3**; `atol=1e-12` → **1.9e-9** [kendi ölçümüm]. SI'da aynı
  hata bileşenleri karıştırır: konum ~7e6, hız ~7.5e3 → skaler `atol=1e-6` hız için 1e-10 bağıl,
  konum için 1.4e-13 bağıl demektir. `atol` vektörel verilmeli veya her şey boyutsuz olmalı [1].
- **Euler neden yetmez (ölçüldü):** açık Euler, dairesel 7000 km, N=1000 adım/tur → 1 turda konum
  hatası **%36**, enerji kaybı **%6.8**; N=10⁴ → %3.8, %0.78; 100 turda N=10⁴ → konum hatası **%726**,
  enerji %85. Hata $h^1$: %1 doğruluk için ~10⁵ adım/tur, $10^{-6}$ için ~$10^8$ adım/tur.
  Semplektik Euler bile 1. mertebe (N=1000'de 1.8e-4) → yetersiz.
- **RK4 (ölçüldü):** tek turda konum hatası N=50…800 için `p=4.34, 4.20, 4.11, 4.06` → $O(h^4)$
  (yerel $O(h^5)$ [3]). Dairesel yörüngede enerji kaybı **tur başına $1.71\times10^3(h/T)^5$**
  (N=100→800: 1.71e-7, 5.34e-9, 1.67e-10, 5.22e-12; oran **32**) — h⁴ terimi dairesel simetride
  iptal olur; $e=0.7$'de ise salınım genliği $h^4$ (oran → 16). Kayıp **zamanla doğrusal birikir**
  (1→1000 tur: $1.71\times10^{-7}\to1.71\times10^{-4}$); $e=0.7$, N=100/tur, 100 turda
  $\Delta\varepsilon/\varepsilon_0=+0.287$ ve $r/r_0=4.06$ (yörünge şişer).
- **RK45 / DOP853 (ölçüldü, 10 tur, dairesel 7000 km):** DOP853 `rtol=1e-9` → 2570 RHS, hata 8.4e-10;
  `rtol=1e-12, atol=1e-9` → 6050 RHS, 1.1e-11; RK45 aynı toleranslarda 7694 / 29288 RHS ve
  7.7e-7 / 9.0e-10. DOP853 12 aşamalı 8(7) gömülü çift, 7. mertebe dense output [1][2];
  SciPy "yüksek doğruluk (küçük `rtol`, `atol`) için DOP853" önerir [1].
- **Sert (stiff) problem:** alçak irtifada yoğunluk $e^{-h/H}$ ile patlar, sürükleme zaman ölçeği
  yörünge periyodundan çok kısa olur; açık RK adımı bu ölçeğe takılır. SciPy reçetesi: "çok sayıda
  iterasyon, ıraksama veya başarısızlık → problem sert olabilir, `Radau`/`BDF`" [1].
- **Semplektik (ölçüldü):** ayrık Hamiltonian $H=T(\mathbf p)+V(\mathbf q)$ için Strang/velocity
  Verlet 2. mertebe, zaman-tersinir, enerji salınımı **sınırlı** (1000 turda max 3.87e-6 ≈ 10 turdaki
  değer; N ikiye katlanınca 16'ya bölünüyor). Yoshida 4 (üçlü sıçrama, 3 ivme/$h$) $O(h^4)$: 1000 turda
  max 2.6e-10. Ama **faz** birikir: Verlet dairesel tam olarak tur başına $-82.68/N^2$ rad
  ($=-(2\pi/3)(\omega h)^2$) [kendi ölçümüm]; 100 turda N=100 → 0.83 rad, N=200 → 0.21 rad.
- **Enerji korunumu tek başına doğrulama değildir:** semplektik yöntem "gölge" (shadow) bir
  Hamiltonian'ı korur [8][11], gerçek çözümden fazı kayar. Bağımsız doğrulama: **analitik Kepler
  çözümüyle konum/hız karşılaştırması** (evrensel değişken [10], doğrulandı: 10 turda 2.4 mm).
- **Olay doğruluğu (ölçüldü):** `DOP853`, `rtol=1e-9` → çarpma zamanı 0.035 µs hata; `rtol=1e-6` → 0.67 ms;
  `rtol=1e-12` → 0.2 ns mertebesi. Çarpma noktasında $\lVert\mathbf r\rVert-R=10^{-9}$ m.
- **Olay tuzakları (ölçüldü):** (i) $g(t_0)=0$ ise olay **t=0'da** tetiklenir → başlangıcı yüzeyin
  tolerans kadar içine/dışına kaydır; (ii) $g$ işaret değiştirmeyen teğet kökler kaçırılır: periapsi
  $R-5$ m'ye dalan yörüngede 0 olay, dense grid'de $\min g=-5$ m; (iii) `direction` yanlış seçilirse
  giriş/çıkış karışır; (iv) sekmeden sonra entegratör **yeniden başlatılmalı** (ölçüldü: 4 sekmede
  enerji kaybı ~5e-13).
- **Karar tablosu (özet):** analitik Kepler + olay eşikleri (enerji, SOI, çarpışma) → **analitik**
  (yörünge elemanları sabitse); sürükleme/itki/J2 açık → **DOP853**; uzun (≥10²–10³ tur) gösteri ve
  enerji estetiği → **Verlet (N≥200/tur) veya Yoshida 4 (N≥50–100/tur)**; eğitim/karşılaştırma →
  **RK4 (N≥400/tur; e=0.7 için ≥800)**. Ayrıntı: §2–§4, Tablo 3; tüm ölçümler Ek C.

---

## 1. Hareket denklemi, durum vektörü ve ölçekleme

### 1.1 Denklem ve ek ivmeler

$$\ddot{\mathbf r}=-\frac{\mu}{r^3}\mathbf r+\mathbf a_{\rm ek},\qquad
\mathbf a_{\rm ek}=\mathbf a_D+\mathbf a_T+\mathbf a_{J_2}\ (+\cdots),\qquad r=\lVert\mathbf r\rVert .$$

| Terim | İfade | Bağlılık | Kaynak |
|---|---|---|---|
| Merkezî çekim | $-\mu\mathbf r/r^3$ | konum | 01, 02 |
| Sürükleme | $-\tfrac12\rho(h)\,(C_DA/m)\,\lVert\mathbf v_{\rm rel}\rVert\mathbf v_{\rm rel}$, $\mathbf v_{\rm rel}=\mathbf v-\boldsymbol\Omega\times\mathbf r$ | konum, **hız** | 08 |
| İtki | $(T/m)\,\hat{\mathbf u}(t)$; sabit kütle akışı $\dot m=-T/(I_{sp}g_0)$ | hız (yön) / zaman / kütle | 09 |
| $J_2$ | $-\tfrac32 J_2\mu R^2/r^5\,[(1-5z^2/r^2)x,\ (1-5z^2/r^2)y,\ (3-5z^2/r^2)z]$ | konum (muhafazakâr) | 07 |

> Tasarım notu: $J_2$ ivmesi bir potansiyelin ($V_{J_2}\propto -r^{-3}(3\sin^2\phi-1)$) gradyanıdır,
> dolayısıyla toplam enerji korunur ve Verlet uygulanabilir [7][8]. Sürükleme ve itki (yön) hıza
> bağlıdır; Verlet'in varsayımı "ivme yalnızca konuma bağlı" olduğundan [6] bu terimler açıkken
> semplektik özellik kaybolur (§4.3).

### 1.2 Birinci mertebe sistem

$$\frac{d}{dt}\begin{bmatrix}\mathbf r\\ \mathbf v\end{bmatrix}
=\begin{bmatrix}\mathbf v\\ -\mu\mathbf r/r^3+\mathbf a_{\rm ek}(t,\mathbf r,\mathbf v)\end{bmatrix}
=:f(t,\mathbf y),\qquad \mathbf y\in\mathbb R^{6}\ (düzlemde\ \mathbb R^4).$$

Düzlemsel modda $\mathbf r=(x,y)$, $\mathbf v=(u,w)$; 3B sürükleme/itki için 6 (ve sabit itkide
yakıt için 7. bileşen $m$ veya $m(t)$ dışarıdan). Korunum nicelikleri (§6):
$\varepsilon=\tfrac12v^2-\mu/r$ (özgül enerji, J/kg), $\mathbf h=\mathbf r\times\mathbf v$ (özgül açısal
momentum, m²/s), eksantriklik vektörü $\mathbf e=(\mathbf v\times\mathbf h)/\mu-\hat{\mathbf r}$.

### 1.3 Boyutsuzlaştırma

$L$ uzunluk, $T=\sqrt{L^3/\mu}$, $V=\sqrt{\mu/L}=L/T$ alınır: $\mathbf r=L\tilde{\mathbf r}$, $t=T\tau$,
$\mathbf v=V\tilde{\mathbf v}$. Türev zinciriyle (türetme):

$$\tilde{\mathbf r}'=\tilde{\mathbf v},\qquad
\tilde{\mathbf v}'=-\frac{\tilde{\mathbf r}}{\tilde r^3}+\tilde{\mathbf a}_{\rm ek},\qquad
\tilde{\mathbf a}_{\rm ek}=\frac{L^2}{\mu}\,\mathbf a_{\rm ek}.$$

| Nicelik | Ölçek | Değer (birim çember $r_0=L$) | Örnek: $L=r_0=7000$ km, Dünya |
|---|---|---|---|
| Uzunluk | $L$ | $1$ | $1$ birim $=7.000\times10^6$ m |
| Zaman | $T=\sqrt{L^3/\mu}$ | $1$ rad; periyot $2\pi$ | 1 birim $=928.1$ s; $T_{\rm orb}=5828.5$ s |
| Hız | $V=\sqrt{\mu/L}$ | $1$ (dairesel) | 7546.05 m/s |
| Özgül enerji | $V^2=\mu/L$ | $-1/2$ | $-2.84715\times10^7$ J/kg |
| Özgül açısal momentum | $LV=\sqrt{\mu L}$ | $1$ | $5.2820\times10^{10}$ m²/s |
| İvme | $V/T=\mu/L^2$ | $1$ | 8.131 m/s² |
| $J_2$ ivmesi (yüzey) | $\mu/L^2$ | $\approx\tfrac32J_2(R/L)^2$ | $1.6\times10^{-3}$ (göreli) |
| Sürükleme (LEO) | $\mu/L^2$ | $\tfrac12\rho C_DA/m\, V^2 L^2/\mu$ | $\sim10^{-8}$–$10^{-6}$ (400 km'de) |

**Neden önemli (kondisyon ve tolerans):**
1. Adaptif çözücü hatayı $\text{atol}+ \text{rtol}\,|y_i|$ ile ölçer [1]; bileşenlerin ölçekleri farklıysa
   (SI: $|r|\sim7\times10^6$, $|v|\sim7\times10^3$) skaler `atol` bir bileşende gevşek, diğerinde sıkı olur.
2. Boyutsuzlaştırmada tüm bileşenler $O(1)$; `rtol` ve `atol` aynı "sayı" anlamına gelir. Ölçüm:
   boyutsuz `rtol=1e-12`, `atol=1e-6` → 6.5e-3 hata (tolerans `atol`'a takıldı); `atol=1e-12` → 1.9e-9.
3. Kayan nokta çözünürlüğü: bir konum bileşeni 7e6 m ise 1 ULP $\approx 7\times10^6\cdot2^{-52}
   \approx 1.6\times10^{-9}$ m [9]. Yani 1 nm altı konum doğruluğu SI'da zaten temsil edilemez;
   boyutsuzlaştırma bunu değiştirmez ama "$10^{-12}$ bağıl" hedefinin anlamını netleştirir.
4. Ölçekleme ayrıca türetilmiş büyüklükleri sabitler: $\tilde v_{\rm esc}=\sqrt2$,
   $\tilde v_\infty=\sqrt{2\tilde\varepsilon}$, $\tilde T=2\pi\tilde a^{3/2}$; test eşikleri
   (enerji 0, SOI, yüzey) boyutsuz sayılarla karşılaştırılır.

**Ölçek seçimi:** $L=r_0$ (ilk konum) doğaldır; $L=R$ seçilirse yüzey $R=1$ olur, $h$ doğrudan
$\tilde r-1$'dir. İki seçim de geçerlidir; raporlarda fiziksel birimlere geri ölçekleme yapılmalı.

---

## 2. Tek adımlı yöntemler

### 2.1 Euler (neden yetersiz)

- Açık Euler: $\mathbf y_{n+1}=\mathbf y_n+h f(t_n,\mathbf y_n)$; yerel hata $O(h^2)$, global $O(h)$
  (1. mertebe). Semplektik değildir; enerji tek yönlü sürüklenir [5][8].
- Semplektik (sendik) Euler: $\mathbf v_{n+1}=\mathbf v_n+h\,\mathbf a(\mathbf r_n)$, sonra
  $\mathbf r_{n+1}=\mathbf r_n+h\,\mathbf v_{n+1}$; enerji salınımı $O(h)$ sınırlıdır [5] ama yine 1. mertebe.

**Ölçüm (dairesel 7000 km, 1 tur):**

| Yöntem | N/tur | Konum hatası | $\max\lvert\Delta\varepsilon\rvert/\lvert\varepsilon_0\rvert$ | Not |
|---|---|---|---|---|
| açık Euler | 1000 | 3.59e-1 (%36) | 6.8e-2 (%6.8) | enerji tek yönlü düşer |
| açık Euler | 10 000 | 3.78e-2 | 7.8e-3 | $h^1$; 100 turda konum %726, enerji %85 |
| semplektik Euler | 1000 | 1.76e-4 | 3.95e-5 (sınırlı) | 1. mertebe; 100 turda salınım 0.40 |
| semplektik Euler | 100 000 | 1.76e-8 | 3.95e-9 | $O(h)$: 10× adım → 10× hata |

Sonuç: Euler yalnızca "yanlış örnek" olarak kullanılır. Projede girilmemeli (veya açıkça
"naif" seçeneği olarak etiketlenip uyarı verilmeli).

### 2.2 Klasik 4. mertebe Runge–Kutta (RK4)

$$\mathbf y_{n+1}=\mathbf y_n+\tfrac{h}{6}(\mathbf k_1+2\mathbf k_2+2\mathbf k_3+\mathbf k_4),$$
$$\mathbf k_1=f(\mathbf y_n),\ \mathbf k_2=f(\mathbf y_n+\tfrac h2\mathbf k_1),\
\mathbf k_3=f(\mathbf y_n+\tfrac h2\mathbf k_2),\ \mathbf k_4=f(\mathbf y_n+h\mathbf k_3).$$

Yerel kesme hatası $O(h^5)$, toplam (global) hata $O(h^4)$ [3]; 4 aşama = 4 RHS değerlendirmesi/adım
(ayrıca FSAL yok). Enerji korumaz: dairesel yörüngede **içeri doğru sarmal** (enerji kaybı), $e\neq0$
problemlerde işarete göre dışa sarmal olabilir (ölçüm: $e=0.7$, 100 turda $+28.7\%$).

**Ölçümler (dairesel 7000 km):**

| N/tur | 1 tur konum hatası | $p$ (ardışık) | 10 tur konum hatası | 10 tur $\Delta\varepsilon/\varepsilon_0$ |
|---|---|---|---|---|
| 100 | 6.16e-5 | 4.34 | 1.03e-4 | 1.71e-6 |
| 200 | 3.05e-6 | 4.20 | 3.92e-6 | 5.34e-8 |
| 400 | 1.65e-7 | 4.11 | 1.66e-7 | 1.67e-9 |
| 800 | 9.55e-9 | 4.06 | 7.94e-9 | 5.22e-11 |
| 1600 | 5.72e-10 | — | 4.18e-10 | 1.63e-12 |
| 3200 | — | — | 2.48e-11 | 7.3e-14 |

- **Enerji kaybı zamanla doğrusal:** dairesel, N=100/tur, 1→10→100→1000 tur:
  $\Delta\varepsilon/\varepsilon_0=1.71\times10^{-7}\to1.71\times10^{-6}\to1.71\times10^{-5}
  \to1.71\times10^{-4}$; 1000 turda $r/r_0=0.99983$, yani periyot değişir ve **faz kayması** doğar.
- **Adım ölçeklemesi:** dairesel $|\Delta\varepsilon/\varepsilon_0|$/tur $\approx 1.71\times10^3/N^5$
  (N katlanınca 32); eksantrik $e=0.7$'de tek turdaki max salınım oranı → 16 ($h^4$).
- **$e=0.7$ (rp=7000 km), 100 tur, N=100/tur:** $\Delta\varepsilon/\varepsilon_0=+0.287$,
  $r/r_0=4.06$ — yörünge fiziksel olarak bozulur. $e\ne0$'da 10 tur ve $10^{-8}$ hedefi için
  N≥800–1600/tur gerekir.

RK4 "yeterli" sayılacaksa kriter: tek turda $O(h^4)$ doğrulaması görülmeli ve **en az 100 tur**
için enerji kaybı bütçesi (ör. $|\Delta\varepsilon/\varepsilon_0|<10^{-8}$, N≥400/tur dairesel)
kontrol edilmeli. $e>0.5$ için N≥800/tur.

### 2.3 Gömülü çiftler: RK45 (Dormand–Prince) ve DOP853

- **Dormand–Prince 5(4)** (RK45): 7 aşama, FSAL sayesinde **6 RHS/adım**; 5. ve 4. mertebe iki çözümün
  farkı yerel hata tahminidir; adım 5. mertebe çözümle ilerler ("local extrapolation") [1][4][14].
  MATLAB/Octave `ode45`'in varsayılanı [4]. Dense output 4. dereceden polinom [1].
- **DOP853:** 12 aşamalı 8(7) gömülü çift (Hairer–Nørsett–Wanner; Fortran DOP853'in Python uyarlaması),
  7. mertebe dense output [1][2]. SciPy: "yüksek doğruluk (küçük `rtol`, `atol`) için önerilir" [1].
- **Adım kontrolü (standart uygulama):** her adımda hata tahmini $e_n$ hesaplanır; kabul koşulu
  $e_n\le1$ (ölçekli norm: $\text{atol}_i+\text{rtol}|y_i|$); kabulde $h_{\rm yeni}=h\cdot0.9\cdot e_n^{-1/(p+1)}$
  (güvenlik 0.9, sınırlar 0.2–5). Reddedilen adım tekrarlanır. Bu, `solve_ivp`'in içinde olur [1].
- **Ölçüm (10 tur, dairesel 7000 km; `solve_ivp`, `y0=[r0,0,0,vc]`):**

| Yöntem | `rtol`/`atol` | RHS (`nfev`) | Adım | Bağıl konum hatası |
|---|---|---|---|---|
| RK45 | 1e-6 / 1e-6 | 2042 | 291 | 1.11e-3 |
| RK45 | 1e-9 / 1e-9 | 7694 | 1205 | 7.70e-7 |
| RK45 | 1e-12 / 1e-9 | 29 288 | 4804 | 9.0e-10 |
| RK45 | 1e-13 / 1e-9 | 45 506 | 7551 | 9.5e-11 |
| DOP853 | 1e-6 / 1e-6 | 1106 | 92 | 3.07e-5 |
| DOP853 | 1e-9 / 1e-9 | 2570 | 214 | 8.4e-10 |
| DOP853 | 1e-12 / 1e-9 | 6050 | 504 | 1.1e-11 |
| DOP853 | 1e-13 / 1e-9 | 8234 | 686 | 6.9e-13 |

Aynı doğruluk için DOP853, RK45'ten 3–10× daha az RHS kullanır; $10^{-9}$ hedefi için DOP853
~2570 RHS, sabit adımlı RK4 ~64 000 RHS (N=1600/tur × 10 tur × 4). Adaptif yöntem bu iş yükünde
~25× daha ucuz.

### 2.4 Sert (stiff) problemler

Nerede sertleşir: (i) yoğun atmosferde sürükleme zaman ölçeği $\tau_D=2\beta/(\rho v_{\rm rel})$
(08) periyottan çok küçük; (ii) çok yakın geçiş/çarpışma öncesi $r\to R$; (iii) yüksek itki veya
kütle değişimiyle birleşen ani manevralar; (iv) çok küçük $h$'yi zorlayan bir olay (grazing).

- Açık RK ailesinin kararlılık bölgesi küçüktür; sert problemlerde patlar [3][1].
- SciPy: "şüphedeysen önce RK45 dene; olağandışı çok iterasyon, ıraksama veya başarısızlık varsa
  problem büyük olasılıkla serttir, `Radau` veya `BDF` kullan" [1]. (İkisi de Jacobian ister;
  bizim 6–7 bileşenli sistemde analitik Jacobian kolayca yazılır.)
- Uygulama reçetesi: sürükleme açıkken ve $h<100$ km'ye inen yörüngelerde `Radau`/`LSODA`'ya geç;
  ya da sürüklemeyi **operatör ayrıştırması**yla (yörünge adımı + sürükleme alt adımı) işle.
  Sertleşme testi: aynı problem için DOP853'ün `nfev`/adım sayısı 10× artıyorsa veya `max_step`
  aktif hâle geliyorsa sertlik şüphesi.

### Tablo 3 — Yöntem karşılaştırması

| Yöntem | Mertebe (yerel/global) | RHS/adım | Hata tahmini | Semplektik? | Zaman-tersinir? | Enerji davranışı | Ne için |
|---|---|---|---|---|---|---|---|
| Açık Euler | 2 / 1 | 1 | yok | hayır | hayır | tek yönlü sürüklenme | kullanma |
| Semplektik Euler | 2 / 1 | 1 | yok | evet | evet (sendik) | sınırlı $O(h)$ | kavram gösterimi |
| RK4 | 5 / 4 | 4 | yok (sabit $h$) | hayır | hayır | lineer kayma/kazanç | eğitim, taban çizgi, yakınsama testi |
| RK45 (Dormand–Prince) | 5(4) | 6 (FSAL) | gömülü 5−4 | hayır | hayır | yavaş kayma | genel amaç, orta tolerans |
| DOP853 | 8(7) | 12 | gömülü 8−7 | hayır | hayır | çok yavaş kayma | yüksek doğruluk, proje varsayılanı |
| Velocity Verlet (KDK) | 3 / 2 | 1 (önbellekle) | yok | evet | evet | **sınırlı salınım** | uzun zaman, $T+V$ ayrışabilir |
| Yoshida 4 | 5 / 4 | 3 | yok | evet | evet | sınırlı salınım ($10^{-14}$ taban) | uzun zaman, 4. mertebe |
| Radau / BDF | değişken | çok (Jac.) | var | hayır | hayır | kayma | sert (sürükleme, yakın geçiş) |

---

## 3. Adım kontrolü ve tolerans reçetesi

### 3.1 `solve_ivp` tolerans semantiği [1]

"Çözücü yerel hata tahminlerini `atol + rtol*abs(y)`'nin altında tutar. `rtol` göreli doğruluğu
(doğru basamak sayısı), `atol` mutlak doğruluğu (doğru ondalık sayısı) kontrol eder." Varsayılanlar
`rtol=1e-3`, `atol=1e-6` — yörünge işi için **fazla gevşek**. Farklı ölçekli bileşenler için
`atol` dizi (shape `(n,)`) verilebilir [1].

**Uygulama reçetesi (bu proje):**
- **Boyutsuz çalış:** `rtol=1e-10…1e-12`, `atol=1e-12` (skaler) veya `atol=[1e-12]*n`. Hedef:
  10 turda konum $<10^{-9}$, 100 turda $<10^{-8}$.
- **SI çalışılırsa:** `atol=[1e-4,1e-4,1e-7,1e-7]` (m, m/s) gibi vektörel; `rtol=1e-11…1e-12`.
- `max_step = T/50 … T/200` (olayların kaçmaması ve örnekleme için); `first_step` genelde bırakılır.
- `dense_output=True` (olay sonrası konum, teğet kontrolü, grafik için); bellek için `t_eval` ile isteğe bağlı.
- `rtol` tabanı: SciPy, `rtol < 2.22e-14` ise uyarı verip `max(rtol, 2.220446049250313e-14)` uygular
  [ölçüm: `UserWarning: At least one element of rtol is too small...`]. `rtol=1e-14`/`1e-15` aynı
  `nfev`'i (99 218) verdi → pratik taban ~2e-14; bunun altına inmek anlamsız.
- **`atol` tuzağı (ölçüm, 100 tur, dairesel, boyutsuz):**

| `rtol` | `atol` | `nfev` | Konum hatası |
|---|---|---|---|
| 1e-12 | 1e-6 | 10 058 | **6.50e-3** |
| 1e-12 | 1e-9 | 24 158 | 2.46e-6 |
| 1e-12 | 1e-12 | 53 126 | 1.86e-9 |
| 1e-13 | 1e-13 | 70 886 | 1.66e-10 |

- **SI'daki karşılık (ölçüm, 100 tur, DOP853):** `rtol=1e-12, atol=1e-6` → 6.41e-10 (60 026 RHS);
  `atol` dizisi `[1e-9,1e-9,1e-12,1e-12]` → 6.99e-10 (59 330 RHS); `rtol=1e-13, atol=1e-9` → 6.59e-11
  (81 674 RHS). Yani SI'da varsayılan `atol=1e-6` bu yörünge için zararsız; boyutsuzda felaket.
- **Yuvarlama tabanı:** makine epsilonu (IEEE binary64) $2^{-52}\approx2.22\times10^{-16}$
  (birim yuvarlama $u=2^{-53}\approx1.11\times10^{-16}$) [9]. Rastgele yürüyüşle biriken yuvarlama
  hatası ~$\sqrt{N_{\rm adım}}\,\epsilon$ (Brouwer yasası; WHFast makalesinde enerji hatası için
  açıkça kullanılır [17]). 10⁶ adımda $\sim10^{-13}$ taban beklenir.

**Ölçülen yuvarlama tabanı (Verlet, dairesel, 10 tur — $\max\lvert\Delta\varepsilon\rvert/\eps_0$):**

| N/tur | 10⁴ | 10⁵ | 10⁶ |
|---|---|---|---|
| de_max | 6.3e-14 | 2.3e-13 | 5.4e-13 |
| konum hatası | 8.3e-6 | 8.3e-8 | 8.0e-10 |

Yani adım küçüldükçe hata önce $h^2$ ile düşer, ~$10^{-13}$ tabanına oturur; $h$'yi daha da
küçültmek sadece yuvarlama gürültüsünü artırır. "Optimum $h$" = kesme + yuvarlama dengesi.

---

## 4. Semplektik yöntemler

### 4.1 Ayrışabilir Hamiltonian ve velocity Verlet (KDK)

$H(\mathbf q,\mathbf p)=T(\mathbf p)+V(\mathbf q)$, $T=\tfrac12\lVert\mathbf p\rVert^2$ (birim kütle),
$V=-\mu/r$. Strang ayrıştırması (üslerin simetrik çarpımı) "kick–drift–kick" verir [5][6]:

$$\mathbf v_{n+1/2}=\mathbf v_n+\tfrac h2\mathbf a(\mathbf r_n),\qquad
\mathbf r_{n+1}=\mathbf r_n+h\,\mathbf v_{n+1/2},\qquad
\mathbf v_{n+1}=\mathbf v_{n+1/2}+\tfrac h2\mathbf a(\mathbf r_{n+1}).$$

- Simetrik ve **zaman-tersinir**; 2. mertebe (global $O(h^2)$), yerel $O(h^3)$ [6].
- Enerji **kaymaz**, $O(h^2)$ genlikle salınır [6][8]; korunan nicelik "gölge Hamiltonian"dır [8][11].
- Adım başına **1 yeni ivme** (önceki $\mathbf a(\mathbf r_n)$ önbellekten) → ucuz.
- **Sabit adım şart:** adım değişince basit Verlet formülü düzeltme ister [6]; semplektik koruma
  (kanonik 2-form) sabit $h$'de geçerlidir. Adaptif adım → korunum kaybolur (koruyucu düzeltmeler
  ayrı bir konu, §4.4).

**Ölçüm (dairesel, $\max\lvert\Delta\varepsilon\rvert/\lvert\varepsilon_0\rvert$, 10 tur):**
N=100: 3.87e-6; 200: 2.43e-7; 400: 1.52e-8; 800: 9.51e-10; 1600: 5.95e-11 (tam 16×).
**1000 tur aynı N=100'de:** max 3.87e-6 — 10 turdaki değerle aynı → **büyüme yok** (sınırlı).

**Ama faz:** dairesel, 100 tur sonunda açı hatası: N=100 → −0.8256 rad; 200 → −0.2066; 400 → −0.0517;
(kontrol: N=1000 → −8.27e-3, 2000 → −2.07e-3, 4000 → −5.17e-4). Ampirik tam kural (bu test için):
$\Delta\theta\approx-82.68/N^2$ rad/tur $=-(2\pi/3)(\omega h)^2$ rad/tur. 10 tur sonunda **konum**
hatası: N=100: 8.25e-2; 200: 2.07e-2; 400: 5.17e-3; 800: 1.29e-3; 1600: 3.23e-4; 3200: 8.07e-5.

> Özet: Verlet enerjiyi "mükemmel" korur ama **fazı** $h^2$ ile kaybeder; $10^{-9}$ konum doğruluğu
> tek başına Verlet'le ~10⁶ adım/tur ister (pratik değil). Konum doğruluğu gereken yerde adaptif
> yüksek mertebe; onlarca–binlerce turluk enerji/kararlılık gösterisinde Verlet/Yoshida.

### 4.2 Yoshida 4. mertebe (üçlü sıçrama)

Simetrik 2. mertebe adım $S_2(h)$'in üçlü kompozisyonu [5][13]:

$$S_4(h)=S_2(w_1h)\,S_2(w_0h)\,S_2(w_1h),\qquad
w_1=\frac{1}{2-2^{1/3}}\approx1.351207,\quad w_0=-\frac{2^{1/3}}{2-2^{1/3}}\approx-1.702414 .$$

Adım başına 3 ivme değerlendirmesi (negatif $w_0$ geri adım); sıfır "ücretsiz öğlen" yok. Semplektik
ve tersinir; 4. mertebe [5][13][7]; enerji salınımı $O(h^4)$ (ölçüldü: N=100'de 7.2e-15 = yuvarlama
tabanı; $e=0.7$'de N=50…800 max: 1.4e-1, 7.9e-3, 6.8e-4, 4.5e-5, 2.8e-6 → oran →16).

**Ölçüm (dairesel, 10 tur konum hatası):** N=100: 9.08e-4; 200: 5.67e-5; 400: 3.54e-6; 800: 2.21e-7;
1600: 1.38e-8; 3200: 8.64e-10; 4096: 3.3e-10 (yuvarlama/faz karışımı). Tek tur oranları tam **4.00**.
100 tur, N=200 → 5.67e-4 rad; 1000 tur N=100 → max 2.6e-10 enerji (taban).

### 4.3 Sınırlar: hız-bağımlı kuvvetler, değişken adım

- Velocity Verlet'in türetimi "ivmenin yalnızca konuma bağlı" olduğunu varsayar [6]. Sürükleme
  ($\rho(h)\lVert\mathbf v-\boldsymbol\Omega\times\mathbf r\rVert(\cdot)$) ve yönlü itki ($\hat{\mathbf v}$)
  bu varsayımı bozar: enerji artık korunmaz (sürükleme azaltır), semplektik yapı ve gölge Hamiltonian
  argümanı çökmez ama **geçerli olmaz**; hata davranışı RK gibi "sürüklenen" olur.
- Yapılabilecekler: (i) sürükleme alt sistemini tam çözen operatör ayrıştırması (analitik sürükleme
  adımı: $\mathbf v$'yi $\exp(-\rho v\Delta t/\beta)$ benzeri çarpanla azaltmak) → parçalı semplektik;
  (ii) itki için "kick" alt adımı (sabit yön varsayımıyla); (iii) sürükleme/itki açıkken doğrudan
  **DOP853/RK45** kullanmak (öneri).
- Değişken adım: semplektik koruma sabit $h$'de; adım değişirse korunum bozulur [6]. Adaptif
  semplektik için özel şemalar gerekir (Seyrich & Lukes-Gerakopoulos 2012: simetrik semplektik +
  adım denetleyici, adaptif RK'dan hızlı/doğru [20]).
- Uzun yörünge korunumu için ölçek: yüzlerce–binlerce tur sorunsuz (yukarıdaki 1000 tur ölçümleri);
  milyonlarca tur (Gyr ölçeği) için semplektik düzelticiler ve Wisdom–Holman ayrıştırması gerekir
  (WHFast: 11. mertebe düzelticiler, enerji hatası Brouwer rastgele yürüyüşüne iner [17];
  WHFast512: 5 Gyr Güneş sistemi entegrasyonu [18]).

### 4.4 Gauss–Jackson (kısa not)

Perturbeli Kepler hareketi için Gauss–Radau kollokasyonuna dayanan ikinci mertebeden
öngörücü–düzeltici (Gauss–Jackson) şemaları literatürde geçer. Bu notta ayrıntısına girilmedi ve
bu oturumda konuyu doğrulayan bir kaynak toplanamadı (arXiv'ta "Gauss-Jackson" sorgusu boş döndü);
proje kapsamında gerekli değil, **doğrulanamadı** olarak işaretlenir.

---

## 5. Analitik referans çözümler

### 5.1 Elemanlar ve özel durumlar

$\varepsilon=\tfrac12v^2-\mu/r$, $h=\lVert\mathbf r\times\mathbf v\rVert$, $\alpha=1/a=-2\varepsilon/\mu$
($\alpha>0$ elips, $0$ parabol, $<0$ hiperbol); $p=h^2/\mu$; $e=\sqrt{1+2\varepsilon h^2/\mu^2}$;
periapsis $r_p=p/(1+e)$, apapsis $r_a=p/(1-e)$ (elips); $v_p=\sqrt{\mu(1+e)/r_p}$.

| Yörünge | Koşul | $a$ | Periyot | $f,g$ veya klasik çözüm |
|---|---|---|---|---|
| Dairesel | $e=0$ | $r$ | $2\pi\sqrt{r^3/\mu}$ | $\theta=n t$ |
| Elips | $-1<\varepsilon<0$ | $a>0$ | $2\pi\sqrt{a^3/\mu}$ | $M=E-e\sin E$ → $E$; $f,g$ (Ch. 5.2) |
| Parabol | $\varepsilon=0$ | $\infty$ | — | Barker: $t-t_p=\sqrt{2r_p^3/\mu}\,\tfrac12(D+D^3/3)$ |
| Hiperbol | $\varepsilon>0$ | $a<0$ | — | $M=e\sinh H-H$; $v_\infty=\sqrt{2\varepsilon}$ |

Not: sıfır enerjide $a$ tanımsızdır; $p$ ve $e$ ile çalış. Hiperbolde $r_p=p/(1+e)$ ve $v_\infty$,
çarpışma parametresi $b=h/v_\infty$.

### 5.2 Evrensel değişken formülasyonu (tüm konikler için tek çözücü)

Evrensel anomali $\chi$ ($\dot s=1/r$ tanımıyla ilişkili; ayrıntı [10]) ve $z=\alpha\chi^2$ için
Stumpff fonksiyonları:

$$c_2(z)=\begin{cases}(1-\cos\sqrt z)/z,&z>0\\ (\cosh\sqrt{-z}-1)/(-z),&z<0\\ \tfrac12-z/24+\cdots,&z\approx0\end{cases}\qquad
c_3(z)=\begin{cases}(\sqrt z-\sin\sqrt z)/z^{3/2},&z>0\\ (\sinh\sqrt{-z}-\sqrt{-z})/\sqrt{(-z)^3},&z<0\\ \tfrac16-z/120+\cdots,&z\approx0\end{cases}$$

Evrensel Kepler denklemi (kök bulunacak):
$$\sqrt{\mu}\,\Delta t=r_0\,\chi+\frac{r_0\dot r_0}{\sqrt{\mu}}\chi^2c_2(z)+(1-\alpha r_0)\chi^3c_3(z).$$

Çözümden $f,g$:
$$f=1-\frac{\chi^2}{r_0}c_2(z),\qquad g=\Delta t-\frac{\chi^3}{\sqrt{\mu}}c_3(z),\qquad
\dot f=\frac{\sqrt{\mu}}{r_0r}\big(\alpha\chi^3c_3(z)-\chi\big),\qquad \dot g=1-\frac{\chi^2}{r}c_2(z),$$
$$\mathbf r(t)=f\,\mathbf r_0+g\,\mathbf v_0,\qquad \mathbf v(t)=\dot f\,\mathbf r_0+\dot g\,\mathbf v_0 .$$
Bu, klasik Kepler denkleminin elips/parabol/hiperbol hepsini kapsayan genellemesidir; kapalı form
yoktur, kök bulma gerekir (Newton/Laguerre) [10]. Simge normalizasyonu kaynaklara göre değişir
([10]'da $\mu$ ölçekli $s$ yazımı vardır); yukarıdaki $\chi$ biçimi standart astrodinamik
kitaplarındaki (Curtis/Vallado) gösterimdir [21] ve aşağıdaki sayısal testle teyit edilmiştir.

**Doğrulama (bu notta koşturuldu):** $r_p=7000$ km, $e=0.7$; $t=0.25,1,3.3,10$ tur için evrensel
Kepler çözümü ile DOP853 (`rtol=1e-13`) arasındaki konum farkı: **5.3e-6 m, 1.5e-4 m, 2.7e-5 m,
2.4e-3 m**; hız farkı ≤2e-6 m/s. Bu, hem formüllerin hem de entegratörün bağımsız çapraz kontrolüdür.

> **Çok turlu uygulama tuzağı (ölçüldü):** kaba Newton başlangıcıyla $\Delta t=10.7\,T$ çağrısı
> ıraksadı (`|r|~3e7 m` saçma değer). Çözüm: eliptik yörüngede $\Delta t$'yi önce periyoda göre
> indirgemek, $\Delta t'=\Delta t-NT$ ($N=\lfloor\Delta t/T\rfloor$); bu haliyle 10.7T ve 11.9T'de
> analitik çözüm DOP853 ile **1e-3 m** uyumlu. Proje "çok turlu geçişler" (§03) için bu indirgemeyi
> varsayılan yapmalı.

### 5.3 Sayısal–analitik karşılaştırma protokolü

1. Aynı başlangıç durumundan analitik ($f,g$, periyot indirgemeli) ve sayısal çözüm üret.
2. Karşılaştırma metrikleri: $\lVert\mathbf r_{\rm num}-\mathbf r_{\rm an}\rVert/r_0$,
   $\lVert\mathbf v_{\rm num}-\mathbf v_{\rm an}\rVert/V$, faz farkı $\Delta\theta$, ve
   $t=T,2T,\dots$ örnekleri (tur sonları).
3. "Enerji korunumu testi" **tek başına** yetmez: semplektikler enerjiyi korurken fazı kaybeder;
   RK4 ise fazı $h^4$ ile iyi tutarken enerjiyi kaybeder. İki test birlikte raporlanır.
4. Periapsis geçişi olan $e\ge0.5$ yörüngelerde karşılaştırmayı periapsis yakınında da yap
   (adım denetimi ve olay doğruluğu için). Ölçüm (DOP853, $e=0.7$, tek tur, `rtol=1e-10`):
   49 adım; $h_{\min}=0.03$ s, $h_{\max}=2670$ s (oran ~77 000); adımların %67'si $r<r_{\rm orta}$
   bölgesinde → adaptif kontrol periapsis etrafında adımı gerçekten küçültüyor.

---

## 6. Korunum kontrolleri ve hata metrikleri

### 6.1 Tanımlar

$$\varepsilon=\tfrac12v^2-\frac{\mu}{r},\qquad
\mathbf h=\mathbf r\times\mathbf v,\qquad
\mathbf e=\frac{\mathbf v\times\mathbf h}{\mu}-\frac{\mathbf r}{r},\qquad
c_3=-\frac{\mu}{h^2}\,\mathbf h\times\mathbf e\ \text{(Laplace–Runge–Lenz)}.$$
Konik kimlikleri (test): $\varepsilon=-\mu/(2a)$ (elips), $h=\sqrt{\mu p}$,
$e=\sqrt{1+2\varepsilon h^2/\mu^2}$, $\mathbf r\cdot\mathbf v=\mu\dot r$.

### 6.2 Metrikler

| Metrik | Tanım | Neyi yakalar | Tuzak |
|---|---|---|---|
| Enerji hatası | $\lvert\Delta\varepsilon/\varepsilon_0\rvert$, $\Delta\varepsilon=\varepsilon-\varepsilon_0$ | RK sürüklenmesi, yanlış $h$ | $\varepsilon_0\to0$ (parabolik) ise bölme! O zaman $\lvert\Delta\varepsilon\rvert/V^2$ kullan |
| Açısal momentum | $\lVert\Delta\mathbf h\rVert/\lVert\mathbf h_0\rVert$ | merkezî kuvvet ihlali, $J_2$ karışımı | $J_2$'de $\mathbf h$ artık sabit değil (presesyon) |
| Eksantriklik vektörü | $\mathbf e$ (dairesel başlangıçta $\mathbf e_0=0$) | yörüngenin şekil bozulması; dairesel testte sürüklenme | $h\to0$'da sayısal gürültü |
| Faz hatası | $\Delta\theta=\operatorname{atan2}(y,x)\big|_{\rm num}-\theta_{\rm an}$ (mod $2\pi$) | semplektiklerin birikimi | çok turda $2\pi$ katlama |
| Konum hatası | $\lVert\mathbf r_{\rm num}-\mathbf r_{\rm an}\rVert/r_0$ | toplam | periapsiste büyür |
| Göreli tur/olay | $\lvert T_{\rm num}-T_{\rm an}\rvert/T$, olay zamanı | periyot, olay | — |

### 6.3 Ölçülen tablo (dairesel 7000 km; 100 tur için N=200/tur, "10 tur" sütunu N=100/tur)

| Yöntem | 10 tur max $\lvert\Delta\varepsilon/\varepsilon_0\rvert$ (N=100) | 1000 tur max (N=100) | 100 tur konum hatası (N=200) | 100 tur faz (N=200) | $\max\lVert\mathbf e\rVert$ (100 tur, N=200) |
|---|---|---|---|---|---|
| RK4 | 1.71e-6 | 1.71e-4 (lineer) | 2.66e-4 | +2.66e-4 rad | 3.5e-12 |
| Verlet | 3.87e-6 | **3.87e-6 (sınırlı)** | 2.06e-1 | −0.2066 rad | 1.3e-5 |
| Yoshida 4 | 2.58e-10 | **2.58e-10 (sınırlı)** | 5.67e-4 | +5.67e-4 rad | 3.2e-10 |
| DOP853 `rtol=1e-12` | — | — | 6.4e-10 | — | 1.1e-14 |

Not: Verlet'te 100 tur, N=200/tur için max 2.43e-7, tur sonu değeri 1.6e-10 (enerji salınımı sıfırı
geçiyor) — bu yüzden "max" metriği kullanılmalı. RK4 100 tur, N=200/tur konum hatası 2.66e-4'ün
tamamı faz kaymasıdır ($\Delta r/r\sim\lvert\Delta\varepsilon/\varepsilon\rvert$ 5.3e-7 kalır).
"10 tur" ve "1000 tur" N=100/tur değerleridir; Yoshida'nın ikisinde de aynı çıkması enerjinin
sınırlı olduğunu doğrular. Hücrelerdeki "—" ölçülmedi; hepsi bu notun Python koşularındandır (Ek C).

### 6.4 Kabul eşikleri (öneri)

| Kullanım | Konum hatası | $\lvert\Delta\varepsilon\rvert/\lvert\varepsilon_0\rvert$ | $\lVert\Delta\mathbf h\rVert/\lVert\mathbf h_0\rVert$ | Faz | Not |
|---|---|---|---|---|---|
| Etkileşimli önizleme (≤10 tur) | ≤1e-6 | ≤1e-8 | ≤1e-8 | ≤1e-6 rad | DOP853 `rtol=1e-10`; Verlet konum için yetersiz (~10⁶ adım/tur) |
| Rapor/analiz (≤100 tur) | ≤1e-8 | ≤1e-10 | ≤1e-10 | ≤1e-8 rad | DOP853 `rtol≤1e-12`; ölçülen 6.4e-10 ✓ |
| Uzun gösteri (≤10³ tur) | ≤1e-3 | sınırlı: Verlet ≤1e-6, Yoshida ≤1e-8 | ≤1e-6 | ≤0.1 rad | Verlet N≥200/tur; Yoshida N≥100/tur |
| Eğitim/demo | $O(h^4)$ testi geçmeli | testte ≤1e-8 (N≥400/tur, 100 tur) | ≤1e-8 | — | RK4 |
| Parabolik/hiperbolik kaçış | ≤1e-8 | $\lvert\Delta\varepsilon\rvert/V^2$ ≤1e-10 | ≤1e-10 | — | $v_\infty$ sabit kontrolü |

Cihaz epsilonu ve tavan: hedef toleranslar $10^{-14}$'ün altına inmemeli (`rtol` tabanı 2.2e-14 [1]);
100 tur için 1e-10–1e-12 bandı güvenli. 10³ tur sonunda 1e-13'ün altı yuvarlama gürültüsü.

---

## 7. Olay tespiti

### 7.1 Genel çerçeve

Olay: $g(t,\mathbf y(t))=0$ sıfırı. `solve_ivp` her adımın iki ucundaki $g$ değerlerinin **işaret
değiştirmesini** arar, bulduğunda adım içinde kök bulur (yoğun çıktı + kök bulma) [1]. Bu nedenle:
negatiften pozitife geçiş (`direction=+1`), pozitiften negatife (`direction=-1`), ya da her iki yön
(`direction=0`); `terminal=True` ise olay anında entegrasyon durur, `status=1` olur; `terminal=False`
ise kaydedilir ve devam edilir [1]. "Aynı adım içinde birden fazla sıfır geçişi olursa olaylar
kaçırılabilir" (SciPy dokümanı) [1] — teğet/duble kökler bu yüzden problemlidir (§7.4).

**Olay fonksiyonları tablosu (proje için):**

| Olay | $g(t,\mathbf y)$ | Yön | `terminal` | Not |
|---|---|---|---|---|
| Yüzey çarpması | $r-(R+r_b)$ | −1 (yaklaşım) | **True** | $r_b$: cisim yarıçapı; dışarısı $g>0$ |
| Yüzeyden ayrılma/sekme sonrası kontrol | aynı | +1 | False | sekmeden sonra yukarı hız |
| Etki küresi (SOI) giriş/çıkış | $r-r_{\rm SOI}$ | −1 / +1 | False (kaydet) veya True (mod değiştir) | 05 |
| Atmosfer arayüzü | $h-h_{\rm atm}$ ($h=r-R$) | −1 giriş, +1 çıkış | False | model geçişi; 08 |
| Kaçış enerjisi | $\varepsilon=v^2/2-\mu/r$ | +1 | False | sürükleme varsa asla $+$'ya geçmez; itki veya impuls ile geçer |
| Yakıt bitti | $m-m_{\rm dry}$ | −1 | **True** | $m(t)=m_0-\dot m t$ ise $t_e=(m_0-m_{\rm dry})/\dot m$; $m$ durum bileşeni olabilir |
| Yanma/impuls sonu | $t-t_{\rm burn}$ | +1 | False/True | zaman olayı |
| Periapsis / apoapsis | $\mathbf r\cdot\mathbf v$ | +1 (peri) / −1 (apo) | False | $\dot r=0$; 05, 03 |

### 7.2 Ölçülen olay zamanı doğruluğu

Test: $R=6371$ km'den 7000 m/s, 45° eğimle fırlatma; analitik çarpma zamanı (Kepler elemanlarından,
$e=0.7235$) $t_{\rm imp}=2348.403285$ s. Olay $g=r-R$:

| Yöntem | `rtol`/`atol` | `nfev` | $t_{\rm ev}-t_{\rm an}$ | Olay noktasında $r-R$ |
|---|---|---|---|---|
| RK45 | 1e-6 / 1e-3 | 116 | **+0.673 ms** | 0.0 m |
| RK45 | 1e-9 / 1e-6 | 284 | −0.99 µs | 9.3e-10 m |
| DOP853 | 1e-9 / 1e-6 | 269 | −0.035 µs | 0.0 m |
| DOP853 | 1e-12 / 1e-9 | 425 | −1.5e-7 ms (≈−0.15 ns) | −9.3e-10 m |
| DOP853 | 1e-13 / 1e-10 | 473 | −2.3e-8 ms | 9.3e-10 m |

Ayrıca SOI olayı: 12000 m/s, 20° fırlatma ($\varepsilon=+9.435\times10^6$ J/kg, $e=1.0398$,
$a=-21\,123$ km, $v_\infty=4344$ m/s); $r_{\rm SOI}=9.24\times10^8$ m geçişi
**$t=195\,423.29$ s**; olay durumunda $r/r_{\rm SOI}=1.0000000000000002$ → olay fonksiyonu kökü
makine hassasiyetinde tutuluyor. İtki enerji geçişi: 300 km'den $a_T=0.5$ m/s² teğetsel itki ile
$\varepsilon=0$ (parabolik) geçişi **$t=9371.02$ s**'de, `status=1` ile durdu.

**Yorum:** olay zamanı hatası entegratör toleransıyla ölçeklenir (≈ tolerans × zaman ölçeği);
`rtol=1e-9` ms altı, `1e-6` yarım milisaniye. Proje çıktısında olay zamanı **toleransla birlikte**
raporlanmalı (ör. "2348.403285 s ± 1 µs").

### 7.3 Terminal olmayan olaylar ve yeniden başlatma

- `terminal=False` olaylar `sol.t_events[k]` / `sol.y_events[k]` listelerine yazılır; entegrasyon
  devam eder. SOI çıkışı, atmosfer giriş/çıkışı, peri/apo geçişleri böyle kaydedilir.
- **Terminal olaydan sonra durum:** `sol.y_events[0][-1]` çarpışma **öncesi** durumdur
  ($\lVert\mathbf r\rVert=R$'ye tolerans içinde). Çarpışma sonrası hız 10'dan: sekme
  ($\mathbf v'=\mathbf v-2(\mathbf v\cdot\hat{\mathbf n})\hat{\mathbf n}$ elastsik) veya
  restitüsyon/sürtünme (10). Sonra **yeni bir `solve_ivp` çağrısı** yapılır: entegratörün adım
  geçmişi, dense output'u ve olay geçmişi sıfırlanır. Aksi hâlde eski interpolant süreksizlik
  sonrası geçersizdir.
- **Ölçüm (sekme):** aynı fırlatma 4 kez sekince her seferinde $t=2348.403285$ s; sekme sonrası
  $\Delta\varepsilon/\varepsilon_0\sim5\times10^{-13}$; $\lVert\mathbf r\rVert-R\sim10^{-9}$ m.
  Yani her sekme enerjiye ~$5\times10^{-13}$ ekler; 10⁴ sekmede ~$5\times10^{-9}$ (kabul eşiği 1e-8
  ise 10⁴ sekme sınırda).
- **`g(t0)=0` tuzağı (ölçüldü):** yüzeyden ($r=R$) dairesel hızla ($v=\sqrt{\mu/R}$) fırlatınca
  olay fonksiyonu $g(0)=0$ olduğundan olay **$t=0$'da** tetiklenir (`t_events=[0.]`, `status=1`).
  Çözüm: başlangıç noktasını tolerans kadar yüzeyin dışına ($R+10^{-6}$ m) koy veya olay
  fonksiyonuna $r\le R+\delta$ koşulu ekle; ya da `direction` ve "ilk adımdan sonra" bayrağı kullan.

### 7.4 Teğet (grazing) sıfırlar ve çoklu geçişler

Çift katlı kökte $g$ işaret değiştirmez → adım uçlarında işaret aynı kalır → **olay kaçırılır** [1].
Ölçüm ($r_a=R+400$ km, $r_p=R+\Delta$, `DOP853 rtol=1e-12`, `max_step=P/20`):

| $\Delta=r_p-R$ | Olay sayısı | Yoğun ızgarada $\min g$ | Yorum |
|---|---|---|---|
| $0$ m | 0 | $-3.6\times10^{-6}$ m | tam teğet; yuvarlama nedeniyle $\min g$ işareti belirsiz |
| $+1$ m | 0 | $+1.0$ m | değme; doğru davranış (olay yok) |
| $-1$ m | 0 | $-1.0$ m | **kaçırıldı** (çukur ~5 s) |
| $-5$ m | 0 | $-5.0$ m | **kaçırıldı** (çukur ~11 s) |

Nedeni: adaptif çözücü $g$'nin işaret değiştirdiği kısa aralığa adım uçları denk gelmiyor;
`max_step=P/20` (~265 s) çukur süresinden (~5–11 s) çok uzun. (Çukur süresi kestirimi: periapsiste
bağıl radyal ivme $v_p^2/r-\mu/r^2\approx0.30$ m/s² → $\Delta t\approx2\sqrt{2\lvert g_{\min}\rvert/a_{\rm rel}}$.)
**Çözümler:**
(i) yüzey/atmosfer gibi geometrik olaylarda `max_step`'i çukur süresine göre seç (bu örnekte
≤2 s → pratikte pahalı); (ii) her adımda dense output'un birkaç noktasında (ör. 5–10) $g$'yi
örnekleyip **yerel minimum** ara; $\min g<0$ ise sıfırı ikiye bölerek bul; (iii) periapsis
yüksekliğini **analitik elemanlardan** kontrol et ($r_p<R$ → çarpışma var, ayrıca "teğet mi?" bayrağı);
(iv) proje için en sağlamı: çarpışma olayı `terminal`, ama "grazing uyarısı" için adım başına
$r_{\min}$ izlemesi yapmak.

### 7.5 Olaylar için ek notlar

- **Yoğun olay:** `events=[...]` listesi; terminal olaylarda her birinin `t_events`'i dolu gelir.
  Olay fonksiyonu bir Python `def` olmalı ve `terminal`/`direction` nitelikleri **fonksiyon nesnesine**
  atanmalı (`g.terminal=True`) [1].
- **`nfev` maliyeti:** olay kök bulma ek RHS çağrısı yapar; ölçümde 425 → 473 RHS (rtol 1e-12→1e-13).
- **`sol.status`:** −1 başarısız, 0 aralık sonu, 1 terminal olay [1].
- **`direction`'ın önemi:** yüzey olayında `direction=-1` yerine `0` bırakılırsa, sekmeden hemen
  sonraki dışa gidişte olay tekrar tetiklenebilir; `+1` ise çarpmayı hiç görmez.
- **Olay zamanından sonra devam:** terminal olayla durduysan $t_{\rm hit}$'ten yeni $y$ ile başla;
  `t_eval` kullanarak örnekleme zamanlarını olay öncesi/sonrası ayrı üret.
- **SOI/atmosfer geçişlerinde model değişimi:** olay noktasında yeni kuvvet modeliyle yeniden başlat;
  süreksiz kuvvet, entegratörün hata kestirimini bozar (adım geçmişi sıfırlanmalı).

---

## 8. Doğrulama protokolü

### 8.1 Test vakaları (matris)

| # | Vaka | Başlangıç | Analitik referans | Beklenen | Neyi doğrular |
|---|---|---|---|---|---|
| T1 | Dairesel yüzey yörüngesi | $r=R=6371$ km, $v=\sqrt{\mu/R}=7909.79$ m/s | $T=2\pi\sqrt{R^3/\mu}=5060.84$ s; $\varepsilon=-\mu/(2R)$ | 10 tur konum ≤1e-9 (DOP853) | temel yörünge, ölçek |
| T2 | ISS yüksekliği (400 km) | $r=6771$ km, $v=7672.60$ m/s | $T=5544.86$ s, $e=0$ | aynı | LEO rejimi, dönem |
| T3 | Ay yörüngesi | $a=384\,400$ km, $v=1018.30$ m/s | $T=27.452$ g (iki-cisim; gerçek 27.32 g) | periyot %0.1 içinde | uzun periyot, büyük ölçek |
| T4 | Hiperbolik kaçış | $r=R$, $v=11\,186.1$ m/s ($=v_{\rm esc}$) ya da $v=12\,000$, 20° | $\varepsilon>0$ ($9.435e6$ J/kg), $e=1.0398$, $v_\infty=4344$ m/s | $\varepsilon,v_\infty$ sabit; SOI geçişi | kaçış eşiği, hiperbol |
| T5 | $J_2$'siz vs $J_2$'li presesyon | $a=6771$ km, $i=51.6°$, $J_2=1.08263e-3$ | $\dot\Omega=-\tfrac32 n J_2(R_e/a)^2\cos i=-5.021°$/gün; düğüm periyodu 71.70 g | işaret ve mertebe | basıklık terimi; $J_2$ muhafazakârdır (enerji korunur) |
| T6 | Sürüklemesiz enerji korunumu | herhangi elips (ör. $e=0.7$, $r_p=7000$ km) | $\varepsilon,\mathbf h,\mathbf e$ sabit | $\lvert\Delta\varepsilon/\varepsilon_0\rvert<10^{-10}$ (DOP853) | entegratör temizliği |
| T7 | Sürüklemeli enerji azalışı | 400 km dairesel, $\beta=24.07$ kg/m² (08) | $\dot a=-a\rho v/\beta<0$; $\varepsilon$ monoton azalır | işaret + büyüklük | sürükleme, tek yönlü enerji |
| T8 | Periapsis geçişi | $e=0.7$ | $v_p=\sqrt{\mu(1+e)/r_p}=9838$ m/s, $r_p$ korunur | periapsis hatası ≤1e-6 | adım denetimi, yakın geçiş |
| T9 | Çarpışma zamanı | $R$'den 7000 m/s 45° | $t_{\rm imp}=2348.403285$ s | olay hatası ≤1 ms (`rtol=1e-9`'da ≤1 µs) | olay tespiti |
| T10 | Sekme | aynı + esnek yansıma | aynı $t_{\rm imp}$ her sekmede; $\varepsilon$ sabit | $\Delta\varepsilon/E_0<10^{-11}$/sekme | süreksizlik sonrası yeniden başlatma |
| T11 | Evrensel Kepler | rastgele elips/hiperbol | $f,g$ çözümü | 10 turda ≤1e-3 m (DOP853) | analitik referans |
| T12 | Teğet (grazing) | $r_p=R-5$ m | çarpışma **var** | "kaçırılmamalı" (veya uyarı) | olay sınır durumu |

T5 için kullanılan sabitler: $\mu=3.986004418\times10^{14}$, $R_e=6378.137$ km, $J_2=1.08263\times10^{-3}$
(07). 400 km'de $n=\sqrt{\mu/a^3}=1.133\times10^{-3}$ rad/s, $\dot\Omega=-1.014\times10^{-6}$ rad/s.

### 8.2 Yakınsama testi (zorunlu)

$h$ ikiye bölününce hata oranı $2^p$ olmalı: RK4 $p=4\to16\times$; Verlet $p=2\to4\times$;
Yoshida 4 $\to16\times$. Ölçüm (1 tur, dairesel): RK4 oranları 20.2, 18.5, 17.3, 16.7 (p→4);
Verlet 3.98, 3.99, 4.00, 4.01; Yoshida 16.05, 16.01, 16.00, 16.00. 10 tur ve enerji için ayrı
yakınsama koşusu ekle: RK4 enerji (dairesel) oranı 32 ($h^5$); Verlet enerji salınımı oranı 16 ($h^2$).
Öneri: yakınsama testi **üç yöntem için de** `pytest.mark.parametrize` ile koşsun; tolerans
$|p_{\rm ölçülen}-p_{\rm beklenen}|\le0.15$ (küçük $N$'de $p$ azalır, en büyük iki $N$'yi kullan).

### 8.3 Parametre setleri

- **Birim setleri:** "boyutsuz" (varsayılan testler); "SI-Dünya" ($\mu,R$); "Ay" ($\mu$ Ay, $R$ Ay);
  "küçük gezegenek" (12; düşük $\mu$, küçük $R$).
- **Yörünge setleri:** $e\in\{0,0.3,0.7,0.95\}$; $i\in\{0°,51.6°,90°\}$ (J2 için kritik 63.43° dahil);
  $r_p\in\{R+1\text{ km},R+100\text{ km},R\}$; $v/v_c\in\{0.7,0.95,1.0,1.1,\sqrt2\cdot1.001\}$.
- **Kuvvet setleri:** saf iki-cisim; +$J_2$; +sürükleme (H=8.5 km, $\rho_0=1.225$); +itki
  (sabit $T/m$); kombinasyonlar. Her sette kullanılacak yöntem/`rtol`/`max_step` bir konfigürasyon
  tablosunda (JSON/YAML) tutulmalı.
- **Tohum:** rastgele testlerde `np.random.default_rng(seed)`; ölçülen değerler bu nottaki gibi
  tekrar üretilebilir olmalı.

### 8.4 pytest önerileri

```python
# tests/test_integrators.py (öneri)
import numpy as np, pytest, math
import sys; sys.path.insert(0, "src")
from orbit.integrators import rk4_step, verlet_step, yoshida4_step
from orbit.kepler import rv_universal          # f,g çözümü (§5.2)
from orbit.propagate import propagate          # solve_ivp sarmalayıcısı

MU, R = 3.986004418e14, 6371e3
r0, vc = 7000e3, math.sqrt(MU/7000e3)

@pytest.mark.parametrize("step,p", [(rk4_step, 4), (verlet_step, 2), (yoshida4_step, 4)])
def test_convergence_order(step, p):
    errs = []
    for N in (200, 400):
        y = np.array([r0, 0.0, 0.0, vc]); h = 2*math.pi*math.sqrt(r0**3/MU)/N
        for _ in range(N): y = step(y, h)
        ra, _ = rv_universal(np.array([r0, 0.0]), np.array([0.0, vc]), 2*math.pi*math.sqrt(r0**3/MU))
        errs.append(np.linalg.norm(y[:2] - ra)/r0)
    assert abs(math.log2(errs[0]/errs[1]) - p) < 0.2

def test_verlet_energy_bounded_not_drifting():
    # 1000 tur, N=100/tur: max |dE/E0| < 1e-5, son deger ile 10 tur degeri arasinda buyume yok
    ...

def test_event_impact_time_matches_analytic():
    # T9: |t_ev - 2348.403285| < 1e-3 s  (rtol=1e-9, atol vektorel)
    ...

def test_grazing_documented_limitation():
    # rp = R - 5 m: ya olay bulunur ya da minimize_radius() uyarisi uretilir (regresyon)
    ...

def test_universal_kepler_roundtrip():
    # rastgele elips: rv_universal -> elemanlar -> rv_universal  |delta r| < 1e-8 r0
    ...

def test_energy_conservation_without_drag():
    # T6: DOP853 rtol=1e-12, 10 tur, |dE/E0| < 1e-11, |dh|/h0 < 1e-11
    ...
```

- Testlerde `assert abs(x - y) < 1e-12` gibi **mutlak** eşitlik kullanma; bağıl tolerans ve beklenen
  mertebe kullan. Yavaş testleri (1000 tur) `@pytest.mark.slow` ile ayır; CI'da hızlı alt kümeyi koş.
- Altın değerler (golden values) saklanacaksa: `np.savez` + `np.allclose(rtol=1e-10, atol=0)`.
- Regresyon: iki farklı yöntemle (DOP853 ve Verlet/Yoshida) aynı problemin sonuçlarını karşılaştır
  (birbirini doğrulama), analitik referansı olmayan J2/sürükleme durumlarında bile.
- Ölçüm sonuçlarını JSON olarak raporla: `{"case":"T1","method":"DOP853","rtol":1e-12,"nfev":6050,
  "pos_err":1.09e-11,"event_err_s":...}`.

### 8.5 Raporlama

Her koşu için: yöntem, tolerans (veya $h$), `nfev`, adım sayısı, $\max\lvert\Delta\varepsilon/\varepsilon_0\rvert$,
$\lVert\Delta\mathbf h\rVert/\lVert\mathbf h_0\rVert$, faz ve konum hatası, olay zamanı ve hatası.
Tabloyu bu notun Tablo'ları gibi ver; "ölçüldü" ile "teorik" ayrımını koru. Enerji eşiği
($\varepsilon\ge0$) ve SOI kararları analitik elemanlardan **ve** sayısal durumdan ayrı ayrı
hesaplanıp karşılaştırılmalı (05).

---

## 9. Python notları (SciPy)

### 9.1 Boyutsuz RHS + DOP853 + olay fabrikası

```python
import math, numpy as np
from scipy.integrate import solve_ivp

# Ölçek: L = r0, T = sqrt(L^3/mu), V = sqrt(mu/L).  Dünya: mu=3.986004418e14, L=7e6
MU = 3.986004418e14
def make_rhs(mu=1.0, drag=None, thrust=None, J2=0.0, Re=1.0):
    def rhs(t, y):
        r = y[:2]; v = y[2:]
        rn = math.hypot(r[0], r[1])
        a = -mu * r / rn**3
        if J2:   # 2B, z=0: (1-5z^2/r^2)=1. 3B icin z terimi (3-5z^2/r^2) eklenmeli (07).
            a = a - 1.5*J2*mu*Re**2/rn**5 * r
        if drag is not None:
            rho, beta = drag(t, rn)          # yogunluk, balistik katsayı (L/M biriminde)
            vrel = v                         # donen atmosfer icin: v - Omega x r (08)
            a = a - 0.5*rho/beta * math.hypot(*vrel) * vrel
        if thrust is not None:
            a = a + thrust(t, y)
        return np.concatenate([v, a])
    return rhs
```

> Simetrik `solve_ivp` için `rhs` saf olsun (yan etki yok). 3B'de $J_2$ tam ifadesi 07'deki gibi
> yazılmalı; buradaki kısa hâl yalnızca API iskeletini gösterir.

```python
def surface_event(R_tilde, direction=-1, terminal=True, eps=0.0):
    def g(t, y):
        return math.hypot(y[0], y[1]) - (R_tilde + eps)
    g.terminal = terminal
    g.direction = direction
    return g

r0, vc = 1.0, 1.0
y0 = np.array([r0, 0.0, 0.0, vc])
ev = surface_event(1.0, direction=-1)          # r - 1 = 0 (birim yarıçap)
sol = solve_ivp(make_rhs(1.0), (0.0, 2*math.pi), y0, method="DOP853",
                rtol=1e-12, atol=1e-12, max_step=2*math.pi/200,
                events=ev, dense_output=True)
print(sol.status, sol.t_events, sol.y_events)   # status=1: terminal olay
```

### 9.2 Sabit adımlı kıyaslama döngüleri (saf NumPy; 6 B'den isen döngü yeterli)

```python
def rk4_step(y, h, f):
    k1 = f(y); k2 = f(y + 0.5*h*k1); k3 = f(y + 0.5*h*k2); k4 = f(y + h*k3)
    return y + h/6*(k1 + 2*k2 + 2*k3 + k4)

def verlet_step(y, h, acc):
    r, v = y[:2], y[2:]; a = acc(r)
    rn = r + h*v + 0.5*h*h*a
    an = acc(rn)
    return np.concatenate([rn, v + 0.5*h*(a + an)])

W1 = 1/(2 - 2**(1/3)); W0 = -(2**(1/3))/(2 - 2**(1/3))   # Yoshida üçlü sıçrama
def yoshida4_step(y, h, acc):
    f = lambda s, y: verlet_step(y, s, acc)
    y = f(W1*h, y); y = f(W0*h, y); y = f(W1*h, y)
    return y
```
`acc(r) = -mu*r/|r|^3`; `verlet_step` önbelleksiz 1 ivme çağrısıdır (her adımda), yani
`fev` ≈ adım sayısı. Yoshida 4 = üç `verlet_step` çağrısı; her alt adım bir ivme hesapladığı için
adım başına **3 ivme** değerlendirmesi (ilk alt adımda önceki `a(r)` önbellekteyse 2 yeni).

### 9.3 Çarpışma–sekme–yeniden başlatma

```python
def bounce_loop(y, rhs, ev, R_tilde, max_bounces=4, t0=0.0):
    t = t0; out = []
    for k in range(max_bounces):
        s = solve_ivp(rhs, (t, t + 10.0), y, method="DOP853",
                      rtol=1e-12, atol=1e-12, events=ev, max_step=2*math.pi/200)
        if not len(s.t_events[0]): break
        t = s.t_events[0][0]; y = s.y_events[0][0].copy()
        nhat = y[:2] / np.linalg.norm(y[:2])
        vn = y[2:] @ nhat
        y[2:] = y[2:] - 2*vn*nhat        # elastik; restitüsyon k: y[2:] -= (1+k)*vn*nhat
        out.append((t, y.copy()))
    return out
```
Notlar: her segment yeni `solve_ivp` çağrısı (tolerans ve `ev` aynı); olayda dönüş hızı negatifse
(recipe `direction=-1`) sekme yönü pozitiftir; yeniden başlatmada ilk adımda $g\approx0$ olduğu
için $g$'yi `+eps` ile kaydır (yukarıdaki `eps` argümanı) yoksa $t=0$'da tekrar tetiklenir.

### 9.4 Evrensel Kepler çözücü (doğrulandı)

```python
import math, numpy as np
from scipy.optimize import newton

def stumpff(z):
    if z > 1e-8:
        s = math.sqrt(z);   return (1 - math.cos(s))/z, (s - math.sin(s))/s**3
    if z < -1e-8:
        s = math.sqrt(-z);  return (math.cosh(s) - 1)/(-z), (math.sinh(s) - s)/s**3
    return 0.5 - z/24 + z*z/720, 1/6 - z/120 + z*z/5040

def rv_universal(r0, v0, dt, mu=3.986004418e14):
    r0n = np.linalg.norm(r0); vr0 = (r0 @ v0)/r0n; alpha = 2/r0n - (v0 @ v0)/mu
    sq = math.sqrt(mu)
    def F(chi):
        z = alpha*chi*chi; C, S = stumpff(z)
        return r0n*vr0/sq*chi*chi*C + (1 - alpha*r0n)*chi**3*S + r0n*chi - sq*dt
    chi = newton(F, sq*abs(alpha)*dt if alpha > 0 else sq*dt/r0n, tol=1e-13, maxiter=100)
    z = alpha*chi*chi; C, S = stumpff(z)
    f = 1 - chi*chi/r0n*C; g = dt - chi**3/sq*S
    r = f*r0 + g*v0; rn = np.linalg.norm(r)
    fd = sq/(r0n*rn)*(alpha*chi**3*S - chi); gd = 1 - chi*chi/rn*C
    return r, fd*r0 + gd*v0
```
**Kullanım notu:** eliptik yörüngede `dt`'yi önce periyoda göre indirge (`dt % T`), yoksa Newton
başlangıç tahmini birkaç turdan sonra ıraksıyor (ölçüldü: 10.7T'de saçmalıyor; indirgemeyle 1e-3 m).

### 9.5 `solve_ivp` tuzak listesi

- Varsayılan `rtol=1e-3, atol=1e-6` [1] → 10 turda %0.003 hata (ölçüldü: DOP853 3.07e-5).
- `atol` skaler ve boyutsuz → `atol` baskın (ölçüm §3.1).
- `rtol<2.2e-14` uyarı ve kırpma [1].
- `t_eval` yalnızca `t_span` içinde ve sıralı olmalı; `dense_output=True` ile `sol.sol(t)` her yerde.
- olay fonksiyonu `float` döndürmeli; `terminal`/`direction` fonksiyona atanır [1].
- `args=` ile parametre geçir; `fun(t,y,*args)` imzası; `events` de aynı `args`'ı alır [1].
- `vectorized=True` yalnızca `fun(t, Y)` (n,k) matrisini kabul ediyorsa; `solve_ivp`'de çoğu yöntemde
  hız getirmez [1].
- 6 bileşenli sistemde `Radau`/`BDF` için Jacobian'ı analitik ver (sürükleme türevleri dahil) [1].

---

## 10. Kaynaklar

> Erişim: 2026-12-27. `unige.ch` (Hairer), `link.springer.com` ve `archive-ouverte.unige.ch` bu
> oturumda bot koruması/503 verdi; bu kaynakların künyesi DOI/Crossref üzerinden doğrulandı ve
> içerik iddiaları kendi ölçümlerim veya Wikipedia'nın ilgili maddesiyle çaprazlandı (işaretli).

1. SciPy — `scipy.integrate.solve_ivp` (v1.18.0 dokümanı) — https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html
2. SciPy — `scipy.integrate.DOP853` sınıf dokümanı — https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.DOP853.html
3. Wikipedia — Runge–Kutta methods — https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods
4. Wikipedia — Dormand–Prince method — https://en.wikipedia.org/wiki/Dormand%E2%80%93Prince_method
5. Wikipedia — Symplectic integrator — https://en.wikipedia.org/wiki/Symplectic_integrator
6. Wikipedia — Verlet integration — https://en.wikipedia.org/wiki/Verlet_integration
7. Wikipedia — Leapfrog integration (Yoshida 4. mertebe bölümü) — https://en.wikipedia.org/wiki/Leapfrog_integration
8. Wikipedia — Energy drift — https://en.wikipedia.org/wiki/Energy_drift
9. Wikipedia — Machine epsilon — https://en.wikipedia.org/wiki/Machine_epsilon
10. Wikipedia — Universal variable formulation — https://en.wikipedia.org/wiki/Universal_variable_formulation
11. Hairer, E., Lubich, C., Wanner, G. (2006). *Geometric Numerical Integration*, 2. baskı, Springer. DOI: 10.1007/3-540-30666-8 — https://doi.org/10.1007/3-540-30666-8 (DOI/Crossref ile doğrulandı; Springer sayfası 503 döndü)
12. Hairer, E., Lubich, C., Wanner, G. (2003). "Geometric numerical integration illustrated by the Størmer–Verlet method", *Acta Numerica* 12, 399–450. DOI: 10.1017/S0962492902000144 — https://doi.org/10.1017/S0962492902000144
13. Yoshida, H. (1990). "Construction of higher order symplectic integrators", *Physics Letters A* 150(5–7), 262–268. DOI: 10.1016/0375-9601(90)90092-3 — https://doi.org/10.1016/0375-9601(90)90092-3
14. Dormand, J. R., Prince, P. J. (1980). "A family of embedded Runge–Kutta formulae", *J. Comput. Appl. Math.* 6(1), 19–26. DOI: 10.1016/0771-050X(80)90013-3 — https://doi.org/10.1016/0771-050X(80)90013-3
15. Hairer, E., Nørsett, S. P., Wanner, G. (1993). *Solving Ordinary Differential Equations I*, Springer. DOI: 10.1007/978-3-540-78862-1 — https://doi.org/10.1007/978-3-540-78862-1
16. Press, W. H., Teukolsky, S. A., Vetterling, W. T., Flannery, B. P. *Numerical Recipes* (17.1 Runge–Kutta, 17.2 Adaptive Stepsize Control) — https://numerical.recipes/
17. Rein, H., Tamayo, D. (2015). "WHFast: a fast and unbiased implementation of a symplectic Wisdom–Holman integrator for long-term gravitational simulations", *MNRAS* 452, 376. arXiv:1506.01084 — https://arxiv.org/abs/1506.01084
18. Dagli, R., Rein, H. (2026). "A Very Fast Symplectic Integrator for Planetary Systems: WHFast512 in x86 Assembly", arXiv:2609.25339 — https://arxiv.org/abs/2609.25339
19. Deng, C., Wu, X., Liang, E. (2020). "The use of Kepler solver in numerical integrations of quasi-Keplerian orbits", *MNRAS* 496, 2946. arXiv:1911.02773 — https://arxiv.org/abs/1911.02773
20. Seyrich, J., Lukes-Gerakopoulos, G. (2012). "A symmetric integrator for non-integrable Hamiltonian relativistic systems", *Phys. Rev. D* 86, 124013. arXiv:1207.3175 — https://arxiv.org/abs/1207.3175
21. Vallado, D. A. (2013). *Fundamentals of Astrodynamics and Applications*, 4. baskı (Open Library künyesi) — https://openlibrary.org/works/OL27967365W
22. Battin, R. H. (1999). *An Introduction to the Mathematics and Methods of Astrodynamics*, AIAA. DOI: 10.2514/4.861543 — https://doi.org/10.2514/4.861543
23. Crossref REST API (DOI künye doğrulaması) — https://api.crossref.org/
24. Bu proje: `arastirma/07-basiklik-j2.md` (J2 ifadeleri), `arastirma/08-atmosfer-suruklenme.md` (sürükleme, $\beta$, $H$) — yerel notlar.

---

## Ek A — Formül tablosu

| Nicelik | Formül | Kaynak |
|---|---|---|
| Hareket denklemi | $\ddot{\mathbf r}=-\mu\mathbf r/r^3+\mathbf a_{\rm ek}$ | 02, 07, 08, 09 |
| Durum denklemi | $\dot{\mathbf y}=[\mathbf v;\ -\mu\mathbf r/r^3+\mathbf a_{\rm ek}]$ | §1.2 |
| Ölçekleme | $L,\ T=\sqrt{L^3/\mu},\ V=\sqrt{\mu/L}$; $\tilde{\mathbf a}=\mathbf aL^2/\mu$ | §1.3 |
| RK4 | $\mathbf y_{n+1}=\mathbf y_n+\frac h6(\mathbf k_1+2\mathbf k_2+2\mathbf k_3+\mathbf k_4)$; yerel $O(h^5)$, global $O(h^4)$ | [3] |
| Dormand–Prince 5(4) | 7 aşama, 6 RHS (FSAL), gömülü hata $e=y^{(5)}-y^{(4)}$ | [1][4][14] |
| DOP853 | 8(7) gömülü, 12 aşama, dense output 7. mertebe | [1][2] |
| Tolerans kuralı | yerel hata $\le \text{atol}+\text{rtol}\lvert y_i\rvert$ | [1] |
| Velocity Verlet | $\mathbf v_{n+1/2}=\mathbf v_n+\frac h2\mathbf a(\mathbf r_n)$; $\mathbf r_{n+1}=\mathbf r_n+h\mathbf v_{n+1/2}$; $\mathbf v_{n+1}=\mathbf v_{n+1/2}+\frac h2\mathbf a(\mathbf r_{n+1})$ | [6] |
| Yoshida 4 | $S_2(w_1h)S_2(w_0h)S_2(w_1h)$, $w_1=\frac{1}{2-2^{1/3}}$, $w_0=-\frac{2^{1/3}}{2-2^{1/3}}$ | [5][13] |
| Enerji | $\varepsilon=\tfrac12v^2-\mu/r$; $\varepsilon=-\mu/(2a)$ | 02 |
| Açısal momentum | $\mathbf h=\mathbf r\times\mathbf v$; $h^2=\mu p$ | 02 |
| Eksantriklik vektörü | $\mathbf e=(\mathbf v\times\mathbf h)/\mu-\mathbf r/r$; $e=\sqrt{1+2\varepsilon h^2/\mu^2}$ | 02 |
| Evrensel Kepler | $\sqrt\mu\,\Delta t=r_0\chi+\frac{r_0\dot r_0}{\sqrt\mu}\chi^2c_2+(1-\alpha r_0)\chi^3c_3$ | [10] |
| $f,g$ | $f=1-\frac{\chi^2}{r_0}c_2$, $g=\Delta t-\frac{\chi^3}{\sqrt\mu}c_3$ | [10] |
| Stumpff $c_2,c_3$ | bkz. §5.2 (küçük $z$'de seri: $c_2\simeq\frac12-\frac{z}{24}$, $c_3\simeq\frac16-\frac{z}{120}$) | [10] |
| Enerji eşiği olayı | $g=\tfrac12v^2-\mu/r$, `direction=+1` | §7.1 |
| Yüzey olayı | $g=r-(R+r_b)$, `direction=-1`, `terminal=True` | §7.1 |
| Brouwer tabanı | $\lvert\Delta E\rvert\sim\sqrt{N_{\rm adım}}\,\epsilon_{64}$; $\epsilon_{64}=2.22\times10^{-16}$ | [9][17] |
| Verlet faz kayması (ölçülen) | $\Delta\theta\approx-82.68/N^2$ rad/tur $=-(2\pi/3)(\omega h)^2$ rad/tur | kendi ölçümüm |
| RK4 enerji kaybı (ölçülen, dairesel) | $\Delta\varepsilon/\varepsilon_0\approx-1.71\times10^3/N^5$/tur | kendi ölçümüm |

## Ek B — Terimler (TR / EN)

| TR | EN | Not |
|---|---|---|
| Gömülü Runge–Kutta çifti | embedded Runge–Kutta pair | RK45, DOP853 |
| Yerel kesme hatası / toplam hata | local truncation error / global error | RK4: $O(h^5)$ / $O(h^4)$ |
| Adaptif adım denetimi | adaptive stepsize control | `rtol`, `atol`, güvenlik çarpanı |
| Sert problem | stiff problem | sürükleme, yakın geçiş |
| Semplektik / geometrik integrator | symplectic / geometric integrator | — |
| Gölge (değiştirilmiş) Hamiltonian | shadow (modified) Hamiltonian | [8][11] |
| Zaman-tersinir | time-reversible | Verlet/Yoshida |
| Bölme / ayrıştırma | splitting (Strang, kick-drift-kick) | $T+V$ |
| Üçlü sıçrama | triple jump | Yoshida 4 |
| Olay fonksiyonu | event function | $g(t,y)=0$ |
| Terminal olay | terminal event | entegrasyonu durdurur |
| Yön (`direction`) | zero-crossing direction | +1/−1/0 |
| Yoğun çıktı | dense output | `sol.sol(t)` |
| Sekme / süreksizlik | bounce / discontinuity | yeniden başlatma |
| Teğet sıfır (çift kök) | grazing / tangent (even-multiplicity) root | işaret değişmez |
| Evrensel değişken | universal variable | $\chi$, $c_2$, $c_3$ |
| Makine epsilonu | machine epsilon | $2^{-52}$ |
| Faz hatası | phase error | semplektikte birikimli |
| Yakınsama mertebesi | order of convergence | $p=\log_2(e_h/e_{h/2})$ |

## Ek C — Ölçüm özeti (bu not için koşulan Python deneyleri)

Ortam: Python 3, NumPy 1.26.4, SciPy 1.15.3; $\mu=3.986004418\times10^{14}$ m³/s², $R=6371$ km,
$r_0=7000$ km ($v_c=7546.05$ m/s, $T=5828.5$ s). Tüm sayılar bu koşulardan; yuvarlanmıştır.

| Deney | Kurulum | Sonuç |
|---|---|---|
| Euler açık | 1 tur, N=1000 / 10⁴ / 10⁵ | konum 3.59e-1 / 3.78e-2 / 3.80e-3; $\Delta\varepsilon$ 6.8e-2 / 7.8e-3 / 7.9e-4 |
| Euler açık | 100 tur, N=10⁴ | konum 7.26, $\Delta\varepsilon/\varepsilon_0=0.85$ |
| Semplektik Euler | 1 tur, N=10³ / 10⁴ / 10⁵ | konum 1.76e-4 / 1.76e-6 / 1.76e-8; enerji max 3.95e-5 / 3.95e-7 / 3.95e-9 (sınırlı) |
| RK4 yakınsama | 1 tur, N=50…800 | p = 4.34, 4.20, 4.11, 4.06 |
| Verlet yakınsama | 1 tur, N=50…800 | p = 1.99, 2.00, 2.00, 2.00 |
| Yoshida 4 yakınsama | 1 tur, N=50…800 | p = 4.00 (tam) |
| RK4 enerji | dairesel, 100 tur, N=100…800 | 1.71e-5, 5.34e-7, 1.67e-8, 5.22e-10 (∝h⁵; N=100 doğrudan ölçüldü) |
| RK4 $e=0.7$ enerji | 1 tur, N=50…800 | 1.22e-1, 2.85e-3, 9.77e-5, 4.72e-6, 2.53e-7 (∝h⁴) |
| Verlet enerji | dairesel, 10 tur, N=100…1600 | 3.87e-6, 2.43e-7, 1.52e-8, 9.51e-10, 5.95e-11 (16×) |
| Verlet uzun | 1000 tur, N=100/tur | max 3.87e-6 = 10 turdaki değer (büyüme yok); konum 100 turda 0.82 |
| Yoshida uzun | 1000 tur, N=100/tur | max 2.58e-10; 100 tur, N=200: konum 5.67e-4 |
| RK4 uzun | 1000 tur, N=100/tur | $\Delta\varepsilon/\varepsilon_0=1.71e-4$ (lineer), $r/r_0=0.99983$ |
| $e=0.7$ 100 tur | N=100/tur, 100 tur | RK4: +0.287, $r/r_0=4.06$; Verlet: max 0.108; Yoshida: 7.9e-3 |
| DOP853 10 tur | rtol/atol | 1e-6/1e-6: 1106 RHS, 3.07e-5; 1e-9/1e-9: 2570, 8.4e-10; 1e-12/1e-9: 6050, 1.1e-11; 1e-13/1e-9: 8234, 6.9e-13 |
| RK45 10 tur | aynı | 2042, 1.11e-3; 7694, 7.7e-7; 29 288, 9.0e-10; 45 506, 9.5e-11 |
| DOP853 100 tur | SI | rtol=1e-12, atol=1e-6: 60 026 RHS, 6.41e-10; vektörel atol: 59 330, 6.99e-10; rtol=1e-13: 81 674, 6.59e-11 |
| Boyutsuz atol tuzağı | 100 tur | rtol=1e-12, atol=1e-6 → 6.50e-3; atol=1e-12 → 1.86e-9 |
| rtol tabanı | rtol=1e-14/1e-15 | `UserWarning`, 99 218 RHS, 3.73e-11 (kırpma 2.22e-14) |
| Verlet yuvarlama | 10 tur, N=10⁴…10⁶ | max $\Delta\varepsilon$ 6.3e-14 / 2.3e-13 / 5.4e-13; konum 8.3e-6 / 8.3e-8 / 8.0e-10 |
| Olay zamanı | 7000 m/s 45°, analitik 2348.403285 s | RK45 1e-6: +0.673 ms; DOP853 1e-9: −0.035 µs; 1e-12: −0.15 ns |
| Sekme | 4 sekme | t=2348.403285 s (her); $\Delta E/E_0\le1.2e-12$; $r-R=10^{-9}$ m |
| SOI olayı | 12000 m/s, 20° | $t=195\,423.29$ s, $r/r_{\rm SOI}=1+2e-16$ |
| Enerji olayı | $a_T=0.5$ m/s², 300 km | $\varepsilon=0$ geçişi $t=9371.02$ s (`status=1`) |
| Grazing | $r_a=R+400$ km, $r_p=R-5$ m | 0 olay; dense $\min g=-5$ m; $r_p=R$: $\min g=-3.6e-6$ |
| $g(t_0)=0$ | yüzeyden dairesel | olay $t=0$'da tetikleniyor |
| Periapsis adım denetimi | $e=0.7$, DOP853 1e-10, 1 tur | 49 adım; $h_{\min}=0.03$ s, $h_{\max}=2670$ s; %67 adım iç bölgede |
| Evrensel Kepler | $e=0.7$, DOP853 1e-13 | 10 turda 2.4e-3 m; periyot indirgemesiz 10.7T ıraksıyor |
| Referans sabitler | — | $v_c(R)=7909.79$ m/s; $v_c(6771\text{ km})=7672.60$; $v_{\rm esc}(R)=11186.14$; Ay $T=27.452$ g; GEO $T=86\,163.6$ s; $J_2$ düğüm gerilemesi $-5.021°$/gün (71.70 g) |

## Ek D — Açık kalanlar

- Gauss–Jackson ve Wisdom–Holman'ın tek gezegen + $J_2$/sürükleme durumunda ayrıntılı uygulaması
  bu notta ele alınmadı (WHFast yalnızca N-cisim için, [17][18]).
- Sürükleme için operatör ayrıştırmalı semplektik şema (analitik alt-adım) tasarımı öneri düzeyinde
  kaldı; sürükleme açıkken proje DOP853 kullanacak.
- Rastgele testlerde (hipotez tabanlı) parametre dağılımları belirlenmedi; §8.3'teki setler başlangıç.
- Sertlik eşiği için nicel bir `nfev` kuralı (ör. "RHS sayısı > 50×N_tur") bu notta ölçülmedi;
  sürükleme açık LEO testiyle kalibre edilmeli (08, 09).
