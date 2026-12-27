# 08 — Atmosfer Modelleri, Sürüklenme (Drag) ve Yörünge Bozunması

> Araştırma notu · proje: gezegen etrafında atılan cismin yörüngesi
> Tarih: 2026-12-27 · Tüm URL'ler 2026-12-27'de okundu
> Bağımlı notlar: 01 (gravitasyon), 02 (iki-cisim), 03 (Kepler), 04 (fırlatma), 06 (dönen gezegen),
> 07 (J2), 09 (itki), 10 (çarpışma), 11 (sayısal yöntemler), 12 (küçük gezegenekler)
>
> Kapsam: hidrostatik denge ve ölçek yüksekliği, tek-üstel (izotermal) atmosfer, sürükleme kuvveti ve
> $C_D$, dönen atmosfer, yörünge bozunması ve ömür, yeniden giriş (Allen–Eggers, terminal hız, niteliksel
> ısınma), "atmosferin dışı / kaçış" ayrımı, Jeans kaçışı, sayısal entegrasyon notları. Projedeki
> `Atmosphere` sınıfının varsayılanlarıyla karşılaştırmalıdır.
>
> **Kısa cevap:** Varsayılan tek-üstel model ($\rho_0=1.225$, $H=8.5$ km, kesme 100 km) oyuncak spor topu
> atışları (≤20 km; 20 km'de ~%30, 30 km'de ~2 kat fazla) için yeterlidir, ama 100 km'de gerçek yoğunluğu
> **17 kat fazla** verir;
> 100 km üstünde ise yoğunluğu sıfırladığı için **400 km'deki bir yörüngede bozunma hiç görülmez**.
> Gerçek LEO ömrü bu modelle hesaplanamaz.

---

## 0. Bir bakışta

- **Atmosferin fiziği:** hidrostatik denge $\mathrm dp/\mathrm dh=-\rho g$ ile ideal gaz $p=\rho R_sT$
  birleşince $\mathrm d\ln p/\mathrm dh=-1/H$ ve $H=R_sT/g=kT/(mg)$ çıkar [7][10][31]. İzotermal
  varsayımda $p=p_0e^{-h/H}$, $\rho=\rho_0e^{-h/H}$ [7][31]. Dünya'da deniz seviyesi sıcaklığıyla
  $H=8.43$ km, NASA fact sheet yuvarlaması **8.5 km** [1][7]; gerçek atmosfer izotermal değildir
  (troposferde $T$ düşer, 11–25 km arası sabit, üstünde tekrar artar) [10].
- **Sürükleme:** $F_D=\tfrac12\rho C_DA v_{\rm rel}^2$, vektörel
  $\mathbf a_D=-\tfrac12\rho(C_DA/m)|\mathbf v_{\rm rel}|\mathbf v_{\rm rel}
  =-\rho|\mathbf v_{\rm rel}|\mathbf v_{\rm rel}/(2\beta)$; balistik katsayı
  $\beta=m/(C_DA)$ [kg/m²] [11][19][22]. Dönen atmosferde $\mathbf v_{\rm rel}=\mathbf v-\boldsymbol\Omega\times\mathbf r$ [19].
- **Futbol topu:** $A=\pi d^2/4=0.03801$ m², $m=0.43$ kg, $C_D=0.47$ için
  $\beta=24.07$ kg/m² (istenen "245" değil; 245, $C_D=0.047$ alınınca çıkan on kat hatadır).
- **Yörünge bozunması (dairesel):** $\varepsilon=-\mu/(2a)$, $\mathrm d\varepsilon/\mathrm dt=v a_D$'den
  $$\frac{\mathrm da}{\mathrm dt}=-\frac{a\,\rho(h)\,v}{\beta}\quad\Big(\text{veya }-a\rho v\,C_DA/m\Big),\qquad
  v=\sqrt{\mu/a}.$$
  Eksantrikte sürükleme en çok periapsiste etkir: apapsis iner, yörünge daireleşir; $\mathrm de/\mathrm dt<0$
  (periapsis-sabit impuls modelinde $\mathrm de=(1-e)\,\mathrm da/a$); saf sürükleme çizgiyi döndürmez
  ($\mathrm d\omega/\mathrm dt\simeq0$) [21][22].
- **Ömür:** $\mathrm dt=\beta\,\mathrm da/(a\rho\sqrt{\mu/a})$; üstel atmosferde
  $$t\simeq\frac{H}{|\dot a_0|}=\frac{\beta H}{a_0\rho(h_0)v_0}\qquad(\text{kaba};\, h_0\gg H)$$
  [22][24]. 400 km'de futbol topu, USSA76 yoğunluğu $2.80\times10^{-12}$ kg/m³ ve $C_D\simeq2.2$ ile:
  $\dot a_0=2.45$ km/gün, ömür $\approx21$ gün (USSA76 profiliyle sayısal integral; $H/|\dot a_0|\approx23$ gün).
  Projenin 100 km kesmeli modeli bu yörüngede $\rho=0$ verir → **bozunma yok**.
- **Yeniden giriş:** dairesel yörüngeden $\Delta v$ retro yakma periapsisi
  $\Delta r_p\simeq4r_0\Delta v/v_c$ kadar düşürür (400 km'den 100 m/s → periapsis ≈58 km, yani 100 km'lik
  giriş arayüzünden geçer) [türetme: (6.1)–(6.2)].
  Girişte Allen–Eggers: $V=V_Ee^{-\rho H/(2\beta\sin|\gamma|)}$, tepe yavaşlama
  $a_{\max}=V_E^2\sin|\gamma|/(2eH)$ **$\beta$'dan bağımsız**; $\beta$ sadece tepe noktasının yüksekliğini
  değiştirir: $\rho^*=\beta\sin|\gamma|/H$ [23][24]. Terminal hız
  $v_t=\sqrt{2mg/(\rho C_DA)}=\sqrt{2g\beta/\rho}$ [18]. Isınma niteliksel: $q\propto \sqrt{\rho/r_n}\,V^3$
  (Sutton–Graves/FAA katsayısı $1.74$–$1.83\times10^{-4}$ SI) [23][25].
- **"Atmosferin dışı" ≠ kaçış:** 100 km'yi aşan bir balistik sıçrama hâlâ $\varepsilon<0$'dır ve geri düşer.
  Sonsuza ulaşmak için $\varepsilon\ge0$ gerekir; sürükleme daima enerji **azaltır**, kaçışa yardım etmez;
  ancak hiperbolik gelişte drag, $\varepsilon>0\to\varepsilon<0$ yapıp **aerocapture** ile bağlayabilir [35].
- **Küçük cisimler:** Jeans parametresi $\lambda_J=GMm/(kTr)$; büyük $\lambda$ = tutma. Kaba eşik
  $v_{\rm esc}\gtrsim6v_{\rm mean}$ ($\lambda_J\gtrsim 40$–$50$) [31][34]. Dünya: N₂ $\lambda\approx196$ (tutar),
  He $\approx28$ (kaçar), H $\approx7$ (kaçar) [31][33][34]. Ceres: tüm gazlar $\lambda<5$ → atmosfer tutamaz [29][30][37].
- **Araç için öneri:** spor topu/eğik atış bölgesi (≤20 km) için izotermal $H=8.5$ km makul (30 km'de
  ~2 kat fazla); yeniden giriş ısıtması için 30–80 km'de $H\simeq7.2$ km daha iyidir [24][25]; **yörünge
  bozunması için tek-üstel model kullanılmamalı** — çok katmanlı/USSA76 benzeri tablo veya en az
  $h>100$ km'de büyüyen $H(h)$ gerekir [8][21].

---

## 1. Semboller, birimler, varsayımlar

**Tablo 1.** Semboller (SI; örneklerde km, km/s, gün kullanılmıştır).

| Sembol | Anlam | Birim |
|---|---|---|
| $h$ | Yüzeyden (radyal) yükseklik | m |
| $r=R+h$ | Gezegen merkezinden uzaklık; küresel modelde $R$ ortalama yarıçap | m |
| $\mu=GM$ | Kütle çekim parametresi | m³/s² |
| $g(h)=\mu/r^2$ | Yerel çekim ivmesi (küresel) | m/s² |
| $p,\rho,T$ | Basınç, yoğunluk, sıcaklık | Pa, kg/m³, K |
| $M,\ R_s=R^*/M$ | Ortalama molar kütle; özgül gaz sabiti ($R^*=8.31446$ J mol⁻¹ K⁻¹) | kg/mol, J kg⁻¹ K⁻¹ |
| $m_{\rm mol}=M/N_A$ | Ortalama molekül kütlesi | kg |
| $H$ | Basınç (ve izotermal yoğunluk) ölçek yüksekliği, $H=R_sT/g=kT/(m_{\rm mol}g)$ | m |
| $\boldsymbol\Omega=\Omega\hat{\mathbf z}$ | Gezegenin dönme vektörü; Dünya için $7.292115\times10^{-5}$ rad/s | rad/s |
| $m,\ A,\ C_D$ | Cisim kütlesi, akıma dik kesit alanı, sürükleme katsayısı | kg, m², — |
| $d$ | Kürenin çapı; $A=\pi d^2/4$ | m |
| $\beta$ | Balistik katsayı $\beta=m/(C_DA)$; $K\equiv1/\beta=C_DA/m$ | kg/m², m²/kg |
| $\mathbf v_{\rm rel}$ | Cismin **atmosfere göre** hızı | m/s |
| $v$ | İnertyal hız büyüklüğü; dairesel yörüngede $v=\sqrt{\mu/r}$ | m/s |
| $\varepsilon$ | Özgül mekanik enerji | J/kg |
| $\mathbf h_{\rm ang}=\mathbf r\times\mathbf v$ | Özgül açısal momentum | m²/s |
| $e,a,\omega$ | Dışmerkezlik, yarı-büyük eksen, periapsis argümanı | —, m, rad |
| $\gamma$ | Uçuş yolu açısı: hızdan yerel yataya; **inen** girişte $\gamma<0$ | rad |
| $\lambda_{\rm mfp},\ \mathrm{Kn}$ | Ortalama serbest yol; Knudsen sayısı $\mathrm{Kn}=\lambda_{\rm mfp}/L$ | m, — |
| $\lambda_J$ | Jeans kaçış parametresi $GMm/(kTr)$ | — |
| $\tau_D$ | Sürükleme zaman ölçeği $v_{\rm rel}/a_D=2\beta/(\rho v_{\rm rel})$ | s |

**Varsayımlar.** Küresel gezegen ($R=6371$ km, $\mu=398\,600.4418$ km³/s², Dünya için); atmosfer küresel
simetrik ve gezegenle birlikte dönüyor; sürükleme yalnızca hıza zıt (kaldırma/Magnus yok); sabit kütle
(itki yoksa); tek-üstel yoğunluk. Dünya sayısal örneklerinde aksi belirtilmedikçe
$\rho_0=1.225$ kg/m³, $H=8500$ m, $\Omega=7.292115\times10^{-5}$ rad/s alınmıştır [1][8][19].

---

## 2. Atmosferin fiziksel temeli

### 2.1 Hidrostatik denge ve ideal gaz

Kesiti $1$ m² olan bir hava kolonunda $h$ ile $h+\mathrm dh$ arasındaki basınç farkı, aradaki havanın
ağırlığına eşittir: $p(h)-p(h+\mathrm dh)=\rho g\,\mathrm dh$. Dolayısıyla

$$\frac{\mathrm dp}{\mathrm dh}=-\rho g,\qquad g(h)=\frac{\mu}{(R+h)^2}. \tag{2.1}$$

İdeal gaz: $p=\rho R_sT$, $R_s=R^*/M$ [1][7][31]. (2.1)'de yerine koyunca

$$\frac{1}{p}\frac{\mathrm dp}{\mathrm dh}=-\frac{g}{R_sT}=-\frac{1}{H(h)},\qquad
\boxed{\,H=\frac{R_sT}{g}=\frac{kT}{m_{\rm mol}g}=\frac{R^*T}{Mg}\,}. \tag{2.2}$$

$H$, basıncın (izotermal ve sabit bileşimde yoğunluğun da) $e$ kat azaldığı yüksekliktir [7].
Dünya için deniz seviyesinde $H=287.05\times288.15/9.80665=8435$ m; NASA fact sheet 8.5 km'ye yuvarlar [1][7].
Sabit sıcaklıkta (2.2) integre edilirse

$$p(h)=p_0\exp\!\Big(-\frac{h}{H}\Big),\qquad
\rho(h)=\rho_0\exp\!\Big(-\frac{h}{H}\Big)=\frac{p(h)}{R_sT}. \tag{2.3}$$

**İzotermal değilse:** $H$ yüksekliğe bağlıdır ve

$$p(h)=p_0\exp\!\left[-\int_0^h\frac{\mathrm dh'}{H(h')}\right],\qquad
\rho(h)=\frac{p(h)}{R_sT(h)}. \tag{2.4}$$

Sabit sıcaklık gradyanı $L=-\mathrm dT/\mathrm dh$ (lapse rate) için $T=T_0-Lh$:
$H=R_sT/g$ sabit olmadığından (2.4) analitik olarak

$$p(h)=p_0\left(1-\frac{Lh}{T_0}\right)^{\,g/(R_sL)},\qquad
\rho(h)=\rho_0\left(1-\frac{Lh}{T_0}\right)^{\,g/(R_sL)-1} \tag{2.5}$$

