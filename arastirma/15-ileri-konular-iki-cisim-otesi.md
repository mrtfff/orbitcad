---
title: "15 — İki-Cisim Ötesi ve İleri Konular: CR3BP/Lagrange Noktaları, Yörünge Manevraları, Düşük İtki, Yerçekimi Yardımı, İhmal Edilen Pertürbasyonlar"
date: 2026-12-27
tags: [arastirma, orbita, cr3bp, lagrange, jacobi, hill, halo, hohmann, bi-elliptik, duzlem-degistirme, fazlama, lambert, dusuk-itki, edelbaum, yercekimi-yardimi, srp, gelgit, j2, gorelilik, yarkovsky]
status: tamam
kaynak_tarama: "SearXNG (duckduckgo/google cse) zaman aşımına düştü → yedek websearch + doğrudan sayfa/PDF okuma (NASA, ESA, üniversite ders notları, arXiv, Springer, AIAA, Wikipedia 'raw'), hepsi 2026-12-27 tarihinde okundu"
---

# 15 — İki-Cisim Ötesi ve İleri Konular

> **Kapsam.** Bu not, projenin "saf 2-cisim" modelinin **dışında kalan** ve gerçek görev tasarımında
> kaçınılmaz olan konuları derliyor: (a) **kısıtlı üç-cisim problemi (CR3BP)** — dönen çerçeve, etkin
> potansiyel $\Omega$, Jacobi integrali $C=2\Omega-v^2$, sıfır hız eğrileri, $L_1$–$L_5$, kararlılık
> (Gascheau–Routh $\mu<0{,}03852$), Hill yaklaşımı, halo/Lissajous yörüngeleri, düşük enerjili
> transferler, "gezengenek" üçüncü cisim etkisi; (b) **yörünge manevraları** — Hohmann, bi-elliptik,
> düzlem değiştirme, fazlama/randevu, Lambert problemi; (c) **düşük itki** — sarmal, Edelbaum, iyon
> itici örneği, rejim sınırları; (d) **yerçekimi yardımı** — hiperbolik sapma, $\Delta E=V_p\cdot\Delta v_\infty$,
> patched-conic, görev örnekleri; (e) **ihmal edilen etkiler** — $J_2$, $J_3/J_4$/tesseral, üçüncü cisim
> gelgiti, güneş radyasyon basıncı, sürükleme, gelgit/Roche, genel görelilik, Yarkovsky/YORP;
> (f) **aracın kapsamı ve yol haritası**, Python notları.
>
> **Proje bağlamı.** Gezegen etrafında yatay/eğik fırlatılan cisim; saf 2-cisim Newton (01–04) + opsiyonel
> dönme (06), $J_2$ (07), atmosfer (08), itki (09), çarpışma (10), sayısal (11), küçük gezegen (12),
> literatür (13), zaman/koordinat (14). Bu not (15) o modelin **hangi sırayla genişletileceğini** söyler.
>
> **Sembol uyarısı (kritik).** Bu notta **iki ayrı $\mu$** vardır:
> - **$\mu\equiv GM$** (km³/s²) — çekim parametresi (01–14 notlarındaki kullanım);
> - **$\mu\equiv m_2/(m_1+m_2)$** (boyutsuz) — CR3BP'nin **kütle oranı** (§3). CR3BP'de uzunluk birimi
>   $a$ (iki ana cismin ayrılığı), zaman birimi $n^{-1}$ ($n=\sqrt{G(m_1+m_2)/a^3}$) alınır; bu yüzden
>   $\mu$ bir **sayı**dır, km³/s² değildir. Karıştırılmaması için CR3BP bölümünde çekim parametresi
>   hiç kullanılmaz; sadece $\mu$ (boyutsuz) ve $n$ yazılır.
> - Ayrıca **$r_1,r_2$**: CR3BP'de "küçük cisme uzaklıklar"; **$r_p$** periapsis; **$R$** yarıçap oranı
>   $r_2/r_1$ (bi-elliptik); **$r_b$** ara apoapsis. $\Omega$ iki anlamda değil: bu notta yalnızca
>   **etkin potansiyel** (CR3BP).
>
> **Erişim tarihi:** 2026-12-27. Tüm URL'ler bu tarihte okundu; `[n]` numaraları son bölümdeki
> kaynak listesiyle birebir eşleşir. Okunmayan sayfa atıf edilmedi; doğrulanamayan sayı "doğrulanamadı"
> diye işaretlendi.
>
> **İlgili notlar:** `05-kacis-hiperbolik-soi.md` (hiperbol, $v_\infty$, Hill/SOI), `07-basiklik-j2.md`
> ($J_2$, düğüm presesyonu), `08-atmosfer-suruklenme.md` (sürükleme), `09-itti-roket-oberth.md`
> (impuls, $\Delta v$, spiral kaçış, iyon itici örneği), `11-sayisal-yontemler-dogrulama.md` (integratör).

---

## 0. Semboller ve birimler

| Sembol | Anlam | Birim (SI / pratik) |
|---|---|---|
| $\mu$ (boyutsuz) | CR3BP kütle oranı $m_2/(m_1+m_2)\le\tfrac12$ | — |
| $n$ | Ana çiftin ortalama hareketi $\sqrt{G(m_1+m_2)/a^3}$ | rad/s |
| $a$ | Ana çiftin ayrılığı (CR3BP uzunluk birimi) | m / km |
| $x,y,z$ | Dönen (synodic) çerçevede boyutsuz konum | — / km |
| $r_1,r_2$ | Küçük cisimden $m_1$ ve $m_2$'ye uzaklık | — / km |
| $\Omega$ | Etkin (pseudo) potansiyel $\tfrac12(x^2+y^2)+\frac{1-\mu}{r_1}+\frac{\mu}{r_2}$ | — (boyutsuz) |
| $C$ | Jacobi integrali $C=2\Omega-v^2$ | — |
| $\alpha$ | Hill ölçeği $(\mu/3)^{1/3}$ | — |
| $r_{\rm H},r_{\rm SOI}$ | Hill; Laplace etki küresi | m / km |
| $r_p,r_b$ | Periapsis; ara apoapsis (bi-elliptik) | m / km |
| $R=r_2/r_1$, $B=r_b/r_1$ | Yarıçap oranları | — |
| $\Delta i$, $s$ | Düzlem değişimi açısı; bunun 1. yanmaya düşen payı | rad; — |
| $v_\infty$ | Hiperbolik artık hız (gezegene göre) | m/s / km/s |
| $\delta$, $e$ | Hiperbolik sapma açısı; dışmerkezlik | rad; — |
| $V_p$ | Gezegenin güneş merkezli hızı | km/s |
| $a_T$ | İtki (itme) ivmesi $F/m$ | m/s² |
| $A/m$ | Alan/kütle oranı (SRP, sürükleme) | m²/kg |
| $P_0$ | 1 AU'da güneş radyasyon basıncı | N/m² |
| $J_2$ | İkinci zonal harmonik (basıklık) | — |
| $\beta$ | Yelken hafiflik sayısı $a_{\rm SRP}/g_\odot$ | — |

**Varsayımlar (aksi belirtilmedikçe).** İki-cisim ve CR3BP'de nokta kütleler, dairesel ana yörünge (CR3BP),
kütlesiz üçüncü cisim; manevralarda impuls yaklaşımı (yanma süresi $\ll$ yörünge periyodu);
$g_0=9{,}80665$ m/s² sadece $I_{sp}\leftrightarrow v_e$ birim dönüşümünde; Dünya için
$\mu_\oplus=398\,600{,}4418$ km³/s², $R_\oplus=6378{,}137$ km ($\mu$ değerleri 07 notundan).

---

## 1. Kısa özet — proje için 16 çıkarım

1. **Saf 2-cisim temel model olarak doğru seçilmiş.** Bir gezegen etrafındaki yörüngede baskın terim
   merkezî çekimdir; diğer her şey (basıklık, sürükleme, üçüncü cisim, ışık basıncı, görelilik) bir
   **pertürbasyondur** ve oranları $\sim10^{-3}$'ten $\sim10^{-10}$'a kadar iner (§8).
2. **CR3BP, "üçüncü cisim"i eklemenin en küçük tutarlı yoludur:** iki devin kütle çekimi + merkezcil
   terim tek bir $\Omega$ potansiyelinde toplanır; Coriolis kuvveti **iş yapmaz**, bu yüzden bir
   enerji integrali (Jacobi) kalır [23][31].
3. **Jacobi integrali** $C=2\Omega-v^2$ yalnızca dönen çerçevede hıza bağlı tek integraldir; $C$
   büyükse hareket küçük cisim civarına hapsolur, $C$ küçülürse "boyunlar" açılır [24][31].
   Dünya–Ay için eşik değerler: $C_{L_1}=3{,}1883$, $C_{L_2}=3{,}1722$, $C_{L_3}=3{,}0121$,
   $C_{L_4}=C_{L_5}=3-\mu+\mu^2=2{,}9880$ (bu notta hesaplandı; [31][41] ile uyumlu).
4. **Lagrange noktaları** üç doğrusal ($L_1,L_2,L_3$, beşinci derece denklemin kökleri) ve iki
   eşkenar ($L_4,L_5$, $(x,y)=(\tfrac12-\mu,\pm\tfrac{\sqrt3}{2})$) noktadan ibarettir [23][28].
   Küçük $\mu$'de $L_1,L_2$ ikincil kütleden $\alpha\,a=(\mu/3)^{1/3}a$ uzaklıkta (Hill yarıçapı),
   $L_3$ büyük kütlenin öte yanında $x=-1-\tfrac{5}{12}\mu$ [16][28][33].
5. **Kararlılık:** $L_4,L_5$ yalnızca **$\mu<\mu_R=\tfrac12(1-\sqrt{23/27})=0{,}0385209$** için
   doğrusal kararlıdır (Gascheau 1843; Routh 1875); $L_1,L_2,L_3$ **her zaman kararsızdır**
   [25][47][48]. $L_4,L_5$ için de sırasıyla $2{:}1$ ve $3{:}1$ rezonanslarında ince istisnalar
   vardır ($\mu=0{,}0243$ ve $0{,}0135$) [48].
6. **Hill yaklaşımı** = CR3BP'nin küçük cismin **komşuluğundaki** yerel hâli: $r\ll a$ iken $\Omega$
   Taylor açılır, ölçek $r_H$ ve $n^{-1}$ seçilirse **$\mu$ denklemden düşer**; CM denklemleri
   $\ddot x-2n\dot y-3n^2x=-\mu_2x/r^3$ vb. [27][33]. Bu, $r_H$ ile SOI arasındaki köprüyü verir:
   $r_{\rm SOI}/r_{\rm H}\approx0{,}62$ (Dünya) (05 notu).
7. **Gerçek görevler $L_1/L_2$ çevresinde tutunamaz:** halo/Lissajous yörüngeleri kararsızdır
   (Güneş–Dünya'da hata her turda ~1500 kat büyür; kontrolsüz çıkış <180 gün, Dünya–Ay'da ~14 gün)
   [44][46]. JWST 42 günde bir, SOHO yılda ~50 cm/s $\Delta v$ ile istasyon tutar [3][45].