verir. Dünya troposferi için $L=6.5$ K/km, $g/(R_sL)=5.256$: USSA76 ve NASA Glenn modelindeki
$5.2559$ ve $4.2559$ üsleri budur [10].
**Ölçek yüksekliği yalnızca "bir yükseklik ölçüsü" değildir:** yoğunluk ölçek yüksekliği
$H_\rho=-\rho/(\mathrm d\rho/\mathrm dh)$ ile basınç ölçek yüksekliği $H_p=p/(\rho g)$ (izotermal değilse)
farklıdır [6]. Örneğin USSA76'da 100 km'de $H_p\simeq6.0$ km [8]; bileşim değiştikçe (O₂'nin atomik O'ya
ayrışması) ortalama mol kütlesi düşer, $H$ büyür.

**Notlar.** (i) $g$ yükseklikle azalır: USSA76'da $g(100\ \mathrm{km})=9.505$ m/s², deniz seviyesinin
%3.1 altı [8]; sabit $H$ kullanan model 100 km'de $H$'yi ~%3 küçük hesaplar. (ii) Basit bir "sabit $H$"
geometrik yükseklikte (2.1) yerine $g_0$ koymak demektir; $h\ll R$ için kabul edilebilir.
(iii) Yukarıda hava kütlesi tek gaz sayılır; 100 km üstünde moleküler difüzyon ve iyonlaşma nedeniyle bu
bozulur [7][8].

**Tablo 2.** Hidrostatik ölçek yüksekliği: (2.2) ile hesaplanan $H$ ve literatürdeki değer.

| Cisim | $M$ (g/mol) | $T_0$ (K) | $g_0$ (m/s²) | $H=R_sT_0/g_0$ | Kaynak değeri |
|---|---|---|---|---|---|
| Dünya | 28.964 | 288.15 | 9.80665 | 8.43 km | 8.5 km [1][7] |
| Mars | 43.49 | 214 | 3.73 | 10.97 km | 11.0 km [2][7] |
| Venüs | 43.45 | 737 | 8.87 | 15.90 km | 15.9 km [3][7] |
| Titan | ~28 | 94 | 1.352 | ~20.2 km | 21 km [7]; 20.7 km proje [38] |

Gaz devlerinde "yüzey" 1 bar referans seviyesidir; Wikipedia [7] ölçek yükseklikleri Jüpiter 27, Satürn 59.5,
Uranüs 27.7, Neptün 19.1–20.3 km verir. Bu değerlerin hesabı gaz karışımına ve birbirine uymayan
referans $T$/$g$ seçimlerine duyarlıdır; bu notta tek tek türetilmediler.

Dikkat: "deniz seviyesi sıcaklığıyla $H$" ile "atmosferin ortalama sıcaklığıyla $H$" aynı değildir.
Dünya'da ortalama 255 K alınırsa $H=7.46$ km; Wikipedia $T=290$ K ile 8.5 km verir [7]. Gaz devlerinde
"yüzey" 1 bar referans seviyesidir; katı yüzey yoktur.

### 2.2 Gerçek atmosfer ve tek-üstel modelin sınırları

USSA76 [8][9], 0–1000 km için tanımlı, orta enlem (45°N) ortalama yıllık, orta güneş aktivitesi
koşullarında idealize bir profildir [9]. Sıcaklık ve yoğunluk katmanları:

- **Troposfer (0–11 km):** $T$ 288.15 K'den 216.65 K'ye doğrusal düşer; yoğunluk 1.225 → 0.364 kg/m³ [10].
- **Alt stratosfer (11–25 km):** $T\simeq216.65$ K sabit; yoğunluk üstel azalır [10].
- **Üst stratosfer/mesosfer (25–~86 km):** $T$ 270 K civarına çıkar, sonra 180 K'ye iner; yoğunluk 1.85×10⁻⁵ kg/m³'e (80 km) düşer [8][10].
- **Termosfer (>86 km):** UV soğurmasıyla $T$ 100 km'de ~195 K'den 300 km'de ~976 K'ye, 400 km'de ~996 K'ye
  çıkar; ortalama mol kütlesi 28.96'dan ~16'ya düşer (atomik oksijen baskın) [8]. Yoğunluk 100 km'de
  $5.60\times10^{-7}$, 200 km'de $2.54\times10^{-10}$, 400 km'de $2.80\times10^{-12}$ kg/m³ [8].

**Tablo 3.** USSA76 [8] ile projedeki tek-üstel modelin ($\rho_0=1.225$, $H=8.5$ km, kesme yok sayılırsa)
karşılaştırması. $\rho_{\rm exp}=\rho_0e^{-h/H}$; proje $h>100$ km'de $\rho=0$ döndürür [38].

| $h$ (km) | $T_{\rm USSA76}$ (K) | $\rho_{\rm USSA76}$ (kg/m³) | $\rho_{\rm exp}$ (kg/m³) | $\rho_{\rm exp}/\rho_{\rm USSA76}$ |
|---:|---:|---:|---:|---:|
| 0 | 288.15 | 1.225 | 1.225 | 1.00 |
| 20 | 216.65 | 8.891×10⁻² | 1.165×10⁻¹ | 1.31 |
| 50 | 270.65 | 1.027×10⁻³ | 3.416×10⁻³ | 3.33 |
| 80 | 198.64 | 1.846×10⁻⁵ | 1.002×10⁻⁴ | 5.43 |
| 100 | 195.08 | 5.604×10⁻⁷ | 9.523×10⁻⁶ | 17.0 |
| 120 | 360.0 | 2.220×10⁻⁸ | 9.056×10⁻⁷ | 40.8 |
| 150 | 634.4 | 2.075×10⁻⁹ | 2.655×10⁻⁸ | 12.8 |
| 200 | 854.6 | 2.541×10⁻¹⁰ | 7.404×10⁻¹¹ | 0.29 |
| 300 | 976.0 | 1.916×10⁻¹¹ | 5.756×10⁻¹⁶ | 3.0×10⁻⁵ |
| 400 | 995.8 | 2.803×10⁻¹² | 4.475×10⁻²¹ | 1.6×10⁻⁹ |

**Sonuçlar.**
1. Tek-üstel model **20 km'ye kadar %30 içinde**, 50 km'de 3 kat, 80 km'de 5 kat, 100 km'de 17 kat fazla
   yoğunluk verir. Nedeni: troposferde $T$ düştüğü için gerçek $H\approx6$–$7$ km'dir, model ise 8.5 km kullanır.
2. 120 km'de model 40 kat fazladır; 200 km'de ise 3.4 kat **azdır**, çünkü termosferde $T$ ~1000 K'ye çıkıp
   $H$ 30–60 km'ye büyür [8]. Yani tek bir $H$ ile 100 km üstü hiçbir aralıkta doğru değildir.
3. Projenin `top_altitude=100 km` kesmesi, 100 km üstündeki bu hatayı "sıfır sürükleme" ile maskeler;
   400 km'de gerçek yoğunluk 2.8×10⁻¹² kg/m³ iken model 0 verir [8][38]. Spor topu/alt-yörünge
   demoları için kabul edilebilir; **yörünge ömrü/LEO için değil**.
4. 100 km sınırında modelin yoğunluğu $\approx9.5\times10^{-6}$ kg/m³'tür: bu, yörünge hızında (~7.8 km/s)
   küçük bir cisim için **ihmal edilebilir değildir** (Bölüm 8). Yoğunluk kesme yüzeyinde süreksiz sıfıra
   düşer; entegratör bunu "sert" bir olay olarak görür (Bölüm 9).

**Hangi basitleştirme?**
- **Spor topu / kısa menzil (≤20 km):** izotermal $\rho_0=1.225$, $H=8.5$ km (proje) uygun; $C_D$ ve
  türbülans belirsizliği (%±30) baskındır. 30 km'de model ~2 kat fazla yoğunluk verir. $H=8.0$ km
  troposfer için biraz daha iyidir.
- **Yeniden giriş / tepe ısınma (30–80 km):** $H\simeq7.2$ km yaygın bir uzlaşıdır [24]; FAA'nın
  $\beta=0.000139\ \mathrm{m^{-1}}\Rightarrow H=7.19$ km kullanımı buna eşittir [25]. Daha iyisi birkaç
  katmanlı $H(h)$ (USSA76 veya NASA Glenn parça fonksiyonu [10]).
- **Yörünge bozunması (≥150–200 km):** tek-üstel model kullanılamaz; en az $H(h)$'yi tablo ile büyüten
  bir model (USSA76 [8], NRLMSISE-00 benzeri) ve güneş etkinliği parametresi gerekir [19][21].
- **Dönen gezegen:** $\boldsymbol\Omega\times\mathbf r$ terimi mutlaka kalmalı; etkisi prograde ekvator
  LEO'da sürüklemede ~%12'dir (Bölüm 3.3).

---

## 3. Sürükleme kuvveti, katsayısı ve atmosferin sınırı

### 3.1 Kuvvet ve ivme

Akıma dik $A$ kesitli bir cisim, $\rho$ yoğunluklu gazda $v_{\rm rel}$ bağıl hızıyla giderken süpürdüğü
kütle hızı $\dot m=\rho A v_{\rm rel}$'dir. Moleküller hız kaybediyorsa momentum aktarımı
$\sim\rho A v_{\rm rel}^2$ mertebesindedir; aerodinamik gelenekte

$$\boxed{\,F_D=\tfrac12\rho\,C_D\,A\,v_{\rm rel}^2\,},\qquad
\mathbf F_D=-\tfrac12\rho\,C_D\,A\,|\mathbf v_{\rm rel}|\,\mathbf v_{\rm rel}. \tag{3.1}$$

[11][18][19]. İvme ($m$ sabit):

$$\mathbf a_D=\frac{\mathbf F_D}{m}=-\frac12\rho\frac{C_DA}{m}|\mathbf v_{\rm rel}|\,\mathbf v_{\rm rel}
=-\frac{\rho\,|\mathbf v_{\rm rel}|\,\mathbf v_{\rm rel}}{2\beta},\qquad
\boxed{\,\beta\equiv\frac{m}{C_DA}\,}\quad [\mathrm{kg/m^2}]. \tag{3.2}$$

Küresel cisim için $A=\pi d^2/4$. $\beta$ büyükse (ağır, küçük kesit, aerodinamik olarak ince) aynı
yoğunlukta yavaşlama küçüktür; küçükse (hafif, geniş) çabuk frenlenir. Tersine $K=C_DA/m=1/\beta$
"sürükleme parametresi" denir. **Yoğunluk irtifası:** küresel modelde $h=r-R$; basık (oblate) gezegende
$\mathbf r$ yönünde elipsoid yüzeyine olan uzaklık kullanılmalıdır (projede `planet.altitude(r)` [38]).
Atmosfer tabakaları yüzeye göre tanımlı olduğundan $h$'nin bu tanımı önemlidir (ekvatorda +7 km, kutupta
−14 km fark, [1]); uydu ölçeğinde sürüklemeye etkisi %1 mertebesindedir, ama yakın yüzey atışlarında
yüzey fraksiyonundaki fark büyüktür.

**Moleküler türetme (neden $C_D\approx2$ serbest-molekül akışta?):** $\Delta t$ süresinde $A$'ya çarpan
kütle $\Delta m=\rho A v_{\rm rel}\Delta t$; tamamen soğrulursa momentum kaybı $\Delta p=\Delta m\,v_{\rm rel}$;
kuvvet $F=\rho A v_{\rm rel}^2$ [19, §3.95–3.97]. (3.1) ile karşılaştırıldığında bu, $\tfrac12C_D=1$,
yani $C_D\simeq2$ demektir. Serbest-molekül akışta moleküller yüzeyden geri saçıldığı için 1.5–3.0
(cisme göre 2.0–2.3) değerleri bulunur [19]. Sürekli akışta ise $\tfrac12\rho v^2$ dinamik basınçtır ve
$C_D$ şekil/Re'ye göre 0.1–1.3 arasında değşir [11][12][17].

### 3.2 $C_D$ değerleri ve rejimler

**Tablo 4.** Düzgün küre için $C_D$ (kesit alanı $\pi d^2/4$'e göre).

| Rejim | Koşul | $C_D$ | Kaynak / not |
|---|---|---|---|
| Stokes | $\mathrm{Re}\lesssim1$ | $24/\mathrm{Re}$ | [12][18]; viskoz sürükleme |
| Oseen | $\mathrm{Re}\lesssim5$ | $(24/\mathrm{Re})(1+\tfrac{3}{16}\mathrm{Re})$ | [12] |
| Newton platosu | $10^3\lesssim\mathrm{Re}\lesssim2\times10^5$ | 0.44–0.47 | [11][12][13]; düzgün küre (White 0.47) |
| Sürükleme krizi | $\mathrm{Re}\approx2$–$4\times10^5$ | ~0.08–0.12 | [12][13]; sınır tabakası türbülanslı |
| Süpersonik | $M\gtrsim1$ | ~1.0'a tırmanır (en yüksek $M\approx1.5$–2) | [16]; hipersonikte 0.92'ye iner |
| Hipersonik | $M\gtrsim5$ | 0.92 asimptot | [16][17] |
| Serbest molekül (uydu) | $\mathrm{Kn}\gtrsim10$ | 1.5–3.0 (tipik 2.0–2.3; küre için ~2) | [19] |

**Futbol topu:** NASA Glenn, 40 mph (18 m/s) hızda, $\mathrm{Re}\approx3\times10^5$ civarında pürüzlü
futbol topu için $C_D\simeq0.25$ der [14]. Rüzgâr tüneli çalışmalarında alt-kritik bölgede $C_D\approx0.44$–$0.47$,
krizden sonra 0.15–0.25; kritik $\mathrm{Re}\approx2.2$–$3.3\times10^5$ (dikişli paneller düzgün küreden
önce türbülansa sokar) [15]. Dolayısıyla **projedeki $C_D=0.47$ düzgün-küre alt-kritik platosudur**:
100 m/s'de ($\mathrm{Re}\approx1.5\times10^6$) gerçek değer ~0.2'dir; 0.47 yaklaşık 2 kat muhafazakârdır.
Dönüş (Magnus) ve kaldırma bu notun dışında; top dönüyorsa yörünge bozulur.

**Knudsen rejimi:** 100 km'de havanın ortalama serbest yolu $\lambda_{\rm mfp}=0.141$ m'dir (deniz
seviyesinde $6.6\times10^{-8}$ m) [28]. Futbol topu için $L=d=0.22$ m → $\mathrm{Kn}=\lambda_{\rm mfp}/L\simeq0.64$:
geçiş rejimi (sürekli akış değil); bu yüzden 100 km'de $C_D$ 0.47 değil 1–2 civarı alınmalıdır. 400 km'de
$\mathrm{Kn}\gg10$: serbest molekül akışı, $C_D\simeq2$ [19][28]. (Tablo 4'teki "uydu 2.0–2.3" değeri
budur.)

### 3.3 Dönen atmosferde bağıl hız

Atmosfer gezegenle birlikte döndüğü varsayılırsa [19, §3.5]:

$$\boxed{\,\mathbf v_{\rm rel}=\mathbf v-\boldsymbol\Omega\times\mathbf r\,},\qquad
\boldsymbol\Omega\times\mathbf r=\Omega(-y,\ x,\ 0)\ \text{(z ekseni etrafında)}. \tag{3.3}$$

Büyüklüğü $|\boldsymbol\Omega\times\mathbf r|=\Omega r\cos\phi$ ($\phi$ enlem; dönme eksenine dik uzaklık).
Prograde ekvatoral dairesel yörüngede hız ile atmosfer hızı aynı yöndedir, $v_{\rm rel}=v-\Omega a$;
sürükleme $v_{\rm rel}^2$ ile gittiğinden

$$\frac{a_D(\text{dönen})}{a_D(\text{durgun})}\simeq\left(1-\frac{\Omega a\cos i}{v}\right)^2. \tag{3.4}$$

Dünya'da $a=6771$ km (400 km yükseklik) için $\Omega a=494$ m/s; $v=7672$ m/s → oran
$(1-0.0643)^2=0.875$, yani sürükleme **%12.5 azalır**. Yüzeyde ekvator hızı 465 m/s'dir; 100 m/s'lik
bir atışta %1'den azdır. Retrograd yörüngede tersine işaretle büyür. Eğimli yörüngede ortalama
$\Omega a\cos i$ mertebesindedir. Üst atmosferde rüzgârlar birkaç yüz m/s'ye çıkabilir; 7.7 km/s'ye göre
sürükleme belirsizliği birkaç %'dir [19][20]. **Vektör uyarısı:** $\mathbf a_D$, $\mathbf v_{\rm rel}$'e
zıttır, $\mathbf v$'ye değil; bu yüzden eğimli yörüngede $\mathbf a_D$'nin yörünge düzlemine dik küçük bir
bileşeni de vardır (Bölüm 5.2).

### 3.4 Atmosferin üstü / kesme yüksekliği

Üstel yoğunluğun sabit bir üstü yoktur. Pratikte:
- $5H$ sonrası yoğunluk $e^{-5}=0.0067$'ye (Dünya'da 42 km), $10H$ sonrası $4.5\times10^{-5}$'e (85 km) düşer.
- **Kármán çizgisi:** FAI tanımı **100 km**; astronomi/havacılık ayrımı için konvansiyon, fiziksel bir
  sınır değil [27]. Wikipedia: 100 km civarında uydular bir tur bile atamadan bozunur; dairesel yörünge
  için pratik en düşük yükseklik ~150 km, eliptik yörüngelerde periapsis ~90 km [21][27].
- **Giriş arayüzü (entry interface):** NASA Dünya için **122 km (400 000 ft)** kullanır [25]; Wikipedia
  120 km der; Venüs ~250 km, Mars ~80 km [26].
- **Proje:** `top_altitude=100 km` (Dünya), Mars 200 km, Venüs 250 km, Titan 600 km [38]. Bu bir
  "kesme" (cutoff) değeridir; üstünde $\rho=0$ döndürülür.

### 3.5 Balistik katsayı büyüklükleri

**Tablo 5.** Tipik $\beta=m/(C_DA)$ [kg/m²].

| Cisim | $\beta$ | Not |
|---|---|---|
| Futbol topu ($C_D=0.47$) | 24.1 | bu notun hesabı; $K=0.04155$ m²/kg |
| Futbol topu ($C_D=2.2$ serbest molekül) | 5.14 | $K=0.1945$ m²/kg |
| Uydu, $m/A=100$ kg/m², $C_D=2.2$ | 45.5 | tipik serbest-molekül uydu mertebesi [19] |
| Mürettebatlı kapsül | 200–500 | [24] |
| İnce balistik füze savaş başlığı | birkaç bin | [24] |

Kapsül geniş $\beta$'lıysa daha derinde ve daha kısa sürede yavaşlar; $a_{\max}$ bundan bağımsız
kalır (Bölüm 6.3) [24]. Futbol topunun $\beta\approx24$ kg/m² olması, onu "kapsül" değil "hafif, geniş,
çabuk frenlenen" sınıfına sokar.

---

## 4. Hareket denklemi, enerji ve açısal momentum

İnertyal çerçevede, itki $\mathbf a_T$ yoksa:

$$\frac{\mathrm d^2\mathbf r}{\mathrm dt^2}=-\frac{\mu}{r^3}\mathbf r+\mathbf a_D(\mathbf r,\mathbf v),\qquad
\mathbf a_D=-\frac{\rho(h)}{2\beta}|\mathbf v_{\rm rel}|\,\mathbf v_{\rm rel},\quad
\mathbf v_{\rm rel}=\mathbf v-\boldsymbol\Omega\times\mathbf r. \tag{4.1}$$

Dönen çerçevede yazılsaydı Coriolis/merkezkaç terimleri eklenirdi (06 numaralı not); burada çerçeve
inertiyaldir, dönme yalnızca $\mathbf v_{\rm rel}$'de görünür.

**Enerji.** Özgül mekanik enerji $\varepsilon=\tfrac12v^2-\mu/r$. Sürüklemenin gücü:

$$\frac{\mathrm d\varepsilon}{\mathrm dt}=\mathbf v\cdot\mathbf a_D
=-\frac{\rho}{2\beta}\,|\mathbf v_{\rm rel}|\,(\mathbf v_{\rm rel}\cdot\mathbf v). \tag{4.2}$$