8. **Hohmann** dairesel iki yörünge arasında **iki-impulslu en ucuz** transferdir; 400 km→GEO:
   $\Delta v_1=2{,}398$, $\Delta v_2=1{,}457$, toplam **3,854 km/s**, 5,29 saat (bu notta hesaplandı;
   300 km'de 3,893 km/s, 5,28 h [18][35][37]).
9. **Hohmann maliyeti $R=r_2/r_1$ ile önce artar ($R=15{,}58$'de tepe), sonra $R\to\infty$'da
   $\sqrt2-1$'e iner.** Bu tepenin varlığı bi-elliptiğin varlık sebebidir [53][56].
10. **Bi-elliptik** üç impulsludur; $R>11{,}9388$ için $r_b\to\infty$ limiti Hohmann'ı yener;
    $R>15{,}5817$ için **her** $r_b>r_2$ kazanır; kazanç küçüktür (%1–8) ama süre katlanır [29][56].
    Düzlem değişimiyle birleşince çok daha çekici olur (§4.4).
11. **Düzlem değiştirme** $\Delta v=2v\sin(\Delta i/2)$: 400 km'de 1° = 133,8 m/s, 28,5° = 3,775 km/s
    (Hohmann'dan pahalı!). Çare: (i) apojide döndür, (ii) yanmayı dönüşle **birleştir**
    $\Delta v=\sqrt{v_1^2+v_2^2-2v_1v_2\cos\Delta i}$ [53][54]. 400 km 28,5°→GEO: ardışık 5,368;
    hepsi apojide 4,222; optimal bölme $s\approx0{,}078$ ile **4,196 km/s** (bu notta).
12. **Fazlama** aynı yörüngede zaman kaydırma manevrasıdır: $T_{\rm ph}=T(1-\Delta\theta/2\pi k)$,
    $\Delta v_{\rm tot}=2|v_{\rm ph}-v_c|$. 400 km'de 10° için 0,146 km/s, 30° için 0,465 km/s.
    Randevunun son adımı Lambert ile yapılır [30][38][39].
13. **Lambert problemi** (iki konum + süre → yörünge) evrensel değişken $z$ (Stumpff $C,S$) ile tek
    bilinmeyenli kök bulmaya indirgenir; çok turlu çözümler ayrı dallardır [86][87][88]. Fırlatma
    penceresi (porkchop, $C_3=v_\infty^2$), gezegenler arası transfer ve **balistik yakalama** bunun
    uygulamalarıdır [15][89].
14. **Düşük itki** $a_T/g\ll1$ rejimidir: sürekli teğetsel itkiyle **sarmal** $\Delta v=v_{c0}-v_{cf}$
    (kaçışta $\Delta v\to v_c$, impulsun $\sqrt2+1=2{,}414$ katı; 09 notu §6.5); eğimle birlikte
    **Edelbaum** $\Delta V=\sqrt{V_0^2+V_f^2-2V_0V_f\cos(\tfrac{\pi}{2}\Delta i)}$ [82][84][85].
    Örnek (09 notu §9.6): 0,1 N, 1000 kg, $I_{sp}=3000$ s, 400 km → kaçış: 7,31 km/s, **2,05 yıl**, 220 kg.
15. **Yerçekimi yardımı** gezegen çerçevesinde **hız korunur, yön döner**: $e=1+r_pv_\infty^2/\mu$,
    $\delta=2\arcsin(1/e)$; güneş çerçevesinde $\Delta\vec v=\Delta\vec v_\infty$,
    $\Delta\varepsilon=V_p\cdot\Delta\vec v_\infty$, maksimum $V_p\,2v_\infty\sin(\delta/2)$
    (gezegenin **arkasından** geçiş). Verilen $r_p$'de en büyük kazanç $v_\infty=\sqrt{\mu/r_p}$'de
    ($e=2$, $\delta=60^\circ$) ve $\Delta v_{\max}=\sqrt{\mu/r_p}$'dir [36][57][58][60][61].
16. **İhmal listesi sıralıdır:** $J_2$ (LEO'da $1{,}4\times10^{-3}g$) $\gg$ Ay/Güneş gelgiti
    (LEO'da $\sim10^{-7}g$) $\approx$ sürükleme (400 km'de $A/m=0{,}02$ için $\sim5\times10^{-7}g$)
    $\gg$ SRP ($\sim10^{-8}g$) $\gg$ görelilik ($\sim10^{-9}g$) [13][68][71]. Rejim değiştikçe
    sıra değişir (GEO'da SRP ve Ay gelgiti $J_2$'yi geçer).

---

## 2. Neden saf 2-cisim temel model? (ölçek analizi)

Bir cisim $r$ yarıçapında dairesel yörüngedeyken merkezî ivme $g=\mu/r^2$. Bir perturbasyonun
"önemli" olması için $a_{\rm pert}\gtrsim g$ değil, **birikimli** olması gerekir: uzun süreli (secular)
etkiler $a_{\rm pert}/g\sim10^{-3}$ iken bile yüzlerce turda yörüngeyi tanınmaz hâle getirebilir.
Ölçü olarak iki sayı kullanılır:

$$
\epsilon\equiv\frac{a_{\rm pert}}{g(r)},\qquad
\mathcal{A}\equiv\frac{a_{\rm pert}}{g}\times(\text{tur sayısı}) .
$$

Dünya yörüngesinde tipik değerler (bu notta hesaplandı; kaynaklar §8'de):

| Etki | 400 km LEO | GEO (35 786 km) | Not |
|---|---|---|---|
| $J_2$ | $1{,}25\times10^{-2}$ m/s² ($1{,}4\times10^{-3}g$) | $8{,}3\times10^{-6}$ m/s² ($3{,}7\times10^{-5}g$) | $a_{J_2}\propto r^{-4}$ (ekvatorda) |
| Ay gelgiti | $1{,}2\times10^{-6}$ m/s² | $7{,}3\times10^{-6}$ m/s² | $\propto r$ (gelgit) |
| Güneş gelgiti | $5{,}4\times10^{-7}$ m/s² | $3{,}3\times10^{-6}$ m/s² | $\propto r$ |
| Sürükleme ($A/m=0{,}02$) | $\sim4{,}8\times10^{-6}$ m/s² | $\approx0$ | $\rho$'ya üstel duyarlı |
| SRP ($A/m=0{,}02$, soğuran) | $9{,}1\times10^{-8}$ m/s² | $9{,}1\times10^{-8}$ m/s² | $\propto r^{-2}$ (Güneş'ten), tutulmada 0 |
| Genel görelilik | $\sim5{,}7\times10^{-9}$ m/s² | $\sim9{,}4\times10^{-10}$ m/s² | $\propto g\cdot GM/(c^2r)$ |
| $J_3/J_4$ | $J_2$'nin $2{,}3\times10^{-3}$ / $1{,}5\times10^{-3}$'ü | — | aynı $r^{-4}$ ölçeği |

**Sonuç:** Tek bir "doğru" model yoktur; **rejim** vardır. Saf 2-cisim, $\epsilon\lesssim10^{-6}$ ve
süre kısa olduğunda (birkaç tur, LEO dışı) yeterlidir. $J_2$ 07'de, sürükleme 08'de, itki 09'da
zaten opsiyonel olarak eklenmiş; bu not kalanları **sırayla** eklemeyi önerir (§9).

---

## 3. Kısıtlı üç-cisim problemi (CR3BP)

### 3.1 Kurulum ve boyutsuzlaştırma

İki ana kütle $m_1\ge m_2$ birbirleri etrafında **dairesel** yörüngede (açısal hız $n$), kütlesiz
üçüncü cisim $m\ll m_2$ bunların alanında hareket eder [23][24][28]. Bu problemin klasik
monografisi Szebehely'dir [20]. Birimler:

$$
a=1,\quad G(m_1+m_2)=1,\quad n=1,\quad \mu=\frac{m_2}{m_1+m_2}\in(0,\tfrac12].
$$

Bu seçimle Kepler'in üçüncü yasası $n=\sqrt{G(m_1+m_2)/a^3}=1$ olur; ana cisimler
$(-\mu,0,0)$ ve $(1-\mu,0,0)$'da sabittir; $r_1,r_2$ bu noktalara uzaklıklardır [28]. Uzunluk birimi
$a$, zaman birimi $1/n$ (ana çiftin periyodu $2\pi$), hız birimi $na$'dır.

### 3.2 Dönen çerçevede hareket denklemleri ve $\Omega$

Inertial çerçevede $\ddot{\mathbf r}_I=-Gm_1(\mathbf r-\mathbf r_1)/r_1^3-Gm_2(\mathbf r-\mathbf r_2)/r_2^3$.
Dönen çerçeveye geçiş ($\boldsymbol\omega=\hat{\mathbf z}$):
$\ddot{\mathbf r}_I=\ddot{\mathbf r}+2\boldsymbol\omega\times\dot{\mathbf r}+\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r)$.
Bileşenler [28][31]:

$$
\boxed{\;
\begin{aligned}
\ddot x-2\dot y&=x-\frac{1-\mu}{r_1^3}(x+\mu)-\frac{\mu}{r_2^3}(x-1+\mu)=\Omega_x,\\
\ddot y+2\dot x&=y-\frac{1-\mu}{r_1^3}y-\frac{\mu}{r_2^3}y=\Omega_y,\\
\ddot z&=-\frac{1-\mu}{r_1^3}z-\frac{\mu}{r_2^3}z=\Omega_z,
\end{aligned}\;}
\qquad
\Omega=\frac{x^2+y^2}{2}+\frac{1-\mu}{r_1}+\frac{\mu}{r_2}.
$$

- $2\dot y,\ -2\dot x$ terimleri **Coriolis** (jiroskopik, iş yapmaz) [31];
- $\tfrac12(x^2+y^2)$ **merkezcil** potansiyel (dönen çerçevenin bedeli);
- $\Omega$ "pseudo-potansiyel"dir: **gerçek bir potansiyel değil**, çünkü Coriolis bir kuvvet
  potansiyelinden türemez. Yine de $\Omega$'nın tek başına gradyanı denklemlerin sağ yanını verir [28].
- Toplam 6 yuva (3 konum + 3 hız), tek bilinen integral (Jacobi) → sistem **integral alınabilir
  değil**, kaos mümkündür. (CR3BP'nin "kısıtlı" olması, üçüncü cismin ana çifti etkilememesidir;
  $m_3$ sonlu olsaydı genel üç-cisim problemi, Poincaré'nin ünlü sonucuyla kaotik olurdu.)

### 3.3 Jacobi integrali $C=2\Omega-v^2$

Denklemleri $\dot{\mathbf r}$ ile skaler çarpıp $\Omega$'nın zamandan bağımsızlığını kullanırız [24][31]:

$$
\ddot{\mathbf r}=-2\boldsymbol\omega\times\dot{\mathbf r}+\nabla\Omega
\;\Longrightarrow\;
\dot{\mathbf r}\cdot\ddot{\mathbf r}
=\underbrace{-2\dot{\mathbf r}\cdot(\boldsymbol\omega\times\dot{\mathbf r})}_{=0}
+\dot{\mathbf r}\cdot\nabla\Omega
=\frac{d\Omega}{dt}.
$$

Sol taraf $\frac{d}{dt}\big(\tfrac12 v^2\big)$; dolayısıyla

$$
\boxed{\;C=2\Omega-v^2=\text{sabit},\qquad v^2=\dot x^2+\dot y^2+\dot z^2\;}
$$

Jacobi (1836) integrali [24][26]. Yorum: dönen çerçevede Hamiltonian $H=\tfrac12v^2-\Omega=-C/2$'dir;
$C$ büyük = enerji küçük. $C$ **yalnızca dönen çerçevede hız büyüklüğüne** bağlıdır; inertial hız
değildir. (Not: bazı kaynaklar $C_J=-2H$ der, işaret farkı sadece tanım farkıdır [31].)

**Inertial enerji korunmaz.** İnertial çerçevede potansiyel zamana bağlıdır ($\Omega=\Omega(x,y,t)$),
bu yüzden $E=\tfrac12|\dot{\mathbf r}_I|^2+\Phi$ sabit **değildir**. Korunan tek şey Jacobi
integralidir; o da **dönen çerçevedeki** toplam enerjidir. (İnertial hız ile dönen hız arasındaki
bağıntı: $\mathbf v_I=\dot{\mathbf r}+\boldsymbol\omega\times\mathbf r$.)

### 3.4 Sıfır hız yüzeyleri (ZVS/ZVC) ve Hill bölgeleri

$v^2\ge0$ olduğundan hareket yalnızca

$$
2\Omega(x,y,z)\ge C
$$

bölgesinde mümkündür. Sınır $2\Omega=C$ **sıfır hız yüzeyi**dir (düzlemde **sıfır hız eğrisi**);
orada kinetik enerji sıfırdır ve cisim "döner" [23][24][26]. $C$ kritik değerleri tam olarak Lagrange
noktalarındaki yüksekliklerdir: $C_i=2\Omega(L_i)$ (orada $v=0$). Dünya–Ay için:

| $C$ aralığı | İzin verilen bölge (açılan boyun) |
|---|---|
| $C>C_{L_1}=3{,}1883$ | Üç ayrık bölge (Dünya, Ay, dış) — hiçbir geçiş yok |
| $C_{L_2}<C<C_{L_1}$ | $L_1$ boynu açık: Dünya↔Ay geçişi |
| $C_{L_3}<C<C_{L_2}$ | $L_2$ boynu da açık: Ay'dan dışarı kaçış |
| $C_{L_4}=C_{L_5}<C<C_{L_3}$ | $L_3$ boynu: üç bölge de bağlı |
| $C<C_{L_4}=2{,}9880$ | Yasak bölge kalmaz (her yer serbest) |

(Bu tablo [31]'deki cascade'in bu notta sayısal karşılığıdır; $C$ değerleri bu notta $\Omega$'dan
hesaplandı, [31][41] ile uyumlu.) **Ders:** Jacobi sabiti, "bu enerjiyle hangi bölgeye geçilebilir?"
sorusunun tek cevabıdır; düşük enerjili transferler (§3.9) tam bu boyunların açılmasına dayanır.

### 3.5 Lagrange noktaları: konumlar ve yaklaşık formüller

**Doğrusal noktalar ($L_1,L_2,L_3$).** $y=z=0$ alınıp $\Omega_x=0$ yazılır:

$$
f(x)=x-\frac{(1-\mu)(x+\mu)}{|x+\mu|^3}-\frac{\mu(x-1+\mu)}{|x-1+\mu|^3}=0 .
$$

Bu, her aralıkta tek kökü olan **beşinci derece** bir denklemdir ($L_1$: $(-\mu,1-\mu)$, $L_2$:
$(1-\mu,\infty)$, $L_3$: $(-\infty,-\mu)$) [28][32][41]. $\mu\ll1$ için küçük cismin yanında
$\gamma$ uzaklığını $\Omega_x=0$'a koyup açarsak en büyük terimler çakışır:

$$
-3\gamma+\frac{\mu}{\gamma^2}=0\;\Longrightarrow\;
\boxed{\;\gamma=\left(\frac{\mu}{3}\right)^{1/3}=\alpha\;}
$$

Yani $L_1$ ve $L_2$, küçük cisimden **Hill yarıçapı** $\alpha$ kadar uzaktadır (ikisi de \(\alpha\)'nın
zıt yönlerinde) [28][33][41]. Daha iyi açılım (Murray & Dermott, [16]'dan aktaran [33]):

$$
\begin{aligned}
r_2(L_1)&=\alpha-\tfrac13\alpha^2-\tfrac19\alpha^3-\tfrac{23}{81}\alpha^4,\\
r_2(L_2)&=\alpha+\tfrac13\alpha^2-\tfrac19\alpha^3-\tfrac{31}{81}\alpha^4,\\
x(L_3)&=-1-\tfrac{5}{12}\mu .
\end{aligned}
$$

$L_3$ büyük cismin öte yanında, **+$\tfrac{5}{12}\mu$** kadar dışarıda: yani $L_3$ "karşıt Dünya"
değil, büyük cismin yörüngesinden biraz **geniş** bir yörüngededir [16][33][41].
$\mu$'nün $\tfrac12$'ye yakın olduğu ikili sistemlerde (ör. Pluto–Charon, $\mu=0.11$) bu
"$\mu\ll1$" formülleri **bozulur**; kökler sayısal bulunmalıdır (Python §10.1).

**Eşkenar noktalar ($L_4,L_5$).** $y\ne0$ için $\Omega_y=0$ ve $\Omega_x=0$ birlikte
$r_1=r_2=1$ verir (üç kütle eşkenar üçgen kurar) [23][28][34]:

$$
\boxed{\;L_{4,5}=\left(\frac12-\mu,\ \pm\frac{\sqrt3}{2},\ 0\right),\qquad r_1=r_2=1\;}
$$

**Sayısal değerler (bu notta, `brentq` ile §10.1):**

| | Güneş–Dünya ($\mu=3{,}0035\times10^{-6}$, $a=149{,}598\times10^6$ km) | Dünya–Ay ($\mu=0{,}0121506$, $a=384\,400$ km) |
|---|---|---|
| $\alpha=(\mu/3)^{1/3}$ | $0{,}010004$ → $1{,}4966\times10^6$ km | $0{,}159401$ → $61\,274$ km |
| $L_1$ (küçük cisimden) | $0{,}0099705$ → **$1{,}4916\times10^6$ km** | $0{,}150934$ → **$58\,019$ km** |
| $L_2$ (küçük cisimden) | $0{,}0100372$ → **$1{,}5015\times10^6$ km** | $0{,}167833$ → **$64\,515$ km** |
| $L_3$ ($x$) | $-1{,}00000125$ (≈ $-2a$) | $-1{,}005063$ ($-1{,}9929\,a$) |
| $C_{L_1}$ | $3{,}0009$ | $3{,}1883$ |
| $C_{L_2}$ | $3{,}0009$ | $3{,}1722$ |
| $C_{L_3}$ | $3{,}0000$ | $3{,}0121$ |
| $C_{L_4}=C_{L_5}=3-\mu+\mu^2$ | $2{,}999997$ | $2{,}9880$ |

**Uyarı (literatür tuzağı).** Güneş–Dünya $L_1,L_2$ için kaynaklar 1,491–1,498 milyon km arasında
farklı sayılar verir. Fark **hangi kütle oranının** kullanıldığından gelir: yalnız Dünya
($\mu=3{,}0035\times10^{-6}$) → 1,4916/1,5015 milyon km; Dünya+Ay **birleşik kütlesi**
($\mu=3{,}0404\times10^{-6}$) → 1,4976/1,5077 milyon km ve Hill yarıçapı 1,5027 milyon km [28].
Popüler "**1,5 milyon km**" her ikisinin de yuvarlanmış hâlidir [1][2][4][5]. Aracın HUD'unda
hangi $\mu$ kullanıldığı **yazılmalıdır**; "JWST 1,50 milyon km'de" cümlesi bu iki tanımdan
birine göre doğrudur.

**Doğrulanmış görev değerleri:** JWST $L_2$ çevresinde 250 000–832 000 km uzaklıkta salınan,
~6 ay periyotlu bir **halo** yörüngesindedir (düzleme dik); Dünya'dan en uzak ~1,8 milyon km
[1][2][3]. SOHO $L_1$ çevresinde ~180 gün periyotlu, ~200 000 × 650 000 × 200 000 km çaplı
bir halo/Lissajous yörüngesindedir [5][6].

### 3.6 Kararlılık: Gascheau–Routh ölçütü ve kararsızlık ölçekleri

**Doğrusal noktalar.** Denge civarında $\delta\mathbf r$ için Jacobian'ın izi sıfır, karakteristik
denklem $\lambda^4+(4-\Omega_{xx}-\Omega_{yy})\lambda^2+(\Omega_{xx}\Omega_{yy}-\Omega_{xy}^2)=0$
biçimindedir; $L_1,L_2,L_3$ için sabit terim negatiftir → **bir çift gerçek (biri pozitif) kök**
var, yani kararsız [25][47]. Pozitif gerçek kök yörüngesel "sapma zamanı"nı verir; Güneş–Dünya
$L_1,L_2$ için zaman sabiti ~**23 gün**, $L_3$ için ~150 yıl olarak raporlanmıştır [41].

**Eşkenar noktalar.** $L_4$'te $\Omega_{xx}=\tfrac34$, $\Omega_{yy}=\tfrac94$,
$\Omega_{xy}=\tfrac{3\sqrt3}{4}(1-2\mu)$ olduğundan karakteristik denklem [47][48]:

$$
\boxed{\;\lambda^4+\lambda^2+\tfrac{27}{4}\mu(1-\mu)=0\;}
$$

$\lambda^2=\tfrac12\left[-1\pm\sqrt{1-27\mu(1-\mu)}\right]$. Kararlılık (dört sanal kök) için
iç karekök negatif olmalıdır:

$$
27\mu(1-\mu)\le1
\;\Longleftrightarrow\;
\mu\le\mu_R=\frac12\left(1-\sqrt{\frac{23}{27}}\right)=0{,}0385209\ldots
$$

[47][48]. Eşdeğer biçimler: $M_1/M_2>(25+3\sqrt{69})/2\approx24{,}96$ [41]; genel üç kütle için
Gascheau $ \frac{(m_1+m_2+m_3)^2}{m_1m_2+m_2m_3+m_1m_3}>27$ [48]. **Sayısal kontrol:** Dünya–Ay
$\mu=0{,}01215<0{,}03852$ → CR3BP'de **kararlı** (Kordylewski toz bulutları bu bölgede [41]);
Güneş–Jüpiter $\mu=9{,}54\times10^{-4}$ → çok kararlı (Truva asteroitleri: MPC'de 2026'da 15 765
Jüpiter Truvası [11]; Lucy görevi $L_4$ ve $L_5$'teki sekiz Truva'yı ziyaret eder [14]); Güneş–Dünya
$\mu=3\times10^{-6}$ → düşük $\mu$'de deniz kulağı (tadpole/horseshoe) yörüngeleri oluşur
(2010 TK7 / 706765 Ushas, 2020 XL5) [12][41].

**İnce nokta:** $\mu<\mu_R$ içinde bile, iki özfrekansın oranı rasyonel olduğu **iki** değerde
($\mu_{2:1}=0{,}02429$ ve $\mu_{3:1}=0{,}01352$) doğrusal kararlılık bozulur; bunlar dışında
$L_4,L_5$ için kararlılık KAM/Arnold–Moser düzeyinde kanıtlanmıştır [47][48]. $\mu_R$ üstünde bile
$\mu\approx0{,}039$'a kadar **sonlu genlikte** (sıfır hızdan bırakılan cisim) geçici kararlılık
olduğu gösterilmiştir; bu, Feigenbaum katlamalarıyla kaosa gider [48].

**Işık basıncıyla:** SRP, çekimi etkili biçimde azaltır (güneş yelkeni); bu durumda $L_4$ için
kararlılık aralığı daralır: $\mu\lesssim0{,}0286$ (tüm yelken yönelimleri için) [49]. Dünyanın
ışığı için mertebe: birim alan başına basınç $\sim4{,}5\times10^{-6}$ N/m², bir "yelken" cismin
etkin $\beta$'sı $10^{-3}$–$10^{-2}$ düzeyinde olduğundan kararlılık şartı asla bu bölgede değildir.

**İstasyon tutma.** Halo yörüngeleri de kararsızdır: sapma her turda ~**1500 kat** büyür; kontrolsüz
bir JWST ~180 günde, Dünya–Ay halo'su ~14 günde bölgeden çıkar [44][46]. Uygulamalar:
JWST ~42 günde bir itici ateşlemesi [3]; SOHO (Floquet-mod) ~50 cm/s/yıl [45]; ISEE-3 her ~3 ayda
bir ~2 m/s [44]. Güneş–Dünya $L_1$ için yıllık istasyon tutma birkaç on cm/s mertebesindedir [46].

### 3.7 Hill yaklaşımı ve SOI bağlantısı

Küçük cismin **yakın komşuluğu** ($r\ll a$) ile ilgilendiğimizde, orijini $m_2$'ye taşıyıp
$r/a$ ve $\mu$'de genişletmek gerekir. $r\sim r_H=\alpha a$ ölçeğinde $r_H/a\sim\alpha\sim\mu^{1/3}$;
$\mu/r^3$ ile $\alpha$ dengelenir [27][33]. Sonuç **Hill denklemleri** ($n$ = ana yörünge hızı):

$$
\boxed{\;
\begin{aligned}
\ddot x-2n\dot y-3n^2x&=-\frac{\mu_2}{r^3}x,\\
\ddot y+2n\dot x&=-\frac{\mu_2}{r^3}y,\\
\ddot z+n^2z&=-\frac{\mu_2}{r^3}z,
\end{aligned}\;}
\qquad r=\sqrt{x^2+y^2+z^2},
$$

($\mu_2=Gm_2$; $x$ dışa, $y$ hareket yönünde, $z$ yörünge normali) [27][33]. Ölçek $x=r_H\xi$,
$t=\tau/n$ seçilirse $r_H$ ve $\mu_2$ **denklemden silinir** [33]:

$$
\xi''-2\eta'=3\xi-\frac{\xi}{s^3},\qquad \eta''+2\xi'=-\frac{\eta}{s^3},\qquad \zeta''=-\zeta-\frac{\zeta}{s^3},\quad s^2=\xi^2+\eta^2+\zeta^2 .
$$

Yorum: **$-3n^2x$** terimi "gelgit + merkezcil"dir (büyük cismin çekim gradyanı $+2n^2x$ ile
merkezcil $-n^2x$ birleşir); $-2n\dot y,+2n\dot x$ Coriolis; $-\mu_2\mathbf r/r^3$ küçük cismin
kendi çekimi. Başlangıç noktası $|x|\ll r_H$'de CM (Clohessy–Wiltshire) denklemlerine döner:
$\ddot x-2n\dot y-3n^2x=0$ — yani "iki uydu arasındaki rölatif hareket" ile aynı yapıdadır [27][43].

**Hill küresi ile SOI bağlantısı:**
- $r_H=a\,(\mu/3)^{1/3}$: $L_1$–$L_2$ uzaklıklarının ortalaması (üstteki tablo: Güneş–Dünya'da
  $L_1$ ve $L_2$ $r_H$'nin $\mp\frac13\alpha^2$ kadar içinde/dışında);
- $r_{\rm SOI}=a\,(\mu)^{2/5}$ (Laplace): "hangi iki-cisim modeli daha az yanlış?" ölçütü (05 notu);
- Oran $r_{\rm SOI}/r_{\rm H}\approx0{,}62$ (Dünya), $0{,}53$ (Mars), $0{,}51$ (Merkür), $0{,}91$ (Jüpiter) (05 notu).

**Neden SOI'nin kenarı 2-cisim modelini kırar?** Güneş–Dünya SOI'sinin kenarında ($r\approx9{,}24\times10^5$ km)
Dünya çekimi $g=\mu/r^2=4{,}66\times10^{-4}$ m/s², Güneş'in **gelgit** ivmesi $2GM_\odot r/A^3=7{,}3\times10^{-5}$ m/s²
(≈ %16) olur (bu notta). Yani SOI, "pertürbasyon ≈ merkezî ivme / 6" sınırına karşılık gelir;
içeride 2-cisim, dışarıda Güneş yörüngesi doğrudur. **Araçta:** Hill yaklaşımı "backyard" (r≪r_H)
hesabı için, SOI ise "hangi model" anahtarı için kullanılır; ikisi **farklı** iki yarıçaptır.

### 3.8 Halo, Lissajous ve Lyapunov yörüngeleri

Doğrusal noktaların çevresindeki yerel dinamik "merkez × merkez × eyer"dir: iki titreşimli
(merkez) yön ve bir üstel (kararsız) yön [45]. Bu yapı bir aile doğurur:

| Aile | Tanım | Örnek |
|---|---|---|
| **Lyapunov** | Düzlem içi periyodik yörünge (2B) | $L_1,L_2$ çevresinde, "kapı" rolü |
| **Halo** | Düzlem dışı **periyodik** yörünge; tek frekans | JWST ($L_2$, ~6 ay), SOHO ($L_1$, ~180 gün) [1][5][40] |
| **Lissajous** | Düzlem içi/dışı frekansları farklı, **yarı-periyodik** (2-torus) | Gaia ($L_2$, sıkı Lissajous) [41] |
| **Quasi-halo** | Halo'nun torus komşuluğu | modern görevler [46] |

Ölçüler: JWST $L_2$'den 250 000–832 000 km, düzlem dışı maksimum 520 000 km, Dünya'ya en fazla
1,8 milyon km [1][3]. Herschel $L_2$ halosu ~700 000 km genlik, ~178 gün [94]. Lyapunov
yörüngelerinin **kararlı/kararsız manifoldları** "otoyol" ağı oluşturur: bu, §3.9'daki düşük
enerjili transferlerin mekanizmasıdır [21][45][90].

### 3.9 Düşük enerjili transferler ve WSB (kısaca)

Halo/Lyapunov yörüngelerinin **kararsız manifoldu** bir "tüp"tür: bu tüpten ayrılan cisim ek
yakıt harcamadan uzaklaşır; hedef yörüngenin **kararlı manifoldu** içine giren cisim yakalanır.
İki tüp kesişirse **bedava transfer** vardır [21][45][90][91].

- **Belbruno–Miller (1993):** Ay'a **balistik yakalama**lı "zayıf kararlılık sınırı" (WSB)
  transferleri; Hohmann'a göre **%18 daha az $\Delta v$** (~100–200 m/s tasarruf, yakıtın %5–10'u) [89][92].
- **Hiten (1991, Japonya):** WSB transferiyle Ay'a ulaşan ilk görev; Koon–Lo–Marsden–Ross bunu
  Sun–Earth ve Earth–Moon CR3BP'lerinin manifoldlarını birleştirerek yeniden üretti [90][91].
- **Merdiven:** 200 km Dünya yörüngesinden Earth–Moon $L_1$/$L_2$'ye ~**3150 m/s**; aynı enerjiyle
  (+~50 m/s) Sun–Earth $L_1$/$L_2$'ye de ulaşılır — bu "tesadüf" düşük enerjili Ay transferlerinin
  neden mümkün olduğunu açıklar [91].
- **Sayısal örnek:** çift-üç-cisim modelinde (BiCircular) tam çözüm, Sun–Earth $L_2$ halosuna
  giden bir yol üzerinde bir ara düzeltme (~34 m/s) gerektirir; manifoldlar ~1.0–1.1 milyon km'de
  örtüşür [91].
- **Maliyet:** Tipik olarak 3–4 aylık süre (Hohmann'ın ~5 gününe karşı), dolunay civarı ve
  "otoyol" geometrisine duyarlı; güvenlik/iletişim kısıtları nedeniyle ticari görevlerde az kullanılır.

### 3.10 "Gezengenek" üçüncü cisim etkisi (yıldızsız/başıboş gezegen)

**Tanım karışıklığı:** Bu projede "gezengenek" iki farklı anlamda geçiyor: 12. notta **kullanıcı
tanımlı küçük gezegen** (küre varsayımıyla), 05. notun §6.6'sında **yıldızsız (rogue/free-floating)
gezegen**. Bu bölüm ikinci anlamı kullanır (İngilizce literatürde *free-floating planet, FFP*).

**Neden SOI yok:** $r_H=a(\mu/3)^{1/3}$ ve $r_{\rm SOI}=a\mu^{2/5}$ bir "yıldız + yörünge yarıçapı"
çifti ister. Başıboş bir gezegen için böyle bir çift yoktur; çekim alanı yalnızca kendi $GM$'si ile
tanımlanır (05 notu §6.6). Bir cismin yörüngesine "yakalanma" ancak **üçüncü bir cismin** (yıldız, başka
gezegen) sağladığı enerji kaybıyla (ya da gaz sürtünmesiyle) olur.

**Etkinin ölçüsü (gelgit + impuls):** Uzaktan $b$ çarpmalı, $v_\infty$ hızıyla geçen $M_p$ kütleli
bir gezegenin, $r\ll b$ uzaklıktaki bir yörüngeye uyguladığı **gelgit ivmesi**

$$
a_{\rm tide}\simeq \frac{2GM_p\,r}{b^3},\qquad
\Delta v_{\rm imp}\sim \frac{2GM_p}{b\,v_\infty}
$$

(impuls yaklaşımı: geçiş süresi $b/v_\infty$ yörünge periyodundan çok kısa; [51]). Sayısal örnek
(bu notta): Jüpiter kütleli bir başıboş gezegen $v_\infty=10$ km/s ile

| $b$ | $\Delta v$ (impuls) |
|---|---|
| 1 AU | 169 m/s |
| 10 AU | 16,9 m/s |
| 100 AU | 1,69 m/s |
| 1000 AU | 0,17 m/s |

Yani **1 AU'dan geçen jovian bir gezegen** bir gezegen sistemini dağıtabilir; 100 AU ötede etki
Dünya yörüngesinde santimetre/saniye düzeyindedir. Literatür: Jüpiter kütleli bir yıldızlar arası
cismin (ISO) bile milyonlarca yıl içinde Güneş Sistemi'ni dengesizleştirebileceği; kahverengi cüce
kütleli bir geçişin dış gezegenlerin dışmerkezlik/eğimlerini 10–100 yılda hızla artırdığı
gösterilmiştir [51][93]. Başıboş bir gezegenin yıldız–gezegen çiftine çarpması ise dört sonuç
verir: **flyby, exchange, yakalama, bozulma** [52]; yani "gezengenek" bir üçüncü cisim olarak
hem **dışarıdan bozucu** (gelgit, spike) hem de **yeni bir gezegen** (exchange) rolü oynayabilir.
Bir gezegen sisteminde FFP geçişi Truva sayı asimetrisini bile açıklamak için kullanılmıştır [50].

**Araç için:** başıboş bir gezegen senaryosunda "referans yıldız" yoksa (i) yalnızca tek-cisim
$\mu$ ve enerji ölçütü kullanılır; (ii) üçüncü cisim eklenirse **onun da konumu bir yörüngedir**
(ya da hiperbolik geçiş); (iii) etki **gelgit** olarak, sabit bir $b$ ve $v_\infty$ ile raporlanır.

---

## 4. Yörünge manevraları

### 4.1 Impuls manevrası (özet)

Konum sabit, $\mathbf v\mapsto\mathbf v+\Delta\mathbf v$; enerji $\Delta\varepsilon=\mathbf v\cdot\Delta\mathbf v+\tfrac12|\Delta\mathbf v|^2$,
$\Delta v$ vektörü teğetse en verimli (Oberth). Bu notun tüm manevra formülleri impuls
varsayımındadır; sonlu yanma düzeltmesi 09 notu §7'de. İtki/yakıt bağlantısı Tsiolkovsky:
$m_0/m_1=\exp(\Delta v/v_e)$, $v_e=I_{sp}g_0$ (09 notu; kitap [19]).

### 4.2 Hohmann transferi

İki dairesel yörünge ($r_1<r_2$) arasında, periapsisi $r_1$ apoapsisi $r_2$ olan transfer elipsi:
$a_t=(r_1+r_2)/2$ [17][18][19][37]. Vis-viva $v=\sqrt{\mu(2/r-1/a)}$ ile

$$
\boxed{\;
\begin{aligned}
\Delta v_1&=v_{p,t}-v_{c1}=\sqrt{\frac{\mu}{r_1}}\left(\sqrt{\frac{2r_2}{r_1+r_2}}-1\right)
=\sqrt{\frac{\mu}{r_1}}\left(\sqrt{\frac{2\rho}{1+\rho}}-1\right),\\
\Delta v_2&=v_{c2}-v_{a,t}=\sqrt{\frac{\mu}{r_2}}\left(1-\sqrt{\frac{2r_1}{r_1+r_2}}\right)
=\sqrt{\frac{\mu}{r_1}}\frac{1}{\sqrt\rho}\left(1-\sqrt{\frac{2}{1+\rho}}\right),\\
t_H&=\pi\sqrt{\frac{a_t^3}{\mu}},\qquad \rho\equiv r_2/r_1,
\end{aligned}\;}
$$

ve toplam $\Delta v_H/v_{c1}=\sqrt{\frac{2\rho}{1+\rho}}-\sqrt{\frac{2}{\rho(1+\rho)}}+\frac{1}{\sqrt\rho}-1$
[53][54]. 

| $r_1$ | $v_{c1}$ (km/s) | $\Delta v_1$ | $\Delta v_2$ | Toplam | Süre |
|---|---|---|---|---|---|
| 200 km (6578 km) | 7,7843 | 2,4546 | 1,4773 | **3,9319 km/s** | 5,259 h |
| 300 km (6678 km) | 7,7258 | 2,4257 | 1,4668 | **3,8926 km/s** | 5,275 h |
| 400 km (6778 km) | 7,6686 | 2,3975 | 1,4565 | **3,8540 km/s** | 5,291 h |

($r_2=42\,164$ km GEO; bu notta hesaplandı; literatürdeki 3,89/3,93 km/s ve 5,27 h değerleriyle
uyumlu [35][37][38]. "3,9 km/s" popüler sayısı 300–400 km aralığının yuvarlanmış hâlidir.)

**Tek-eğri gözlemi (bi-elliptiğin anahtarı):** $\Delta v_H/v_{c1}$ $R$ ile **artar**, $R=15{,}58$'de
tepe yapar ($0{,}53627$), sonra $R\to\infty$'da $\sqrt2-1=0{,}41421$'e iner [53][56]. Sebep:
çok uzak hedeflerde ikinci yanma sıfıra gider ("kaçış yanması + bedava daireselleştirme").
Bu tepe, "daha uzağa iki-impulslu gitmek, daha yakına gitmekten ucuz" paradoksudur.

**Ne zaman en iyi:** Varsayımlar (dairesel, eşdüzlemli, iki impuls, serbest süre) altında Hohmann
**global minimum**dur [18][53]. Dışmerkezli yörüngelerde veya 3+ impuls serbest bırakılırsa değil.

### 4.3 Bi-elliptik transfer

Üç impuls: (1) $r_1$'den $r_b$ apoapsisli elipse; (2) $r_b$'de periapsisi $r_2$'ye çıkar;
(3) $r_2$'de daireselleştir (ters yönde) [29][53]. $a_1=(r_1+r_b)/2$, $a_2=(r_2+r_b)/2$.
$v_{c1}$ biriminde ($R=r_2/r_1$, $B=r_b/r_1$):

$$
\boxed{\;
\begin{aligned}
\frac{\Delta v_1}{v_{c1}}&=\sqrt{\frac{2B}{1+B}}-1,\\
\frac{\Delta v_2}{v_{c1}}&=\sqrt{\frac{2R}{B(B+R)}}-\sqrt{\frac{2}{B(B+1)}},\\
\frac{|\Delta v_3|}{v_{c1}}&=\sqrt{\frac{2B}{R(B+R)}}-\frac{1}{\sqrt R},\\
\lim_{B\to\infty}\frac{\Delta v_{\rm bi}}{v_{c1}}&=(\sqrt2-1)\left(1+\frac{1}{\sqrt R}\right).
\end{aligned}\;}
$$

[29][52][56]. $B=R$ konursa $\Delta v_3=0$ ve **Hohmann'a** döner.

**Eşikler (bu notta sayısal doğrulandı):**

| Aralık | Kazanan |
|---|---|
| $R<11{,}9388$ | Hohmann, **her** $r_b$ için |
| $11{,}9388<R<15{,}5817$ | Bi-elliptik, ama ancak **$r_b$ yeterince büyükse** |
| $R>15{,}5817$ | Bi-elliptik, **her** $r_b>r_2$ için (klasik Ting sonucu) |

[56]. Neden 15,58: Hohmann eğrisi tam o noktada tepenin üstündedir; $r_b$'yi $r_2$'den biraz
öteye taşımak tam o zaman kazandırır ($\partial C/\partial B|_{B=R}=dg/dR$) [30][56].

| Örnek ($R=20$) | $\Delta v/v_{c1}$ | Hohmann'a göre kazanç | Süre oranı |
|---|---|---|---|
| Hohmann | 0,53473 | — | 1 |
| Bi-elliptik $B=40$ | 0,52563 | %1,70 | 7,56 |
| Bi-elliptik $B=100$ | 0,51593 | %3,52 | — |
| Bi-elliptik $B=1000$ | 0,50786 | %5,03 | — |
| $B\to\infty$ | 0,50683 | %5,22 | $\to\infty$ |

**Yorum:** Saf yarıçap değişiminde kazanç **%8'i geçmez** ve süre katlanır; bu yüzden gerçek
görevlerde tek başına kullanılmaz [53]. **Asıl değeri düzlem değişimiyle** ortaya çıkar (§4.4):
$\Delta i$ büyükse, dönüşü çok yavaş (dolayısıyla çok ucuz) bir apojide yapmak büyük tasarruf
sağlar [53][54]. Gerçek kullanım: **süpersenkron GTO** — fırlatıcı uyduyu GEO'nun ötesine
taşır, uydu apojide düzlem değiştirir, sonra GEO'ya iner (Cape Canaveral'ın 28,5° eğimini
"bedavaya" silmenin yolu) [55].

### 4.4 Düzlem değiştirme

**Tek impuls (hız büyüklüğü sabit, yön $\Delta i$ döner):**

$$
\boxed{\;\Delta v=2v\sin\frac{\Delta i}{2}\;}
$$

[53][54][59]. 400 km'de ($v=7{,}6686$ km/s) (bu notta):

| $\Delta i$ | 1° | 5° | 10° | 28,5° | 45° | 60° |
|---|---|---|---|---|---|---|
| $\Delta v$ (km/s) | 0,1338 | 0,6690 | 1,3367 | **3,7753** | 5,8693 | 7,6686 |

28,5° tek başına 3,775 km/s — LEO→GEO'nun tamamı (3,854) kadar! [59]

**Birleşik manevra (hız değişimi + dönüş aynı yanmada):** kosinüs teoremi

$$
\Delta v=\sqrt{v_1^2+v_2^2-2v_1v_2\cos\Delta i}
$$

[53][54]. "Ardışık" (önce daireselleştir, sonra döndür) her zaman daha pahalıdır.

**Apsis seçimi:** $\Delta v\propto v$, yani **en yavaş noktada** (apojide) döndür. Hohmann +
düzlem değişimi: toplam $\Delta i$'yi iki yanma arasında $s$ ve $1-s$ olarak bölmek en iyidir:

$$
\Delta v_1=\sqrt{v_1^2+v_p^2-2v_1v_p\cos(s\Delta i)},\quad
\Delta v_2=\sqrt{v_2^2+v_a^2-2v_2v_a\cos((1-s)\Delta i)}
$$

[53]. Lisowski (1995) yaklaşımı (kareler toplamını minimize eder):
$\tan(s\Delta i)=\dfrac{\sin\Delta i}{\cos\Delta i+\rho^{3/2}}$ [53]; $\rho=1$'de $s=\tfrac12$
(dönüşü iki yanmaya eşit böl). **Sayısal (400 km 28,5° → GEO, bu notta):**

| Strateji | $\Delta v$ (km/s) |
|---|---|
| Hohmann + GEO'da ayrı düzlem değişimi (ardışık) | 3,854 + 1,514 = **5,368** |
| Dönüşün tamamı perijide (birleşik) | 6,402 |
| Dönüşün tamamı apojide (birleşik) | 4,222 |
| **Optimal bölme $s\approx0{,}078$** | **4,196** ($\Delta v_1=2{,}422$, $\Delta v_2=1{,}775$) |

(Lisowski formülü $s\approx0{,}059$ verir; tam sayısal minimum $s\approx0{,}078$, fark ihmal
edilebilir. Literatürdeki 300 km için 4,231 km/s değeri aynı hesabın 300 km hâlidir [55].)

**Bi-elliptik + dönüş (saf dönüş, $r_1=r_2$):** apojide $2v_A\sin(\Delta i/2)$; optimal apoapsis

$$
\rho_A=\frac{\sin(\Delta i/2)}{1-2\sin(\Delta i/2)}\quad(\ge1\ \text{için}\ \Delta i\ge38{,}94^\circ)
$$

[53]. $\Delta i\to60^\circ$'de $\rho_A\to\infty$; **üzerinde "sonsuz bi-elliptik" optimal kalır**.
Üç-impuls stratejisinin tek impulsu yendiği eşik **$\Delta i\approx38{,}94^\circ$**'dir [53];
"kaçıp dönme" (sonsuz) stratejisinin tek impulsu yendiği eşik ise
$2(\sqrt2-1)v=2v\sin(\Delta i/2)$ → **$\Delta i\approx48{,}94^\circ$** [58]. İkisi farklı
karşılaştırmalardır (sonlu optimal apoapsis vs sonsuz limit); not edilmelidir. Ayrıca yarıçap
değişimiyle birleşince eşik daha da düşer (ör. LEO→GEO'da 28,5° için bile bi-elliptik+plane
change süpersenkron GTO'lar kullanılır) [55].

### 4.5 Fazlama (phasing) ve randevu; yörünge eşleme

**Aynı yörüngede iki cisim.** Hedef $\Delta\theta$ açı kadar öndeyse, $T_{\rm ph}$ periyotlu bir
"fazlama yörüngesi"ne geçilir; $k$ tur sonunda hedef yetişir [30][38][39]:

$$
\boxed{\;T_{\rm ph}=T\left(1-\frac{\Delta\theta}{2\pi k}\right),\qquad
a_{\rm ph}=r\left(\frac{T_{\rm ph}}{T}\right)^{2/3},\qquad
\Delta v_{\rm tot}=2\left|\sqrt{\mu\left(\frac{2}{r}-\frac{1}{a_{\rm ph}}\right)}-\sqrt{\frac{\mu}{r}}\right|\;}
$$

[30]. (Bulunduğun nokta fazlama elipsinin **apoapsisi** olur; geriye yanma, daha hızlı $a_{\rm ph}<r$
yörüngesi.) 400 km'de (bu notta):

| $\Delta\theta$ | $T_{\rm ph}$ (s) | $a_{\rm ph}$ (km) | periapsis (km) | $\Delta v_{\rm tot}$ (km/s) |
|---|---|---|---|---|
| 5° | 5476,5 | 6715,2 | 6652,3 | 0,0720 |
| 10° | 5399,4 | 6652,0 | 6525,9 | 0,1461 |
| 30° | 5090,8 | 6396,1 | 6014,1 | 0,4650 |

Sınır: 400 km'de 5°'de bile periapsis 274 km irtifaya iner (termosfer); ~7°'de 200 km'ye,
10°'de 148 km'ye düşer; 30°'de $(6014\ \text{km}<R_\oplus)$ **yüzeye çarpar**. Büyük açı farkları
için **çok turlu** ($k>1$) ya da Hohmann'lı çözüm kullanılır [30][40].

**Randevu ve yörünge eşleme (rendezvous/orbit matching).** İki aşama: (i) **fazlama** (aynı
yörüngeye gel, açı farkını kapat), (ii) **son yaklaşma** (küçük düzeltmeler; CW/Hill denklemleriyle
$v$-barrier, terminal yaklaşma). Yörünge eşleme = hedefin *durum vektörünü* (konum **ve** hız)
eşitlemek; sadece yörünge düzlemini/yüksekliğini değil, **fazı** da eşitlemek gerekir [38][43].
Hohmann tipik randevuda yetmez çünkü hedef o sırada başka bir noktadadır: ya fazlama yapılır ya
da Lambert (çok turlu) çözülür [15][41].

### 4.6 Lambert problemi

**Soru:** $\mathbf r_1$'den $\mathbf r_2$'ye **verilen** $\Delta t$'de giden iki-cisim yörüngesi ve
$\mathbf v_1,\mathbf v_2$ nedir? (İki nokta + zaman = sınır değer problemi.) **Lambert teoremi:**
uçuş süresi yalnızca $a$, $r_1+r_2$ ve kiriş $c=|\mathbf r_2-\mathbf r_1|$'e bağlıdır; yörünge
şeklinin diğer ayrıntılarına değil [19][22][86]. Bu yüzden "transfer süresi → $a$" tersine
çevrilebilir ve tek bilinmeyenli kök bulma yeter.

**Evrensel değişken formülasyonu (Bate–Mueller–White / Stumpff).** $z$, yörünge tipine göre
$\Delta E^2$ (elips) ya da $-\Delta F^2$ (hiperbol) gibi davranır; Stumpff fonksiyonları

$$
C(z)=\sum_{k\ge0}\frac{(-z)^k}{(2k+2)!},\qquad S(z)=\sum_{k\ge0}\frac{(-z)^k}{(2k+3)!},
$$

[86][87] ile

$$
\begin{aligned}
y(z)&=r_1+r_2+A\,\frac{zS(z)-1}{\sqrt{C(z)}},\qquad \chi=\sqrt{\frac{y}{C(z)}},\\
\sqrt{\mu}\,\Delta t&= y^{3/2}S(z)+A\sqrt{y},\qquad
z=\alpha\chi^2=\chi^2/a\ \ (\text{elipste } \Delta E^2,\ \text{hiperbolde } -\Delta F^2),\\
f&=1-\frac{y}{r_1},\quad g=A\sqrt{\frac{y}{\mu}},\quad \dot g=1-\frac{y}{r_2},\\
\mathbf v_1&=\frac{\mathbf r_2-f\mathbf r_1}{g},\qquad
\mathbf v_2=\frac{\dot g\,\mathbf r_2-\mathbf r_1}{g},
\end{aligned}
$$

$$
A=\sin\Delta\nu\sqrt{\frac{r_1r_2}{1-\cos\Delta\nu}}
$$

($\Delta\nu<180^\circ$: kısa yol; $>180^\circ$: uzun yol; prograde/retrograde ayrımı
$(\mathbf r_1\times\mathbf r_2)_z$'nin işaretiyle belirlenir) [19][87]. **Çok turlu:** $z$'nin
$\Delta t$ eğrisi $z>0$'da salınır; her $(2\pi)^2$ aralığı bir tur ekler ve her tur için **iki**
çözüm vardır (kısa periyot / uzun periyot) [88]. Saf $z$-taraması sayısal olarak kırılgandır;
Izzo (2015) bunu Lancaster–Blanchard değişkeni $x$ ile tek-eğri probleme çevirip Householder
iterasyonlarıyla tek turda ~2, çok turda ~3 adımda çözer (13 hane doğruluk) [86].

**Uygulamalar:**
- **Fırlatma penceresi / porkchop:** $(t_{\rm kalkış},t_{\rm varış})$ ızgarasının her hücresinde
  Lambert çözülür; $C_3=v_\infty^2$ konturlanır. Mars için tipik süreler 200–300 gün [15][86].
- **Gezegenler arası transfer:** patched-conic; $v_\infty$ → Dünya'dan kaçış $\Delta v$; varışta
  yakalama [15].
- **Balistik yakalama / WSB:** Lambert çözümleri manifold "otoyol"una başlangıç tahmini olur;
  Ay'a 3–4 aylık, yakıtça ucuz yolların tasarımı §3.9 [89][90].
- **Aracın için en doğrudan kullanım:** state vektörü + hedef tarih → "gereken $\Delta v$";
  ayrıca çok turlu Lambert, "iki geçiş arasında kaç tur?" (14. notun tekrar-geçiş konusu) ile
  doğal bağlantılıdır.

**Bu notta doğrulanmış iki sınav:**
- Dünya→Mars 180° "Hohmann-benzeri", 258,9 gün: çözücü $v_1=32{,}731$, $v_2=21{,}477$ km/s
  verir; vis-viva ile birebir ($v_{\infty,\rm çıkış}=2{,}95$, varış $2{,}65$ km/s).
- 200 günlük hızlı transfer: $v_{\infty,\rm çıkış}=3{,}49$; 400 gün: 3,81 km/s.
- Hohmann testi: 179,5° ayrılmış iki nokta ile 5,291 saat: $v_{p,t}=\sqrt{\mu(2/r_1-1/a_t)}$
  birebir (10,066 km/s) — §10.4'teki kod.

### 4.7 Düşük itkili transferlere giriş

İtki ivmesi $a_T=F/m$ yerel çekime göre çok küçükse ($a_T/g\ll1$) yörünge "elips üzerinde
sıçrama" değil, **sürekli sarmal** olur. Bu rejim §5'te ayrıntılıdır: impuls manevralarının
$\Delta v$ bütçesi geçersizdir; gerçek maliyet $a_T$'nin integrasyonundan gelir.

---

## 5. Düşük itki: sarmal, Edelbaum, iyon itici, rejim sınırları

### 5.1 Rejim sınırları ve boyutsuz ölçütler

İki boyutsuz sayı rejimi belirler: $\epsilon_T\equiv a_T/g$ (itki ivmesi / yerel çekim) ve
yörünge başına hız kazancı $\delta v_{\rm orb}/v_c\approx2\pi\epsilon_T$ (09 notu §7–8). Tipik
sınıflar:

| Rejim | $\epsilon_T=a_T/g$ | Tur başına $\Delta v/v_c$ | Kaç tur sürer | Örnek |
|---|---|---|---|---|
| **İmpuls** | $>10^{-1}$ | $>0{,}5$ | $\ll1$ (yanma süresi $\ll T$) | kimyasal üst kademe, katı motor (§4) |
| **Sonlu yanma** | $10^{-2}$–$10^{-1}$ | $0{,}06$–$0{,}6$ | 1–10 | kimyasal transfer yanması, elektrikli iticide "tırmanma" |
| **Çok-turlu düşük itki** | $10^{-4}$–$10^{-2}$ | $10^{-3}$–$10^{-1}$ | 10–1000 | Hall itici, güneş elektrikli itki (SEP) |
| **Sarmal (quasi-dairesel)** | $<10^{-4}$ | $<10^{-3}$ | $>10^3$ | iyon itici, yelken ($\beta\sim10^{-2}$) |

Örnek: 09 notu §9.6'daki iyon itici $a_0=F/m_0=10^{-4}$ m/s², $g=8{,}68$ → $\epsilon_T=1{,}15\times10^{-5}$;
tur başına $\Delta v/v_c=2\pi\epsilon_T=7{,}2\times10^{-5}$ → 7,31 km/s'lik kaçış
$\approx1{,}1\times10^4$ turda (2,05 yıl) tamamlanır. **Sınır:** $\epsilon_T\sim10^{-3}$'ün
üstünde yörünge dışmerkezliği belirgin artar, "sarmal" varsayımı bozulur; $\epsilon_T\sim10^{-1}$
üstünde impuls yaklaşımı iyi çalışır (09 notu §7.2 tablosu: $a_0=1$ m/s²'de hata %9, $a_0=10$'da %0,1).

### 5.2 Sürekli teğetsel itkiyle sarmal yükselme/alçalma

Quasi-dairesel varsayım ($v\approx v_c=\sqrt{\mu/r}$, $\varepsilon=-\mu/(2r)$) ve teğetsel itki:
$\frac{d\varepsilon}{dt}=v_c a_T$ → $\frac{\mu}{2r^2}\frac{dr}{dt}=\sqrt{\frac{\mu}{r}}a_T$ →
$a_T\,dt=\frac{\sqrt\mu}{2r^{3/2}}dr$; integrasyon (09 notu §6.5):

$$
\boxed{\;\Delta v_{\rm spiral}=\sqrt{\mu}\left(\frac{1}{\sqrt{r_0}}-\frac{1}{\sqrt{r_f}}\right)=v_{c0}-v_{cf}\;}
$$

$r_f\to\infty$: $\Delta v\to v_{c0}$ (impulsun $\sqrt2-1=0{,}414$'ünün **2,414 katı**).
Sabit ivme $a$ için süre $t=v_{c0}/a$; sabit itki $F$'de $m_f=m_0e^{-\Delta v/v_e}$,
$t_b=(m_0-m_f)v_e/F$ (09 notu). Sayısal (400 km→GEO): $\Delta v=7{,}6686-3{,}0747=4{,}594$ km/s;
kaçışa 7,6686 km/s.

### 5.3 Edelbaum: eşzamanlı yarıçap + eğim değişimi

Düşük itkide eğim değişimi "yörünge düzlemini döndürmek" değil, **düğümlerde düzlem dışı itkiyi
dönüşümlü uygulamak**tır (yaw $\beta(t)$). Edelbaum (1961) dairesel yörüngeler arası minimum
$\Delta V$'yi kapalı formda buldu [82]; Kechichian (1997) modern reformülasyonu verdi [83]:

$$
\boxed{\;\Delta V=\sqrt{V_0^2+V_f^2-2V_0V_f\cos\!\left(\frac{\pi}{2}\Delta i\right)}\;}
$$

[84][85]. ($\Delta i$ radyan; $\Delta i>2$ rad'da $\min\{\Delta i,2\}$ alınır, o zaman
$\Delta V=V_0+V_f$ [85].) **Saf eğim** ($V_0=V_f=V$): $\Delta V=\frac{\pi}{2}V\Delta i$
[84] — impulsun $2V\sin(\Delta i/2)\approx V\Delta i$'sinden $\pi/2\approx1{,}57$ kat pahalı
(küçük açılarda). Sebep: düzlem dışı itki yalnız düğümlerde etkili olduğundan sabit yaw profiliyle
ortalama verim ~$\pi/2$ faktörü kadar düşer.

| 400 km → GEO | $\Delta V$ (km/s) |
|---|---|
| Edelbaum, $\Delta i=0$ | 4,594 (= spiral) |
| $\Delta i=5^\circ$ | 4,642 |
| $\Delta i=28{,}5^\circ$ | **5,898** |
| $\Delta i=50^\circ$ | 7,674 |
| (karşılaştırma) impuls, birleşik, $\Delta i=28{,}5^\circ$ | 4,196 (§4.4) |
| (karşılaştırma) saf eğim $\Delta i=28{,}5^\circ$ Edelbaum @LEO | 5,992 |

**Yorum:** Eğim değişimi düşük itkide **pahalıdır**; düşük itkili görevler genelde eğimi "zaten
doğru" olan fırlatma (ekvatora yakın) veya düşük $\Delta i$ seçerler. (SEP ile LEO→GEO
"birleşik" görevlerde toplam $\Delta v$ 5–6 km/s mertebesindedir; kimyasal Hohmann + düzlem
değişimi 4,2 km/s + kütle oranı avantajı nedeniyle SEP yine de tercih edilir: $I_{sp}$ 3–5 kat.)

### 5.4 İyon itici örneği (09 notu §9.6 ile birebir)

$m_0=1000$ kg, $F=0{,}1$ N, $I_{sp}=3000$ s ($v_e=29{,}42$ km/s), 400 km dairesel yörünge,
$a_0=10^{-4}$ m/s², $T/W_0=1{,}15\times10^{-5}$:

| Model | $\Delta v$ (km/s) | Süre | Yakıt (kg) |
|---|---|---|---|
| İmpuls (tek prograde, kaçış) | 3,1764 | anlık | 102,3 |
| Sarmal, sabit ivme $a_0$ | 7,6686 ($=v_c$) | 2,430 yıl | 229,5 |
| Sarmal, sabit itki, $\Delta v=v_c$ | 7,6686 | 2,139 yıl | 229,5 |
| **Tam sayısal (DOP853, teğetsel)** | **7,31** | **2,051 yıl** | **220,0** |

(MIT 16.522 tablosunun $\epsilon\sim10^{-5}$ satırı $\Delta v_{\rm esc}/v_c=0{,}9575$; bizim
0,953 — sabit itkide ivme %30 arttığı için daha düşük, 09 notu.) Kaynak verisi: 09 notu §9.6.

### 5.5 Düşük itkinin sınırları (özet)

1. **Güç/parlama:** güneş elektrikli itkide $F\propto1/r^2$; gölgede sıfır (güneş yelkeni,
   SEV, "eclipse" düzensizliği). Güneş'ten uzakta güç düşer (bu notta doğrulanmadı).
2. **Yönlendirme kaybı:** düzlem dışı/radyal bileşenler ortalama verimi düşürür; optimum yaw
   profili sabit değildir [83][84].
3. **Radyasyon kuşağı/Van Allen:** LEO'dan yavaş kalkışta uzun süre radyasyona maruz kalma.
4. **Oberth kaybı:** sarmalda $\Delta v$ 1,4–2,4 kat artar (§5.2); kurtarmak için itki
   periapsis civarında yoğunlaştırılır (çok periapsisli "thrust arc").
5. **Modellenmesi:** ortalama (averaged) element denklemleri; yarı-periyodik salınımlar
   $O(\epsilon_T)$ [84]. Araçta **$a_T$'yi bir durum değişkeni** olarak taşımak ve enerji
   eşiğini izlemek gerekir (09 notu §8.3).

---

## 6. Yerçekimi yardımı (gravity assist / swing-by)

### 6.1 Gezegen çerçevesinde hiperbol: $|\mathbf v_\infty|$ korunur, yön döner

Yaklaşma hızı $v_\infty$ (gezegene göre) ve periapsis $r_p$ verildiğinde hiperbolün dışmerkezliği

$$
\boxed{\;e=1+\frac{r_p v_\infty^2}{\mu_p},\qquad
\delta=2\arcsin\frac{1}{e}=2\arcsin\frac{1}{1+r_pv_\infty^2/\mu_p},\qquad
b=\frac{\mu_p}{v_\infty^2}\sqrt{e^2-1}\;}
$$

[36][57][60][61]. Burada $\mu_p=GM_p$ gezegenin parametresidir, $\delta$ **iki asimptot arasındaki**
dönme açısıdır; $\sin(\delta/2)=1/e$ [61]. Enerji gezegen çerçevesinde korunur: çıkar ve girerken
$|\mathbf v_\infty|$ aynıdır (yalnız yön değişir). Asimptotlar arası hız vektörü farkı

$$
|\Delta\mathbf v_\infty|=\left|\mathbf v_{\infty}^{+}-\mathbf v_{\infty}^{-}\right|=2v_\infty\sin\frac{\delta}{2}=\frac{2v_\infty}{e}
$$

[36][60]. Gezegene göre hız değişimi "bedava" değildir: yaklaşmak da uzaklaşmak da aynı $v_\infty$
ile olur; **heliosentrik** hız değişir.

### 6.2 Güneş çerçevesinde: $\Delta\vec v$, $\Delta\varepsilon=V_p\cdot\Delta\vec v_\infty$

$\mathbf V_p$ gezegenin güneş hızı (geçiş süresince sabit, patched-conic), $\mathbf u_\pm$ artık
hızlar: $\mathbf v_\pm=\mathbf V_p+\mathbf u_\pm$, $|\mathbf u_+|=|\mathbf u_-|=v_\infty$ [36][65]:

$$
\boxed{\;\Delta\varepsilon=\frac{|\mathbf v_+|^2-|\mathbf v_-|^2}{2}
=\mathbf V_p\cdot(\mathbf u_+-\mathbf u_-)=\mathbf V_p\cdot\Delta\mathbf v_\infty\;}
$$

[58][62]. Bu, "gerçek" enerji artışıdır; gezegenin kinetik enerjisi azalır (kütle oranı nedeniyle
ölçülemez; Voyager'da Jüpiter ~$10^{-24}$ km/s yavaşlar [60][64]). **Maksimum kazanç:**
$\Delta\mathbf v_\infty\parallel\mathbf V_p$ iken (cisim gezegenin **arkasından** geçer)

$$
\Delta\varepsilon_{\max}=V_p\,2v_\infty\sin\frac{\delta}{2}=V_p\frac{2v_\infty}{e},\qquad
\Delta v_{\rm helio,max}=\frac{2v_\infty}{e}
$$

[65][67]. Gezegenin **önünden** geçiş aynı büyüklükte **yavaşlatır** (MESSENGER, Parker; [7][8]).
Kazanç kaybı aynı hiperbolün iki yanıdır; "hangi taraf" hedeftir [62][64].

**Optimum $v_\infty$ (sabit $r_p$):** $\Delta v=2v_\infty/(1+r_pv_\infty^2/\mu_p)$
ifadesini $v_\infty$'ya göre türetirsek maksimum $v_\infty=\sqrt{\mu_p/r_p}$'de, $e=2$,
$\delta=60^\circ$ ve

$$
\boxed{\;\Delta v_{\max}=\sqrt{\mu_p/r_p}=v_c(r_p)\;}
$$

[60] (Venüs 250 km için 7,18 km/s [60]). Bu, "bir gezegenin verebileceği hız değişimi o
periapsisteki dairesel hızı geçemez" demektir. Ayrıca $\delta\le\pi$ (ancak $r_p\to0$); gerçek
sınır: gezegen yarıçapı + atmosfer. Tablo (bu notta):

| Cisim / $r_p$ | $\Delta v_{\max}=\sqrt{\mu_p/r_p}$ (km/s) |
|---|---|
| Dünya, 300 km irtifa | 7,73 |
| Venüs, 250 km | 7,18 |
| Mars, 300 km | 3,41 |
| Jüpiter, 1,1 $R_J$ | 40,1 |

**Örnek (Jüpiter, bu notta doğrulandı):** $v_\infty=5{,}78$ km/s, $r_p=10\,R_J$ →
$e=1{,}189$ → $\delta=114{,}6^\circ$ → $|\Delta\mathbf v_\infty|=9{,}73$ km/s;
$V_J=13{,}06$ km/s ile maksimum $\Delta\varepsilon=127$ km²/s². (NEXUS örneği: geliş 7,52 km/s →
farklı yönelimlerde 15,38 veya 17,14 km/s; $\Delta\varepsilon$ sırasıyla 90,1 ve 118,6 km²/s² [61].)

### 6.3 Görev örnekleri (sayılar)

| Görev | Yardımlar | Kazanç / not |
|---|---|---|
| **Voyager 1** | Jüpiter, Satürn | Jüpiter +16 km/s ($r_p\approx277\,500$ km) [63] |
| **Voyager 2** | J, S, U, N | +10, +5, +2, −2/−3 km/s [63][64] |
| **Cassini** | V, V, E, J (VVEJGA) | +3,7; +3,1; +4,1; +2,1 km/s; 6,7 yıl [9][10][63] |
| **New Horizons** | Jüpiter (2,3 milyon km) | +3,8 km/s; 2007-02-28 [63] |
| **Parker Solar Probe** | 7× Venüs (son 2024-11-06, 376 km) | **yavaşlatma**; perihelion 6,2 milyon km, ~700 000 km/saat (NASA: "430 000 mph") [7][67] |
| **MESSENGER** | E, V×2, M×3 | Merkür'e yavaşlama/yakalama [60] |
| **Galileo** | V, E×2 | Jüpiter'e gidiş [8] |
| **Ulysses** | J | Ekliptiğin dışına çıkış [64] |

**Parker'ın neden 7 Venüs geçişi:** Dünya'nın 29,8 km/s hızından 6,2 milyon km'lik periheliona
doğrudan inmek ~21 km/s $\Delta v$ ister (hesaplama [67]); bu kimyasal olarak mümkün değildir.
Venüs geçişi her seferinde hem **hız düşürür** hem de **perihelionu** düşürür (cisim önden geçer,
$\Delta\varepsilon<0$) [7][8].

### 6.4 Patched-conic hesabı ve sınırları

Prosedür: (i) güneş merkezli iki-cisim yayında cismi SOI'ye getir (Lambert/Kepler); (ii) SOI
içinde gezegen merkezli hiperbol çöz ($r_p$ seç, $\delta$); (iii) çıkış artık hızını döndür,
$\mathbf v_+=\mathbf V_p+\mathbf u_+$ ile güneş merkezli yeni yayı başlat [15][61][65][66].
Sınırlar: SOI sınırında yapılan "yapıştırma" hata $\sim r_{\rm SOI}/D$; gezegenin kütlesi ve
SOI tanımı sayıları %birkaç değiştirir; gerçek çözüm N-cisim entegrasyonu gerektirir
(SOI yarıçapı optimize edilerek hata azaltılabilir, 05 notu). **Bütçede dikkat:** yardım bir *itki*
değildir; rocket denklemine $\Delta v$ olarak **yazılmaz** [62].

### 6.5 "Yasak" dönüşler: yardımın sınırları (kısa)

- **Sınırsız dönüş yoktur:** $\delta<\pi$ ve $r_p\ge R_p$ → $\delta_{\max}=2\arcsin(1/(1+R_pv_\infty^2/\mu_p))$;
  Dünya için $v_\infty=9$ km/s'de $\delta_{\max}\approx50^\circ$, 5 km/s'de ~90° [61].
- **Sınırsız hız kazancı yoktur:** $|\Delta\mathbf v_\infty|\le2v_\infty$; heliosentrik hız
  en fazla $V_p+2v_\infty$ olur (ör. Jüpiter'in "önüne" $V_p-v_\infty$, arkasına $V_p+2v_\infty$).
- **Enerji kazancı "arter" değildir:** kazanç $\mathbf V_p\cdot\Delta\mathbf v_\infty$ işaretine
  bağlıdır; aynı geometride iki farklı yan aynı büyüklükte zıt işaret verir [62].
- **Yardım yakalamaz:** gezegen çerçevesinde enerji korunur; bir hiperbolü elipse çevirmek
  (yakalama) için **itki** ya da üçüncü cismin gelgiti gerekir. (Düşük enerjili transferlerde
  "geçici yakalama" manifold/üç-cisim etkisidir, tek geçişli bir swayb değil [90][91].)
- **Aynı gezegeni tekrar kullanmak:** rezonanslı yörüngeler (ör. Cassini'nin Titan'ları,
  Galileo'nun Ganymede'leri) aynı cismi düzinelerce kez kullanır; her biri ~100–800 m/s [60][64].

---

## 7. Manevra bütçesi: hangi $\Delta v$ ne kadar?

Bu bölüm §4–6'nın sayısal özetidir; §8 belirsizliklerin büyüklüğünü verir.

| Manevra (400 km başlangıç) | $\Delta v$ (km/s) | Not |
|---|---|---|
| Dairesel yükseltme 400→500 km (Hohmann) | 0,056 | 0,0280 + 0,0279; küçük yükseltme ucuz |
| Tek düzlem değişimi 1° | 0,1338 | 1° bile ~28 m/s düzeltme değerinde |
| LEO→GEO (Hohmann) | 3,854 | §4.2 |
| LEO→GEO + 28,5° (birleşik optimal) | 4,196 | §4.4 |
| LEO→GEO + 28,5° (düşük itki, Edelbaum) | 5,898 | §5.3 |
| LEO→ kaçış (impuls) | 3,176 | 09 notu §6.2 |
| LEO→ kaçış (sarmal, sürekli teğetsel) | 7,669 | §5.2 |
| LEO→ Ay yörüngesi (apoapsise kadar; Hohmann benzeri) | 3,082 | + 0,829 daireselleştirme = 3,911 |
| 10° phasing (aynı yörünge) | 0,146 | §4.5 |
| Yerçekimi yardımı (Jüpiter, $v_\infty=5{,}78$, $10R_J$) | 9,73 (vektör) | bedava; 127 km²/s² enerji [61] |

---

## 8. İhmal edilen etkiler ve büyüklük mertebeleri

Bu bölüm "hangi rejimde neyi ihmal edebilirim?" sorusunun cevabıdır. Her etki için **ivme**,
**mertebe**, **nerede önemli**, **ne zaman ihmal** ve **araçta durumu** verilir.

### 8.1 $J_2$ (basıklık)

Potansiyel: $V=-\frac{\mu}{r}\left[1-J_2\left(\frac{R_e}{r}\right)^2P_2(\sin\phi)\right]$,
$P_2(x)=\tfrac12(3x^2-1)$; ivme (07'de ayrıntılı):

$$
\mathbf a_{J_2}=-\frac32 J_2\mu R_e^2\,\frac{1}{r^5}
\begin{pmatrix}x(1-5z^2/r^2)\\ y(1-5z^2/r^2)\\ z(3-5z^2/r^2)\end{pmatrix}
$$

[22][55]. Mertebe (bu notta): 400 km ekvatorda $a_{J_2}=1{,}25\times10^{-2}$ m/s²
($1{,}4\times10^{-3}g$); GEO'da $8{,}3\times10^{-6}$ m/s² ($3{,}7\times10^{-5}g$). **Secular sonuç:**
düğüm presesyonu $\dot\Omega=-\tfrac32 nJ_2(R_e/p)^2\cos i$ (07 notu §; 400 km, 51,64° için
$-5{,}00^\circ$/gün, 07 notu) ve periapsis dönmesi. **Ne zaman ihmal:** kısa süreli (< 1 gün) LEO
hesaplarında bile **hayır** (bir turda ~0,02°'lik düğüm kayması birikimli); sadece "tam dönüşlü
bir tur" gösteriminde etkisi görülmez. Güneş–Dünya ölçeğinde $J_2$ yoktur; Dünya'nın kendi
çevresinde 07'de zaten modellenmiş.

**$J_3,J_4$ ve tesseral:** $J_3/J_2=2{,}34\times10^{-3}$, $J_4/J_2=1{,}50\times10^{-3}$
(bu notta; $J_3=-2{,}53\times10^{-6}$, $J_4=-1{,}62\times10^{-6}$ [71]); yani $J_3,J_4$
$J_2$'nin ~%0,2'si. Tesseral harmonikler (seyrek fonksiyonlar) yüzey altı kütle dağılımına
duyarlı: 400 km'de 41–70. derece terimler "günde onlarca metre" düzeyinde, 800 km'de birkaç
metre, 1200 km üstünde hiç [72]. **Ne zaman ihmal:** mühendislik düzeyinde (açı, periyot, $\Delta v$
bütçesi) $J_2$ yeter; **santimetre düzeyi yörünge belirleme** (GNSS, altimetre, yer gözlem)
tesseral+tide gerekir [68].

### 8.2 Üçüncü cisim gelgit ivmesi (Güneş/Ay)

$$
\mathbf a_{\rm tide}=-GM_3\left[\frac{\mathbf D+\mathbf r}{|\mathbf D+\mathbf r|^3}-\frac{\mathbf D}{D^3}\right]
\simeq \frac{GM_3}{D^3}\left[3(\hat{\mathbf D}\cdot\mathbf r)\hat{\mathbf D}-\mathbf r\right]
=\frac{2GM_3}{D^3}\mathbf r_\parallel-\frac{GM_3}{D^3}\mathbf r_\perp
$$

radyal (uzayan) katsayı $2$, dik (sıkıştıran) $-1$. Mertebe (bu notta; [13] ile uyumlu):

| $r$ | $a_{\rm tide,\odot}$ (m/s²) | $a_{\rm tide,Moon}$ (m/s²) | $g$ (m/s²) | Oran |
|---|---|---|---|---|
| 400 km | $5{,}37\times10^{-7}$ | $1{,}17\times10^{-6}$ | 8,676 | $6{,}2\times10^{-8}$ (Güneş), $1{,}3\times10^{-7}$ (Ay) |
| GEO | $3{,}34\times10^{-6}$ | $7{,}28\times10^{-6}$ | 0,224 | $1{,}5\times10^{-5}$, $3{,}2\times10^{-5}$ |
| 0,9 SOI (834 000 km) | $6{,}6\times10^{-5}$ | $1{,}4\times10^{-4}$ | $5{,}7\times10^{-4}$ | ~0,12 (Güneş), ~0,25 (Ay) |
| Ay yörüngesi (384 400 km) | $3{,}05\times10^{-5}$ | $6{,}64\times10^{-5}$ | — | Ay kendi alanı; Dünya modeli geçersiz |

(*Ay, Dünya çevresinde **merkezî** cisimdir; "Ay gelgiti" burada örnek olarak hesaplandı.)
[13] tablosu 500 km için Güneş $5{,}6\times10^{-7}$, Ay $1{,}2\times10^{-6}$; GEO için Güneş
$3{,}5\times10^{-6}$, Ay $7{,}3\times10^{-6}$ verir (birebir uyum) [13].

**Ne zaman ihmal:** LEO'da kısa süre için evet (oran $10^{-7}$); GEO'da SRP ve $J_2$ ile
karşılaştırılabilir (oran $10^{-5}$, 1 yılda birikimli); **Ay'a giden/gezegenler arası her
hesapta hayır** — zaten "kaçış" tanımı SOI/Hill kavramına dayanır (05 notu). Uzun süreli GEO
istasyon tutmada Ay ve Güneş birlikte 0,001–0,01 m/s²/gün mertebesinde sapma üretir.

### 8.3 Güneş radyasyon basıncı (SRP)

1 AU'da ışınım akısı $W=1361$ W/m²; momentum akısı $P_0=W/c=4{,}54\times10^{-6}$ N/m²
(literatürde 1366–1368 W/m² ile 4,56×10⁻⁶ yaygındır) [79][80][81].

$$
\boxed{\;a_{\rm SRP}=\nu\,\frac{W}{c}\,\frac{A}{m}\,\frac{1}{r_{\rm AU}^2}
=\nu\,P_0\,\frac{A}{m}\,\frac{1}{r_{\rm AU}^2},\qquad \nu=1+\eta\;}
$$

soğuran yüzey $\nu=1$, **tam yansıtan** $\nu=2$ (9,08×10⁻⁶ N/m²) [79]; $\eta\approx0{,}85$–0,9
ek olarak kullanılır [80].

| $A/m$ (m²/kg) | Soğuran $a$ (m/s²) | Yansıtan $a$ (m/s²) | Örnek cisim |
|---|---|---|---|
| 0,01 | $4{,}5\times10^{-8}$ | $9{,}1\times10^{-8}$ | tipik büyük uydu (10 m²/1000 kg) |
| 0,02 | $9{,}1\times10^{-8}$ | $1{,}8\times10^{-7}$ | orta uydu |
| 0,05 | $2{,}3\times10^{-7}$ | $4{,}5\times10^{-7}$ | hafif yapı |
| 1 | $4{,}5\times10^{-6}$ | $9{,}1\times10^{-6}$ | güneş yelkeni adayı |
| 20 | $9{,}1\times10^{-5}$ | $1{,}8\times10^{-4}$ | çok ince yelken |

[13][79][80]. **Duyarlılık A/m'dir**; yörünge yükseldikçe $a_{\rm SRP}/g\propto r^2$ büyür
(GEO'da $A/m=0{,}02$ için oran ~$4\times10^{-7}$ (yansıtıcıda iki katı); 400 km'de $1\times10^{-8}$). **Tutulma:**
Dünya gölgesinde SRP yoktur → GEO'da günde iki kez sıfıra düşen bir "kare dalga"; uzun süreli
etkisi rezonanslıdır. **Güneş yelkeni:** $\beta=a_{\rm SRP}/g_\odot=\sigma_*/\sigma$,
$\sigma_*=1{,}53\times10^{-3}$ kg/m² (1,53 g/m²) [80][81]; $\beta=0{,}05$ için
$\sigma\approx30$ g/m², $a_0\approx0{,}3$ mm/s² [80]. **Ne zaman ihmal:** LEO'da kütleli
cisimler için evet; GEO'da **hayır** (yılda km mertebesinde); yelken, künt, yüksek A/m
cisimlerde ve asteroit/Yarkovsky ölçeğinde **hayır** [79][81].

### 8.4 Atmosfer sürüklemesi (LEO)

$$
\mathbf a_D=-\frac12\rho(r)\,C_D\,\frac{A}{m}\,v_{\rm rel}\,\mathbf v_{\rm rel},
\qquad
\mathbf a_D\approx-\frac{\rho\,C_D A}{m}\,v^2\ \ (\text{hızın yönüne ters})
$$

[73] (metin: 08 notu). 400 km'de $\rho\approx3{,}7\times10^{-12}$ kg/m³ (orta güneş etkinliği) ve $v=7{,}67$ km/s:
$a_D=2{,}4\times10^{-4}\,(A/m)$ m/s² → $A/m=0{,}02$ için $4{,}8\times10^{-6}$ m/s²
($5{,}5\times10^{-7}g$) (bu notta). 500 km'de $6\times10^{-5}\,(A/m)$ [13] — $\rho$ iki kat
düşse bile sürükleme yarıya iner; **$\rho$ güneş lekesi döngüsüyle on kat değişebilir** [72][73].
GOCE (250 km): 1,1 m² kesitli 1070 kg uyduda ~0,012 N sürükleme [73]; 250 km'de ivme
~$8\times10^{-6}$ m/s² mertebesinde [73] — 400 km'dekinin 3 katı.

**Ne zaman ihmal:** 400 km'de ($A/m=0{,}02$) 1 turda $\Delta v_D\approx a_D T\approx0{,}027$ m/s
(küçük) ama bir günde ~0,4 m/s → yılda ~150 m/s; yarıçap kaybı $\dot r=-2a_Dr^2/\mu\approx-1{,}1\times10^{-6}$
m/s ≈ **0,1 km/gün** (bu notta). Yani 400 km'de sürükleme "yavaş" değildir: yıllık ömür için
reboost gerekir; 600 km üstünde ömür onlarca yıl; GEO'da tamamen yok. Yüksek A/m (küçük kübik
uydular, moloz) için 500 km'de bile yıllar değil aylar.

### 8.5 Gelgit kuvveti ve Roche limiti

Bir cismin (uydu, asteroit) kendi çekimine karşı dağılmaması için, merkezden $d$ uzaklıkta
merkezî cismin gelgit ivmesi kendi yüzey çekimini geçmemelidir. Katı cisim için:

$$
d_{\rm rigid}=R_M\left(\frac{2\rho_M}{\rho_m}\right)^{1/3},
\qquad
d_{\rm fluid}\approx2{,}44\,R_M\left(\frac{\rho_M}{\rho_m}\right)^{1/3}
$$

[42]. ($R_M,\rho_M$: merkezî cisim; $\rho_m$: uydu yoğunluğu.) Dünya–Ay ($\rho_m=\rho_{\rm Moon}=3344$
kg/m³): $d_{\rm rigid}\approx9\,490$ km, $d_{\rm fluid}\approx18\,400$ km (bu notta); Ay
384 400 km'de olduğundan güvenli. **Kayaç uydu için** ($\rho=3000$): 9 840 / 19 060 km.
**Jüpiter–Shoemaker–Levy 9:** Roche limiti içinden geçişte parçalanma (1992) — gözlemlenmiş örnek
[42]. **Bir cismin kendi içindeki gelgit:** $\Delta a\approx2GM_3 r_{\rm body}/D^3$; 1 km'lik
cisim için Ay etkisi $\approx2\times10^{-10}$ m/s² (bu notta) — ihmal edilebilir.

**Ne zaman ihmal:** gezegen uyduları/çarpışan cisimler hariç her yerde; "gezegen etrafında
atılan top" senaryosunda **her zaman** ihmal (parçalanma yok). Roche, **asteroit uyduları** ve
parçalanma senaryoları (10/12 notları) için anlamlıdır.

### 8.6 Genel görelilik düzeltmeleri

**Potansiyel derinliği:** $\epsilon_{\rm GR}=GM/(c^2r)$. Değerler (bu notta; Ashby'nin
$GM/(c^2a_1)=6{,}95349\times10^{-10}$ değeriyle uyumlu [69]):

| Yer | $GM/(c^2r)$ |
|---|---|
| Dünya yüzeyi | $6{,}95\times10^{-10}$ |
| 400 km | $6{,}54\times10^{-10}$ |
| GEO | $1{,}05\times10^{-10}$ |
| Güneş yüzeyi | $2{,}12\times10^{-6}$ |

$GM/c^2$: Dünya **4,435 mm**, Güneş **1477 m** — yani Schwarzschild yarıçapının yarısı [69][95].

**Yörünge perihelion dönmesi (1PN):**

$$
\boxed{\;\Delta\omega=\frac{6\pi GM}{c^2\,a(1-e^2)}\ \text{rad/orbit}\;}
$$

[74][95]. Merkür: $a=0{,}3871$ AU, $e=0{,}2056$ → $0{,}1035''$/tur × 415,2 tur/yüzyıl =
**42,98″/yüzyıl** (gözlenen artık ~43″) [74][95]. **Dünya uydusu (400 km dairesel):**
$1{,}23\times10^{-8}$ rad/tur $=2{,}5\times10^{-3}$″/tur → ~15 tur/gün → **~14″/yıl**
(bu notta hesaplandı; LAGEOS'ta ~3″/yıl mertebesi, bilinen "jeodezik presesyon" ölçümleriyle
tutarlı). **Yörünge mekaniği bütçesinde:** LEO'da bile yıllık 14″ — $J_2$'nin yanında
ihmal edilebilir (14″ ≈ 0,004°); **ama** GNSS/SLR (uydu lazer telemetrisi) düzeyinde
**hayır**.

**Saat etkileri (GPS örneği):** uyduda saat, yerel saatten **45 μs/gün** hızlı (kütleçekim
potansiyeli), **7 μs/gün** yavaş (özel görelilik) → net **38 μs/gün**; fırlatma öncesi
$4{,}4647\times10^{-10}$'luk kalıcı ofset uygulanır [69]. Yörünge dışmerkezliği nedeniyle
kalan periyodik terim $\Delta t_r=-\frac{2}{c^2}\mathbf r\cdot\mathbf v$ [70]. Ayrıca $J_2$'nin
saat üzerindeki hız terimi $4{,}4647\times10^{-10}$'daki düzeltmelerin bir parçasıdır [69].

**Araç için:** $\epsilon_{\rm GR}\sim10^{-10}\text{–}10^{-9}$; LEO'da kısa süreli gösterimde
**ihmal**; **yörünge elemanlarının uzun süreli (yıl) hesabında ve GPS-benzeri zaman senkronunda
eklenmeli** (basit post-Newton 1PN ivmesi: $\mathbf a_{\rm GR}=\frac{\mu}{c^2r^3}[(4\mu/r-v^2)\mathbf r+4(\mathbf r\cdot\mathbf v)\mathbf v]$
— bu notta test edilmedi, küçük bir ek).

### 8.7 Yarkovsky ve YORP (asteroitler)

**Yarkovsky:** güneş ışığını soğuran, dönen cisim akşam terminatöründe sıcak kalır ve ısısal
foton yayınıyla geri teper; **iletkesel (transverse) ivme** yarı-büyük ekseni kaydırır [76][78].
Ölçek: $da/dt\propto(\cos\gamma)/(\rho D)$; **1 km'lik cisimde $10^{-4}$–$10^{-3}$ AU/Myr**
(küçük NEO'lar) [76]. Bennu ($D\approx490$ m): $da/dt=-284{,}6\pm0{,}2$ m/yıl, ivme $\sim10^{-12}$
m/s², 20 yılda yüzlerce km'lik yörünge kayması [75][78]. Diurnal (dönme yönüne bağlı: prograde
artı, retrograde eksi) baskın; seasonal her zaman negatif [76].
**YORP:** aynı ışınımın **torku**; dönme hızı ve eksen eğikliğini milyonlarca yılda değiştirir
[76][77]; km ölçeğinde zayıftır ama yüzlerce metreye kadar örneklere ölçülmüştür.

**Ne zaman ihmal:** uydular ve gezegenler için **her zaman** (ivme $\sim10^{-12}$ m/s²);
**asteroit/gezengenek** dinamiğinde (12. not) birkaç milyon yıllık evrimde **hayır**. Araçta
$\Delta v_{\max}\sim10^{-7}$ m/s (Bennu'da 20 yıl) mertebesinde; "top" ölçeğinde $10^{-30}$.
**YORP**, kütlesiz asteroidin dönmesini değiştirdiğinden 12'deki dönme/kırılma sınırlarıyla
etkileşir (12. notun dönme/kırılma sınırları).

### 8.8 Diğer (kısaca)

- **Manyetik alan/plazma:** Dünya manyetosferi $B\sim3\times10^{-5}$ T (yüzey) → 10⁵ m/s hızda
  $\sim3$ V/m; nötr cisimde etki yok; **manyetik tork** (attitude) ve **elektrodinamik çekme**
  (uzun iletken tether, $I\times B$) mühendislik konusu [kaynak: bu notta doğrulanmadı].
- **Poynting–Robertson:** toz için SRP'nin hız bağımlı hâli ($\propto v/c$); mm/mikron boyutunda
  baskın; uydularda ihmal [76].
- **Güneş rüzgârı:** dinamik basınç $\sim$1–6 nPa (1 AU), SRP'nin $\sim10^{-4}$'ü (1–6 nPa); yelken için
  katkı ihmal (bu notta hesaplandı).
- **Albedo/termal:** yansıyan ışık ve Dünya'nın termal ışıması SRP'nin %10–30'u (yörünge düzlemi
  değişiminde); hassas GNSS yörünge çözümlerinde modellenir (bu notta mertebe tahmini).
- **GNSS'te göreli ölçek (mertebe sırası):** $J_2$ en büyük; Ay/Güneş bir mertebe küçük; SRP
  iki mertebe küçük [68].

### 8.9 Özet tablo: "hangi rejimde ne, ne zaman ihmal?"

| Etki | LEO 400 km | GEO | Ay transferi / SOI | 1 AU (Güneş) | Ne zaman ihmal edilir | Araçta |
|---|---|---|---|---|---|---|
| $J_2$ | $10^{-2}$ m/s² | $8\times10^{-6}$ | Dünya'nınki 4000 km'de | — | Kısa, 1 tur dışı? **hayır** | Var (07) |
| $J_3,J_4$ | $J_2$'nin $10^{-3}$'ü | $\sim10^{-8}$ | — | — | Mühendislik düzeyinde evet | Ops. |
| Tesseral (41–70°) | 10'lar m/gün | — | — | — | cm düzeyi orbit için hayır | Yok |
| Ay gelgiti | $10^{-6}$ | $7\times10^{-6}$ | $10^{-5}$ | — | LEO kısa evet; GEO/hayır | Ops. |
| Güneş gelgiti | $5\times10^{-7}$ | $3\times10^{-6}$ | $10^{-5}$ | $6\times10^{-7}$ (Dünya'nın) | LEO kısa evet; değilse hayır | Ops. |
| SRP | $10^{-7}$ | $10^{-7}$ (A/m=0,02) | $10^{-7}$ | $10^{-7}$ | LEO kısa evet | Önerilen |
| Sürükleme | $5\times10^{-6}$ | 0 | 0 | 0 | GEO ve üstü evet | Var (08) |
| Gelgit/Roche | 0 | 0 | 0 | 0 | Gezegen topu için her zaman | Yok |
| Görelilik | $6\times10^{-9}$ | $10^{-9}$ | $10^{-10}$ | $6\times10^{-10}g_\odot$ | Kısa gösterim evet | Ops. |
| Yarkovsky | 0 | 0 | 0 | — | Jeodezik uyduda evet | Yok |
| YORP | 0 | 0 | 0 | — | Asteroidde hayır | Yok |

---

## 9. Aracın kapsamı ve yol haritası

### 9.1 Neden saf 2-cisim "temel"?

- **Analitik**: Kepler çözümü kapalı form (01–04); enerji/açısal momentum integrali → doğrulama
  kapısı (11 notu §).
- **Parametrik**: gezegen $(R,M,g,\rho)$ ve fırlatma $(\mathbf r_0,\mathbf v_0)$ → yörünge
  elemanları hemen raporlanır.
- **Kalibrasyon**: her ek model, saf 2-cisim çözümüne **pertürbasyon** olarak bağlanır
  (ör. $J_2$ 07, sürükleme 08) → sayısal hata ayıklaması kolay.
- **Ölçek**: kullanıcı "gezengenek" (küçük, kullanıcı tanımlı) için 2-cisim zaten **yeterince
  doğru**; gerçek gezegenlerde opsiyonlar gerekir.

### 9.2 Önerilen sıra (maliyet/etki)

| Sıra | Modül | Neden bu sırada | Ek maliyet | Test |
|---|---|---|---|---|
| 0 | Saf 2-cisim + Kepler | temel | — | enerji, $h$, periyot (11) |
| 1 | Dönme (06) + $J_2$ (07) | var olan; "gerçek" gezegen | düşük | $\dot\Omega$ formülü, yay uzunluğu |
| 2 | **Sürükleme (08)** | var olan; LEO'da kritik | düşük | yükseklik kaybı tablosu |
| 3 | **İtki (09)** | var olan; kullanıcı senaryosu | orta | Tsiolkovsky, Oberth |
| 4 | **Manevra kütüphanesi (Hohmann, düzlem, fazlama, bi-elliptik)** | yeni; formül tabanlı, sayısal yok | düşük | §4 tablolarına karşı |
| 5 | **CR3BP modu ($L_1$–$L_5$, ZVC, halo iskeleti)** | yeni; ikinci ana model | orta | $\mu_R$, $C$ değerleri, Jacobi korunumu |
| 6 | **SRP** | yelken/yüksek A/m hikâyesi | düşük | $a_{\rm SRP}$ tablosu |
| 7 | **Lambert modülü** | planlama/geçiş aracı | orta (kök bulma) | Hohmann testi (§10.4) |
| 8 | **Düşük itki (sürekli teğetsel, sonra Edelbaum)** | 09'un sürekli moduna eklenir | orta | iyon örneği (09 notu §9.6) |
| 9 | **Görelilik (1PN + saat)** | son; hassasiyet | düşük | Merkür 43″ |
| 10 | **Yerçekimi yardımı modülü** | CR3BP veya patched-conic'e bağlanır | orta | §6.2 örneği (Jüpiter) |
| 11 | Yarkovsky/YORP (küçük cisim) | asteroid modu gerektirir | yüksek | Bennu 284 m/yıl |
| 12 | Tesseral/tide | sadece "bilimsel hassasiyet" modu | yüksek | GRACE/GOCE verisi |

**Kural:** Her yeni modül **anahtarla** açılmalı ve varsayılan **kapalı** olmalı; HUD'da
"model: 2-cisim" / "model: CR3BP" / "model: 2-cisim+J2+drag" gibi açıkça yazılmalı. 05'teki
"SOI bir fiziksel sınır değildir" dersi burada da geçerli: yeni modüller **rapor eşiği** değil,
**eşitliklerin kendisi**ni değiştirmeli.

### 9.3 CR3BP modu için veri modeli (öneri)

```yaml
model: cr3bp
primaries: "Earth-Moon"   # mu=0.0121506, a=384400 km, n=2.6617e-6 rad/s
frame: synodic           # x: m1->m2, z: açısal momentum, origin: barycenter
state: [x, y, z, vx, vy, vz]   # her biri boyutsuz (a, n*a)
outputs: [C, regions(C), L_distances, t_cross_L1, ...]
```

- Birim dönüşümü tek yerde ($a$, $n= \sqrt{G(m_1+m_2)/a^3}$) — 09'daki "$v_e$ km/s" hatasının
  CR3BP karşılığı "$\mu$ boyutsuz mu?" tuzağıdır.
- **Fiziksel zamana** çeviri: $t_{\rm fiz}=t_{\rm boyutsuz}/n$ (Dünya–Ay $n=2{,}6617\times10^{-6}$
  rad/s → bir tur 27,3 gün).
- **Jacobi korunumu her adımda** raporlanmalı (11'deki enerji testinin analoğu): $|C(t)-C(0)|/|C(0)|$.
- **ZVC çizimi** için $2\Omega=C$ eğrisi: (i) ızgara (1000×1000) → kontur, (ii) her $L_i$'deki
  $C_i$ işaretli; "boyun açılma" animasyonu §3.4 tablosuna göre.
- **Halo** için iskelet: Lyapunov'u başlat, Poincaré kesiti + katsayı; tam halo hesabı bu
  notun kapsamı dışında (diferansiyel düzeltme gerekir) [44][46].

### 9.4 Web/CAD önerileri

- **3B sahne:** yörünge izleri + Lagrange noktaları (5 küçük işaret) + yakınlıkta ZVC izi (düzlemde);
  "gezegen döner mi" 06'daki gibi ayrı.
- **Grafik: $\Delta v$ bütçesi** (manevra kartları): her manevra bir kart, üzerinde formül ve
  sayı; toplam $\Delta v$ → kütle oranı → yakıt.
- **Grafik: bi-elliptik vs Hohmann** eğrisi ($R$ yatay, $\Delta v/v_{c1}$ dikey, $R=11{,}94$ ve
  15,58 işaretli).
- **Grafik: $C$–bölge diyagramı** (GEO veya Dünya–Ay için).
- **Animasyon: zaman çizelgesi** — 4–6 haftalık düşük itki "sarmalı" 30 saniyeye sıkıştırılmalı.
- **Renk:** "SAF 2-CİSİM" varsayılan; her yeni etki açıldığında HUD'da **etki oranı** ($\epsilon$)
  ve rengi değişsin (yeşil < $10^{-4}$, sarı $10^{-4}$–$10^{-2}$, kırmızı > $10^{-2}$).
- **CAD tarafı (sculta/cad):** sadece "kütleçekim haritası" görselleştirmesi için değil;
  **Roche** ve **gelgit** sahnesi bir "parçalanan uydu" 3B senaryosu olarak yapılabilir
  (uydunun iki ucu arasındaki gelgit ivmesi vektör alanı). Ölçü: 12'deki $R$–$M$–$\rho$ presetleri.

### 9.5 Kapsam dışı bırakılacaklar (öneri)

- Tam CR3BP halo/quasi-halo **yörünge inşası** (diferansiyel düzeltme + çoklu turlar) → ayrı bir
  "ileri modül".
- Tesseral harmonikler ($>J_4$), tide, manyetosfer, yelkenin optik modeli ($\eta,\alpha$).
- Düşük itki için **optimal kontrol** (Q-law/Lyapunov) → sadece "sürekli teğetsel" + Edelbaum.
- Yarkovsky/YORP → sadece "asteroit" modunda bilgi notu.

---

## 10. Python notları

### 10.1 Lagrange noktaları (kök bulma)

```python
import numpy as np
from scipy.optimize import brentq

def lagrange_points(mu):
    """Boyutsuz CR3BP: m1 at (-mu,0), m2 at (1-mu,0)."""
    def f(x):
        return (x - (1-mu)*(x+mu)/abs(x+mu)**3
                  - mu*(x-1+mu)/abs(x-1+mu)**3)
    L1 = brentq(f, -mu + 1e-12, 1-mu - 1e-12)
    L2 = brentq(f, 1-mu + 1e-12, 2.0)
    L3 = brentq(f, -2.0, -mu - 1e-12)
    return L1, L2, L3

def Omega(x, y, mu):
    r1 = np.hypot(x+mu, y); r2 = np.hypot(x-1+mu, y)
    return 0.5*(x*x+y*y) + (1-mu)/r1 + mu/r2

# Saglama: (mu, a_km) -> beklenen degerler (bu not)
for name, mu, a in (("Sun-Earth", 3.00348959632e-6, 149597870.7),
                    ("Earth-Moon", 0.012150584, 384400.0)):
    L1, L2, L3 = lagrange_points(mu)
    print(name, (1-mu-L1)*a, (L2-(1-mu))*a, L3)
# Sun-Earth: 1.4916e6, 1.5015e6, -1.00000125
# Earth-Moon: 58019 km, 64515 km, -1.005063
# C = 2*Omega: L1..L3, L4 = 3 - mu + mu^2
```

**Beklenen testler:** Güneş–Dünya $L_1=0{,}990027$, $L_2=1{,}010034$; Dünya–Ay
$L_1=0{,}836915$, $L_2=1{,}155682$, $L_3=-1{,}005063$; $C_{L_4}=3{,}1883$ (Earth–Moon) — §3.5
tablosuna karşı. **Tuzak:** $|x+\mu|^3$ yerine $(x+\mu)^3$ yazmak $L_3$'ün işaretini bozar.

### 10.2 Jacobi korunumu + ZVC

```python
def cr3bp_rhs(t, s, mu):
    x, y, z, vx, vy, vz = s
    r1 = np.sqrt((x+mu)**2 + y*y + z*z)
    r2 = np.sqrt((x-1+mu)**2 + y*y + z*z)
    ax = 2*vy + x - (1-mu)*(x+mu)/r1**3 - mu*(x-1+mu)/r2**3
    ay = -2*vx + y - (1-mu)*y/r1**3 - mu*y/r2**3
    az = -(1-mu)*z/r1**3 - mu*z/r2**3
    return [vx, vy, vz, ax, ay, az]

def jacobi(s, mu):
    x, y, z, vx, vy, vz = s
    return 2*Omega(x, y, mu) - (vx**2 + vy**2 + vz**2)
```

- RK4/DOP853 ile bir halo-benzeri başlangıçtan entegre et; $|C(t)-C(0)|/C_0<10^{-8}$ (DOP853,
  `rtol=1e-12`).
- $L_4$ kararlılık testi: $\mu=0{,}01$ (kararlı, 27μ(1−μ)=0{,}267) ve $\mu=0{,}05$
  (kararsız, 27μ(1−μ)=1,28>1) → §3.6.

### 10.3 Hohmann / bi-elliptik / düzlem değişimi

```python
def hohmann(r1, r2, mu=398600.4418):
    a = 0.5*(r1+r2)
    v1, v2 = np.sqrt(mu/r1), np.sqrt(mu/r2)
    vp = np.sqrt(mu*(2/r1 - 1/a)); va = np.sqrt(mu*(2/r2 - 1/a))
    return dict(dv1=vp-v1, dv2=v2-va, dv=(vp-v1)+(v2-va),
                t_h= np.pi*np.sqrt(a**3/mu))

def bielliptic(R, B, mu=1.0, r1=1.0):
    """R=r2/r1, B=rb/r1; vc1 biriminde."""
    d1 = np.sqrt(2*B/(1+B)) - 1
    d2 = np.sqrt(2*R/(B*(B+R))) - np.sqrt(2/(B*(B+1)))
    d3 = np.sqrt(2*B/(R*(B+R))) - 1/np.sqrt(R)
    return d1+d2+d3

# hohmann(6778.137, 42164.0) -> dv1=2.3975, dv2=1.4565, dv=3.8540 km/s, t=5.291 h
# R=20, B=40 -> 0.525631 vs Hohmann 0.534731 ; R=11.938765 esik
```

**Beklenen testler:** §4.2 ve §4.3 tabloları; `bielliptic(20, 40)` 0,525631; `hohmann` eğrisinin
tepesi $R=15{,}5817$'de 0,53627.

### 10.4 Lambert (evrensel değişken) — çalışan iskelet

```python
import numpy as np
from scipy.optimize import brentq

def stumpff(z):
    if abs(z) < 1e-8:
        return 0.5 - z/24 + z*z/720, 1/6 - z/120 + z*z/5040
    if z > 0:
        s = np.sqrt(z)
        return (1-np.cos(s))/z, (s-np.sin(s))/s**3
    s = np.sqrt(-z)
    return (np.cosh(s)-1)/(-z), (np.sinh(s)-s)/s**3

def lambert(r1v, r2v, dt, mu, prograde=True):
    r1, r2 = np.linalg.norm(r1v), np.linalg.norm(r2v)
    c = np.arccos(np.clip(np.dot(r1v, r2v)/(r1*r2), -1, 1))
    cross = r1v[0]*r2v[1] - r1v[1]*r2v[0]
    if (prograde and cross < 0) or ((not prograde) and cross >= 0):
        c = 2*np.pi - c
    A = np.sin(c)*np.sqrt(r1*r2/(1-np.cos(c)))
    def tof(z):
        C, S = stumpff(z)
        y = r1 + r2 + A*(z*S - 1)/np.sqrt(C)
        if y < 0: return np.nan, y
        chi = np.sqrt(y/C)
        return (chi**3*S + A*np.sqrt(y))/np.sqrt(mu), y
    # z araligi [-4pi^2, 4pi^2] taranir; her isaret degisimi brentq ile koklenir
    zs = np.linspace(-4*np.pi**2 + 1e-6, 4*np.pi**2 - 1e-6, 2000)
    prev, roots = None, []
    for z in zs:
        t, _ = tof(z)
        if np.isnan(t): continue
        if prev is not None and (t-dt)*(prev[0]-dt) < 0:
            a, b = sorted((prev[1], z))
            roots.append(brentq(lambda zz: tof(zz)[0]-dt, a, b, xtol=1e-13))
        prev = (t, z)
    out = []
    for z in roots:
        _, y = tof(z)
        f, g = 1-y/r1, A*np.sqrt(y/mu)
        gdot = 1-y/r2
        out.append(dict(z=z, v1=(r2v - f*r1v)/g, v2=(gdot*r2v - r1v)/g))
    return out

# Test: 400 km -> GEO, 179.5 deg, dt = 5.291 h -> |v1|=10.066, |v2|=1.618 km/s
```

**Not:** Bu iskelet tek turlu/serbest dallar için doğrulanmıştır; **çok turlu** çözümler için
$z$ aralığı $(2\pi)^2$'lik dilimlere ayrılmalı ve her dilimde iki kök aranmalıdır [88]. Ayrıca
$z\approx z_{\min}$ (teğet) civarında eğri düz olduğundan tarama gürültülüdür; pratikte
Izzo'nun $x$-değişkeni ve Householder iterasyonu önerilir [86].

### 10.5 SRP, gelgit, $J_2$ karşılaştırması

```python
def srp_accel(A_over_m, W=1361.0, c=299792458.0, nu=1.0, r_au=1.0):
    return nu*(W/c)*A_over_m/r_au**2          # m/s^2

def tidal(mu3, D, r):
    return 2*mu3*r/D**3                        # m/s^2 (radyal)

def j2_accel(x, y, z, mu=398600.4418, Re=6378.137, J2=1.08262668e-3):
    r = np.sqrt(x*x+y*y+z*z); fac = -1.5*J2*mu*Re**2/r**5
    return np.array([fac*x*(1-5*z*z/r**2),
                     fac*y*(1-5*z*z/r**2),
                     fac*z*(3-5*z*z/r**2)])    # km/s^2

# 400 km, A/m=0.02: a_SRP = 9.1e-8 m/s^2
# 400 km: a_tide(Moon) = 1.17e-6, a_tide(Sun) = 5.37e-7 m/s^2
# 400 km, ekvator: |a_J2| = 1.25e-2 m/s^2 --> a_J2/a_tide_Moon ~ 1e4
```

**Kontrol tablosu (bu not):** $a_{J_2}(400\text{ km})=1{,}248\times10^{-2}$; $a_{\rm tide,Moon}=1{,}170\times10^{-6}$;
$a_{\rm tide,\odot}=5{,}374\times10^{-7}$; $a_{\rm SRP}(A/m=0{,}02)=9{,}08\times10^{-8}$;
oranlar §2 tablosu ile birebir.

### 10.6 Yerçekimi yardımı ve düşük itki (iki satır)

```python
def flyby(vinf, rp, mu_p):
    e = 1 + rp*vinf**2/mu_p
    delta = 2*np.arcsin(1/e)                  # rad
    dv_inf = 2*vinf*np.sin(delta/2)            # = 2*vinf/e
    return e, delta, dv_inf

# Jupiter: mu=126686534 km^3/s^2, rp=10*71492 km, vinf=5.78 -> e=1.1885, delta=114.57 deg, dv=9.73 km/s
# max dv at fixed rp: vinf=sqrt(mu/rp) -> dv_max=sqrt(mu/rp)

def edelbaum(V0, Vf, di_rad):
    return np.sqrt(V0**2 + Vf**2 - 2*V0*Vf*np.cos(0.5*np.pi*min(di_rad, 2.0)))
```

**Beklenen:** §5.3 tablosu (4,594 / 5,898 km/s); §6.2 örneği (9,73 km/s; $e=1{,}189$).

### 10.7 Test listesi (birim test)

| Test | Beklenen |
|---|---|
| `lagrange_points(3.0034896e-6)` | $L_1$ 1,4916×10⁶ km, $L_2$ 1,5015×10⁶ km |
| `lagrange_points(0.012150584)` | 58 019 / 64 515 km; $C_{L_4}=3{,}1883$ |
| `hohmann(6778.137, 42164)` | 3,8540 km/s; 5,291 h |
| `hohmann(6678.137, 42164)` | 3,8926 km/s; 5,275 h |
| `bielliptic(11.938765, 1e6)` | ≈ Hohmann (0,53409) |
| `lambert(180°'ye yakın, dt=t_H)` | $|v_1|=10{,}066$, $|v_2|=1{,}618$ |
| `srp_accel(0.02)` | 9,08×10⁻⁸ m/s² |
| `tidal(4902.8, 384400, 6778)` | 1,17×10⁻⁶ m/s² |
| `flyby(5.78, 714920, 126686534)` | $\delta=114{,}57^\circ$, 9,73 km/s |
| `edelbaum(7.6686, 3.0747, rad(28.5))` | 5,898 km/s |
| GPS saat ofseti | $4{,}4647\times10^{-10}$ → 38,6 μs/gün |

---

## 11. Sayısal örnekler — derli toplu tablo

| Konu | Girdi | Sonuç |
|---|---|---|
| Güneş–Dünya Hill | $\mu=3{,}0035\times10^{-6}$, $a=149{,}598\times10^6$ km | $r_H=1{,}4966\times10^6$ km |
| Güneş–Dünya $L_1$ / $L_2$ | aynı | 1,4916 / 1,5015 $\times10^6$ km |
| Dünya–Ay $L_1$ / $L_2$ / $L_3$ | $\mu=0{,}0121506$, $a=384\,400$ km | 58 019 / 64 515 km; $x=-1{,}005063$ |
| Dünya–Ay $C_{L_1}\dots C_{L_4}$ | aynı | 3,1883 / 3,1722 / 3,0121 / 2,9880 |
| $L_4$ kararlılık sınırı | $\mu_R$ | 0,0385209 |
| Hohmann 400→GEO | $\mu_\oplus$ | 2,3975+1,4565=3,8540 km/s, 5,291 h |
| Hohmann tepe noktası | $R$ | 15,5817 (0,53627 $v_{c1}$) |
| Bi-elliptik eşik | $R$ | 11,938765 |
| Düzlem değişimi 1° @400 km | $v=7{,}6686$ | 133,8 m/s |
| LEO 28,5°→GEO birleşik | $\mu_\oplus$ | 4,196 km/s (optimal $s=0{,}078$) |
| Edelbaum 400 km→GEO, 28,5° | $V_0,V_f$ | 5,898 km/s |
| Phasing 10° @400 km | — | 0,146 km/s |
| İyon itici 400 km→kaçış | 0,1 N, 1000 kg, $I_{sp}=3000$ s | 7,31 km/s, 2,051 yıl, 220 kg |
| Jüpiter flyby | $v_\infty=5{,}78$, $10R_J$ | $\delta=114{,}57^\circ$, 9,73 km/s; $\Delta\varepsilon_{\max}=127$ km²/s² |
| Flyby tavanı | Venüs 250 km | 7,18 km/s |
| $J_2$ @400 km | ekvator | 1,25×10⁻² m/s² |
| SRP @1 AU, $A/m=0{,}02$ | $W=1361$ | 9,1×10⁻⁸ m/s² (soğuran) |
| Ay gelgiti @400 km | — | 1,17×10⁻⁶ m/s² |
| GR Merkür | $a,e$ | 42,98″/yüzyıl |
| GR Dünya uydusu 400 km | $a$ | 2,5×10⁻³″/tur (~14″/yıl) |
| GPS saat | — | 38 μs/gün hızlı |
| Yarkovsky Bennu | $D\approx490$ m | −284,6 m/yıl |
| Roche (Dünya-Ay) | $\rho_m=3344$ | 9 490 km (katı) / 18 400 km (akışkan) |

---

## 12. Tuzaklar, doğrulanamayanlar ve açık noktalar

1. **$\mu$ iki anlamda** — CR3BP'de boyutsuz oran, diğer her yerde $GM$. Koddaki değişken adı
   ayrılmalı (`mu_mass`, `mu_dimless`).
2. **$C$ tanımı işaret farkı:** bazı kaynak $C=2\Omega-v^2$ [31], bazıları "Jacobi sabiti"
   olarak $C_J=-2H$; sayısal karşılaştırmada $+C$ → $-C$ dönüşümü yapılmalı.
3. **"1,5 milyon km"** Dünya'nın mı Dünya+Ay'ın mı $\mu$'su? (§3.5 uyarısı) — fark 6 000 km.
4. **Hohmann "$R<11{,}94$ her zaman en iyi"** [56] yalnız *iki impulslu* ve *süre serbest*
   varsayımıyla; üçüncü bir impuls eklemek $R>11{,}94$'te kazandırır. Bu, "Hohmann her yerde
   en iyidir" ifadesinin sınırıdır.
5. **$15{,}58$ iki ayrı yerde:** (i) Hohmann $\Delta v$'nin **tepesi**; (ii) bi-elliptiğin
   **her** $r_b$ için kazandığı eşik. Aynı sayı, farklı iki anlam (matematiksel olarak bağlantılı:
   $dg/dR=0$).
6. **Bi-elliptik + düzlem değişimi eşikleri:** 38,94° (üçlü, optimal sonlu apoapsis) vs 48,94°
   (sonsuz limit, tek impuls karşılaştırması) [53][58]; hangisinin karşılaştırıldığı yazılmalı.
7. **Edelbaum "$\pi/2$" faktörü:** impuls düzlem değişiminin $2\sin(\Delta i/2)\approx\Delta i$
   yaklaşımıyla karıştırılmamalı; düşük itkide ortalama verim $\pi/2$'de 1/1,57 = 0,64'e iner.
8. **SRP'de $1+\eta$ ile "$\nu$"** karışıklığı: yansıtıcılık $\nu=1+\eta$ (eta=0 soğuran, 1 tam
   yansıtan); literatürdeki "4,56×10⁻⁶" soğuran, "9,12×10⁻⁶" yansıtandır.
9. **"SRP bir kuvvet değil, bir basınçtır"**: ivme $A/m$ ile çarpılır; aynı basınç ($P_0=4{,}5\times10^{-6}$ N/m²),
   $A/m=10$ m²/kg olan 1 kg'lık bir yelkende $4{,}5\times10^{-5}$ m/s², $A/m=0{,}02$ olan 1000 kg'lık
   uyduda $9\times10^{-8}$ m/s² üretir — 500 kat fark.
10. **Görelilik "her yerde ihmal" değil:** LEO'da yıllık 14″ ($J_2$'nin yanında küçük ama SLR'de
    ölçülür); GPS'te 38 μs/gün = günde 11,4 km ışık yolu demektir; düzeltilmezse konum saniyede
    ~0,13 m kayar. Mutlaka düzeltilmeli [69].
11. **Yarkovsky işareti:** prograde dönme dışa, retrograde içe; seasonal her zaman içe [76].
    "Yarkovsky" ile "YORP" karıştırılmamalı (biri yörünge, biri dönme).
12. **Manifold "otoyol" ≠ "bedava":** düşük enerjili transferlerin süresi uzundur ve geometri
    (dolunay, düğüm) hassastır; sayısal örnekler BiCircular/eph içinde 34 m/s düzeltme görür [91].
13. **Bu notta doğrulanamayanlar:** (a) $L_1,L_2$ için "zaman sabiti 23 gün" ve "150 yıl"
    Wikipedia'nın Cornish'e atfettiği değerlerdir [41], birincil makaleyi okumadım; (b) SOHO
    istasyon tutma "50 cm/s/yıl" bir konferans bildirimi değeridir [45]; (c) LEO'daki GR
    presesyonun "14″/yıl" değeri bu notta formülden hesaplandı, literatürdeki LAGEOS
    ölçümleriyle birebir karşılaştırılmadı; (d) "manyetik tork/elektrodinamik tether" satırı
    kaynak okumadan mertebe tahminidir; (e) istasyon tutma maliyetleri (SOHO ~50 cm/s/yıl, JWST 42 gün)
    göreve/yörüngeye özgüdür, genel sabit değildir.
14. **Kaynaklardaki yuvarlama:** kaynaklarda $\Delta v$ 3,85/3,89/3,93 km/s (300 vs 400 km farkı);
    "1,5 milyon km"; "6 ay" vs "168 gün" (JWST); Truva sayısı (MPC: 15 819 bilinen [11]; Lucy
    makalesi hedefleri [14]; "> 1 milyon" tahmini [41]). Hepsini bir tabloda "kaynak değeri vs hesap"
    diye ayırmak iyi olur (yapıldı: §11).

---

## 13. Kaynaklar (erişim: 2026-12-27)

**NASA / ESA / ajans**
[1] NASA Science, *Webb's Orbit at Sun-Earth Lagrange Point 2 (L2)* — https://science.nasa.gov/asset/webb/webbs-orbit-at-sun-earth-lagrange-point-2-l2/
[2] NASA Science, *Orbit* (James Webb) — https://science.nasa.gov/mission/webb/orbit/
[3] STScI, *JWST Orbit* (JWST User Documentation) — https://jwst-docs.stsci.edu/jwst-observatory-characteristics/jwst-orbit
[4] ESA Science & Technology, *JWST: Orbit / Navigation* — https://sci.esa.int/web/jwst/-/33217-orbit-navigation
[5] NASA SOHO, *An Uninterrupted View of the Sun* — https://soho.nascom.nasa.gov/about/orbit.html
[6] Stanford SOLAR Center, *Ask a Solar Physicist: How is SOHO Orbit Location (L1) Calculated?* — https://solar-center.stanford.edu/FAQ/QL1.html
[7] NASA Science, *Parker Solar Probe* — https://science.nasa.gov/mission/parker-solar-probe/
[8] NASA Science, *Basics of Spaceflight: A Gravity Assist Primer* — https://science.nasa.gov/learn/basics-of-space-flight/primer/
[9] NASA Science, *Gravity Assists* (Cassini) — https://science.nasa.gov/mission/cassini/gravity-assists/
[10] NASA Science, *Interplanetary Trajectory* (Cassini VVEJGA) — https://science.nasa.gov/resource/interplanetary-trajectory/
[11] Minor Planet Center, *Trojan Minor Planets* — https://www.minorplanetcenter.net/iau/lists/Trojans.html
[12] NASA/JPL, *NASA's WISE Finds Earth's First Trojan Asteroid* (2011) — https://www.jpl.nasa.gov/news/nasas-wise-finds-earths-first-trojan-asteroid/
[13] *A new approach to modelling space weather impact on the aerodynamic drag of LEO objects*, J. Space Weather Space Clim. (2026), Table 1 (Stark et al. 2011'den) — https://www.swsc-journal.org/articles/swsc/full_html/2026/01/swsc250083/T1.html
[14] H. F. Levison et al., *NASA's Lucy Mission to Trojan Asteroids*, Space Science Reviews (2025) — https://pmc.ncbi.nlm.nih.gov/articles/PMC12226690/
[15] NASA, *Trajectory Browser User Guide* — https://trajbrowser.arc.nasa.gov/user_guide.php

**Kitaplar**
[16] C. D. Murray & S. F. Dermott, *Solar System Dynamics*, Cambridge Univ. Press (1999) — https://doi.org/10.1017/cbo9781139174817
[17] D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı (2013) — https://microcosmpress.com/publishing/fundamentals-of-astrodynamics-and-applications-fourth-edition/
[18] H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı (2020) — https://www.educate.elsevier.com/book/details/9780128240250
[19] R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, Dover (1971), ISBN 978-0-486-60061-1 (basılı; doğrudan okunmadı)
[20] V. G. Szebehely, *Theory of Orbits: The Restricted Problem of Three Bodies*, Academic Press (1967) — https://shop.elsevier.com/books/theory-of-orbit/szebehely/978-0-12-395732-0
[21] W. S. Koon, M. W. Lo, J. E. Marsden, S. D. Ross, *Dynamical Systems, the Three-Body Problem and Space Mission Design* (2022) — https://ross.aoe.vt.edu/books/Ross_3BodyProblem_Book_2022.pdf
[22] O. Montenbruck & E. Gill, *Satellite Orbits: Models, Methods and Applications* (2000) — https://doi.org/10.1007/978-3-642-58351-3

**Ders notları / referans sayfaları**
[23] A. Tommei (Univ. Pisa), *The Circular Restricted Three-Body Problem* — https://people.unipi.it/tommei/wp-content/uploads/sites/124/2021/08/3body.pdf
[24] R. Fitzpatrick (UT Austin), *The Three-Body Problem* — https://farside.ph.utexas.edu/teaching/336k/lectures/node118.html
[25] R. Fitzpatrick, *Stability of Lagrange Points* — https://farside.ph.utexas.edu/teaching/celestial/Celestialhtml/node86.html
[26] MIT OCW 16.346 Astrodynamics, *Lecture 25: The Restricted Problem of Three Bodies* — https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/resources/lec_25/
[27] MIT OCW 16.346, *Lecture 26: The Clohessy-Wiltshire Equations of Relative Motion* — https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/e4f0632a9f1c98f7e9b25492e1a30eb1_lec_26.pdf
[28] D. Ghate (MDO Lab), *The Circular Restricted Three-Body Problem* — https://devendra-ghate.github.io/courses/sfm/sfm-slides/cr3bp.html
[29] D. Ghate (MDO Lab), *The Bi-elliptic Transfer* — https://devendra-ghate.github.io/courses/sfm/sfm-slides/bielliptic-transfer.html
[30] D. Ghate (MDO Lab), *Phasing* — https://devendra-ghate.github.io/courses/sfm/sfm-slides/phasing.html
[31] M. Montilla (Univ. de Sevilla), *The Circular Restricted Three-Body Problem: Equilibria, Linearization, and Zero-Velocity Curves* — https://rodas.us.es/rodas/file/599dd950-20ca-42b3-bf8e-4344fb18dbb7/1/3BP_Full_Course_Montilla.pdf
[32] C. Ormel (Univ. Amsterdam), *Lecture 10: The 2 and 3 body problems* — https://staff.fnwi.uva.nl/c.w.ormel/Teaching/Lecture10-expanded.pdf
[33] Univ. Maryland (A320), *Restricted three-body problem* notları — https://pages.astro.umd.edu/~jpha/A320_3body.pdf
[34] MIT OCW 16.07, *Lecture 18: Exploring the Neighborhood: The Restricted Three-Body Problem* — https://ocw.mit.edu/courses/16-07-dynamics-fall-2009/841521e447f7e8ef98d92c4a9755eef2_MIT16_07F09_Lec18.pdf
[35] Brahe documentation, *LEO to GEO Hohmann Transfer* — https://docs.brahe.space/latest/examples/geo_hohmann_transfer.html
[36] PolyU AAE Virtual Lab, *Gravity Assists* — https://www.polyu.edu.hk/aae/AAEVirtualLab/modules/interplanetary-transfers/gravity-assist.html
[37] PolyU AAE Virtual Lab, *Catching Up* (phasing) — https://www.polyu.edu.hk/aae/AAEVirtualLab/modules/orbital-manoeuvres/phasing.html
[38] B. Weber, *Orbital Mechanics & Astrodynamics — Phasing Maneuvers* — https://orbital-mechanics.space/orbital-maneuvers/phasing-maneuvers/
[39] Wikipedia, *Orbit phasing* — https://en.wikipedia.org/wiki/Orbit_phasing
[40] Wikipedia, *Halo orbit* — https://en.wikipedia.org/wiki/Halo_orbit
[41] Wikipedia, *Lagrange point* — https://en.wikipedia.org/wiki/Lagrange_point
[42] Wikipedia, *Roche limit* — https://en.wikipedia.org/wiki/Roche_limit
[43] Wikipedia, *Clohessy–Wiltshire equations* — https://en.wikipedia.org/wiki/Clohessy%E2%80%93Wiltshire_equations
[44] A. Farrés et al., *Geometrical Analysis of Station-Keeping Strategies About Libration Point Orbits*, NASA NTRS (2022) — https://ntrs.nasa.gov/api/citations/20220005226/downloads/AFarres_2022_JGCD.pdf
[45] Scholarpedia, *Space Manifold dynamics* — http://www.scholarpedia.org/article/Space_Manifold_dynamics
[46] *Libration point orbits: A brief journey through fundamental dynamics and applications*, Acta Astronautica (2026) — https://doi.org/10.1016/j.actaastro.2026.05.016
[47] L. Benacchio, *Stability of L4 and L5 in the restricted planar three-body problem* (tesi, Univ. Padova) — https://www.math.unipd.it/~fasso/did/tesi/Tesi%20Benacchio.pdf
[48] B. Sicardy, *Stability of the triangular Lagrange points beyond Gascheau's value*, Celest. Mech. Dyn. Astron. (2010) — https://lesia.obspm.fr/perso/bruno-sicardy/biblio/biblio/Sicardy_Gascheau_CelMec10.pdf
[49] *The stability of the triangular libration points for the plane circular restricted three-body problem with light pressure*, arXiv:1212.2179 — https://arxiv.org/abs/1212.2179
[50] *The invasion of a free-floating planet and the number asymmetry of Jupiter Trojans*, A&A (2023) — https://www.aanda.org/articles/aa/full_html/2023/06/aa46223-23/aa46223-23.html
[51] *Rendez-vous with massive interstellar objects, as triggers of destabilization*, MNRAS 528 (2024) — https://academic.oup.com/mnras/article/528/4/6411/7604616
[52] *Interaction of free-floating planets with a star-planet pair*, arXiv:1201.1385 — https://ar5iv.labs.arxiv.org/html/1201.1385
[53] *Impulsive Transfer* (kitap bölümü, Wiley 2024) — https://doi.org/10.1002/9781394293827.ch6
[54] Attractor docs, *Hohmann, bi-elliptic and plane-change transfers* — https://attractor.joystik.dev/docs/hohmann-transfers
[55] Attractor docs, *J2 and the oblate Earth* — https://attractor.joystik.dev/docs/j2-perturbations
[56] Atlas of Engineering, *Bi-Elliptic Transfers and the Radius-Ratio Threshold* — https://atlasofengineering.com/aerospace-engineering/bi-elliptic-transfers-and-the-radius-ratio-threshold/
[57] *Going too far in order to arrive cheaply*, Astronomy & Celestial Mechanics — https://www.astronomy-celestial-mechanics.com/essays/going-too-far-in-order-to-arrive-cheaply/
[58] *Flying further away in order to turn*, Astronomy & Celestial Mechanics — https://www.astronomy-celestial-mechanics.com/essays/flying-further-away-in-order-to-turn/
[59] Orb3e, *Impulsive transfers* — https://orb3e.erikevenson.net/impulsive.html
[60] Space Stack Exchange, *Venus gravity assist (and aerobraking) — how much delta-V?* — https://space.stackexchange.com/questions/32408/venus-gravity-assist-and-aerobraking-how-much-delta-v-can-it-add
[61] NEXUS EDU, *Gravity Assists (Patched)* — https://getnexusedu.com/course/orbital-mechanics/10/gravity-assists-patched
[62] Atlas of Engineering, *Gravity Assists and Frame-Dependent Energy* — https://atlasofengineering.com/aerospace-engineering/gravity-assists-and-frame-dependent-energy/
[63] M. Franc, *The Gravitational Assist*, WDS'11 Proceedings — https://physics.mff.cuni.cz/wds/proc/pdf11/WDS11_309_f12_Franc.pdf
[64] The Planetary Society, *Gravity assist* (D. Shortt, 2013) — https://www.planetary.org/articles/20130926-gravity-assist
[65] A. Nanjangud, *Hyperbolic Orbits and Interplanetary Trajectories* (Lecture 8) — https://www.angadhn.com/SpacecraftDynamics/orbital-mechanics/Lecture8/Lecture8.html
[66] MAIA, *Patched Conics* — https://www.maia.ub.es/dsg/wsem/documents/PatchedConics.pdf
[67] Orbit Codex, *Gravity Assists: Voyager to Parker Solar Probe* — https://orbitcodex.com/knowledge-base/gravity-assists
[68] ESA Navipedia, *Perturbed Motion* — https://gssc.esa.int/navipedia/index.php/Perturbed_Motion
[69] N. Ashby & R. A. Nelson, *The global positioning system, relativity, and extraterrestrial navigation*, IAU Symp. 261 (2010) — https://adsabs.harvard.edu/pdf/2010IAUS..261...22A
[70] GPS.gov, *Computing GPS Satellite Velocity and Acceleration from the Broadcast Navigation Message* (2019) — https://archive.gps.gov/technical/icwg/meetings/2019/09/GPS-SV-velocity-and-acceleration.pdf
[71] KnownX MPT, *Gravity* (üçüncü cisim, J2..J4) — https://knowncorp.com/docs/knownx-mpt/propagation/gravity/
[72] SatKit, *Force Model* (Montenbruck & Gill tabanlı mertebe tablosu) — https://satkit.dev/guide/forces/
[73] TU Delft AE2104, *Orbital Mechanics — Slides 8* (pertürbasyon tablosu) — https://ocw.tudelft.nl/wp-content/uploads/AE2104-Orbital-Mechanics-Slides_8.pdf
[74] M. J. W. Hall, *Simple precession calculation for Mercury: a linearization approach*, Am. J. Phys. 90, 857 (2022) — https://doi.org/10.1119/5.0098846
[75] S. R. Chesley et al., *Orbit and bulk density of the OSIRIS-REx target Asteroid (101955) Bennu*, Icarus (2014) — https://echo.jpl.nasa.gov/asteroids/chesley_etal_2014_Bennu.pdf
[76] D. Vokrouhlický & W. F. Bottke, *The Yarkovsky and YORP Effects*, Annu. Rev. Earth Planet. Sci. (2006) — https://doi.org/10.1146/annurev.earth.34.031405.125154
[77] D. Vokrouhlický et al., *The Yarkovsky and YORP Effects*, arXiv:1502.01249 (2015) — https://arxiv.org/abs/1502.01249
[78] *Direct Detections of the Yarkovsky Effect: Status and Outlook*, IAU Symp. (2015) — https://doi.org/10.1017/S1743921315008790
[79] C. R. McInnes, *Solar sailing: mission applications and engineering challenges*, Phil. Trans. R. Soc. A (2003) — https://doi.org/10.1098/rsta.2003.1280
[80] A. Farrés, *Contribution to the Dynamics of a Solar Sail* (PhD thesis) — http://www.maia.ub.es/~ari/webfiles/PhD-Thesis-afarres.pdf
[81] C. R. McInnes, *Solar sails* (kitap bölümü, 2026) — https://doi.org/10.1017/9781009700429.011
[82] T. N. Edelbaum, *Propulsion Requirements for Controllable Satellites*, ARS Journal 31 (1961) — https://doi.org/10.2514/8.5723
[83] J. A. Kechichian, *Reformulation of Edelbaum's Low-Thrust Transfer Problem Using Optimal Control Theory*, JGCD 20 (1997) — https://doi.org/10.2514/2.4145
[84] M. Di Carlo & M. Vasile, *Analytical solutions for low-thrust orbit transfers*, Celest. Mech. Dyn. Astron. (2021) — https://link.springer.com/article/10.1007/s10569-021-10033-9
[85] *Orbital Depot Location Optimization for Satellite Constellation Servicing with Low-Thrust Transfers*, J. Spacecraft and Rockets (2025) — https://arc.aiaa.org/doi/10.2514/1.A36386
[86] D. Izzo, *Revisiting Lambert's problem*, Celest. Mech. Dyn. Astron. 121, 1 (2015) — https://doi.org/10.1007/s10569-014-9587-y ; arXiv:1403.2705 — https://arxiv.org/abs/1403.2705
[87] NASA NTRS, *A Unified Form of Lambert's Equations* (1969) — https://ntrs.nasa.gov/api/citations/19690027552/downloads/19690027552.pdf
[88] *A universal approach for solving the multi-revolution Lambert's problem*, Celest. Mech. Dyn. Astron. (2025) — https://link.springer.com/article/10.1007/s10569-025-10251-5
[89] E. Belbruno & J. Miller, *Sun-perturbed Earth-to-Moon transfers with ballistic capture*, JGCD 16 (1993) — https://doi.org/10.2514/3.21079
[90] W. S. Koon, M. W. Lo, J. E. Marsden, S. D. Ross, *Low Energy Transfer to the Moon*, Celest. Mech. Dyn. Astron. 81 (2001) — https://link.springer.com/article/10.1023/A:1013359120468
[91] W. S. Koon, M. W. Lo, J. E. Marsden, S. D. Ross, *Shoot the Moon*, AAS 00-166 — https://www.cds.caltech.edu/~koon/papers/shootthemoon_5-12-00.pdf
[92] NASA NTRS (1991), *A method for the construction of a lunar transfer trajectory using ballistic capture* — https://ntrs.nasa.gov/citations/19930033911
[93] *The Dynamics of Planetary Ejection*, arXiv:2608.00173 — https://arxiv.org/html/2608.00173v2
[95] *Einstein's perihelion formula and its generalization*, arXiv:2504.13222 — https://arxiv.org/html/2504.13222
[94] ESA, *Herschel: Spacecraft orbit and operation* (OT1) — http://herschel.esac.esa.int/Docs/Herschel_OT1/html.bak/ch02s02.html

---

## 14. Bu nottan çıkan "altın değerler" (hızlı referans)

| Nicelik | Değer |
|---|---|
| Dünya–Ay $\mu$ | 0,0121506 |
| Güneş–Dünya $\mu$ | 3,0035×10⁻⁶ (Dünya); 3,0404×10⁻⁶ (Dünya+Ay) |
| Güneş–Dünya $L_1,L_2$ | 1,4916 / 1,5015 ×10⁶ km ($a=149{,}598$ milyon km) |
| Güneş–Dünya Hill | 1,4966×10⁶ km |
| Dünya–Ay $L_1,L_2,L_3$ | 58 019 / 64 515 km; $x=-1{,}005063$ |
| $C$ (D–Ay) $L_1..L_4$ | 3,1883 / 3,1722 / 3,0121 / 2,9880 |
| $\mu_R$ (Gascheau–Routh) | 0,0385209 (≈1/25,96) |
| $L_4$ marjinal $2{:}1,3{:}1$ | $\mu=0{,}02429$, $0{,}01352$ |
| Kararsızlık zaman ölçeği $L_1,L_2$ (S–D) | ~23 gün |
| Halo büyüme/tur | ~1500 |
| Hohmann 400→GEO | 3,8540 km/s, 5,291 h |
| Hohmann tepe | $R=15{,}5817$ |
| Bi-elliptik eşik | $R=11{,}938765$ |
| Düzlem değişimi 1°/400 km | 133,8 m/s |
| LEO 28,5°→GEO birleşik | 4,196 km/s |
| Edelbaum 400 km→GEO, 28,5° | 5,898 km/s |
| Düzlem değişimi 1° @GEO ($v=3{,}075$ km/s) | 53,7 m/s |
| $J_2$ @400 km | 1,25×10⁻² m/s² (1,4×10⁻³g) |
| $P_0$ @1 AU | 4,54×10⁻⁶ N/m² (1361 W/m²) |
| Ay/Güneş gelgiti @400 km | 1,17×10⁻⁶ / 5,37×10⁻⁷ m/s² |
| GR $GM/(c^2R_\oplus)$ | 6,95×10⁻¹⁰ |
| Merkür GR | 42,98″/yüzyıl |
| GPS | 38 μs/gün |
| $\beta$ için $\sigma_*$ | 1,53 g/m² |
| Bennu Yarkovsky | −284,6 m/yıl |
| Roche (Dünya, Ay yoğunluğu) | 18 400 km (akışkan) |
| En büyük flyby $\Delta v$ | $\sqrt{\mu_p/r_p}$; Venüs 250 km: 7,18 km/s |