Bağlı bir yörüngede (LEO'da $v\gg|\boldsymbol\Omega\times\mathbf r|$; prograde veya retrograd fark etmez)
$\mathbf v_{\rm rel}\cdot\mathbf v>0$ olduğundan $\dot\varepsilon<0$: sürükleme **daima** enerjiyi azaltır.
Sürüklemenin atmosfere verdiği $\mathbf F_D\cdot\mathbf v_{\rm rel}$'in tamamı ısıdır.

**Açısal momentum.** $\mathbf h_{\rm ang}=\mathbf r\times\mathbf v$:

$$\frac{\mathrm d\mathbf h_{\rm ang}}{\mathrm dt}=\mathbf r\times\mathbf a_D. \tag{4.3}$$

Düzlemsel (atmosferin dönmesi ihmal) sürüklemede $\mathbf a_D\parallel\mathbf v$ olduğu için tork
$\mathbf r\times\mathbf v$ yönündedir; $\mathbf h_{\rm ang}$'nin büyüklüğü azalır, **yönü değişmez**:
yörünge düzlemi (eğim, düğüm) korunur. $\boldsymbol\Omega\times\mathbf r$ dahil edildiğinde düzlem dışı
küçük bir bileşen kalır.

**Bağlı kalma.** $\varepsilon<0$ ise yörünge eliptiktir ve $r\le r_a=a(1+e)<2a=-\mu/\varepsilon<\infty$;
$\varepsilon\ge0$ ise parabolik/hiperboliktir. Sürükleme $\varepsilon$'yi daha negatif yapar; enerjiyi
artırmaz. Dışarıdan iş (itki) yoksa bağlı bir yörünge asla kendiliğinden kaçışa dönüşmez; tersine
(zamanla) sürükleme bağlı yörüngeyi daha bağlı hale getirir. Ters yön — hiperbolik ($\varepsilon>0$) bir
gelişin sürüklemeyle bağlanması — **aerocapture** olarak mümkündür [35].

---

## 5. Dairesel ve eksantrik yörüngede sürükleme: bozunma

### 5.1 Dairesel yörünge: $\mathrm da/\mathrm dt$ türetmesi

Bağlı yörünge için $\varepsilon=-\mu/(2a)$, dairesel için $v^2=\mu/a$:

$$\varepsilon=-\frac{\mu}{2a},\qquad \frac{\mathrm d\varepsilon}{\mathrm da}=\frac{\mu}{2a^2}. \tag{5.1}$$

Dairesel yörüngede $\mathbf v_{\rm rel}\approx\mathbf v$ (dönme düzeltmesi (5.5)'te); (4.2):

$$\frac{\mathrm d\varepsilon}{\mathrm dt}=\mathbf v\cdot\mathbf a_D
=-\frac12\rho\frac{C_DA}{m}v^3
=-\frac{\rho v^3}{2\beta}. \tag{5.2}$$

Zincir kuralı $\dot a=(\mathrm da/\mathrm d\varepsilon)\dot\varepsilon$:

$$\frac{\mathrm da}{\mathrm dt}=\frac{2a^2}{\mu}\left(-\frac{\rho v^3}{2\beta}\right)
=-\frac{a^2\rho v^3}{\mu\beta}. \tag{5.3}$$

$v^2=\mu/a\Rightarrow v^3/\mu=v/a$ olduğundan

$$\boxed{\,\frac{\mathrm da}{\mathrm dt}=-\frac{a\,\rho(h)\,v}{\beta}
=-a\,\rho(h)\,v\,\frac{C_DA}{m}\,},\qquad v=\sqrt{\frac{\mu}{a}}. \tag{5.4}$$

**Sağlama (Wikipedia biçimi):** Wikipedia'nın dairesel bozunma hızı
$\mathrm dR/\mathrm dt=\alpha_oT/\pi$, $\alpha_o=\tfrac12\rho v^2C_DA/m$ [21]. $T=2\pi\sqrt{a^3/\mu}=2\pi a/v$:
$$\frac{\alpha_oT}{\pi}=\frac{2\alpha_oa}{v}=\frac{\rho v^2(C_DA/m)\,a}{v}
=\frac{a\rho v}{\beta},$$
(5.4) ile aynı. [22]'deki enerji yöntemi de aynı sonucu verir.

**Dönme ve eğim düzeltmesi.** Dönen atmosferde dairesel hızla $\mathbf v_{\rm rel}$'in büyüklüğü
$v_{\rm rel}\simeq v-\Omega a\cos i$ (ekvatoral prograde için tam). Bu durumda (4.2)'de
$\mathbf v\cdot\mathbf a_D=-\rho v\,v_{\rm rel}^2/(2\beta)$ kalır; (5.1) ile

$$\frac{\mathrm da}{\mathrm dt}\simeq-\frac{a\,\rho\,v_{\rm rel}^2}{\beta\,v}
=-\frac{a\rho v}{\beta}\left(1-\frac{\Omega a\cos i}{v}\right)^2. \tag{5.5}$$

Sürükleme kuvveti de $\mathbf v_{\rm rel}^2$ ile gittiğinden hem $a_D$ hem $\dot a$ aynı çarpanla azalır.
Ekvatoral prograde LEO'da $\Omega a/v=0.0643$: çarpan $0.875$ → $\dot a$ ~%12.5 azalır. Bu notun
sayısal örneklerinde dönme ihmal edilmiştir; düzeltme mertebesi %10'dur (dönen sistem için (4.2) tam
ifadeyi verir).

**Görünürdeki "hız artışı" (paradoks):** $a$ azalırken $v=\sqrt{\mu/a}$ **artar**. Toplam enerji
$\varepsilon$ azalır; viryal teoremden $K=-E$, $U=2E$: sürüklemenin aldığı $\Delta E$'nin yarısı
potansiyel enerjinin azalmasından, yarısı kinetik enerjinin artmasından gelir. Yani "frenleme hızlandırır"
çelişki değildir; daha iç yörünge daha hızlıdır [21].

### 5.2 Eksantrik yörünge ve yörünge elemanları

Gauss gezegen denklemleri (radyal $R$, teğetsel $T$, düzlem normali $N$ ivme bileşenleriyle;
[22], klasik biçim):

$$\frac{\mathrm da}{\mathrm dt}=\frac{2a^2}{h_{\rm ang}}\Big(e\sin\nu\,R+\frac{p}{r}T\Big), \tag{5.6}$$
$$\frac{\mathrm de}{\mathrm dt}=\frac{1}{h_{\rm ang}}\Big[p\sin\nu\,R+\big((p+r)\cos\nu+re\big)T\Big], \tag{5.7}$$
$$\frac{\mathrm d\omega}{\mathrm dt}=\frac{1}{h_{\rm ang}e}\Big[-p\cos\nu\,R+(p+r)\sin\nu\,T\Big]
-\frac{r\sin\nu\cos i}{h_{\rm ang}\sin i}N, \tag{5.8}$$
$$\frac{\mathrm di}{\mathrm dt}=\frac{r\cos(\omega+\nu)}{h_{\rm ang}}N,\qquad
\frac{\mathrm d\Omega}{\mathrm dt}=\frac{r\sin(\omega+\nu)}{h_{\rm ang}\sin i}N, \tag{5.9}$$

burada $p=a(1-e^2)$, $h_{\rm ang}=\sqrt{\mu p}$, $\nu$ gerçek anomali. Saf sürüklemede
$R\simeq0$, $T=-a_D<0$, $N$ yalnızca dönen atmosfer/rüzgâr kaynaklı küçük bir terimdir.

**Sonuçlar.**
- **Dairesel:** $e=0$'da $T$ terimi $aT/h\,(1+\cos\nu)$; yörünge boyu ortalaması $\cos\nu=0$ → $e$
  birinci mertebede değişmez. Yani tam dairesel bir yörünge dairesel kalır (sürükleme kendisi
  "daireleştirme" eğilimindedir).
- **$e>0$:** yoğunluk $e^{-h/H}$ olduğundan sürükleme neredeyse tamamen **periapsis civarında** etkir.
  Periapsiste teğetsel bir $\Delta v<0$ impulsu: $h_{\rm ang}$ ve $\varepsilon$ azalır; periapsis
  (yaklaşık) sabit kalır, apapsis iner. $\Delta v$'den $r_p=a(1-e)$ sabit tutularak

  $$\Delta a=\frac{2a^2}{\mu}v_p\Delta v,\qquad
  \Delta e=\frac{1-e}{a}\Delta a\;\;\Rightarrow\;\;
  \frac{\mathrm de}{\mathrm dt}\simeq\frac{1-e}{a}\frac{\mathrm da}{\mathrm dt}<0. \tag{5.10}$$

  Yani apapsis $r_a=2a-r_p$: $\Delta r_a=2\Delta a<0$ ($r_p$ sabit); $r_a$ azalır. Bu, literatürdeki
  "sürükleme önce yörüngeyi daireleştirir, sonra düşürür" ifadesidir [22][24].
- **$\omega$ (apsis çizgisi):** (5.8)'de $T$ terimi periapsis etrafında simetrik olduğundan ortalama
  $\mathrm d\omega/\mathrm dt\simeq0$. Yani **saf sürükleme apsis çizgisini döndürmez**; Dünya'da
  apsidal presesyonun asıl sürücüsü J2'dir (07). $N\neq0$ (dönen atmosfer, kaldırma) küçük bir terim
  ekler; pratikte ihmal edilir.
- **Eğim/düğüm:** durgun atmosferde $N=0$ → $i,\Omega$ sabit. Dönen atmosferde $N$ mertebesi
  $a_D\sin i$ kadar olup uzun vadede küçük eğim değişimi verir; bu notta ihmal edilmiştir [19].
- **Ortalama $\dot a$ (eksantrik):** (5.6)'nın yörünge ortalaması

  $$\left\langle\frac{\mathrm da}{\mathrm dt}\right\rangle
  =-\frac{2a^2}{h_{\rm ang}}\left\langle\frac{p}{r}\,\frac{\rho v_{\rm rel}^2}{2\beta}\right\rangle
  \simeq-\frac{a^2}{\beta h_{\rm ang}}\left\langle\frac{p}{r}\rho v^3\right\rangle; \tag{5.11}$$

  periapsiste $\rho$ patladığı için ortalama, periapsis geçişleri tarafından belirlenir. $e$ küçükse
  (5.4)'e, $e\to1$ ise periapsis-impuls modeline indirgenir. Bu yüzden periapsisi 150 km altında olan
  eliptik yörüngeler, apapsisi çok yüksek olsa bile birkaç turda girer.

### 5.3 Yörünge ömrü

Dairesel yörünge varsayımıyla $\mathrm dt=\mathrm da/\dot a$. (5.4) ve $\mathrm da=\mathrm dh$:

$$t=\int_{h_f}^{h_0}\frac{\beta\,\mathrm dh}{\rho(h)\,\sqrt{\mu(R+h)}}. \tag{5.12}$$

$\rho=\rho_0e^{-h/H}$ koyulursa

$$t=\frac{\beta}{\rho_0\sqrt{\mu}}\int_{h_f}^{h_0}\frac{e^{h/H}}{\sqrt{R+h}}\,\mathrm dh. \tag{5.13}$$

$h_0\gg H$ ve integralin üst sınır civarında (birkaç $H$ içinde) yoğunlaşması nedeniyle $\sqrt{R+h}$
yavaş değişir; $\sqrt{R+h}\simeq\sqrt{a_0}$ ve $h_f$ alt sınırı ihmal edilirse

$$\boxed{\,t\simeq\frac{\beta H}{\rho(h_0)\,a_0\,v_0}=\frac{H}{|\dot a_0|}\,},\qquad
|\dot a_0|=\frac{a_0\rho(h_0)v_0}{\beta},\quad v_0=\sqrt{\frac{\mu}{a_0}}. \tag{5.14}$$

Bir sonraki terim: $\sqrt{R+h}$ aşağıda büyüdüğü için integral küçülür,
$t\simeq (H/|\dot a_0|)[1-H/(2a_0)+O((H/a_0)^2)]$; 400 km'de $H/a_0\sim0.007$ — düzeltme %0.7.
(5.14) "ilk yükseklikte bir ölçek yüksekliği düşme süresi"dir; **en iyi kestirim değil, mertebe
kestirimi**dir; $H$'nin sabit kaldığı aralıkta ve $h_0\gg H$ için doğrudur [22][24]. Daha doğru ömür
için (5.13) veya katmanlı $\rho(h)$ ile sayısal integral gerekir; güneş etkinliği yoğunluğu bir
mertebeye kadar değiştirebilir [21].

**Tablo 6.** Kaba ömür kıyası (farklı cisimler; *kaynak değerleri*).

| Durum | Yükseklik | Kaba ömür | Kaynak |
|---|---:|---|---|
| Büyük uydu (temsili) | 100 km | ~2 saat | [21] |
| " | 200 km | ~1 hafta | [21] |
| " | 500 km | ~2 yıl | [21] |
| " | 600 km | ~20 yıl | [21] |
| " | 800 km | ~200 yıl | [21] |
| Futbol topu, $C_D=2.2$, USSA76, $\beta=5.14$ | 400 km → 120 km | ~21 gün (sayısal); $H/|\dot a_0|=23$ gün | bu not, Bölüm 8 |
| Futbol topu, $C_D=0.47$ | 400 km → 120 km | ~99 gün (sayısal); $109$ gün | bu not |
| Proje modeli (kesme 100 km) | 400 km | **$\infty$** ($\rho=0$) | [38] |
| Proje modeli, kesme kaldırılsa | 400 km → 120 km | ~$6\times10^6$ yıl (anlamsız) | bu not |

Son iki satır, tek-üstel modelin 100 km üstünde neden kullanılamayacağını özetler: ya sıfır (kesme)
ya da astronomik derecede yanlış (kesmesiz) ömür.

### 5.4 Dairesel yörüngeyi korumak için itki

Dairesel kalmak için sürüklemeyi tam olarak karşılayan teğetsel itki ivmesi gerekir:
$a_T=a_D=\rho v_{\rm rel}^2/(2\beta)$. Yörünge başına hız kaybı

$$\Delta v_{\rm tur}=a_D\,T=\frac{\rho v^2}{2\beta}\cdot\frac{2\pi a}{v}
=\frac{\pi\rho a v}{\beta}=\pi\rho\,C_DA/m\,a\,v. \tag{5.15}$$

Futbol topu, 400 km, $C_D=2.2$, $\rho=2.80\times10^{-12}$: $a_D=1.60\times10^{-5}$ m/s²,
$\Delta v_{\rm tur}=0.0890$ m/s; $T=5545$ s (günde 15.6 tur) → **1.39 m/s/gün ≈ 506 m/s/yıl**.
$I_{sp}=300$ s ($v_e=2942$ m/s) roket denklemiyle yıllık yakıt kesri
$e^{506/2942}-1=0.188$ (~%19/yıl). $C_D=0.47$ ile 108 m/s/yıl, %3.7/yıl [38]. Yıllık %19'luk yakıt
kesri, futbol topu boyutunda bir cismi 400 km'de itkiyle tutmanın pratikte sürdürülemez olduğunu
gösterir; gerçek uydularda $\beta$ 10–100 kat büyük olduğundan sorun bu kadar şiddetli değildir
(Tablo 5). "İtki" modu (09 numaralı not) ile sürüklemeyi dengelemek için gereken sürekli itki:

$$F_T=m\,a_D=\frac{\rho v_{\rm rel}^2\,C_DA}{2}=\frac{m\rho v_{\rm rel}^2}{2\beta}. \tag{5.16}$$

---

## 6. Yeniden giriş (re-entry)

### 6.1 Yörüngeden çıkış: deorbit yakması ve periapsis

Dairesel yörüngede $r_0$, $v_c=\sqrt{\mu/r_0}$ iken ters yönde anlık $\Delta v$ uygulanırsa
$v_1=v_c-\Delta v$, $\delta\equiv\Delta v/v_c$:

$$\varepsilon=\frac{v_1^2}{2}-\frac{\mu}{r_0}=-\frac{\mu}{2r_0}(1+2\delta-\delta^2),\qquad
a'=\frac{r_0}{1+2\delta-\delta^2}, \tag{6.1}$$

$$\frac{r_p}{r_0}=\frac{(1-\delta)^2}{1+2\delta-\delta^2}=1-4\delta+O(\delta^2),\qquad
\Delta r_p\simeq 4r_0\frac{\Delta v}{v_c}. \tag{6.2}$$

(6.2) yakma noktasının apoapsis kaldığını varsayar (teğetsel impuls). Dünya'da 400 km dairesel
($r_0=6771$ km, $v_c=7672.6$ m/s), $\Delta v=100$ m/s ($\delta=0.01303$): $a'=6600.1$ km,
$r_p=6429.2$ km → **periapsis 400 km'den 58 km'ye iner** (birinci mertebe 353 km verirdi; doğrusu 342 km). Bu yüzden ~100 m/s'lik bir retro yakma yeterlidir; gerçekte giriş açısı ve ısı yükü için
daha ince hedeflenir (Shuttle tipik $\gamma\simeq-1^\circ$ ile $-2^\circ$ [25]). Giriş arayüzüne
(100–122 km) ulaştıktan sonra sürükleme artık yörünge bozunması değil **giriş** rejimidir.

### 6.2 Giriş açısı ve giriş koridoru

$\gamma$: hızın yerel yataya göre açısı, inen girişte negatif. $s=\sin|\gamma|$. Küçük $|γ|$ (sığ, 1–3°):
uzun ve daha az şiddetli ısınma, kaldırma ile yönlendirilebilir, "skip" (atlayıp çıkma) riski; büyük
$|γ|$ (dik, >10–15°): kısa, çok yüksek tepe yavaşlama ve ısı akısı; Allen–Eggers yaklaşımı burada
geçerlidir [24][25]. Balistik (kaldırmasız) girişte bile tepe ivme sığlıkla düşer; ama sığ girişte
yerçekimi ve eğrilik terimleri ihmal edilemez (Chapman analizi; sığ balistik girişte tepe ~8–9 g) [24].

### 6.3 Allen–Eggers balistik giriş çözümü

Varsayımlar: kaldırma yok; $|\gamma|$ sabit (dik giriş, sürükleme yerçekiminden baskın); $\beta$ sabit;
üstel atmosfer; $M>5$ [23][24]. Enerji denklemi $\mathrm dV/\mathrm dt=-\rho V^2/(2\beta)$ ve
$\mathrm dh/\mathrm dt=-V\sin|\gamma|$ birleştirilir:

$$\frac{\mathrm dV}{V}=\frac{\rho_0e^{-h/H}}{2\beta s}\,\mathrm dh
\quad\Rightarrow\quad
\boxed{\,V(h)=V_E\exp\!\left[-\frac{\rho_0H}{2\beta s}e^{-h/H}\right]\,}. \tag{6.3}$$

$V_E$ giriş arayüzündeki hız; $e^{-h_{\rm atm}/H}$ terimi ihmal edilmiştir. Yavaşlama ivmesi
$a=-\dot V=\rho V^2/(2\beta)$; $\rho$'nun $h$'ye göre türevi sıfırlanınca:

$$\rho^*=\frac{\beta s}{H},\qquad V^*=V_Ee^{-1/2}\simeq0.607V_E,\qquad
\boxed{\,a_{\max}=\frac{V_E^2\sin|\gamma|}{2eH}\,}. \tag{6.4}$$

$a_{\max}$ **$\beta$'dan bağımsız**; $\beta$ yalnızca $\rho^*$ (dolayısıyla tepe yüksekliği
$h^*=H\ln(\rho_0/\rho^*)$) değerini değiştirir. Yüksek $\beta$ → daha derinde tepe; aynı $g$ yükü.
Sutton–Graves/FAA ısı korelasyonu $q\propto\sqrt{\rho/r_n}V^3$ için tepe $\rho_q=\beta s/(3H)$,
$V_q=0.846V_E$'de olur [23][25]; yani **ısı tepesi, yavaşlama tepesinden daha yukarıdadır**.

**Örnek (futbol topu).** $V_E=7800$ m/s, $|γ|=5^\circ$, $H=7162$ m [24], $\beta=24.07$:
$s=0.08716$; $a_{\max}=7800^2\times0.08716/(2\times2.718\times7162)=136.2$ m/s² $=13.9$ $g$;
$\rho^*=24.07\times0.08716/7162=2.93\times10^{-4}$ kg/m³ → $h^*=7162\ln(1.225/2.93\times10^{-4})=59.7$ km;
buradaki hız $7800/\sqrt e=4731$ m/s. Tepe ısı akısı $\rho_q=\beta s/(3H)=9.77\times10^{-5}$ → 67.6 km'de,
$q_{\max}\approx k\sqrt{\rho_q/r_n}(0.846V_E)^3$; $k=1.74153\times10^{-4}$ [23], $r_n=0.11$ m için
$q_{\max}\approx1.5$ MW/m² $=150$ W/cm²: futbol topu bu ısıyı göremez, yanar/kavrulur. (Katsayı FAA'ya
göre $1.83\times10^{-4}$; %5 fark [25].)

**Geçerlilik sınırı:** $|γ|\lesssim10$–$15^\circ$ (yörüngeden dönüş) için yerçekimi ve eğrilik
terimleri tepe yavaşlamayı değiştirir; bu durumda tam sayısal entegrasyon veya Chapman çözümü gerekir [24].
Kaldırma ($L/D\ne0$) tepe yükünü 8–9 $g$'den 3–4 $g$'ye düşürebilir [24]; bu not kaldırmasız modeli verir.

### 6.4 Terminal hız

Sabit yoğunlukta düşen (veya yükselen) cisim için $mg=\tfrac12\rho C_DA v_t^2$:

$$\boxed{\,v_t=\sqrt{\frac{2mg}{\rho C_DA}}=\sqrt{\frac{2g\beta}{\rho}}\,}. \tag{6.5}$$

[18]. Dünya deniz seviyesinde futbol topu: $v_t=\sqrt{2\times0.43\times9.80665/(1.225\times0.47\times0.03801)}
=19.6$ m/s ($\approx71$ km/h). Yükseklikle $\rho$ düştüğü için $v_t\propto\rho^{-1/2}$ artar: 30 km'de
($\rho=0.0184$ kg/m³) ~160 m/s. Yani atmosferin üstünde "terminal hız" kavramı anlamsızdır; cisim
serbest düşer, alt katmanlarda frenlenir. Giriş probleminde cisim önce hipersonik sürükleme ile
yavaşlar (Allen–Eggers), sonra terminal hıza yaklaşır; $m/A$ küçük (paraşüt) ise $v_t$ küçük olur.

### 6.5 Isınma (niteliksel + bir korelasyon)

- **Enerji:** yörünge hızında özgül kinetik enerji $\tfrac12v^2\simeq30$ MJ/kg'dır (7.67 km/s);
  bu enerjinin tamamı atmosfere ısı olarak verilir [25]. Futbol topu (0.43 kg) için ~13 MJ.
- **Akı:** durma noktası ısı akısı için yaygın mühendislik korelasyonu
  $\dot q=k\sqrt{\rho/r_n}\,V^3$; Dünya için $k=1.74$–$1.83\times10^{-4}$ SI [23][25]. $V^3$ nedeniyle
  ısı akısı hıza çok duyarlıdır; Allen–Eggers tepe ısı akısı $\dot q_{\max}\propto V_E^3\sqrt{\beta s/r_n}$
  ile ölçeklenir (6.3'ten): büyük $\beta$ ve küçük $r_n$ daha yüksek tepe akı verir. Füze konisi gibi
  küçük $r_n$ ve büyük $\beta$ → çok yüksek yerel akı; geniş/blunt kapsül (küçük $\beta$, büyük $r_n$) →
  şok dalgası önde ayrılır, ısı geniş alana yayılır [25][36].
- **Süre:** dik giriş = yüksek tepe, kısa süre; sığ giriş = düşük tepe, uzun süre (ısı yükü $\int\dot q\,dt$
  daha büyük olabilir) [25]. Sıcaklıklar binlerce K; karbon-fenolik ablatif ısı kalkanı kullanılır [26][36].
- **Hesaplama:** bu notta ısı transferi, ablasyon, radyasyon dengesi ve gerçek gaz etkileri modellenmez;
  $\dot q$ korelasyonu yalnızca mertebe içindir.
- **Futbol topu sayıları (hayali):** 7.9 km/s'de deniz seviyesi yoğunluğunda $\dot q\approx30$ kW/cm²;
  100 km'de (USSA76, $\rho=5.6\times10^{-7}$) $\dot q\approx20$ W/cm² — hâlâ topu tutuşturmaya yeter;
  proje modeli yoğunluğuyla (9.5×10⁻⁶) ~84 W/cm². Gerçek bir top bu hıza ulaşamadan yanar; bu yüzden
  "yörünge hızındaki top" yalnızca ölçek göstergesidir.

### 6.6 "Atmosferin dışına çıkmak" ve "yörüngeden çıkmak"

- **Atmosfer üstü (suborbital sıçrama):** 100–120 km'yi aşan bir balistik yörünge hâlâ eliptiktir
  ($\varepsilon<0$) ve tekrar girer; "uzaya çıktı" demek "kaçtı" demek değildir. Örneğin ~1.4 km/s'lik
  dikey bir atış 100 km'yi aşar (hava sürtünmesi hariç) ama $v_{\rm esc}=11.2$ km/s'nin çok altındadır.
  (Dikey hızla $h_{\max}$: $\tfrac12v^2=\mu(1/R-1/(R+h_{\max}))$.)
- **Kaçış:** sonsuza ulaşmak için $\varepsilon\ge0$; 400 km dairesel yörüngede $v_c=7.673$, $v_{\rm esc}=\sqrt2v_c=10.851$ km/s,
  gereken $\Delta v=3.18$ km/s (impuls; 04 numaralı nota bakınız). Sürükleme $\varepsilon$'yi azalttığı için bu
  eşiği yükseltir (daha fazla $\Delta v$ gerekir), asla düşürmez.
- **Atmosfer dışında sürükleme ihmal edilebilir mi?** Kısa süreli (fırlatma, sıçrama, aylar değil saatler)
  için 120 km üstünde evet; ama **uzun ömürlü LEO'da hayır**: 400 km'de yoğunluk 2.8×10⁻¹² kg/m³
  olmasına rağmen aylar-yıllar içinde yörüngeyi bozar; 800 km'de bile onlarca yıl etkilidir [8][21].
  Proje modeli 100 km'de kestiği için bu rejimi hiç görmez [38].
- **Bağlı → bağsız mı?** Sürükleme yalnızca bağlı yörüngeyi daha bağlı yapar; hiperbolik bir gelişi
  sürüklemeyle bağlamak (aerocapture) mümkündür, ama tersi (bağlıyı sürüklemeyle kaçırmak) yoktur [35].

---

## 7. Gezegen atmosferleri ve Jeans kaçışı

**Tablo 7.** Yüzey (veya 1 bar) atmosfer parametreleri. Değerler NASA fact sheet'lerinden [1][2][3],
Titan için [4][5][6]; "proje" sütunu `presets.py`'deki `Atmosphere` [38].

| Cisim | $p_0$ | $\rho_0$ (kg/m³) | $H$ (km) | $T_0$ (K) | $M$ (g/mol) | $g_0$ (m/s²) | $v_{\rm esc}$ (km/s) | Proje ($\rho_0$, $H$) |
|---|---|---|---|---|---|---|---|---|
| Dünya | 1014 mb | 1.217 (fact sheet); 1.225 (USSA76) | 8.5 | 288 | 28.97 | 9.82 | 11.186 | 1.225, 8.5 km |
| Mars | 6.36 mb (4.0–8.7) | ~0.016 ± 0.006 | 11.0 | ~214 | 43.49 | 3.73 | 5.03 | 0.020, 11.1 km |
| Venüs | 92 bar | ~65 | 15.9 | 737 | 43.45 | 8.87 | 10.36 | 65, 15.9 km |
| Titan | ~1.5 bar | 5.27–5.3 | 21 (21 km [7]; 20.7 proje) | 94 | ~28 | 1.352 | 2.64 | 5.3, 20.7 km |

Notlar:
- **Dünya:** fact sheet 1.217 kg/m³ "yüzey ortalaması"dır; USSA76 deniz seviyesi 1.225'tir [1][8].
  Proje 1.225 kullanır (USSA76).
- **Mars:** NASA fact sheet'in **güncel** sürümü 0.016 ± 0.006 kg/m³ ve 11.0 km der [2]; eski kopyalar
  ve birçok ders notu 0.020 kg/m³, 11.1 km verir (proje de öyle [38]). Fark, referans yüzey/datum ve
  mevsimsel basınç değişimidir; ikisi de aynı mertebededir. $p/(R_sT)=636/(191.2\times214)=0.0155$ kg/m³.
- **Venüs:** 92 bar, 737 K, CO₂ baskın; $H=15.9$ km [3].
- **Titan:** $p\approx1.5$ bar, 94 K, N₂ + %5 CH₄; yoğunluk 5.3 kg/m³ (Dünya'nın 4 katı) [5].
  Basınç ölçek yüksekliği ~21 km [7]; Titan-GRAM *yoğunluk* ölçek yüksekliği yüzeyde 27.6 km, 10 km'de
  22.2, 20 km'de 19.9, 40–70 km'de 13–16 km'dir [6]. Tek bir H=20.7 km alt troposfer için makul; üst
  atmosferde artar. Atmosfer ~600 km'ye uzanır [4].
- **Gaz devleri:** projedeki "yüzey" 1 bar seviyesidir; Wikipedia [7]'nin ölçek yükseklikleri Jüpiter 27,
  Satürn 59.5, Uranüs 27.7, Neptün 19.1–20.3 km'dir; $\rho_0$ değerleri proje varsayımlarıdır
  (Jüpiter 0.16, Satürn 0.19, Uranüs 0.10, Neptün 0.13 kg/m³) [38]. Bunlar gözlem kalibrasyonu değil,
  oyuncak model girdileridir; derinlikle $H$ değişir ve [7]'deki $H$ ile proje $\rho_0$'ı aynı
  basınç–sıcaklık referansından türetilmemiştir.

### 7.1 Jeans kaçış parametresi ve tutma ölçeği

Bir gazın üst atmosferden termal kaçışı, molekülün kütleçekim bağlanma enerjisi ile termal enerjisinin
oranıyla ölçülür [31][33]:

$$\boxed{\,\lambda_J\equiv\frac{GM\,m}{k\,T\,r}=\frac{m\,v_{\rm esc}^2(r)}{2kT}
=\frac{v_{\rm esc}^2}{v_{\rm mp}^2}\,},\qquad
v_{\rm mp}=\sqrt{\frac{2kT}{m}},\quad v_{\rm mean}=\sqrt{\frac{8kT}{\pi m}}=1.128\,v_{\rm mp}. \tag{7.1}$$

Burada $m$ tek molekülün kütlesi, $r$ kaçış seviyesi (exobase veya yüzey). $v_{\rm esc}^2=2GM/r$.
Büyük $\lambda_J$ = bağlanma enerjisi termal enerjiden çok büyük = kaçış zor. Jeans kaçış akısı
(exobase'de Maxwell dağılımıyla) [31][32]:

$$\Phi_{\rm esc}=\frac{1}{2\sqrt{\pi}}\,n_{\rm exo}v_{\rm mp}(1+\lambda_J)e^{-\lambda_J}
\qquad[\mathrm{m^{-2}s^{-1}}]. \tag{7.2}$$

$\lambda_J\ll1$ (bağlanma enerjisi $\sim kT$): gaz basınçla genişler, **hidrodinamik kaçış**; kritik
geçiş $\lambda\approx1.5$–$2.5$ [32]. $\lambda_J\gg1$: kaçış $\sim e^{-\lambda_J}$ kadar küçüktür ve
"tutulur" [31][33]. Pratik kural: **$v_{\rm esc}\gtrsim6\,v_{\rm mean}$**, yani
$\lambda_J\gtrsim(6\times1.128)^2\approx45.8$ ise gaz jeolojik süre boyunca tutulur; $v_{\rm esc}<6v_{\rm mean}$
ise belirgin kayıp olur [34]. Bu keskin bir eşik değildir; $T$ exobase sıcaklığıdır (yüzey değil) [31][34].

**Tablo 8.** Jeans parametresi $\lambda_J$ (7.1) ile hesaplanmıştır; $r$ exobase yarıçapı, $T$ exobase
sıcaklığı. $\lambda\propto m$ olduğundan H/O/C sütunlarından ara değer türetilebilir.
(Earth: $r=6871$ km, $T\approx1000$ K; Mars: $r=3590$ km, $T\approx250$ K; Titan: $r=3575$ km,
$T\approx150$ K; Ceres: $r=470$ km, $T\approx168$ K [37]).

| Cisim | $v_{\rm esc}(r)$ (km/s) | $\lambda_J$(H, 1u) | He (4u) | CH₄ (16u) | H₂O (18u) | N₂ (28u) | CO₂ (44u) | Yorum |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Dünya (exobase) | 10.77 | 7.0 | 28 | 112 | 126 | 196 | 307 | H, He kaçar; N₂/O₂/CO₂ kalır |
| Mars (exobase) | 4.88 | 5.7 | 23 | 92 | 103 | 161 | 253 | CO₂/N₂ kalır; H₂O üstten kaçar |
| Titan (exobase) | 2.24 | 2.0 | 8 | 32 | 36 | 56 | 89 | N₂ kalır; CH₄ sınırda/kaçar |
| Ceres (yüzey) | 0.52 | 0.10 | 0.40 | 1.6 | 1.8 | 2.7 | 4.2 | hiçbir gaz tutulamaz |

Tablo, gözlenen durumla tutarlıdır: Dünya H ve He'yi kaybeder (He'nin kaynağı kabuktaki radyoaktif
bozunmadır), ağır gazları tutar; Titan N₂'yi tutar, CH₄'ü sınırda kaybeder (metanın fotokimyasal
ömrüne karşı yeniden beslenmesi gerekir) [5][31][34]. Ceres gibi yarıçapı ~470 km, $v_{\rm esc}\approx0.51$ km/s
cisimlerde $\lambda_J<5$ olduğundan hiçbir molekül jeolojik süre boyunca bağlı kalamaz; Ceres'in çok ince
su buharı egzostası geçici/subhimitasyon kaynaklıdır [29][30]. **Ölçek kuralı:** $v_{\rm esc}=\sqrt{2GM/R}
=\sqrt{8\pi G\rho/3}\,R\propto R\sqrt{\rho}$; $T\sim100$–$170$ K, $\rho\sim2000$–$3000$ kg/m³ alınırsa
~500 km yarıçapın altındaki kayalık/buzlu cisimlerde N₂/CO₂ için $\lambda\lesssim10$ olur; ~1000 km
yarıçapın üzerindeki cisimler soğuksa ($T\lesssim200$ K) CO₂/N₂ tutabilir. (Bu bir mertebe kuralıdır;
gerçek tutma kaynak, manyetik alan ve zamana da bağlıdır [31][32].)

---

## 8. Bir top için sayısal örnek (Dünya)

**Girdiler:** $m=0.43$ kg, $d=0.22$ m → $A=\pi d^2/4=3.8013\times10^{-2}$ m²; $C_D=0.47$;
$\beta=m/(C_DA)=0.43/(0.47\times0.038013)=24.07$ kg/m²; $K=1/\beta=0.04155$ m²/kg.
Serbest-molekül varsayımıyla $C_D=2.2$: $\beta=5.14$ kg/m², $K=0.1945$ m²/kg.
$C_D=0.047$ alınırsa $\beta=240.7$ kg/m² çıkar — istenen "245" bu on kat hatanın yuvarlanmışıdır;
doğru değer **24.1 kg/m²**'dir.

**Tablo 9.** Futbol topu için sürükleme/ısınma/ömür sayıları. (Aksi belirtilmedikçe $C_D=0.47$;
"fm" satırları $C_D=2.2$.)

| Durum | $v$ (m/s) | $\rho$ (kg/m³) | $a_D$ (m/s²) | Not |
|---|---:|---:|---:|---|
| Deniz seviyesi, 100 m/s yatay | 100 | 1.225 | **254.5** (26.0 $g$) | $F=109$ N; $\mathrm{Re}\approx1.5\times10^6$ → gerçek $C_D\approx0.2$, bu değer muhafazakâr |
| Terminal hız, deniz seviyesi | 19.6 | 1.225 | $g$ (dengede) | $\sqrt{2g\beta/\rho}$; ~71 km/h |
| 100 km, yörünge hızı | 7900 | 5.604×10⁻⁷ (USSA) | 0.727 (fm: 3.40) | $\dot q\approx20.4$ W/cm² [25] |
| 100 km, proje modeli | 7900 | 9.523×10⁻⁶ | 12.35 (fm: 57.8) | 17 kat fazla yoğunluk; $\dot q\approx84$ W/cm² |
| Deniz seviyesi, yörünge hızı (hayali) | 7900 | 1.225 | 1.59×10⁶ (1.6×10⁵ $g$) | $\dot q\approx30$ kW/cm²; top anında yok olur |
| 400 km dairesel, USSA76 | 7672.6 | 2.803×10⁻¹² | 3.43×10⁻⁶ (fm: 1.60×10⁻⁵) | $\dot a$: 0.523 km/gün (fm: 2.45 km/gün) |
| 400 km, proje modeli | 7672.6 | 0 (kesme) | 0 | bozunma yok; kesme kaldırılsa 6×10⁶ yıl |

**400 km ömrü:** USSA76 tablosuyla (5 km aralıklı, 400→120 km) sayısal integral (5.12): 21.2 gün
($C_D=2.2$) / 99.2 gün ($C_D=0.47$). Asimptotik $H/|\dot a_0|$ (5.14) 23.2 / 108.8 gün verir (~%10
fazla). Ömrün %64'ü 350–400 km arasında geçer; 300 km altına inince günler saatlere düşer
(hızla Dünya'ya döner). 400 km'de $C_D=2.2$ için $\dot a_0=2.45$ km/gün = 2.83 cm/s; dairesel hız
7.673 km/s. Başlangıçta 7.67 km/s olan hız, $a$ azaldıkça (enerji kaybına rağmen) artar.

**400 km'de dengeleme:** $\Delta v_{\rm tur}=0.089$ m/s (fm) / 0.019 m/s (Cd 0.47); yıllık
506 / 108 m/s; $I_{sp}=300$ s için yıllık yakıt kesri %18.8 / %3.7. Bu, 1.6×10⁻⁵ m/s²'lik sürekli
ivmeye karşılık gelir ($F=6.9$ µN, fm).

**Giriş örneği:** 400 km'den 100 m/s retro → periapsis 58 km (6.2); $V_E=7.8$ km/s, $|γ|=5^\circ$
için $a_{\max}=13.9$ $g$ (59.7 km), tepe ısı ~68 km'de [23][24]. Bu, bir kapsül için normal bir
giriş profili değil (kapsüller $|γ|\approx1$–$3^\circ$ ve $L/D\approx0.3$ ile 3–4 $g$ hedefler [24][25]);
futbol topu için ise tamamen yıkıcıdır.

**Hız kontrolü:** 100 m/s'de $Q=\tfrac12\rho v^2=6.1$ kPa, $F_D=Q\,C_DA=109$ N; $\mathrm{Re}=
\rho v d/\mu=1.49\times10^6$ ($\mu=1.81\times10^{-5}$ Pa s). Aynı top 30 m/s'de $\mathrm{Re}\approx4.5\times10^5$,
$F_D\approx9.8$ N, $a_D\approx22.9$ m/s² (2.3 $g$). 100 m/s'lik (360 km/h) bir şutun ilk anında sürükleme
ağırlığın ~26 katıdır; tipik 30 m/s'lik (108 km/h) bir serbest vuruşta 2.3 katı. Yörüngeye çıkarmak için
gereken hızda ise topun kendisi erir.

---

## 9. Python notları ve sayısal entegrasyon

Aşağıdaki taslak projedeki `Atmosphere` / `drag_acceleration` / `total_acceleration` yapısıyla
birebir uyumludur [38]; `planet.altitude(r)` ve `planet.surface_velocity(r)` oblate geometriyi de
kapsar.

```python
import math
import numpy as np

def density(h, rho0=1.225, H=8500.0, h_top=100_000.0, enabled=True):
    """Üstel atmosfer: h<0 veya h>h_top -> 0; h=h_top dahil (proje ile aynı)."""
    if not enabled or h < 0.0 or h > h_top:
        return 0.0
    return rho0 * math.exp(-h / H)       # h>=0 olduğundan taşma yok

def drag_accel(r, v, m, Cd, A, *, omega, rho0=1.225, H=8500.0,
              h_top=100_000.0, atm_on=True, R=6.371e6):
    r = np.asarray(r, float); v = np.asarray(v, float)
    if not atm_on or m <= 0.0:
        return np.zeros(3)
    h = np.linalg.norm(r) - R            # oblate için planet.altitude(r)
    rho = density(h, rho0, H, h_top)
    if rho == 0.0:
        return np.zeros(3)
    omega = np.asarray(omega, float)     # (0,0,Omega) ya da (0,0,0)
    v_rel = v - np.cross(omega, r)       # atmosferle birlikte döner
    vr = np.linalg.norm(v_rel)
    if vr == 0.0:
        return np.zeros(3)
    return -0.5 * rho * Cd * A / m * vr * v_rel
```

**Entegrasyon sertliği.** Sürükleme zaman ölçeği

$$\tau_D=\frac{v_{\rm rel}}{a_D}=\frac{2\beta}{\rho\,v_{\rm rel}},\qquad
\frac{a_D}{v_{\rm rel}}=\frac1{\tau_D}. \tag{9.1}$$

Alçak yoğunlukta $\tau_D$ büyük (zayıf, yavaş), yüksek yoğunluk/hızda küçük (sert). Örnekler
(futbol topu, **$C_D=0.47$** alınmıştır; $C_D=2.2$ için $a_D$ 4.68 kat, $\tau_D$ aynı oranda küçüktür):

| Durum | $\rho$ (kg/m³) | $v_{\rm rel}$ | $a_D$ (m/s²) | $\tau_D$ | Açık RK4 için $dt\lesssim2.8\tau_D$ |
|---|---:|---:|---:|---:|---:|
| Deniz seviyesi, 100 m/s | 1.225 | 100 | 254.5 | 0.393 s | ~1.1 s (doğruluk için ≲0.04 s) |
| Deniz seviyesi, 7.9 km/s | 1.225 | 7900 | 1.59×10⁶ | 0.005 s | ~0.014 s (doğruluk ≲0.0005 s) |
| 100 km, USSA76 | 5.6×10⁻⁷ | 7900 | 0.727 | 1.09×10⁴ s | 8 saat; kararlılık sorunu yok |
| 100 km, proje modeli | 9.5×10⁻⁶ | 7900 | 12.3 | 640 s | ~30 dk |
| 60 km, proje modeli | 1.05×10⁻³ | 7900 | 1364 | 5.8 s | ~16 s (doğruluk ≲1.2 s) |
| 400 km, USSA76 | 2.8×10⁻¹² | 7673 | 3.4×10⁻⁶ | 2.2×10⁹ s (~71 yıl) | sınırsız; adım yörünge periyoduyla sınırlı |

Sonuç: **tek sabit $dt$ ile hem 400 km'de yıllar hem deniz seviyesinde milisaniyeler çözülemez.**
Projede varsayılan `dop853` (adaptif DOP853, `dense_output=True`, olaylarla) bu iş için doğru seçimdir;
RK4 yalnızca atmosfersiz (veya çok zayıf sürüklemeli) karşılaştırmalar içindir. `_auto_rk4_dt` şu an
$\min(10,\ T/400,\ t_{\rm end}/4000)$ kullanır [38]; LEO'da $dt\le10$ s, deniz seviyesindeki 100 m/s'lik
top için $dt=10$ s $\gg2.8\tau_D$ → **kararsız** olur. Atmosfer açıkken RK4 kullanılacaksa:

```python
def safe_rk4_dt(dt0, rho, vrel, beta, safety=0.2):
    if rho <= 0.0 or vrel <= 0.0:
        return dt0
    tau = 2.0 * beta / (rho * vrel)      # (9.1)
    return min(dt0, safety * tau)        # safety<=~0.2 (doğruluk; kararlılık sınırı 2.78)
```

**Olaylar.** (i) $h=0$ (veya $r=R$): çarpışma; yüzey normali boyunca yaklaşan hız işaretine göre
`direction=-1` olayı. (ii) $h=h_{\rm top}$: sürüklemenin açılması/kapanması. Proje `density()`'si
kesme yüzeyinin üstünde 0 döndürdüğünden fonksiyon orada **süreksizdir**: 100 km'de proje modelinde
$a_D$ (futbol, $C_D=2.2$) ~58 m/s²'den aniden 0'a düşer. DOP853 süreksiz sağ tarafı adım reddiyle
(çok küçük adımlarla) geçmeye çalışır veya doğruluğunu kaybeder. Öneri: integratorü kesme olayında
bölmek (`terminal` değil, yeni segment) ya da yoğunluğu $H/10$ genişliğinde bir $\tanh$ ile yumuşatmak.
Örneğin:

```python
def smooth_density(h, rho0, H, h_top, w=None):
    w = H / 10.0 if w is None else w
    f = 0.5 * (1.0 + math.tanh((h_top - h) / w))   # h->h_top^-'de 1, ^+'de 0
    return rho0 * math.exp(-h / H) * f
```

**Atmosfer aç/kapa anahtarı.** `atmosphere_enabled=False` iken `drag_accel` sıfır döndürmelidir;
bu, sürüklemesiz Kepler/RK4 karşılaştırmaları (02–04) için şarttır. Aynı gezegenin `Atmosphere.enabled`
alanı ayrıca `False` ise yine sıfır dönmelidir (projede ikisi `AND` ile birleşir [38]). Kapa­tıkken
$h_{\rm top}$ olayı eklenmemelidir.

**Dönen atmosfer.** `omega` gezegenin işaretli $\Omega$'sıdır; projede Venüs'ün ters dönüşü negatif
olabilir, `np.cross(omega, r)` bunu doğru işler. `omega=0` → durgun atmosfer. Eğimli yörüngede
$\mathbf v_{\rm rel}$'in düzlem dışı bileşeni vardır; bırakılırsa $i,\Omega$ yapay olarak değişir.
Proje `planet.surface_velocity(r)=(-ωy, ωx, 0)` kullanır [38], yukarıdaki `np.cross` ile aynıdır.

**Analitik sağlamalar.** Aşağıdaki kapalı formüller test için kullanılabilir:
- Düşey düşme, sabit $\rho$: $v(t)=v_t\tanh(gt/v_t)$, $s(t)=\frac{v_t^2}{g}\ln\cosh(gt/v_t)$ [18,
  §6.4]; $v_t$ (6.5).
- Yatay (yerçekimsiz) yavaşlama: $\mathrm dv/\mathrm dt=-\rho v^2/(2\beta)=-k v^2$,
  $k=\rho/(2\beta)$, $\tau_D(0)=1/(kv_0)$; $v(t)=v_0/(1+t/\tau_D(0))$,
  $x(t)=\frac{2\beta}{\rho}\ln(1+t/\tau_D(0))$.
- Dairesel bozunma: $\dot a=-a\rho v/\beta$; sabit $H$ için (5.13) integrali; sayısal entegrasyonla
  karşılaştırılır. Proje testlerinde enerji korunumu (sürükleme kapalı) ve Kepler–RK4 karşılaştırması
  zaten vardır (11); sürükleme açıkken **enerji azalışı**
  $\Delta\varepsilon=-\int\frac{\rho}{2\beta}|\mathbf v_{\rm rel}|(\mathbf v\cdot\mathbf v_{\rm rel})\,\mathrm dt$
  ile kontrol edilmelidir.
- Allen–Eggers: (6.3) ve (6.4) ile ODE çözümü karşılaştırılır (yüksek Mach, dik giriş, $L=0$).

**Birim/eksen tuzakları.** (i) `h_top` metre; km'yi doğrudan yazmak 100 km yerine 100 m verir.
(ii) $\tau_D$ hesabında $v_{\rm rel}$ kullanılmalı, $v$ değil. (iii) `density` $h<0$'da 0 döndürür;
yüzeyin altına inen bir çözümde sürükleme aniden kaybolur, ama çarpışma olayı $h=0$'da durdurmalıdır.
(iv) $C_D$ ve $A$ sabittir; dönen/tumbling cisimde ortalama izdüşüm alanı $A_{\rm tot}/4$'tür ve
$\lambda_{\rm mfp}\sim d$ olan 100 km civarında $C_D$ 0.47'den ~2'ye çıkar [19].

---

## 10. Açık noktalar, belirsizlikler ve uyarılar

- **Tek-üstel model doğrusu:** Bu notun bütün "gerçek atmosfer" sayıları USSA76'nın statik, orta güneş
  etkinliği profilidir [8][9]. Gerçek termosfer yoğunluğu güneş lekesi çevrimi, mevsim, yerel saat ve
  geomanyetik fırtınalarla bir mertebeye kadar değişir; 400 km'deki ömür bu yüzden 2–10 katı bulan
  belirsizlik taşır [19][21]. "21 gün" sayısı yalnızca USSA76 çerçevesinde anlamlıdır, gerçek bir
  görev öngörüsü değildir.
- **Futbol topu 400 km'de gerçek bir yörünge nesnesi değildir:** tumbling, yüksek alan/kütle oranı,
  ısı ve ablasyon, güneş basıncı, birbirinden bağımsız olmayan varsayımlar; $C_D$ serbest-molekül
  rejimde 2.2 civarıdır, 0.47 değil [19]. Sayı "mertebe göstergesi"dir.
- **"245 kg/m²" hatası:** $C_D=0.47$ için β=24.07; $C_D=0.047$ için 240.7. Ayrıca $A=\pi d^2$ (yarıçap
  yerine çap) kullanılırsa 4 kat küçük β çıkar; $A=\pi d^2/4$ doğrudur.
- **Mars yoğunluğu:** Proje 0.020 kg/m³ kullanır [38]; NASA'nın güncel fact sheet'i 0.016 ± 0.006 der [2].
  Eski fact sheet sürümlerinde 0.020 vardı; proje bu eski değere dayanıyor olabilir. Mars'ta atmosfer
  mevsimsel olarak %30–40 değişir; tek değer ancak mertebe içindir.
- **Titan H'si:** Basınç ölçek yüksekliği 21 km [7], Titan-GRAM *yoğunluk* ölçek yüksekliği yüzeyde 27.6 km
  ve 20 km'de 19.9 km [6]. Tek H seçimi, ölçüm noktasına göre %30 fark yaratır; proje 20.7 km'yi
  alt troposfer için seçmiş [38].
- **$C_D$ belirsizliği:** Düzgün küre 0.47 (alt-kritik) → 0.1 (kriz) → 1.0 (süpersonik); futbol topu
  dikişli olduğundan kriz daha düşük Re'de olur ve 0.2 civarına iner [14][15][16]. Sabit 0.47
  "muhafazakâr" bir varsayımdır; gerçek atış menzili modellenenden **daha uzun** olur.
- **Dönen atmosferin üst atmosferdeki gerçekliği:** $v_{\rm rel}=\mathbf v-\boldsymbol\Omega\times\mathbf r$
  varsayımı üst atmosferde rüzgârlarla bozulur; M&G 'ye göre sapmalar atmosfer hızının (≈465 m/s) %40'ı
  mertebesinde olabilir, sürüklemeye etkisi <~%5'tir [19]; Vallado & Finkleman rüzgârların birkaç yüz m/s
  olabildiğini söyler [20]. Bu notta rüzgâr modellenmemiştir.
- **Isınma:** Yalnızca Sutton–Graves/FAA korelasyonu ile mertebe verildi; ablasyon, radyasyon, kimyasal
  denge, gerçek gaz etkileri yoktur [23][25][36]. Futbol topunun ısısal olarak yok olacağı niteliksel
  sonucu dışında sayısal sıcaklık/kütle kaybı iddiası yoktur.
- **Jeans hesabı:** Exobase yarıçapı ve sıcaklığı cisimden cisme ve zamana göre değişir; tablodaki
  değerler temsili seçimlerdir (Earth 6871 km/1000 K; Mars 3590 km/250 K; Titan 3575 km/150 K;
  Ceres 470 km/168 K [37]). $T$'yi yüzey sıcaklığı almak yanlış sonuç verir [31][34]. Güneş etkinliği,
  manyetik alan, fotokimya ve çarpma erozyonu tabloda yoktur; Jeans yalnızca bir termal kaçış ölçüsüdür.
- **Proje kodunun test edilmediği noktalar:** Bu notta `orbit_tool` kodu çalıştırılmadı; yalnızca
  dosya okuması yapıldı [38]. Bölüm 9'daki sayısal örnekler bağımsız Python ile hesaplandı; proje
  `Atmosphere` / `drag_acceleration` çıktılarıyla birebir karşılaştırma 11 numaralı notun işidir.
- **Doğrulanmamış/ikincil:** Titan-GRAM tablosu [6] bir konferans bildirisi PDF'inden alındı; Titan
  için Wikipedia'nın 21 km'si [7] ile 27.6 km yoğunluk ölçek yüksekliğinin farkı "ölçülen nicelik farkı"
  olarak açıklandı, birincil HASI verisiyle bu notta doğrulanmadı. Mars'ın 0.016 değeri NASA fact
  sheet'in 2025 sürümündendir [2]; eski sürümler 0.020 der (bir arama sonucunda görüldü; bu notta
  ikinci el kopya kaynak olarak listelenmedi).

---

## 11. Kaynaklar

[1] NASA NSSDCA — *Earth Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html (erişim 2026-12-27: $R=6371$ km, $\mu=0.39860\times10^6$ km³/s², $g=9.820$ m/s², $v_{\rm esc}=11.186$ km/s, yüzey yoğunluğu 1.217 kg/m³, ölçek yüksekliği 8.5 km, $T=288$ K, $M=28.97$, dönme 23.9345 sa)
[2] NASA NSSDCA — *Mars Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html (erişim 2026-12-27: yüzey basıncı 6.36 mb, yoğunluk ~0.016 ± 0.006 kg/m³, ölçek yüksekliği 11.0 km, $T\approx214$ K, $M=43.49$, $v_{\rm esc}=5.03$ km/s)
[3] NASA NSSDCA — *Venus Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/venusfact.html (erişim 2026-12-27: 92 bar, ~65 kg/m³, 15.9 km, 737 K, $M=43.45$, $g=8.87$ m/s², $v_{\rm esc}=10.36$ km/s)
[4] NASA Science — *Titan: Facts* — https://science.nasa.gov/saturn/moons/titan/facts/ (erişim 2026-12-27: yüzey basıncı Dünya'dan ~%60 fazla; atmosfer ~600 km'ye uzanır; N₂ ~%95, CH₄ ~%5)
[5] R. D. Lorenz — "The changing face of Titan", *Physics Today* 61(8), 2008 — https://physicstoday.aip.org/features/the-changing-face-of-titan-1760093601423 (erişim 2026-12-27: 1.5 bar, 94 K, 5.3 kg/m³, tropopoz ~40 km)
[6] C. G. Justus, R. D. Braun — *Atmospheric Environments for Entry, Descent and Landing (EDL)*, NASA NTRS 20070032693 (2007) — https://ntrs.nasa.gov/api/citations/20070032693/downloads/20070032693.pdf (erişim 2026-12-27: hidrostatik + ideal gaz → ölçek yüksekliği Denk. 2.1.3, 2.3.2; Titan-GRAM Tablo 6.1.1: yüzeyde 5.27 kg/m³, yoğunluk ölçek yüksekliği 27.6 km, 20 km'de 19.88 km)
[7] Wikipedia — *Scale height* — https://en.wikipedia.org/wiki/Scale_height (erişim 2026-12-27: $H=k_BT/(mg)=RT/(Mg)$ türetmesi; Dünya 8.5, Mars 11.1, Venüs 15.9, Titan 21, Jüpiter 27, Satürn 59.5, Uranüs 27.7, Neptün 19.1–20.3 km)
[8] Public Domain Aeronautical Software (R. L. Carmichael) — *Tables of the U.S. Standard Atmosphere, 1976* — https://www.pdas.com/bigtables.html (erişim 2026-12-27: Tablo 1'den 0–400 km $T,\ p,\ \rho,\ g$; 100 km: 195.08 K, 5.6044×10⁻⁷ kg/m³; 200 km: 2.5407×10⁻¹⁰; 300 km: 1.9159×10⁻¹¹; 400 km: 2.8028×10⁻¹²; 400 km'de $g=8.68$ m/s²)
[9] NOAA/NASA/USAF — *U.S. Standard Atmosphere, 1976*, NOAA-S/T 76-1562 — NASA NTRS 19770009539 — https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/19770009539.pdf (erişim 2026-12-27: 0–1000 km, 45°N, orta güneş aktivitesi tanımı; değerler için [8] kullanıldı)
[10] NASA Glenn Research Center — *Earth Atmosphere Model – Metric Units* — https://www.grc.nasa.gov/www/k-12/airplane/atmosmet.html (erişim 2026-12-27: troposfer 0–11 km, alt stratosfer 11–25 km, üst stratosfer >25 km; sıcaklık profili ve basınç bağıntıları)
[11] NASA Glenn — *Drag of a Sphere* — https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-of-a-sphere/ (erişim 2026-12-27: $D=\tfrac12C_d\rho V^2A$, Re tanımı, küre için $C_d$'nin Re ile değişimi, golf topu örneği)
[12] Purdue Üniversitesi ME 30800 ders notları (C. Wassgren) — *Drag coefficient of a smooth sphere* — https://engineering.purdue.edu/~wassgren/teaching/ME30800/NotesAndReading/LiftAndDrag_LectureNotes.pdf (erişim 2026-12-27: $24/\mathrm{Re}$, $0.44$ platosu, $\mathrm{Re}\approx3\times10^5$ krizi ~0.08)
[13] Volupe — *Drag equation and drag coefficient calculator, with table* — https://volupe.com/support/c_d-and-c_l-calculation/ (erişim 2026-12-27: düzgün küre $C_D\approx0.47$ için $10^4$–$2\times10^5$; kriz ~$3.7\times10^5$)
[14] NASA Glenn — *Drag on a Soccer Ball* — https://www.grc.nasa.gov/www/k-12/airplane/socdrag.html (erişim 2026-12-27: 40 mph'de $\mathrm{Re}\approx3\times10^5$, pürüzlü futbol topu için $C_D\approx0.25$)
[15] *Aerodynamic drag of modern soccer balls*, SpringerPlus (2013), PMC3657093 — https://pmc.ncbi.nlm.nih.gov/articles/PMC3657093/ (erişim 2026-12-27: alt-kritik ortalama $C_D\approx0.47$, kritik Re ~2.2–3.3×10⁵, üst-kritik ~0.15–0.25)
[16] N. A. Zarin — *Measurement of non-continuum and turbulence effects on subsonic sphere drag*, NASA CR-1585 (1970), NTRS 19700022558 — https://ntrs.nasa.gov/citations/19700022558 (erişim 2026-12-27; literatür özeti: küre $C_D$'si $M\approx1.5$–2.0'da ~1.0'a çıkar, hipersonik asimptot 0.92)
[17] S. F. Hoerner — *Fluid-Dynamic Drag* (1965), Bölüm XVIII — https://home.hvl.no/ansatte/gste/ftp/MarinLab_files/Litteratur/Hoerner_1965_Fluid-dynamic_drag.pdf (erişim 2026-12-27: $M=5$–7'de küre/hemisferik baş için terminal basınç sürükleme katsayısı $C_{p,*}=0.92$)
[18] OpenStax — *University Physics Volume 1*, §6.4 *Drag Force and Terminal Speed* — https://openstax.org/books/university-physics-volume-1/pages/6-4-drag-force-and-terminal-speed (erişim 2026-12-27: $F_D=\tfrac12C\rho Av^2$, $v_T=\sqrt{2mg/(\rho CA)}$)
[19] O. Montenbruck, E. Gill — *Satellite Orbits: Models, Methods and Applications* (Springer, 2000), §3.5 (Denk. 3.95–3.98) ve §7.3.4 — PDF: https://ftp.space.dtu.dk/pub/nio/Macau/Montenbruck_2000_SatelliteOrbits.pdf (erişim 2026-12-27: sürükleme ivmesi, $C_D$ 1.5–3.0, küre ~2, $\mathbf v_r=\mathbf v-\boldsymbol\omega_\oplus\times\mathbf r$, $\omega_\oplus=0.7292\times10^{-4}$ rad/s, sapmalar %40 / sürükleme <5%)
[20] D. A. Vallado, D. Finkleman — *A Critical Assessment of Satellite Drag and Atmospheric Density Modeling* — https://www.agi.com/getmedia/280be1f7-7d1a-49f3-8d78-3492ce527d8c/A-Critical-Assessment-of-Satellite-Drag-and-Atmospheric-Density-Modeling.pdf (erişim 2026-12-27: $\mathbf v_{\rm rel}=\mathbf v_{\rm sat}-\mathbf v_{\rm atmos}$, üst atmosfer rüzgârları birkaç yüz m/s)
[21] Wikipedia — *Orbital decay* — https://en.wikipedia.org/wiki/Orbital_decay (erişim 2026-12-27: $\mathrm dR/\mathrm dt=\alpha_oT/\pi$ türetmesi, ömür tablosu 100 km 2 sa, 200 km 1 hafta, 500 km 2 yıl, 600 km 20 yıl, 800 km 200 yıl; dairesel yörünge için ~150 km, periapsis ~90 km sınırı; güneş etkisi)
[22] University of Maryland, Spacecraft Systems Lab, 791S24 L04 — *Ballistic Entry* (PDF) — https://spacecraft.ssl.umd.edu/academics/791S24/791S24L04.ballistic_entryx.pdf (erişim 2026-12-27: sürükleme enerji kaybı $\mathrm d\varepsilon/\mathrm dt=a_Dv$, $\dot a$'nın enerjiden türetimi, balistik giriş denklemleri, tepe yavaşlama, terminal hız)
[23] Wikipedia — *Planar reentry equations* — https://en.wikipedia.org/wiki/Planar_reentry_equations (erişim 2026-12-27: Allen–Eggers $V(h)$, $\rho^*$, $a_{\max}$, Sutton–Graves $k=1.74153\times10^{-4}$, tepe ısı yüksekliği)
[24] University2u — *Entry equations of motion and the Allen–Eggers ballistic entry* — https://university2u.com/space-aerospace/re-entry/entry-equations-and-ballistic-entry/ (erişim 2026-12-27: $\beta=m/(C_DA)$ 200–500 kapsül, binlerce füze; $H=7.2$ km yaygın; $a_{\max}$ bağımsızlığı; sığ girişte Allen–Eggers'ın sınırı)
[25] FAA — *Returning from Space: Re-entry*, FAA-H-8083-18 (Bölüm 4.1.7) — https://www.faa.gov/sites/faa.gov/files/about/office_org/headquarters_offices/avs/III.4.1.7_Returning_from_Space.pdf (erişim 2026-12-27: Shuttle girişi $-1^\circ$ ila $-2^\circ$; giriş arayüzü 122 000 m / 400 000 ft; $\dot q\simeq1.83\times10^{-4}V^3\sqrt{\rho/r_{\rm nose}}$; tepe ısı hızı $\approx0.846V_E$; dik/sığ giriş karşılaştırması)
[26] Wikipedia — *Atmospheric entry* — https://en.wikipedia.org/wiki/Atmospheric_entry (erişim 2026-12-27: Dünya giriş arayüzü ~120 km, Venüs ~250 km, Mars ~80 km; konvektif + radyatif ısınma; ablatif ısı kalkanları)
[27] Wikipedia — *Kármán line* — https://en.wikipedia.org/wiki/K%C3%A1rm%C3%A1n_line (erişim 2026-12-27: FAI 100 km; keskin fiziksel sınır değil; düşük dairesel yörünge ~150 km, periapsis 80 km altı nadiren bir tur tamamlar)
[28] T. Rivell — *Notes on Earth Atmospheric Entry for Mars Sample Return Missions*, NASA/TP-2006-213486 (2006) — https://ntrs.nasa.gov/api/citations/20060053240/downloads/20060053240.pdf (erişim 2026-12-27: deniz seviyesinde ortalama serbest yol $6.63\times10^{-8}$ m; 100 km'de 0.141 m; sürekli/serbest molekül sınırları; USSA76 deniz seviyesi 1.2250 kg/m³)
[29] NASA Science — *Ceres: Facts* — https://science.nasa.gov/dwarf-planets/ceres/facts/ (erişim 2026-12-27: yarıçap ~476 km; çok ince, su buharı içeren atmosfer)
[30] JPL Solar System Dynamics — *Planetary Physical Parameters* — https://ssd.jpl.nasa.gov/planets/phys_par.html (erişim 2026-12-27: Ceres ortalama yarıçap 469.7 km, kütle 938.416×10¹⁸ kg, $v_{\rm esc}=0.51$ km/s)
[31] D. Catling, J. Kasting — *Escape of Atmospheres to Space*, Bölüm 5 (PDF) — https://sseh.uchicago.edu/doc/Catling_and_Kasting_ch_5.pdf (erişim 2026-12-27: $\lambda_J=GMm/(kTr)=v_e^2/v_s^2$, Denk. 5.25–5.26; $\lambda$ küçükse gaz genişler, atmosfer kararsız; exobase tanımı)
[32] *Atmospheric Escape Processes and Planetary Atmospheric Evolution*, arXiv:2003.03231 — https://arxiv.org/abs/2003.03231 (erişim 2026-12-27: Jeans parametresi, kaçış akısı Denk. 3–5; hidrodinamik geçiş $\lambda\approx1.5$–2.5)
[33] *Atmospheres of Rocky Exoplanets*, arXiv:2112.04663 — https://arxiv.org/html/2112.04663v2 (erişim 2026-12-27: $\lambda\equiv GMm/(kTR)$; büyük $\lambda$ → tutma, küçük → kaçış; $r$ baz yarıçapı)
[34] *Survival of Primordial Planetary Atmospheres: Photodissociation-driven Mass Loss*, ApJ (2020) — https://iopscience.iop.org/article/10.3847/1538-4357/ab620c/pdf (erişim 2026-12-27: "Jeans escape is considered significant if the escape velocity is less than about six times the mean molecular speed"; Denk. 1 $\lambda_J$)
[35] S. Dutta, B. Tackett (NASA Langley) — *Aerocapture as an Enabling Technology for Planetary Missions* — https://science.nasa.gov/wp-content/uploads/2023/11/aerocapture-technology-synopsis.pdf (erişim 2026-12-27: aerocapture hiperbolik gelişten sürüklemeyle hızı kaçış hızının altına indirir; tek geçişte yakalama)
[36] NASA — *Spacecraft Re-Entry* (Beginner's Guide to Aeronautics) — https://www.nasa.gov/aeronautics/aeronautics-stem/bga/spacecraft-re-entry/ (erişim 2026-12-27: LEO dönüşü ~17 500 mph, Mach ~25, plazma ve ablatif ısı kalkanı)
[37] W. Neumann vd. — *Ceres' partial differentiation: undifferentiated crust mixing with a water-rich mantle*, A&A 633, A117 (2020) — https://www.aanda.org/articles/aa/full_html/2020/01/aa36607-19/aa36607-19.html (erişim 2026-12-27: Ceres ortalama yüzey sıcaklığı $T_{\rm surf}=168$ K, en yüksek 235 K)
[38] Proje içi kod: `arac/orbit_tool/planet.py` (`Atmosphere`: `rho0=1.225`, `scale_height=8500`, `top_altitude=100_000`, `density(h)`, `surface_velocity`, `altitude`), `arac/orbit_tool/forces.py` (`ObjectSpec` $m=0.43$, $r=0.11$, $C_D=0.47$; `drag_acceleration` $\mathbf v_{\rm rel}=\mathbf v-\Omega\times\mathbf r$), `arac/orbit_tool/simulate.py` (`dop853` varsayılan, `_auto_rk4_dt`) — 2026-12-27'de okundu.

> Not: Numaralar konu bütünlüğüne göre sıralanmıştır; metindeki her [n] bu listedeki kaynağa karşılık gelir.
> "Sayısal integral" etiketli değerler bu notta Python (`numpy`/`scipy`) ile üretilmiştir; USSA76 profili
> [8]'deki 5 km aralıklı tablodan doğrusal enterpolasyonla alınmıştır. [38] proje kodudur; bu notta
> yalnızca okunmuş, çalıştırılmamıştır.

---

## Ek A — Formül özeti

| Nicelik | Formül | Denk. | Kaynak |
|---|---|---|---|
| Hidrostatik denge | $\mathrm dp/\mathrm dh=-\rho g$ | (2.1) | [7][31] |
| Ölçek yüksekliği | $H=R_sT/g=kT/(mg)$ | (2.2) | [7] |
| İzotermal atmosfer | $p=p_0e^{-h/H},\ \rho=\rho_0e^{-h/H}$ | (2.3) | [7] |
| Sürükleme kuvveti | $F_D=\tfrac12\rho C_DA v_{\rm rel}^2$ | (3.1) | [11][18] |
| Sürükleme ivmesi | $\mathbf a_D=-\tfrac12\rho(C_DA/m)|\mathbf v_{\rm rel}|\mathbf v_{\rm rel}$ | (3.2) | [19] |
| Balistik katsayı | $\beta=m/(C_DA)$ | (3.2) | [19][24] |
| Bağıl hız | $\mathbf v_{\rm rel}=\mathbf v-\boldsymbol\Omega\times\mathbf r$ | (3.3) | [19] |
| Enerji kaybı | $\dot\varepsilon=\mathbf v\cdot\mathbf a_D$ | (4.2) | [22] |
| Dairesel bozunma | $\dot a=-a\rho v/\beta$ | (5.4) | türetme; [21] |
| Eksantrik daireleşme | $\dot e\simeq(1-e)\dot a/a$ (periapsis baskın) | (5.10) | türetme; [22] |
| Ömür (kaba) | $t\simeq H/|\dot a_0|=\beta H/(a_0\rho(h_0)v_0)$ | (5.14) | [22][24] |
| Dengeleme $\Delta v$'si | $\Delta v_{\rm tur}=\pi\rho a v/\beta$ | (5.15) | türetme |
| Deorbit periapsis düşüşü | $\Delta r_p\simeq4r_0\Delta v/v_c$ | (6.2) | türetme |
| Allen–Eggers hızı | $V=V_Ee^{-\rho H/(2\beta s)}$ | (6.3) | [23][24] |
| Tepe yavaşlama | $a_{\max}=V_E^2s/(2eH)$ | (6.4) | [23][24] |
| Terminal hız | $v_t=\sqrt{2g\beta/\rho}$ | (6.5) | [18] |
| Isı akısı (korelasyon) | $\dot q=k\sqrt{\rho/r_n}V^3$, $k\approx1.7$–$1.8\times10^{-4}$ | — | [23][25] |
| Jeans parametresi | $\lambda_J=GMm/(kTr)$ | (7.1) | [31] |
| Jeans akısı | $\Phi=\tfrac{1}{2\sqrt\pi}nv_{\rm mp}(1+\lambda_J)e^{-\lambda_J}$ | (7.2) | [31][32] |
| Sürükleme zamanı | $\tau_D=2\beta/(\rho v_{\rm rel})$ | (9.1) | türetme |

## Ek B — Terimler (TR / EN)

| TR | EN | Not |
|---|---|---|
| Sürükleme | drag | hıza (bağıl) zıt kuvvet |
| Balistik katsayı | ballistic coefficient ($\beta$) | $m/(C_DA)$; bazı kaynaklar tersini kullanır ($C_DA/m$) |
| Ölçek yüksekliği | scale height ($H$) | basınç için $R_sT/g$ |
| Hidrostatik denge | hydrostatic equilibrium | $\mathrm dp/\mathrm dh=-\rho g$ |
| Dönen atmosfer | co-rotating atmosphere | $\mathbf v-\boldsymbol\Omega\times\mathbf r$ |
| Yörünge bozunması | orbital decay | enerji kaybıyla $a$ küçülmesi |
| Bağlı/kaçış | bound / escape | $\varepsilon<0$ / $\varepsilon\ge0$ |
| Yeniden giriş | re-entry | giriş arayüzü, giriş açısı |
| Giriş arayüzü | entry interface | NASA 122 km |
| Uçuş yolu açısı | flight path angle ($\gamma$) | inen girişte negatif |
| Terminal hız | terminal velocity | sürükleme = ağırlık |
| Isı kalkanı | heat shield / TPS | ablatif, seramik |
| Serbest molekül akışı | free-molecular flow | $\mathrm{Kn}\gg1$ |
| Jeans kaçışı | Jeans escape | termal kuyruk kaçışı |
| Aerocapture | aerocapture | hiperbolikten sürüklemeyle yakalama |
| Kármán çizgisi | Kármán line | FAI 100 km |

## Ek C — Doğrulama tablosu (kendi kendine kontrol)

| Kontrol | Bağımsız yol | Sonuç |
|---|---|---|
| $A$, $\beta$ | $\pi d^2/4=0.038013$ m²; $0.43/(0.47\times0.038013)$ | $A=0.03801$ m², $\beta=24.07$ |
| $a_D$ (100 m/s, deniz seviyesi) | $\tfrac12\times1.225\times0.04155\times10^4$ | 254.5 m/s² ; $F=109.4$ N |
| Terminal hız | $\sqrt{2\times9.80665\times24.07/1.225}$ | 19.63 m/s |
| $a_D$ (7900 m/s, 100 km USSA) | $\tfrac12\times5.6044\times10^{-7}\times0.04155\times7900^2$ | 0.727 m/s² ($C_D=0.47$); ×(2.2/0.47)=3.40 (fm) |
| $\dot q$ (100 km) | $1.83\times10^{-4}V^3\sqrt{\rho/r_n}$ | 20.4 W/cm² |
| 400 km $v,T$ | $\sqrt{\mu/a}$, $2\pi\sqrt{a^3/\mu}$ | 7672.6 m/s, 5544.9 s |
| 400 km $\dot a$ | $a\rho v/\beta$ | 0.523 km/gün (Cd .47), 2.45 km/gün (fm) |
| 400 km ömür | USSA76 tablosuyla $\int\beta\,\mathrm da/(a\rho v)$; $H/|\dot a_0|$ | 99.2 / 21.2 gün (integral); 108.8 / 23.2 (kaba) |
| Deorbit 100 m/s | $\varepsilon\to a'=r_0/(1+2\delta-\delta^2)$ | $r_p=6429$ km (h=58 km) |
| Allen–Eggers | $V_E=7800$, $5^\circ$, $H=7162$ | $a_{\max}=136.2$ m/s² = 13.9 $g$; $h^*=59.7$ km |
| Jeans (Dünya N₂) | $(10771/770.6)^2$ | 195.6 |
| Proje modeli 100 km | $\rho_0e^{-100/8.5}$ vs USSA | $9.52\times10^{-6}$ vs $5.60\times10^{-7}$ (17.0×) |
