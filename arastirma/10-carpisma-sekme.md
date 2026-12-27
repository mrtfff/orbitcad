---
title: "10 — Yüzey Çarpışması, Sekme (Bounce) ve Temas Modeli"
date: 2026-12-27
tags: [arastirma, orbita, carpisma, sekme, restitution, surtunme, spin, impuls, olay-tespiti]
status: tamam
kaynak_tarama: "web araması + doğrudan sayfa/PDF okuma (2026-12-27)"
---

# 10 — Yüzey Çarpışması, Sekme (Bounce) ve Temas Modeli

> **Kapsam.** Küresel veya basık (oblate) dönen bir gezegenin katı yüzeyine çarpan küçük bir topun
> (yarıçap $r_b$, kütle $m$, eylemsizlik momenti $I$) **temas geometrisi**, **impuls tabanlı çarpışma
> çözümü**, **normal restitüsyon ve Coulomb sürtünmesi**, **spin**, **sekme sonrası yeni yörünge** ve
> **sayısal olay tespiti**. Sabit (dönmeyen) yüzey ile dönen yüzey ayrı ayrı ele alınır; oblate yüzeyde
> yüzey normali ve ekvator şişkinliği ayrıntılanır.
>
> **Bağımlı notlar.** `02` (iki-cisim denklemi), `03` (Kepler/anomaliler), `04` (fırlatma), `06`
> (dönen gezegen/Jacobi), `07` (basıklık/$J_2$), `08` (atmosfer), `09` (itki), `11` (sayısal yöntemler).
> **Erişim tarihi:** 2026-12-27; tüm URL'ler bu tarihte okundu. Numaralar `[n]` kaynakçadadır.

---

## 0. Bir bakışta

- **Temas koşulu (küre):** top merkezi $\mathbf r$ için $g(\mathbf r)=|\mathbf r|-(R+r_b)=0$. Noktasal top
  ($r_b=0$) için $g=|\mathbf r|-R$; çarpışma yüzeyi çarpmadan önce $g>0$, çarpma anında $g=0$ ve
  $g$'nin türevi $v_n=\mathbf v\cdot\mathbf n<0$'dır [32].
- **Oblate gezegen:** yüzey $F=x^2/a_e^2+y^2/a_e^2+z^2/c_p^2=1$ (elipsoid); dış normal
  $\mathbf n=\nabla F/|\nabla F|$'dir ve kutup/ekvator dışında radyal değildir. Dünya'da 45° enlemde
  normal radyalden yalnızca $\approx0.192^\circ$ sapar; ama 7.9 km/s'lik bir yörünge için bu, normal hızda
  $\sim26$ m/s'lik bir terim demektir [3].
- **Temas noktası hızı:** topun temas noktası $\mathbf v_c=\mathbf v-r_b\,\boldsymbol\omega\times\mathbf n$;
  yüzeyin hızı $\mathbf u=\boldsymbol\Omega\times\mathbf r_s$; bağıl temas hızı
  $\mathbf w=\mathbf v_c-\mathbf u$. Normal bileşen $w_n=v_n=\mathbf v\cdot\mathbf n$ (spin ve $\mathbf u$
  teğetsel olduğundan normal bileşene katkı vermez) [28][32].
- **Normal impuls (birim kütle):** $J_n=-(1+e_n)v_n^-=(1+e_n)|v_n^-|$; $v_n^+=-e_nv_n^-$.
  $e_n=1$ tam elastik, $e_n=0$ tamamen plastik (sekme yok) [1][36][38].
- **Normal enerji kaybı:** $D_n=\tfrac12(1-e_n^2)(v_n^-)^2$ (birim kütle).
  $e_n=0$'da tüm normal kinetik enerji, $e_n=1$'de hiçbiri kaybolmaz [38][39].
- **Coulomb sürtünmesi:** $\lvert\mathbf J_t\rvert\le\mu J_n$; kayarken
  $\mathbf J_t=-\mu J_n\,\mathbf w_t/|\mathbf w_t|$, stick (kayma sıfırlanacak) ise
  $\mathbf J_t=\mathbf J_t^*$. Spinsiz noktasal modelde $\mathbf J_t^*=-\mathbf w_t$; gerçek topta
  eylemsizlik nedeniyle $\mathbf J_t^*=-\mathbf w_t/K_t$, $K_t=1+1/\alpha$, $\alpha=I/(mr_b^2)$ [28][32][47].
- **Katı küre için** $\alpha=2/5\Rightarrow K_t=7/2$: kaymayı durdurmak için gereken teğetsel impuls
  $-\tfrac27\mathbf w_t$'dir. Kayma koşulu $\tan\theta\ge\tfrac72\mu(1+e_n)$ ( $\theta$ normalden
  ölçülür); stick ise $\mathbf w_t^+=0$ ve top yuvarlanarak ayrılır [28][32].
- **Enerji muhasebesi:** sabit yüzeyde $\Delta T=-D_n-D_t\le0$. Dönen yüzeyde
  $\Delta T=\mathbf u\cdot\mathbf J_t-D_n-D_t$; $\mathbf u\cdot\mathbf J_t$ gezegenin dönme
  enerjisinden gelir. Dönen çerçevede $E_{\rm rot}=E-\Omega L_z$ asla artmaz (Jacobi benzeri) [2].
- **Sekme sonrası:** aynı konum, yeni hız $\mathbf v^+=\mathbf v^-+J_n\mathbf n+\mathbf J_t$; yeni yörünge
  elemanları $a,e,r_p,r_a$ yeniden hesaplanır. Katı küre üzerinde $e_n>0$ ise $v_r^+>0$ olduğundan yeni
  yörüngenin periapsisi **geride ve yüzeyin altındadır**; top mutlaka yeniden yüzeye düşer. Yalnızca
  $e_n=0$ ( $v_r^+=0$) ve $v_t^+\ge v_c(R_c)$ ise yüzeye teğet bir yörünge mümkündür (§6.1).
- **Düz zemin yaklaşımı:** $h'=e_n^2H$; ardışık sekmelerde $h_n=He_n^{2n}$. Toplam süre (ilk düşüş
  dahil) $T=\sqrt{2H/g}\,(1+e_n)/(1-e_n)$; $e_n<1$ için sonsuz sekme **sonlu** sürede tamamlanır
  (Zeno) [29][30][31][49].
- **Dünya dönen yüzey örneği:** ekvatorda $u=\Omega a_e=465.10$ m/s. Atmosfersiz, inertial çerçevede
  durgun bırakılan $v_n=-10$ m/s'lik top $e_n=0.65,\mu=0.5$ ile doğuya $8.25$ m/s hız, $-187.5$ rad/s
  spin kazanır; toplam kinetik enerjisi $+90.2$ J/kg artar. Yüzey $3837$ J/kg iş yapar; bunun
  $3747$ J/kg'ı sürtünmede ısıya gider (§9.4).
- **Sayısal doğrulama:** $h_0=100$ km, $v_0=7.0$ km/s yatay fırlatma için analitik Kepler çarpışma
  zamanı $321.324362172$ s, DOP853 olay tespiti $321.324362171$ s (fark $<10^{-9}$ s); çarpma hızı
  $7.1368$ km/s, normal $0.6192$ km/s, yüzey normaliyle açı $4.977^\circ$ (§9.3).

---

## 1. Semboller, varsayımlar, referans sabitler

**Tablo 1.** Semboller (SI birimleri; sayısal örneklerde km, km/s, dk da kullanılır).

| Sembol | Anlam |
|---|---|
| $\mu=GM$ | Gezegenin kütle çekim parametresi [m³/s²] |
| $R$ | Küresel model yarıçapı (Dünya için ortalama 6371 km) |
| $a_e,\ c_p$ | Oblate model ekvator ve kutup yarıçapları (WGS84) |
| $\boldsymbol\Omega=\Omega\hat{\mathbf z}$ | Gezegenin açısal hız vektörü ($\Omega=7.2921150\times10^{-5}$ rad/s) |
| $r_b$ | Topun yarıçapı (futbol ~0.11 m, tenis ~0.033 m) |
| $m,\ I=\alpha mr_b^2$ | Topun kütlesi, eylemsizlik momenti; $\alpha=2/5$ katı küre, $2/3$ ince kabuk |
| $\mathbf r,\ \mathbf v$ | Top merkezinin inertial konum ve hızı |
| $\boldsymbol\omega$ | Topun inertial çerçevede açısal hızı |
| $\mathbf r_s$ | Temas noktasının gezegen yüzeyindeki konumu |
| $\mathbf n$ | Yüzeyin dışa birim normali ($\hat{\mathbf r}$ küre için; $\nabla F/\lvert\nabla F\rvert$ oblate için) |
| $\mathbf v_c$ | Topun temas noktasının hızı |
| $\mathbf u$ | Yüzeyin temas noktasındaki hızı, $\mathbf u=\boldsymbol\Omega\times\mathbf r_s$ |
| $\mathbf w=\mathbf v_c-\mathbf u$ | Bağıl temas hızı; $w_n=\mathbf w\cdot\mathbf n=v_n$; $\mathbf w_t=\mathbf w-w_n\mathbf n$ |
| $v_n,\ v_t$ | Normal ve teğetsel hız bileşenleri (içe doğru $v_n<0$) |
| $R_c=R+r_b$ | Küresel modelde top merkezinin temas yarıçapı |
| $e_n$ | Normal restitüsyon katsayısı ($0\le e_n\le1$) |
| $\mu$ (sürtünme) | Coulomb sürtünme katsayısı; kayma için $\mu_s$ veya $\mu_k$ |
| $J_n,\ \mathbf J_t$ | Birim kütle başına normal ve teğetsel impuls [m/s] |
| $K_t=1+1/\alpha$ | Teğetsel etkin ters kütle çarpanı (katı küre için $7/2$) |
| $\beta$ | Teğetsel restitüsyon ($w_t^+=-\beta w_t$; $\beta=0$ stick, $1$ tam geri dönüş) |
| $D_n,\ D_t$ | Birim kütle başına geri dönüşsüz enerji kaybı [J/kg] |
| $\theta$ | Çarpma açısı; aksi söylenmedikçe **normalden** ölçülür ($\tan\theta=\lvert w_t\rvert/\lvert v_n\rvert$) |
| $\varphi$ | Jeosentrik enlem (ekvatordan) |
| $E_{\rm rot}=E-\Omega L_z$ | Dönen çerçevedeki enerji (eksenel simetrik potansiyel için Jacobi benzeri) |

**Varsayımlar.**

1. Gezegen katı, hareketsiz şekilli (küre veya oblate elipsoid), kütlesi topa göre çok büyük; geri
   tepme ve gezegen merkezinin ivmesi ihmal edilir. Gerekirse $M+m$ ve indirgenmiş kütle kullanılır;
   bu notta $m/M\ll1$ alınır.
2. Çarpışma **anlık** (süre $\to0$), top ve yüzey **rijit**, temas noktasal; temas kuvveti impulsif.
   Topun şekli küresel ve değişmez; dönme ekseni değişebilir (küresel simetrik $I$).
3. Normal yönde Newton restitüsyon yasası, teğetsel yönde Coulomb kısıtı geçerli; $e_n$ ve $\mu$
   çarpışma boyunca sabit. Gerçekte ikisi de hız, sıcaklık, nem, basınç ve açıya bağlıdır
   [11][12][13][14][15][19][20][42].
4. Atmosfer, itki ve $J_2$ bu notun çekirdek modelinde yoktur; §7'de etkileşimleri niteliksel ve
   sayısal olarak ele alınır.
5. Yüzey dönüşü eksenel simetrik olduğundan temas koşulu ($g$, $F$) inertial çerçevede zamandan
   bağımsızdır; yalnızca yüzey hızı $\mathbf u$ dönmeden gelir. Triaksiyal veya şekilleri değişen
   cisimlerde $g(t,\mathbf r)$ yazılmalıdır.

**Referans sabitler (aksi belirtilmedikçe bu notun hesaplarında kullanılan).**

- Dünya küresel modeli: $\mu=398\,600.4418$ km³/s², $R=6371.0$ km, $\mu/R^2=9.820$ m/s².
- WGS84 elipsoidi: $a_e=6378.137$ km, $c_p=6356.752314$ km, $1/f=298.257223563$ [3];
  ekvator-kutup farkı $21.384686$ km.
- Dönme: $\Omega=7.2921150\times10^{-5}$ rad/s; ekvator yüzey hızı $\Omega a_e=465.10$ m/s
  (kaynaklarda ~465 m/s) [4].
- Futbol topu: $r_b=0.110$ m, $m=0.43$ kg (FIFA $410$–$450$ g); tenis topu: $r_b=0.0335$ m,
  $m=0.057$ kg; masa tenisi topu: $r_b=0.020$ m, $m=2.7$ g [1][5][8].
- Düz zemin testleri: $g=9.81$ m/s².

> **Not.** Bu nottaki "hesap" etiketli tüm sayılar yukarıdaki sabitlerle kapalı formüllerden
> çıkarılmıştır; kaynaklardan alınan deneysel aralıklar ilgili tabloda ayrıca belirtilmiştir.

---

## 2. Çarpışma tespiti

### 2.1 Noktasal top, sonlu yarıçap ve yasak bölge

Küresel gezegen için top merkezinin yüzeye uzaklığı $|\mathbf r|-R$'dir. Top bir katı küre ise
merkez, yüzeyin $r_b$ kadar dışında kalmalıdır:

$$g(\mathbf r)=|\mathbf r|-(R+r_b)=|\mathbf r|-R_c\ge0. \tag{2.1}$$

- **Noktasal top** ($r_b=0$): $g=|\mathbf r|-R$. "Yüzey yarıçapı" $R$'dir.
- **Sonlu top**: $R_c=R+r_b$. Topun yüzeyi sıyırması merkez yarıçapı $R_c$'de olur; çarpışma anı
  $g=0$'dır.
- **İçeri girme (penetrasyon):** $g<0$ topun yüzeyin altına gömüldüğü anlamına gelir. Sayısal
  çözümde olay tespiti $g=0$'da yapılmalı; entegratör adımı yüzeyi aşıp $g<0$'a geçse bile kök
  bulunup top yüzeye geri yansıtılmalıdır (§2.5).
- **Yarıçapı ihmal etmenin hatası:** kritik yörünge periapsisi $r_b$ kadar kayar (Dünya'da 0.11 m,
  $R$'ye göre $1.7\times10^{-8}$); sıradan çarpmalarda zaman/hız hatası ihmal edilebilir, fakat
  periapsisi yüzeye 0.1 m mertebesinde yaklaşan bir yörüngede "çarpar / çarpmaz" kararı değişebilir.
  Ayrıca oblate yüzeyde normal radyal olmadığından, top merkezinin yüzeyden normal yönünde
  $r_b$ kadar dışarıda olması gerekir; bu, konumda $r_b$ mertebesinde ama normal yönünde
  $\mathcal O(r_b\delta)$ kadar fark yaratır (§2.3).

### 2.2 Küresel gezegen: yörünge kesişimi, çarpma hızı ve açısı

Topun çarpışmadan önceki durumu $(\mathbf r_0,\mathbf v_0)$ olsun. Küresel, merkezi çekimde özgül
enerji ve açısal momentum

$$\varepsilon=\frac{v_0^2}{2}-\frac{\mu}{r_0},\qquad
h=|\mathbf r_0\times\mathbf v_0|=r_0v_0\cos\gamma_0, \tag{2.2}$$

ile korunur ($\gamma_0$: yerel yataydan yukarı uçuş yolu açısı). $r( \nu )=p/(1+e\cos\nu)$,
$p=h^2/\mu$; periapsis $r_p=p/(1+e)$ (not 03). Topun merkezi $R_c$'ye değmeden geçemez. Dışarıdan
($r_0>R_c$) başlayan yörünge için:

- $r_p>R_c$: çarpma yok (tam tur veya kaçış).
- $r_p=R_c$: **teğet/sıyırma (grazing)**; yörünge yüzeye bir noktada değer, $v_n=0$, normal impuls
  doğal olarak sıfırdır.
- $r_p<R_c$: iki kesişim vardır; ilki **giriş** (inbound) çarpışmasıdır. Çarpma anındaki gerçek
  anomali $\nu_c$:

$$\cos\nu_c=\frac{p/R_c-1}{e},\qquad \nu_c<0\ \text{(giriş dalı)},\qquad
v_n^-=\frac{\mu}{h}e\sin\nu_c<0. \tag{2.3}$$

Çarpma hızı ve bileşenleri enerji ve $h$ korunumundan, yörünge elemanlarına gerek kalmadan da
bulunur:

$$v_c^2=v_0^2+2\mu\!\left(\frac1{R_c}-\frac1{r_0}\right),\qquad
v_t^-=\frac{h}{R_c},\qquad
v_n^-=-\sqrt{v_c^2-(v_t^-)^2}, \tag{2.4}$$

$$\sin\theta_{\rm down}=\frac{|v_n^-|}{v_c}=\frac{\sqrt{v_c^2-(h/R_c)^2}}{v_c},
\qquad \tan\theta_{\rm down}=\frac{|v_n^-|}{v_t^-}. \tag{2.5}$$

Bu formüller, yörünge entegrasyonundan bağımsız bir **kontrol** sağlar: sayısal olay çözümü
$(\mathbf r_c,\mathbf v_c)$ bu $v_c,v_t^-,v_n^-$ değerlerine, enerji ve $h$ korunumuna kadar
uymalıdır.

**Teğete yakın (grazing) çarpmalarda normal hız.** Etkin potansiyel
$U_{\rm eff}(r)=h^2/(2r^2)-\mu/r$'dir. Periapsis civarında $r=r_p+\Delta r$ için
$U_{\rm eff}''(r_p)=\mu(1+3e)/r_p^3$ ve

$$|v_n|\simeq\sqrt{\frac{\mu(1+3e)}{r_p^3}}\;\Delta r
\qquad(\Delta r=R_c-r_p\ll R_c). \tag{2.6}$$

Dünya yüzeyi için ön çarpan $\sqrt{\mu/R^3}=\sqrt{g/R}\approx1.24\times10^{-3}$ s⁻¹'dir: periapsisi
yüzeyin 1 km altında olan dairesel benzeri bir yörünge yüzeye $\sim1.24$ m/s normal hızla çarpar.
Bu nedenle sıyırmalar doğal olarak **küçük normal impuls** üretir; $J_n\simeq(1+e_n)|v_n|$ ve
sürtünme de $J_n$ ile sınırlı olduğundan sıyırma çarpmaları yörüngeyi pek değiştirmez.

### 2.3 Oblate (basık) elipsoid: yüzey, normal ve ekvator şişkinliği

Dönme ekseni $\hat{\mathbf z}$ olan oblate elipsoid

$$F(x,y,z)=\frac{x^2+y^2}{a_e^2}+\frac{z^2}{c_p^2}-1=0,\qquad a_e>c_p, \tag{2.7}$$

ile tanımlanır. Jeosentrik enlem $\varphi$ için yüzeyin merkezden radyal uzaklığı

$$\varrho_s(\varphi)=\left[\frac{\cos^2\varphi}{a_e^2}
+\frac{\sin^2\varphi}{c_p^2}\right]^{-1/2}. \tag{2.8}$$

Dış normal gradyandan:

$$\nabla F=2\left(\frac{x}{a_e^2},\frac{y}{a_e^2},\frac{z}{c_p^2}\right),\qquad
\mathbf n=\frac{\nabla F}{|\nabla F|}
=\frac{(x/a_e^2,\ y/a_e^2,\ z/c_p^2)}
{\sqrt{(x^2+y^2)/a_e^4+z^2/c_p^4}}. \tag{2.9}$$

Yüzey noktası $\mathbf r_s=(\varrho_s\cos\varphi\cos\lambda,\varrho_s\cos\varphi\sin\lambda,
\varrho_s\sin\varphi)$ ise normalin jeodetik enlemi $\varphi_n$,

$$\tan\varphi_n=\frac{a_e^2}{c_p^2}\tan\varphi \quad\Longrightarrow\quad
\varphi_n-\varphi\ \text{pole doğru},\quad
\delta\simeq f\sin2\varphi\ \text{(rad)},\quad f=1-\frac{c_p}{a_e}, \tag{2.10}$$

olur. Dünya için $f=1/298.257223563$: en büyük sapma $\delta_{\max}\approx0.00335$ rad $=0.192^\circ$
(45° jeosentrik enlemde); normal radyalden **kutba doğru** döner. Ayrıca
$\mathbf n\cdot\mathbf u=0$'dır, çünkü $\mathbf u=\boldsymbol\Omega\times\mathbf r_s$ azimutaldir
ve $\mathbf n$ meridyen düzlemindedir.

**Tablo 2.** WGS84 oblate yüzeyinde jeosentrik enleme göre radyal yarıçap, yüzey hızı ve normal
sapması [3][4] (bu notun hesabı; $\Omega a_e=465.10$ m/s).

| $\varphi$ (jeosentrik) | $\varrho_s$ (km) | $u=\Omega\varrho_s\cos\varphi$ (m/s) | Normal-radyal sapma $\lvert\delta\rvert$ |
|---:|---:|---:|---:|
| 0° (ekvator) | 6378.137 | 465.10 | 0° |
| 15° | 6376.698 | 449.15 | 0.0965° |
| 30° | 6372.771 | 402.45 | 0.1669° |
| 45° | 6367.418 | 328.32 | 0.1924° |
| 60° | 6362.078 | 231.97 | 0.1664° |
| 75° | 6358.178 | 120.00 | 0.0959° |
| 90° (kutup) | 6356.752 | 0 | 0° |

Oblate yüzeyde top yarıçapı için **tam** temas koşulu, yüzey noktası $\mathbf r_s$'nin
$\min_{\mathbf r_s:F=0}|\mathbf r-\mathbf r_s|=r_b$ olmasıdır (Lagrange çarpanları ile çözülür:
$\mathbf r-\mathbf r_s=\lambda\nabla F(\mathbf r_s)$). Top yarıçapı gezegen yarıçapından çok küçük
olduğundan pratikte şu iki eşdeğer yaklaşım kullanılır:

1. **Birinci mertebe işaretli uzaklık:** $G(\mathbf r)=\dfrac{F(\mathbf r)}{|\nabla F(\mathbf r)|}-r_b=0$
   (yüzeyden yaklaşık dik uzaklık $d\simeq (F-1)/|\nabla F|$).
2. **Şişirilmiş elipsoid:** $F_b(\mathbf r)=x^2/(a_e+r_b)^2+y^2/(a_e+r_b)^2+z^2/(c_p+r_b)^2-1=0$.

Küre için bu yaklaşımlar $r=R_c$'ye, hata $\mathcal O(r_b^2/R)\sim10^{-9}$ m'ye indirgenir; oblate
için hata $\mathcal O(r_b^2/a_e)$ mertebesindedir ve yüzey normali $\nabla F$'den alınır. Nihai
topun temas noktası $\mathbf r_s$ ve normali için $G=0$ yüzeyinin gradyanı kullanılmalıdır; top
merkezinden yüzeye giden dik doğrultu $\mathbf n$'dir, radyal doğrultu değildir.

**Ekvatorda şişkinlik.** Dünya'da $a_e-c_p=21.385$ km'dir; ortalama küre $R=6371$ km'ye göre
ekvator $+7.137$ km, kutuplar $-14.248$ km sapar. Periapsisi 6371–6378 km arasında olan bir yörünge,
**ekvatorda yüzeye çarpar, yüksek enlemlerde/kutuplarda çarpmaz**. §9.5'teki örnekte periapsisi
6374 km olan bir yörünge ekvatorda 4 km derinde, 45°'de ise ~7 km üstte kalır. Ayrıca, oblate yüzeyde
radyal hız $v_r=0$ olsa bile $\mathbf v\cdot\mathbf n\ne0$ olabilir: 45°'de $\delta=0.192^\circ$,
$v_t=7.9$ km/s için $v_n\simeq v_t\sin\delta\simeq26.5$ m/s. Bu, **normal hızın radyal hız olmadığı**
anlamına gelir; oblate çarpışma koşulu §3'teki genel $\mathbf n$ ile yazılmalıdır.

### 2.4 Analitik çarpışma zamanı (küresel, iki-cisim, itkisiz, atmosfersiz)

Yukarıdaki koşullarda çarpışma zamanı Kepler denklemiyle kapalı formda bulunur. Başlangıç
$(\mathbf r_0,\mathbf v_0)$'dan $\varepsilon,h,p,e$ ve yörünge tipi belirlenir (not 03).

- **Elips ($\varepsilon<0$):** $a=-\mu/(2\varepsilon)$.
  $\cos\nu_c=(p/R_c-1)/e$; giriş dalı $\nu_c<0$. Eksantrik anomali

  $$\cos E_c=\frac{e+\cos\nu_c}{1+e\cos\nu_c},\qquad
  \sin E_c=\frac{\sqrt{1-e^2}\sin\nu_c}{1+e\cos\nu_c},\qquad
  r_c=a(1-e\cos E_c). \tag{2.11}$$

  Zamana geçiş Kepler denklemiyle:
  $M_c=E_c-e\sin E_c$, $n=\sqrt{\mu/a^3}$, $\Delta t=(M_c-M_0)/n$ (gerekirse $2\pi$ eklenir;
  başlangıç anomali $M_0$ aynı formülle).

- **Hiperbol ($\varepsilon>0$):** $a_h=-\mu/(2\varepsilon)<0$, $e>1$,
  $\cosh H_c=(e+\cos\nu_c)/(1+e\cos\nu_c)$ (veya $r_c=a_h(1-e\cosh H_c)$),
  $M_c=e\sinh H_c-H_c$, $n=\sqrt{\mu/(-a_h)^3}$, $\Delta t=(M_c-M_0)/n$; $H_c<0$ giriş.

- **Parabol ($\varepsilon=0$, $e=1$, $p=2r_p$):** Barker denklemi
  $t-t_p=\tfrac12\sqrt{p^3/\mu}\,[D+D^3/3]$, $D=\tan(\nu/2)$; sayısal olarak küçük $\varepsilon$
  için elips/hiperbol formüllerinden limit alınır veya universal değişkenler kullanılır.

**Örnek (doğrulama).** §9.3'teki $h_0=100$ km, $v_0=7.0$ km/s yatay fırlatma için
$\nu_c=-159.8759^\circ$, $E_c=-155.3656^\circ$, $M_c=-2.626392$ rad, $n=\sqrt{\mu/a^3}$;
$M_0=\pi$ (apoje başlangıcı) → $\Delta t=321.324362172$ s. DOP853 olay tespiti
$321.324362171$ s verir; fark $8\times10^{-11}$ s'dir (§10). Bu, hem analitik formülün hem de
olay tespitinin doğrulamasıdır.

### 2.5 Sayısal kök ve olay tespiti

**Olay fonksiyonu.** Küre için $g(t)=|\mathbf r(t)|-R_c$; oblate için
$G(t)=F(\mathbf r(t))/|\nabla F(\mathbf r(t))|-r_b$ (veya $F_b$). Çarpışma $g$'nin $+$'dan $-$'ye
geçtiği ilk sıfırdır; $g'(t)=\mathbf v\cdot\mathbf n=v_n<0$'dır. Teğet sıyırmada $g$ sıfıra değip
tekrar pozitife döner (çift kök, işaret değişmez); işaret değişimi arayan tipik olay detektörleri
bunu **kaçırır** [33]. Bu durumda:

- küre için periapsis $r_p$ analitik olarak hesaplanıp $|r_p-R_c|<\varepsilon_{\rm graze}$ kontrol
  edilir;
- veya $g(t)$'nin bir adım içindeki minimumu izlenir; $g_{\min}\le0$ ise teğet kabul edilip
  sıfır normal impuls uygulanır.

**SciPy tarzı olay.** `solve_ivp(..., events=hit)` bir olay fonksiyonu `event(t, y)` alır; türevi
(veya fonksiyonun) işaret değiştirdiği adımda kökü yoğun çıktı (dense output) üzerinde
`brentq` ile bulur [33][35]. `hit.terminal=True` integrasyonu olayda durdurur; `hit.direction=-1`
yalnızca pozitiften negatife geçişi yakalar (başlangıçtaki $g=0$ temasını yok saymak için de
kullanılır) [33]. SciPy kaynak kodu olay denklemini `brentq` ile, `xtol=atol=4*EPS` toleransıyla
çözer [35]; `brentq` sürekli bir fonksiyonun işaret değiştirdiği aralıkta Brent yöntemini kullanır
[34].

**Adım ve penetrasyon.** Sabit adımlı RK4 kullanılıyorsa:

1. $t_i,t_{i+1}$ arasında $g_i>0,\ g_{i+1}\le0$ olan ilk adımı bul;
2. $[t_i,t_{i+1}]$ içinde $g$'yi Hermite kübik interpolasyonu (konum+hız) veya aynı RK4 ile
   yeniden integre ederek `brentq` ile kökü bul [34];
3. konumu $g=0$ yüzeyine yansıt (küre: $\mathbf r\leftarrow R_c\hat{\mathbf r}$; oblate:
   $\mathbf r_s+r_b\mathbf n$'ye yaklaş);
4. impulsu uygula, $\mathbf v^+,\boldsymbol\omega^+$ al, $t=t_{\rm hit}$'ten yeni bir segment
   başlat.

`max_step` (veya sabit adım) yörünge ölçeğine göre küçük seçilmelidir; bir adımda birden fazla
geçiş olursa olay kaçırılabilir [33]. Yörünge için 1–20 s mertebesindeki `max_step` ve
`rtol=1e-10…1e-12` yeterlidir; yüzeye yakın geçişlerde `max_step` küçültülür. Darbe bir kez
uygulandıktan sonra entegratör **yeniden başlatılmalıdır**: hızdaki sıçrama yüksek mertebeli bir
yöntemin hata tahminini bozar; sıçramayı bir adımın içine gömmek yerine olayda durup devam etmek
standart uygulamadır [33]. Yüzeyin biraz altına gömülmüş bir durumdan ($g<0$) başlatmamak için
impuls sonrası konum $g=0^+$'a (ör. $R_c+10^{-6}$ m) ayarlanır veya ilk olay `direction=-1` ile
yok sayılır.

**Çarpışmadan sonraki ilk kontrol.** Her olayda şu artıklar hesaplanır:

$$\delta E= T^+ - T^- - \left(\mathbf u\cdot\mathbf J_t-D_n-D_t\right),\qquad
\delta h=\left(R_c v_t^+\right)-\left(R_c v_t^-+R_c J_{t,t}\right), \tag{2.12}$$

sırasıyla enerji ve açısal momentum artığı (spinsiz modelde $D_t$'de $K=1$ kullanılır).
İyi bir çözümde $\delta E$ ve $\delta h$ tolerans mertebesinde ($10^{-9}$–$10^{-12}$ J/kg,
m²/s) kalır. Pratikte ayrıca §4.3–§5.4'teki kapalı kayıp formülleriyle karşılaştırma yapmak,
impuls kodundaki işaret hatalarını hemen yakalar.

---

## 3. Temas geometrisi ve bağıl hız

### 3.1 Normal

Küre için $\mathbf n=\hat{\mathbf r}=\mathbf r/|\mathbf r|$ (temas noktasında; top merkezinden
dışarı). Oblate için $\mathbf n=\nabla F/|\nabla F|$ Denk. (2.9). Normal her zaman birim
uzunluktadır ve topun merkezine göre temas noktası

$$\mathbf c_b=-r_b\mathbf n \tag{3.1}$$

vektörüyle verilir.

### 3.2 Temas noktası hızı, yüzey hızı, bağıl hız

Top rijit cisim gibi döner ve ötelenir; temas noktasının hızı

$$\mathbf v_c=\mathbf v+\boldsymbol\omega\times(\mathbf c_b)
=\mathbf v-r_b\,\boldsymbol\omega\times\mathbf n. \tag{3.2}$$

Gezegen yüzeyinin temas noktasındaki hızı (dönmeyen çerçevede sabit; dönen gezegende):

$$\mathbf u=\boldsymbol\Omega\times\mathbf r_s,\qquad
\mathbf r_s=\text{temas noktasının konumu (gezegen yüzeyi)}. \tag{3.3}$$

Bağıl temas hızı:

$$\mathbf w=\mathbf v_c-\mathbf u,\qquad
w_n=\mathbf w\cdot\mathbf n=\mathbf v\cdot\mathbf n\equiv v_n,\qquad
\mathbf w_t=\mathbf w-w_n\mathbf n. \tag{3.4}$$

Son eşitlikte $\mathbf u\cdot\mathbf n=0$ (eksenel simetrik yüzeyde $\mathbf u$ azimutal) ve
$(\boldsymbol\omega\times\mathbf n)\cdot\mathbf n=0$ kullanılmıştır. Yani **normal hız, topun
kütle merkezinin normal hızıdır**; spin ve yüzey dönüşü normal bileşeni değiştirmez. Teğetsel
bağıl hız ise hem ötelenme, hem spin, hem yüzey dönüşünü içerir:

$$\mathbf w_t=\big[\mathbf v-\mathbf u-\;r_b\,\boldsymbol\omega\times\mathbf n\big]_t. \tag{3.5}$$

**İşaret kuralı.** $\mathbf n$ dışa doğru olduğundan **yaklaşan** top için $v_n<0$,
**ayrılan** top için $v_n>0$. "Normal hızın içe doğru negatif" ifadesi budur. $w_n$ aynı işareti
taşır. Teğetsel slip vektörü $\mathbf w_t$'nin yönü, sürtünme impulsunun yönünü belirler:
$\mathbf J_t$ daima $-\mathbf w_t$ yönündedir (yüzey topa $-\mu J_n\hat{\mathbf w}_t$ uygular).

### 3.3 Özel durumlar ve büyüklükler

- **Küresel, dönmeyen, spin yok:** $\mathbf w_t=\mathbf v_t=\mathbf v-v_n\mathbf n$.
- **Dönen yüzey, spin yok:** $\mathbf w_t=\mathbf v_t-\mathbf u_t$; $\mathbf u$ yüzeye teğet
  olduğundan $\mathbf u_t=\mathbf u$. Yani topun **yüzeye göre** teğetsel hızı kullanılır, inertial
  $\mathbf v_t$ değil.
- **Ekvator:** $\mathbf u$ doğuya, $|\mathbf u|=\Omega a_e=465.10$ m/s; kutupta $\mathbf u=0$;
  45°'de 328.3 m/s.
- **Atmosferle birlikte dönen top:** $\mathbf v_t=\mathbf u$, spin yoksa $\mathbf w_t=0$; sürtünme
  impulsu yoktur, saf normal sekme olur. **Inertial çerçevede durgun bırakılan** top (atmosfersiz)
  için $\mathbf w_t=-\mathbf u$; ekvatorda $|\mathbf w_t|=465$ m/s, sürtünme doğuya doğru çalışır.
- **Dönen top, düşey düşüş:** $\mathbf v_t=0$ olsa bile $\mathbf w_t=-r_b\boldsymbol\omega\times\mathbf n
  \ne0$; top yana seker ve spin azalır (Cross'un dönen top deneyleri) [24].
- **Oblate, 45°:** normal radyalden 0.192° kutba döner; $\mathbf v$ tam radyal değilse
  $v_n=\mathbf v\cdot\mathbf n$ farkı $\sim v_t\delta$ mertebesindedir (7.9 km/s için ~26 m/s).
  Bu nedenle "periapsis = yüzey" koşulu yerine **$\mathbf v\cdot\mathbf n=0$** koşulu kullanılmalıdır.

---

## 4. Basit impuls modeli (spin yok)

Bu bölümde top noktasal kabul edilir; dönme yoktur. Sonra §5'te spin ve sonlu yarıçap eklenir.
Semboller birim kütle içindir: enerji J/kg, impuls m/s. Fiziksel impuls $m\mathbf J$'tür.

### 4.1 Normal impuls ve restitüsyon

Newton restitüsyon yasası, temas normali doğrultusunda bağıl hızın ayrılma/ yaklaşma oranını
tanımlar [1][36][38][39]:

$$e_n=-\frac{v_n^+}{v_n^-},\qquad 0\le e_n\le1. \tag{4.1}$$

$v_n^-<0$ olduğundan $v_n^+=-e_nv_n^->0$ ( $e_n>0$). Momentum değişimi:

$$\Delta v_n=v_n^+-v_n^-=-(1+e_n)v_n^-,\qquad
J_n=-(1+e_n)v_n^-=(1+e_n)|v_n^-|. \tag{4.2}$$

$J_n$ birim kütle başına normal impuls; yönü $\mathbf n$'dir. Sabit, sonsuz kütleli yüzey için
bu, $m$ kütleli topun $\Delta\mathbf v=J_n\mathbf n$ kazanmasıdır. Gezegen sonlu kütleli olsaydı
$\Delta v_n=(1+e_n)|v_n^-|\,m/(m+M)$ ve gezegenin hızı karşı yönde $m/(m+M)$ ile değişirdi; $m/M\ll1$
için düzeltme ihmal edilir.

**Normal enerji kaybı.** Normal kinetik enerji değişimi:

$$\Delta T_n=\frac12\left[(v_n^+)^2-(v_n^-)^2\right]
=-\frac12(1-e_n^2)(v_n^-)^2\equiv-D_n. \tag{4.3}$$

- $e_n=1$: $D_n=0$, normal hız aynı büyüklükte geri döner (tam elastik).
- $e_n=0$: $v_n^+=0$, $D_n=\tfrac12(v_n^-)^2$, normal kinetik enerjinin tamamı kaybolur
  (tamamen esnek olmayan/plastik çarpma; cisimler ayrılmaz) [1][37].
- $0<e_n<1$: $D_n$ geri dönüşsüz olarak ısı, ses, titreşim ve kalıcı deformasyona gider [15].

$e_n$ **çiftin** özelliğidir (top + yüzey), tek malzemenin değil; hız, sıcaklık ve nemle değişir
[1][11][12][14][15]. Bu notta $e_n$ sabit bir parametre olarak alınır; gerçekçi aralıklar §11'dedir.

### 4.2 Teğetsel Coulomb modeli (spinsiz)

Teğetsel impulsun normal impulsa oranı Coulomb sürtünme konisiyle sınırlıdır [32][48]:

$$|\mathbf J_t|\le\mu J_n. \tag{4.4}$$

İki rejim:

1. **Kayma (sliding):** $|\mathbf w_t|>0$ ve gerekli impuls koni dışında; impuls slip'e zıt,
   büyüklüğü $\mu J_n$:

   $$\mathbf J_t=-\mu J_n\,\frac{\mathbf w_t}{|\mathbf w_t|}. \tag{4.5}$$

2. **Stick (kaymanın durması):** $\mathbf w_t^+=0$ için gereken impuls koni içinde. Spinsiz
   noktasal modelde $\mathbf J_t^*=-\mathbf w_t$. Koşul $|\mathbf w_t|\le\mu J_n$ ise
   $\mathbf J_t=-\mathbf w_t$; $w_t^+=0$.

Teğetsel hız güncellemesi (spinsiz):

$$\mathbf v_t^+=\mathbf v_t^-+\mathbf J_t
\quad\Longleftrightarrow\quad
\mathbf w_t^+=\mathbf w_t^-+\mathbf J_t. \tag{4.6}$$

Dönen yüzeyde $\mathbf v_t$ inertial teğetsel hız; $\mathbf w_t=\mathbf v_t-\mathbf u$; impuls
sonrası inertial hız $\mathbf v_t^+=\mathbf v_t^-+\mathbf J_t$ olur. Yüzey hızı $\mathbf u$ impuls
boyunca sabit kabul edilir.

**Sürtünmesiz sınır ($\mu=0$).** $\mathbf J_t=0$, $\mathbf v_t^+=\mathbf v_t^-$. Yüzeyden ölçülen
$\theta$ için $\tan\theta^+=e_n\tan\theta^-$: top daha yatık açıyla ve daha yavaş ayrılır
[41]. (Normalden ölçülen açı için $\tan\theta_n^+=\tan\theta_n^-/e_n$.) Eğik çarpışmada
normal doğrultuda momentum/restitüsyon, teğetsel doğrultuda (pürüzsüz yüzeyde) her cismin
kendi momentumu korunur [40][41].

**Eğik çarpma, sürtünmeli.** $\mathbf w_t$ ve $\mathbf v_n$ verildiğinde iki rejim, yukarıdaki
skaler koşulla ayrılır; $\mu$ bir değer olarak hem statik hem kinetik katsayı yerine kullanılıyorsa
$\mu=\mu_k$ alınmalı, "stick olabilir mi?" kontrolünde $\mu_s$ kullanılmalıdır. Gerçek top-yüzey
temasında $\mu_s>\mu_k$ farkı ve stick-slip geçişleri önemlidir [19][20][23].

### 4.3 Enerji kaybı (spinsiz)

Kayma rejiminde teğetsel enerji kaybı, $\mathbf J_t\cdot\mathbf w_t$ işinden ve impulsun kendi
kinetik enerji katkısından:

$$D_t=-\left[\mathbf J_t\cdot\mathbf w_t+\frac12|\mathbf J_t|^2\right]
=\mu J_n|\mathbf w_t|-\frac12(\mu J_n)^2>0 \quad(\text{kayma}). \tag{4.7}$$

Stick rejiminde $\mathbf J_t=-\mathbf w_t$:

$$D_t=\frac12|\mathbf w_t|^2. \tag{4.8}$$

Toplam kayıp $D=D_n+D_t$; sabit yüzeyde $\Delta T=-D\le0$. $e_n=1$ ve $\mu=0$ ise $D=0$;
$e_n=1$ fakat $\mu>0$ ise normal enerji korunurken teğetsel enerji kaybolur (topun dönmesi
engellendiği için). $e_n=0$ ise normal hız sıfırlanır; $\mu>0$ teğetsel hızı azaltır; $v_t=0$
ve $v_n$ dik ise $D=\tfrac12(v_n^-)^2$ [1][38][39].

**Spinli gerçek top için düzeltme.** Spinsiz modelde $D_t$ için efektif kütle $m$'dir; topun
dönme serbestliği eklendiğinde teğetsel etkin kütle $m/K_t=(2/7)m$ olur; bu §5'te ayrıntılanır.
Gerçek toplarda tangential elastisite ve titreşim nedeniyle enerjinin bir kısmı geçici olarak
şekil değiştirmede depolanıp geri verilebilir; basit Coulomb modeli bunu temsil etmez [23][43][45].

### 4.4 Dönen yüzey: iş, enerji ve gezegenin dönme enerjisi

Yüzey noktası $\mathbf u$ hızıyla hareket ederken $\mathbf J_t$ impulsu (birim kütle) uygulandığında
temas noktasının göreli kaymasına karşı yapılan geri dönüşsüz iş $D_t$'dir; topun toplam kinetik
enerji değişimi

$$\Delta T_{\rm ball}=\mathbf u\cdot\mathbf J_t-D_t-D_n. \tag{4.9}$$

Buradaki $\mathbf u\cdot\mathbf J_t$ **hareketli yüzeyin topa yaptığı iştir**. Gezegenin tepki
impulsu $-\mathbf J_t$ olduğundan gezegenin eksenel açısal momentumu $\Delta L_z=-(\mathbf r_s\times
\mathbf J_t)_z$ (birim kütle başına) değişir; dönme enerjisi $\Delta E_{\rm gez}=\Omega\Delta L_z
=-\mathbf u\cdot\mathbf J_t$ olur (çünkü $\mathbf u\cdot\mathbf J_t=\Omega(\mathbf r_s\times
\mathbf J_t)_z$). Dolayısıyla

$$\Delta T_{\rm ball}+\Delta E_{\rm gez}=-D_n-D_t\le0. \tag{4.10}$$

Enerji akışı: **gezegenin dönme enerjisi** $\to$ $\mathbf u\cdot\mathbf J_t$ işi $\to$ topun
ötelenme + dönme enerjisi + sürtünmede ısı (ve deformasyon). Sabit yüzeyde $\mathbf u=0$,
$\Delta T=-D_n-D_t$. Dönen yüzeyde top enerji kazanabilir; bu, gezegenin dönme enerjisinden gelir
ve $D_t$ kadar da ısıya dönüşür (§9.4 sayısal örneği).

**Dönen çerçevede enerji (Jacobi benzeri).** Merkezi çekim potansiyeli $\Phi=-\mu/r$ eksenel
simetrik olduğundan dönen çerçevede

$$E_{\rm rot}=\frac12|\mathbf v_{\rm rot}|^2+\Phi_{\rm eff}
=E-\Omega L_z,\qquad
\Phi_{\rm eff}=-\frac{\mu}{r}-\frac12\Omega^2\rho^2 \tag{4.11}$$

bir hareket sabitidir (çarpışmalar arasında) [2]. Yüzey dönen çerçevede durağandır; ona göre
tanımlanan $v_n$, $w_t$ ve Coulomb kaybı bu çerçevededir. Çarpışmada $E_{\rm rot}^+\le
E_{\rm rot}^-$'dir: eşitlik $e_n=1,\ \mu=0$ (ve tangentiel elastik $\beta=1$) için, aksi hâlde
kayıp $D_n+D_t$ kadardır. İnertial enerjideki değişim

$$\Delta E=\Omega\Delta L_z+\Delta E_{\rm rot}
=\mathbf u\cdot\mathbf J_t-D_n-D_t \tag{4.12}$$

ile aynıdır. Bu, "dönen gezegenden sekme ile hız kazanma"nın sınırını verir: kazanılan enerji
gezegenin açısal momentumundan gelir ve dönen çerçevedeki kayıptan büyük olamaz.

---

## 5. Genişletilmiş model: topun spini ve sonlu yarıçapı

### 5.1 Eylemsizlik momenti

Homojen katı küre için $I=\tfrac25mr_b^2$ ($\alpha=0.4$); ince küresel kabuk (futbol topu, tenis
topu) için $I=\tfrac23mr_b^2$ ($\alpha=2/3$) [52]. Gerçek futbol topu katmanlı bir kabuktur;
$\alpha$ pratikte $0.4$–$0.67$ arasındadır; bu notta örnekler aksi belirtilmedikçe $\alpha=2/5$,
futbol için ayrıca $\alpha=2/3$ karşılaştırması verilir. Dönme enerjisi $T_{\rm rot}=
\tfrac12I\omega^2=\tfrac12\alpha m r_b^2\omega^2$.

**Tablo 3.** $\alpha$ ve teğetsel etkin katsayılar.

| Cisim | $\alpha=I/(mr_b^2)$ | $K_t=1+1/\alpha$ | Kaymayı durduran impuls $\mathbf J_t^*$ | İlk spinsiz stick sonrası $v_t^+$ |
|---|---:|---:|---|---|
| Katı küre | $2/5$ | $7/2$ | $-\tfrac27\mathbf w_t$ | $\tfrac57v_t^-$ |
| İnce kabuk | $2/3$ | $5/2$ | $-\tfrac25\mathbf w_t$ | $\tfrac35v_t^-$ |
| Halka/disk (2B) | $1$ | $2$ | $-\tfrac12\mathbf w_t$ | $\tfrac12v_t^-$ |
| Noktasal (spin yok) | $\infty$ (pratikte) | $1$ | $-\mathbf w_t$ | $0$ |

### 5.2 Teğetsel impulsun türetilmesi ve etkin kütle

Teğetsel $\mathbf J_t$ (birim kütle) uygulandığında:

$$\Delta\mathbf v=\mathbf J_t,\qquad
\Delta\boldsymbol\omega=\frac{\mathbf c_b\times(m\mathbf J_t)}{I}
=-\frac{1}{\alpha r_b}\,\mathbf n\times\mathbf J_t. \tag{5.1}$$

Temas noktası hızının teğetsel değişimi:

$$\Delta\mathbf w_t=\Delta\mathbf v+\Delta\boldsymbol\omega\times\mathbf c_b
=\mathbf J_t+\frac{1}{\alpha r_b}\,(\mathbf n\times\mathbf J_t)\times(r_b\mathbf n)
=\mathbf J_t+\frac1\alpha\mathbf J_t
=K_t\mathbf J_t, \tag{5.2}$$

burada $(\mathbf n\times\mathbf J_t)\times\mathbf n=\mathbf J_t$ (çünkü $\mathbf J_t\perp\mathbf n$)
kullanıldı. Böylece

$$K_t=1+\frac1{\alpha},\qquad
\mathbf w_t^+=\mathbf w_t^-+K_t\mathbf J_t. \tag{5.3}$$

Kaymayı durdurmak ($\mathbf w_t^+=0$) için gereken impuls:

$$\mathbf J_t^*=-\frac{\mathbf w_t^-}{K_t}
=-\frac{\alpha}{1+\alpha}\mathbf w_t^-; \tag{5.4}$$

katı küre için $\mathbf J_t^*=-\tfrac27\mathbf w_t^-$, ince kabuk için $-\tfrac25\mathbf w_t^-$.
Bu, MFlowCode'un doğrulama sayfasındaki $5/7$ ve $\tan\theta\ge3.5\mu(1+e)$ sonuçlarıyla
birebir aynıdır [32]; Brach'ın küre çarpışması formülündeki $2/7$ çarpanı da budur [47].
Rijit gövde impuls çerçevesinde (konum değişmez, $\Delta\mathbf v=\mathbf J$,
$\Delta\boldsymbol\omega=I^{-1}(\mathbf c_b\times m\mathbf J)$) bu türetim standarttır [46].

**Spin güncellemesi:**

$$\boldsymbol\omega^+=\boldsymbol\omega^-
-\frac{1}{\alpha r_b}\,\mathbf n\times\mathbf J_t. \tag{5.5}$$

**Katı küre için spin değişiminin büyüklüğü** (kayma sonunda): $\Delta\omega =
\frac{1}{\alpha r_b}|\mathbf J_t|=\frac{5}{2r_b}\cdot\frac27|\mathbf w_t|=\frac{5}{7}\frac{|\mathbf w_t|}{r_b}$.
Yani $r_b\Delta\omega=(5/7)|\mathbf w_t|$; öteleme hızı $(2/7)|\mathbf w_t|$ kaybederken açısal
hız $(5/7)$ oranında etkinleşir [28].

### 5.3 Sticking ve kayma koşulu; açı eşiği

- **Stick (kayma sıfırlanır, yuvarlanma):** $|\mathbf J_t^*|\le\mu J_n$:

  $$\frac{|\mathbf w_t^-|}{K_t}\le\mu J_n. \tag{5.6}$$

- **Kayma:** $|\mathbf w_t^-|/K_t>\mu J_n$; $\mathbf J_t=-\mu J_n\hat{\mathbf w}_t^-$ ve
  $\mathbf w_t^+=\mathbf w_t^--K_t\mu J_n\hat{\mathbf w}_t^-$.

Spinsiz, küresel, sabit yüzeyde $\mathbf w_t=\mathbf v_t$, $J_n=(1+e_n)|v_n|$; $\theta$ normalden
ölçülmek üzere $|v_t|/|v_n|=\tan\theta$:

$$\text{stick: }\quad \frac{\tan\theta}{K_t}\le\mu(1+e_n)
\quad\Longleftrightarrow\quad
\tan\theta\le K_t\mu(1+e_n)
=\frac72\mu(1+e_n)\ \text{(katı küre)}. \tag{5.7}$$

$e_n=0.65,\ \mu=0.5$ için eşik $\tan\theta\le2.8875$ yani $\theta\le70.9^\circ$ (normalden);
yüzeyden 19.1° ve daha dik çarpmalar stick olur. $\theta_{\rm surf}=30^\circ$ (normalden 60°)
→ stick; $\theta_{\rm surf}=15^\circ$ (normalden 75°) → kayma. MFlowCode'un yazımıyla kayma
koşulu $\tan\theta\ge3.5\mu(1+e)$ ( $\theta$ normalden) aynı ifadedir [32].

**Tam geri dönüşlü (tangential elastik) temas.** $\mathbf w_t^+=-\beta\mathbf w_t$ isteniyorsa
$\mathbf J_t=-(1+\beta)\mathbf w_t^-/K_t$; koni koşulu
$(1+\beta)|\mathbf w_t|/K_t\le\mu J_n$ olur. $\beta=1$ (Garwin'in "ultra elastik pürüzlü
topu") için impuls iki katına çıkar: eşik $\tan\theta\le\tfrac12K_t\mu(1+e_n)=\tfrac74\mu(1+e_n)$
(katı küre) [28][27]. Bu, süpertopun geri sekmesini ve spin tersinmesini veren modeldir; gerçek
toplarda $\beta<1$ ve genellikle $\beta\approx0$–$0.6$ arasındadır [24][25][26].

### 5.4 Hız, spin, enerji güncellemeleri (özet)

Birim kütle başına:

$$\mathbf v^+=\mathbf v^-+J_n\mathbf n+\mathbf J_t, \tag{5.8}$$

$$\boldsymbol\omega^+=\boldsymbol\omega^--\frac{1}{\alpha r_b}\mathbf n\times\mathbf J_t, \tag{5.9}$$

$$D_n=\frac12(1-e_n^2)(v_n^-)^2,\qquad
D_t=-\left(\mathbf J_t\cdot\mathbf w_t^-+\frac12K_t|\mathbf J_t|^2\right). \tag{5.10}$$

Stick ($\beta=0$) için $D_t=|\mathbf w_t^-|^2/(2K_t)$; kayma için
$D_t=\mu J_n|\mathbf w_t^-|-\tfrac12K_t(\mu J_n)^2$; genel $\beta$ için
$D_t=(1-\beta^2)|\mathbf w_t^-|^2/(2K_t)$ (koni içinde). Topun toplam kinetik enerji değişimi

$$\Delta T_{\rm ball}=\mathbf u\cdot\mathbf J_t-D_n-D_t
\quad\text{(spinsiz veya spinli, genel)}. \tag{5.11}$$

**Yuvarlanma ucu (flat ground, sabit yüzey, ilk spin yok, stick):**

$$\mathbf w_t^+=0\Rightarrow \mathbf v_t^+=r_b\,\boldsymbol\omega^+\times\mathbf n
\quad(\text{rolling}),\qquad
|\mathbf v_t^+|=\frac{|\mathbf v_t^-|}{K_t}=\frac57|\mathbf v_t^-|, \tag{5.12}$$

$\omega^+=\tfrac57v_t^-/r_b$ (katı küre). Teğetsel kinetik enerji kaybı:

$$D_t=\frac{|\mathbf v_t^-|^2}{2K_t}
=\frac17|\mathbf v_t^-|^2\quad(\alpha=2/5), \tag{5.13}$$

başlangıç teğetsel enerjisinin $(2/7)$'si; kalan $(5/7)$ enerji ötelenme + dönme olarak
dağılır [28]. İnce kabukta $K_t=5/2$: $v_t^+=\tfrac35v_t^-$ ve kayıp $\tfrac15v_t^2$. **Spin
enerjisi** $T_{\rm rot}=\tfrac12\alpha r_b^2\omega^2=\tfrac{\alpha}{2(1+\alpha)^2}v_t^2$; katı
kürede $\tfrac{5}{49}v_t^2$; son toplam teğetsel enerji
$\tfrac12(v_t^+)^2(1+\alpha)=\tfrac12v_t^2/(1+\alpha)=\tfrac{5}{14}v_t^2$; kayıp
$\tfrac17v_t^2$. Bu, (5.13) ile aynıdır.

**Kısa örnek.** Futbol topu $v=20$ m/s, yüzeyden $\theta_{\rm surf}=30^\circ$
($v_n=-10$, $v_t=17.3205$ m/s), $e_n=0.65,\ \mu=0.5$, $r_b=0.11$ m, $\alpha=2/5$:

- $J_n=(1.65)(10)=16.5$ m/s; $|\mathbf w_t|/K_t=17.3205/3.5=4.949<\mu J_n=8.25$ → **stick**.
- $\mathbf J_t=-4.949$ m/s; $v_t^+=12.372$ m/s; $v_n^+=6.5$ m/s;
  $\omega^+=110.46$ rad/s ($\approx17.6$ dev/s); $r_b\omega^+=12.372$ (yuvarlanma).
- $D_n=\tfrac12(1-0.65^2)(100)=28.875$ J/kg; $D_t=17.3205^2/7=42.857$ J/kg;
  toplam kayıp $71.73$ J/kg; başlangıç $T=200$ J/kg; son $T=128.27$ J/kg (spin payı 30.61 J/kg).
- **Spinsiz noktasal model** aynı durumda $|\mathbf v_t|=17.32>\mu J_n=8.25$ olduğundan **kayar**:
  $v_t^+=9.071$ m/s, spin yok, toplam kayıp $137.74$ J/kg. Fark, spin serbestliğinin enerjiyi
  depolar ve kaymayı durdurmasıdır.

Aynı örnekte $\theta_{\rm surf}=15^\circ$: $v_n=-5.1764$, $v_t=19.3185$; $|\mathbf w_t|/K_t=5.5196
>\mu J_n=4.2705$ → **kayma**: $J_t=-4.2705$ m/s, $v_t^+=15.048$ m/s, $v_n^+=3.365$ m/s,
$\omega^+=97.06$ rad/s, $\mathbf w_t^+$ hâlâ $4.372$ m/s (kayma sürüyor); kayıp
$D_n=7.737$, $D_t=50.585$, toplam $58.32$ J/kg (spin payı $22.80$ J/kg).

### 5.5 Teğetsel restitüsyon $\beta$ ve gerçek toplar

Rijit Coulomb modeli $\mathbf w_t^+=0$ (stick) veya kayma impulsu verir; gerçek elastik temas,
temas noktasının kaymasını **tersine çevirebilir** ($\mathbf w_t^+=-\beta\mathbf w_t$).
$\beta=0$ stick, $\beta=1$ tam pürüzlü elastik (Garwin) sınırıdır [27][28]. Cross'un deneysel
"yatay COR"ü $e_x=-\mathbf w_t^+/\mathbf w_t^-$ tam olarak $\beta$'dır: süpertop için
$e_x\approx0.76$, tenis topu için açıya ve $\mu$'ya bağlı olarak değişir, çoğu top için
$0.1$–$0.2$ mertebesindedir [24][25][51]. Gerçek toplarda:

- temas boyunca önce kayma, sonra yapışma (grip), hatta tekrar kayma (slip reversal) görülür;
- bu, temas bölgesinin sonlu yayılımı, tangential elastisite ve Titreşimle ilişkilidir;
- Maw, Barber ve Fawcett'in elastik küre teorisi, orta çarpma açılarında rijit gövde
  teorisinden belirgin sapma verir [45]; farklı yaklaşımların (Walton, Maw, enerjetik
  restitüsyon) karşılaştırması ve $e,\mu$'nun hıza/açıya bağlılığı için [44];
- Biber ve ark. golf topu-çim deneylerinde rijit-sürtünmeli model katsayılarını fit etmiş
  ($r\approx0.54$ ve $0.26$, $\mu\approx1.0$), tangential hız ve spin hatalarının $%15$–$25$
  düzeyinde kaldığını, tam dönmeyen bazı topların kalkışta kaydığını ve spin tersinmesi
  gösterdiğini bulmuştur [42];
- 2208.11685 çalışması, normal yönde rijit/viskoelastik temasta kayma tersinmesinin
  yakalanamayacağını; bunun için teğetsel yay-sönüm (tangential compliance) gerektiğini gösterir
  [43].

Bu nedenle §5'teki model **yön ve büyüklük için iyi bir mühendislik yaklaşımı**, fakat "topun
kaç kez, hangi açıyla ve ne kadar spinle sektiği" sorusunda deneysel kalibrasyon gerektiren bir
modeldir. Sıradan futbolla oynanan "top-düz zemin" simülasyonunda $\beta=0$ ve sabit $e_n,\mu$
kabulü makul; süpertop, golf topu veya yüksek hızlı tenis vuruşu için $\beta$ ve hız bağımlı
$e_n$ gerekir [11][12][13][24][42].

---

## 6. Sekme sonrası hareket

### 6.1 Yeni durum, yeni yörünge ve "yeniden düşüş" teoremi

Çarpışma anında konum değişmez; hız ve spin (5.8)–(5.9) ile güncellenir. Küresel gezegen
üzerinde, çarpışma sonrası top merkezi yine $r=R_c$'dedir ve yeni yörünge elemanları:

$$\varepsilon^+=\frac{(v_n^+)^2+(v_t^+)^2}{2}-\frac{\mu}{R_c},\qquad
h^+=R_cv_t^+,\qquad p^+=\frac{(h^+)^2}{\mu}, \tag{6.1}$$

$$a^+=-\frac{\mu}{2\varepsilon^+},\qquad
e^+=\sqrt{1+\frac{2\varepsilon^+(h^+)^2}{\mu^2}},\qquad
r_p^+=\frac{p^+}{1+e^+},\qquad
r_a^+=\frac{p^+}{1-e^+}\ \ (\varepsilon^+<0) \tag{6.2}$$

olur. ($e^+=0$ dairesel; $e^+>1$ hiperbolik, o zaman $r_a$ tanımsız; parabolik $e^+=1$.)
$r_p^+<R_c<r_a^+$ ise yeni yörünge yüzeyle iki noktada kesişir.

**Teorem (küresel yüzey, bağlı yörünge, $e_n>0$).** $v_n^+=-e_nv_n^->0$ olduğundan top
çarpışma noktasında radyal olarak **dışa** hareket eder. $R_c$ bir dönüm noktası değildir;
periapsis, yörüngenin gerisinde (geçmişte) ve $r_p^+<R_c$'dir. Bağlı bir elipste $r(\nu)$
periapsisten çift simetrik iki kez aynı değeri alır; dolayısıyla top ileri doğru bir süre
yükselip **yeniden $r=R_c$'ye düşer** ve ikinci bir çarpışma olur. Bu, $e_n>0$ olan her
sekmenin (gezegen yüzeyi katı ve küresel kabul edilirse) bir **balistik sıçrama** olduğu
anlamına gelir: kinematik olarak "sekip yörüngeye girmek" mümkün değildir; yörüngeye girmek
için ya $e_n=0$ + yeterli teğetsel hız ya da itki gerekir.

- **$e_n=0$ istisnası:** $v_n^+=0$ ve $v_r^+=0$. Eğer $v_t^+<v_c(R_c)=\sqrt{\mu/R_c}$ ise
  $R_c$ bir **apoapsis** olur, periapsis içeridedir; top anında düşmeye başlar (temas moduna
  geçilmeli; olay $t^+$'da tekrar tetiklenir). Eğer $v_t^+=v_c(R_c)$ ise $R_c$ dairesel
  yörüngenin yarıçapıdır; eğer $v_c(R_c)<v_t^+<v_{\rm esc}(R_c)$ ise $R_c$ periapsisi olan
  elips; $v_t^+\ge v_{\rm esc}=\sqrt{2\mu/R_c}$ ise kaçış yörüngesidir. Bu son durumlarda top
  yüzeyden ayrılır ve bir daha çarpmaz: **sıyırarak yörüngeye girme (grazing insertion)**.
  Gelen yörünge, periapsisi $R_c$'nin altında olan bağlı bir elips olabilir; $e_n=0$ normal
  hareketi tamamen sönümleyerek onu daireselleştirir (§6.2'deki "durma" kriteri).
- **Kaçış:** Sabit yüzeyde $e_n\le1$ ve $\mu\ge0$ için $\varepsilon^+\le\varepsilon^-$.
  Bağlı bir geliş ($\varepsilon^-<0$) **kaçışa dönüşemez**; $e_n=1,\mu=0$'da enerji korunur,
  $e_n=1,\mu>0$'da azalır. Dönen yüzeyde $\mathbf u\cdot\mathbf J_t$ pozitif olabilir; ama
  $E_{\rm rot}$ azalmak zorundadır ve Dünya ölçeğinde kazanç bağlanma enerjisinin binde
  birkaçıdır (§6.3). Yani "sekme ile kaçış" pratikte yoktur; gerekiyorsa itki (not 09)
  gerekir.
- **Hiperbolik geliş:** Dışarıdan gelen ve $\varepsilon^->0$ olan bir yörünge için $e_n>0$
  sekmeden sonra da $\varepsilon^+>0$ kalır; top kaçar. Bu, proje kapsamındaki "gezegen
  etrafında fırlatılan bağlı cisim" durumu değildir; ayrıca ele alınır (not 05).
- **Dönen yüzey:** $\mathbf u$ teğetsel olduğundan $v_n$ değişmez; teorem aynı kalır. Yeni
  yörüngenin enerjisi (6.1)'de $\mathbf v^+$ ile hesaplanır; $\mathbf u\cdot\mathbf J_t$
  terimi $\varepsilon^+$'ya girer (§6.3).

**Sonraki çarpışma zamanı.** Yeni bağlı elipste $R_c$, periapsis ile apoapsis arasındadır.
Çıkıştaki gerçek anomali $\nu_1\in(0,\pi)$ ise (periapsisten ölçülür; çıkış dalı) iniş
$\nu_2=2\pi-\nu_1$'dir; Kepler denklemiyle $\Delta t$ bulunur (not 03). Küçük sıçramalarda
$\Delta t\simeq2v_n^+/g_{\rm eff}$ yaklaşımı kullanılabilir (§6.2).

### 6.2 Düz zemin (yerel yaklaşım), sekme yüksekliği, süre ve Zeno

Yerçekimi ve yüzey eğriliği küçük sıçramalarda sabit alınabilir. Yerel düşey $z$ yönünde
$g_{\rm eff}\simeq g-v_t^2/R$ ( $g=\mu/R^2$; teğetsel hız arttıkça merkezcil terim düşürür;
$v_t\ll v_c$ ve $h\ll R$ iken $g_{\rm eff}\approx g$). Yansıma sonrası düşey hız
$v_n'=e_n|v_n^-|$ (birim kütle; yukarı pozitif) ise:

$$h'=\frac{(v_n')^2}{2g_{\rm eff}}\simeq\frac{e_n^2(v_n^-)^2}{2g},
\qquad t_{\rm hop}=\frac{2v_n'}{g_{\rm eff}}. \tag{6.3}$$

Yükseklikten bırakılan top için $|v_n^-|=\sqrt{2gH}$:

$$h_1=e_n^2H,\quad h_n=He_n^{2n},\quad
v_n^{(n)}=e_n^n\sqrt{2gH},\quad
t_n=2e_n^n\sqrt{\frac{2H}{g}}. \tag{6.4}$$

İlk düşüş $t_0=\sqrt{2H/g}$; toplam süre:

$$T=t_0+2t_0\sum_{n=1}^{\infty}e_n^n
=t_0\,\frac{1+e_n}{1-e_n}
=\sqrt{\frac{2H}{g}}\,\frac{1+e_n}{1-e_n}. \tag{6.5}$$

$e_n<1$ için seri yakınsar: **sonsuz sayıda sekme sonlu sürede** tamamlanır (Zeno) [29][30][31][49].
Toplam yol ($h$: düşüş + her sekmeyi iki kez):

$$D=H+2\sum_{n=1}^{\infty}He_n^{2n}
=H\,\frac{1+e_n^2}{1-e_n^2}. \tag{6.6}$$

$n$ sekmesonra $h_{\rm thr}$'ın altına inmek için gereken sekme sayısı
$n\ge\ln(h_{\rm thr}/H)/(2\ln e_n)$; $e_n=0$'da $n=1$; $e_n=1$'de hiç inmez. Sayısal uygulamada
sonsuz döngüye girmemek için $h_{\rm thr}$ (ör. 1 mm veya top yarıçapı $r_b$) ve/veya
$v_{\rm thr}$ (ör. 1 cm/s) tanımlanıp top "durdu" kabul edilir; sonra **temas modu** (normal
kuvvet dengesi + sürtünme) devreye alınır. Zeno noktası analitik olarak (6.5)'teki $T$'dir;
gerçek topun sonlu temas süresi bu tabloyu sonlu değerlerde keser [49].

**Sayısal test (H=1 m, g=9.81 m/s²).** $e_n=0$: $T=0.4516$ s, $h_1=0$, toplam kayıp 9.81 J/kg;
$e_n=0.65$: $T=2.129$ s, $h_1=0.4225$ m, 1 mm altına 9 sekmede; $e_n=0.745$ (tenis-sert zemin):
$T=3.090$ s, $h_1=0.5550$ m, 1 mm altına 12 sekmede; $e_n=0.8$: $T=4.064$ s; $e_n=1$: hiç
durmaz, $h_n=H$, toplam süre sonsuz (§9.1). Bu, [29]'daki $e=0.8$ örneğiyle (4.064 s) birebir
uyumludur.

**Eğrilik ve dönme etkisi.** Dünya için $g=9.82$ m/s²; $h=1$ m'de $h/R\sim1.6\times10^{-7}$.
Yükseklik 100 km'yi aşınca veya $v_t$ dairesel hıza yaklaşınca yerel düz zemin yaklaşımı
çöker: $g_{\rm eff}\to0$ olur, sıçrama çok uzar ve sonlu dönme etkisi (Coriolis) sapması
görünür. O zaman (6.1)–(6.2) yörünge elemanları kullanılmalıdır (not 03).

### 6.3 Dönen gezegen: sekme ile hız/enerji kazanma ve Jacobi sınırı

Dönen gezegen yüzeyinde $\mathbf u=\boldsymbol\Omega\times\mathbf r_s$'dir. Çarpışma
sonrası $\mathbf v^+=\mathbf v^-+J_n\mathbf n+\mathbf J_t$; yüzey katkısı yalnızca $\mathbf J_t$
üzerinden $\mathbf u\cdot\mathbf J_t$ kadardır. (4.10)–(4.12): toplam enerji kaybı $D_n+D_t$;
dönen çerçevede $E_{\rm rot}$ azalır [2].

**Büyüklük.** Dünya ekvatorunda $u=465.10$ m/s; dairesel yörünge hızı $v_c(R)=7.91$ km/s,
kaçış $11.19$ km/s. Oranlar $u/v_c=0.0588$, $u/v_{\rm esc}=0.0416$. Yüzeyle birlikte dönen
(atmosferli) bir top için $\mathbf v_t=\mathbf u$ ve spin yoksa $\mathbf w_t=0$: sürtünme
impulsu yoktur, top dönen çerçevede saf düşey sekme yapar; inertial enerji değişimi yalnızca
$D_n$'dir. **Atmosfersiz, inertial çerçevede durgun** bırakılan top için $\mathbf w_t=-\mathbf u$:
sürtünme topu doğuya hızlandırır ve spin verir (§9.4). $|v_n|=10$ m/s, $e_n=0.65,\ \mu=0.5$
için $J_n=16.5$ m/s, $\mu J_n=8.25$ m/s, gerekli durdurma impulsu $u/K_t=465.1/3.5=132.9$ m/s
> 8.25 → **kayma**; top $8.25$ m/s doğu kazanır, $\omega=-187.5$ rad/s spin alır; toplam
enerji artışı $90.2$ J/kg olur. Yüzey işi $uJ_t=465.1\times8.25=3837$ J/kg; sürtünme kaybı
$3718$ J/kg; net $+90$ J/kg (normal kayıp $28.9$ J/kg dahil). Yani kazanılan enerji, yüzeyin
sağladığı işin yalnızca %2.4'ü kadardır; kalanı ısıdır.

**Maksimum ölçek (yüzeye göre durgun top).** Bir sekmede teğetsel hız kazancı
$|\Delta v_t|\le\mu(1+e_n)|v_n|$ ve sticking sınırı $|\Delta v_t|\le|\mathbf w_t|/K_t$
ile sınırlıdır. Yüzeye göre durgun bir top için düşünülebilecek en büyük kazanç $u$ (veya
$\beta=1$ idealinde $2u$) hızı kadardır; enerjisi $\tfrac12u^2=0.108$ MJ/kg ($2u$ için
$0.433$ MJ/kg); bağlanma enerjisi $\mu/R=62.57$ MJ/kg olduğundan oran $\lesssim0.7\%$'dir.
Bağlı bir yörüngedeki topun yüzeye göre teğetsel hızı $v_t\gg u$ olduğundan, gerçekçi
$e_n,\mu$ ile dönme sürtünmesi bu cisimlerde **enerjiyi azaltır**, artırmaz. "Dönen gezegenden
sekme ile hız kazanma" bu nedenle yörünge ölçeğinde bir fırlatma mekanizması değildir;
ancak düşen/yavaş bir topun spin ve yanal hız kazanmasında gözlenir (§9.4) ve **hızlı dönen
küçük cisimlerde** $u/v_{\rm esc}$ oranı 1'e yaklaşabildiğinden (not 12) niceliksel olarak
önemli olabilir. Jacobi sınırı (4.11) her durumda geçerlidir: kazanılan energía dönen
çerçevedeki kayıptan büyük olamaz.

**Atmosfer notu.** Gerçek havada hava kütlesi gezegenle birlikte döner; düşen top hava
sürtünmesiyle kısa sürede $\mathbf u$'ya yaklaşır. Bu nedenle ekvator düşüşlerinde $\mathbf w_t$
küçülür, spin kazanımı ve yanal sapma azalır. §9.4'teki $+90$ J/kg, **atmosfersiz** limittir;
atmosferli gerçek düşüşte bu etki ihmal edilebilir. (Atmosferin kendisi zaten §7'deki
sürüklenmeyi getirir; not 08.)

### 6.4 Ardışık sekmeler, sönümleme ve "durma"

**Düz zemin, sabit $e_n,\mu$.**

- Düşey düşüşte $\mathbf w_t=0$: her sekmede $v_n$ $e_n$ ile çarpılır; yatay hız/spin değişmez.
  $h_n=He_n^{2n}$, toplam süre (6.5). Durma: $e_n=0$ veya $v_n$ tolerans altına inince.
- Eğik çarpışma, ilk spin yok: ilk çarpmada stick ise top yuvarlanır ($v_t=r_b\omega$);
  sonraki düz zemin çarpmalarında $\mathbf w_t=0$ olduğundan sürtünme impulsu oluşmaz; yatay
  hız ve spin sabit kalır, yalnızca düşey hız $e_n$ ile azalır. Kayma sürüyorsa her çarpmada
  $v_t$ $\mu J_n$ kadar azalır, spin $\Delta\omega=(5/2)\mu J_n/r_b$ kadar artar; $|\mathbf w_t|\le
  \mu J_n K_t$ olunca yuvarlanmaya geçilir. Yani **spinsiz modelde her sekmede yatay hız
  sıfıra doğru giderken, spinli modelde yuvarlanma hızına oturur** [28][32].
- Spinli eğik çarpmada $e_n$ yalnızca normal bileşeni; teğetsel hız kaybı sürtünme + spin
  değişimiyle olur. $e_n=1$ olsa bile $\mu>0$ enerji kaybettirir; $e_n=1,\mu=0$ ise düz zeminde
  top sonsuza kadar aynı yükseklikte ve aynı yatay hızda seker (kayıp yok).

**Eğri yüzey (gezegen).** Her sekmede $\varepsilon$ azalır (sabit yüzeyde); $a,e,r_p,r_a$
küçülür; sıçrama yüksekliği azalır; $r_p$ yüzeyin altında kaldığı sürece her sıçrama bir sonraki
çarpışmayla biter. Sıçrama yüksekliği $r_b$ veya arazi pürüzü mertebesine inince noktasal
elipsoid model anlamını yitirir; **temas/yuvarlanma modu** gerekir. Dönen gezegende her
sekmede $\Delta L_z$ birikir; top sonunda yüzeyle birlikte dönmeye (rüzgârla) yaklaşır.

**Durma kriterleri (uygulama).**

1. $e_n=0$: ilk çarpmada normal hareket biter; düz zeminde top yatay hızla kaymaya/yuvarlanmaya
   devam eder (bu notun impuls modeli bunu §7'deki temas modeline devreder).
2. $|v_n^+|\le v_{\rm thr}$ (ör. 0.01 m/s) veya $h'\le h_{\rm thr}$ (ör. 1 mm veya $r_b$):
   sonraki sekmeler atlanır, top "durdu" kabul edilir.
3. $e_n<1$ düz zeminde $n$ sekme sayısını (6.4) ile sınırlamak; ayrıca `max_bounces`
   güvenlik sınırı (ör. 10⁴).
4. Eğri yüzeyde bir sıçramanın tepe noktası yüzeyin $h_{\rm thr}$ üstündeyse ve $v_n$ küçükse
   yörünge elemanları yerine temas modeli.
5. Dönen yüzeyde $|\mathbf w_t|$ küçülüp $\mu J_n$ altına inince stick; sonraki çarpmada
   sürtünme yok.

**İtki ile sekme ilişkisi.** (a) İtki çarpmadan hemen önce impulsif uygulanırsa $\mathbf v^-$
değişir, ardından çarpışma modeli uygulanır; sıra önemlidir (itki önce ise $v_n$ ve $J_n$
değişir). (b) Çarpışmadan sonra itki uygulanırsa yeni yörünge elemanları önce sekme sonrası
durumdan hesaplanır, sonra itki eklenir; periapsis $R_c$'nin üstüne çıkarılabilir ve tekrar
düşüş engellenir. (c) Çarpışma süresi sonlu modellenirse itki temas sırasında normal kuvveti
değiştirir; impuls tabanlı model bunu temsil etmez, temas kuvveti modeli gerekir (not 09).

---

## 7. Çarpışma + itki + atmosfer etkileşimi; sayısal zorluklar

### 7.1 İtki

İmpulsif itki $\Delta\mathbf v_{\rm th}$ bir çarpışma anında uygulanırsa toplam hız değişimi
sırayla: $\mathbf v^- \to \mathbf v^-+\Delta\mathbf v_{\rm th}\to$ çarpışma $\to\mathbf v^+$.
Sürekli itki (roket) çarpışma aralarında ODE'ye $\mathbf a_{\rm th}=\mathbf F_{\rm th}/m$
terimi olarak girer; çarpışma anında impulsif kabul edilir. Çarpışma sırasında (sonlu temas
süresi) itki varsa, temas kuvveti ile itki birlikte çözülmelidir; basit impuls modeli yalnızca
"net impuls" verir. $e_n=0$ ile top yüzeyde kalıyorsa, itki yerçekimini yendiği anda kalkış
başlar; bu bir "temas + itki" problemi olup normalkuvvet dengesi ve Coulomb sürtünmesiyle
çözülür. Sekmeden sonra uygulanacak impulsif itkiyle yörünge periapsisi $R_c$'nin üstüne
taşınabilir: gerekli hız değişimi $\Delta v_t$ veya $\Delta v_n$ (6.1)–(6.2) ile hesaplanır.

### 7.2 Atmosfer

Atmosferde sürüklenme kuvveti (birim kütle)

$$\mathbf a_D=-\frac12\rho(h)\frac{C_DA}{m}\,|\mathbf v_{\rm rel}|\,\mathbf v_{\rm rel},
\qquad \mathbf v_{\rm rel}=\mathbf v-(\boldsymbol\Omega\times\mathbf r), \tag{7.1}$$

(not 08). Etkileri:

- **Çarpmayı yumuşatma:** Sürüklenme, yüzeye varış hızını düşürür. FIFA'nın 2 m'lik futbol
  düşüş testinde hava direnci çarpma hızını teorik 6.264 m/s'den 6.19 m/s'ye (yaklaşık %1)
  düşürür [5]; yüksekten düşüşte etki büyür, terminal hıza yaklaşılır. Dolayısıyla $|v_n^-|$,
  $J_n$ ve $D_n$ küçülür; top daha "yumuşak" seker.
- **Yörünge biçimi:** Sürüklenme hızı azaltır, çarpma açısını dikleştirir (yatay hız daha çok
  sönümlenir); spin varsa Magnus kuvveti eklenir (not 08).
- **Dönen hava:** $\mathbf v_{\rm rel}$ havanın (gezegenle birlikte dönen) hızına göredir;
  yere göre $\mathbf w$ sıfır olsa bile hava bağıl hızı farklıdır.
- **Olay tespiti:** Sürüklenme düzgün (smooth) bir kuvvettir; olay fonksiyonu ve kök bulma
  değişmez. Sürüklenme çarpmadan önce enerjinin bir kısmını ısıya çevirir; sekme sonrası
  enerji zaten düşüktür.
- **Aşırı hız / yeniden giriş:** Yüksek hızlı girişte sürüklenme şoku, ablasyon ve plazma
  etkileri bu notun kapsamı dışındadır; $e_n,\mu$ anlamsızlaşır.

### 7.3 Sayısal entegrasyon ve sert çarpışma zorlukları

1. **Süreksizlik:** Hız olay anında sıçrar; yüksek mertebeli RK/DOP853 tek adımda sıçramayı
   geçmemelidir. `solve_ivp` olayında durdur, impulsu uygula, yeni segment başlat [33].
2. **Olayı kaçırma:** Bir adımda iki kez yüzeyi kesen yörünge (çok dar sıçrama) veya teğet
   (çift kök) olay işaret değiştirmeyebilir [33]. `max_step` küçült; periapsis kontrolü
   (2.2) ekle; $g_{\min}$ izle.
3. **Penetrasyon:** Adım sonu $g<0$ olabilir; kök bulunduktan sonra konum yüzeye yansıtılır;
   hız impulsu uygulanır. Aksi hâlde top "içeride" başlar, sonraki olaylar bozulur.
4. **Zeno/chattering:** Sabit $e_n<1$ ile sonsuz sekme sonlu sürede; zaman adımı küçüldükçe
   olay sayısı sonsuza gider. `max_bounces`, $v_{\rm thr}$ veya $h_{\rm thr}$ ile durdur,
   temas moduna geç [29][49].
5. **Enerji/açısal momentum artığı:** Her olayda (2.12) hesaplanır; spinli modelde $D_t$'nin
   (5.10) ve $T_{\rm rot}$'un doğru işaretle girdiği kontrol edilir. Hata büyürse adım
   toleransı düşürülür, olay noktası iyileştirilir.
6. **Grazing duyarlılığı:** $v_n$ küçükken $J_n$ küçüktür; sıyırma/çarpmа sınırı top
   yarıçapı, basıklık, atmosfer ve $J_2$'ye göre değişir. "Çarptı mı?" kararı için
   tolerans ve fiziksel model tutarlı olmalıdır; $r_p$ ile $R_c$ arasındaki fark $10^{-6}$ m
   ise sayısal gürültü kararı değiştirebilir.
7. **Oblate yüzey:** $F=0$ ve $G=0$ fonksiyonları; olay sırasında $\nabla F$ sıfır olmamalı
   (kutuplar hariç; kutuplarda $\nabla F$ düşey, sorun yok). Yüzey normali olaydan sonra
   $\nabla F$'dan yeniden hesaplanmalı; top yüzeye "radyal" değil, normal boyunca geri
   yerleştirilmelidir.
8. **Testler:** $e_n=0$ ve $e_n=1$ düz zemin; enerji korunumu; küre için analitik Kepler
   çarpışma zamanı; oblate için eksenel simetri; JSON/CSV çıktısında olay listesi
   (tür, $t$, $v_n^-$, $v_n^+$, $J_n$, $J_t$, $\omega^+$, $D_n$, $D_t$).

---

## 8. Özel durumlar

**Tablo 4.** Özel durumlar ve sonuçları.

| Durum | Koşul | Sonuç / not |
|---|---|---|
| Kutuplar | $\rho=0$, $\boldsymbol\Omega\times\mathbf r_s=0$ | $\mathbf u=0$; normal radyal; dönme etkisi yok; oblate $c_p$ |
| Ekvator | $\varphi=0$ | $\lvert\mathbf u\rvert=\Omega a_e$ maksimum (465.10 m/s); normal radyal; oblate $a_e$ |
| Dik düşüş | $\mathbf w_t=0$ (spin yok, yüzey durgun) | $J_t=0$; saf normal sekme; $h'=e_n^2H$ |
| Dönen top, düşey | $\mathbf v_t=0$ fakat $\boldsymbol\omega\ne0$ | $\mathbf w_t=-r_b\boldsymbol\omega\times\mathbf n$; yana sekme; spin azalır [24] |
| Teğetsel sıyırma | $r_p=R_c$ (küre) veya $\mathbf v\cdot\mathbf n=0$ (oblate) | $v_n=0$; $J_n=0$; impuls yok; yörünge devam eder |
| Hızlı paralel geçiş | $\lvert v_n\rvert\ll v_t$, periapsis $R_c$'ye yakın | $J_n$ küçük, $\mu J_n$ küçük; yörünge pek sapmaz; sıyırma; atmosferde uzun süre sürüklenme |
| Top yarıçapı ihmal | $r_b=0$ | $R_c=R$; periapsis sınırı $r_b$ kayar; sıyırma kararı değişebilir; oblate normal/konum farkı ihmal |
| Oblate ekvator şişkinliği | periapsis $\in[6371,6378]$ km | Ekvatorda çarpar, kutupta çarpmaz; normal 0.192° sapar; $v_n\ne v_r$ |
| Tamamen plastik | $e_n=0$ | $v_n^+=0$; düz zeminde sekme yok, kayma/yuvarlanma; yörüngede $v_t\ge v_c$ ise sıyırarak yörünge |
| Tam elastik, sürtünmesiz | $e_n=1,\ \mu=0$ | Normal hız büyüklüğü korunur; $D=0$; düz zeminde sonsuz sekme |
| Tam elastik, sürtünmeli | $e_n=1,\ \mu>0$ | Normal korunur; teğetsel enerji kaybı; top döner/yuvarlanır; düşey bileşen aynı kalır |
| Sürtünmesiz eğik | $\mu=0$ | $\mathbf v_t$ değişmez; $\tan\theta^+=e_n\tan\theta^-$ (yüzeyden ölçülen) |
| Yüzeyle birlikte dönen top | $\mathbf v_t=\mathbf u$, $\boldsymbol\omega=0$ | $\mathbf w_t=0$; sürtünme yok; dönen çerçevede düşey sekme |
| Atmosfersiz, ekvatorda durgun | $\mathbf v=0$ (inertial), $\omega=0$ | $\mathbf w_t=-\mathbf u$; sürtünme doğuya; spin; $+90$ J/kg örnek (§9.4) |
| Süpertop | $\beta\approx1$, $e_n\approx1$ | Kayma tersine döner; geri sekme, spin tersinmesi [26][27][28] |
| Çok hafif/çok yumuşak yüzey | $e_n\approx0$ | Enerji topa/yüzeye; deformasyon ısısı; yüzeyde kalma |
| İnce kabuk top | $\alpha=2/3$ | $K_t=5/2$; stick sonrası $v_t^+=\tfrac35v_t$; $D_t=\tfrac15v_t^2$ |
| Dönen top + eğik yüzey | genel | $\mathbf w_t$ hem $\mathbf v_t-\mathbf u$ hem $-r_b\boldsymbol\omega\times\mathbf n$; spin-örtüşme |
| Sınırlayıcı $m/M$ | sonlu gezegen | İki-cisim: $\Delta v=(1+e)\lvert v_n\rvert\,m/(M+m)$; gezegen hızı karşı yönde; enerji korunumu iki cisimde |

**Not.** Tabloda "yüzeyden ölçülen" ifadesi, $\tan\theta^+=e_n\tan\theta^-$ kuralının
$\theta$ yüzeyin teğetinden ölçüldüğü anlamına gelir; normalden ölçülen açıda kural
$\tan\theta_n^+=\tan\theta_n^-/e_n$ olur [41]. Karışıklık, uygulamadaki en yaygın hatadır.

---
## 9. Sayısal örnekler

### 9.1 Düz zeminde düşey sekme (H = 1 m, g = 9.81 m/s²)

Çarpma hızı $v^-=\sqrt{2gH}=4.4294$ m/s; noktasal top için $J_n=(1+e_n)v^-$ (birim kütle).

**Tablo 7.** Düz zemin düşey sekme: yükseklikler, toplam süre ve 1 mm eşiğine iniş.

| $e_n$ | $J_n$ (m/s) | $h_1$ (m) | $h_5$ (m) | $h_{10}$ (m) | $T$ (s) | 1 mm altına sekme sayısı |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4.429 | 0 | 0 | 0 | 0.4516 | 1 (ilk çarpma, sekme yok) |
| 0.50 | 6.644 | 0.2500 | 0.000977 | $9.5\times10^{-7}$ | 1.3549 | 5 |
| 0.65 | 7.309 | 0.4225 | 0.01346 | $1.81\times10^{-4}$ | 2.1290 | 9 |
| 0.745 | 7.729 | 0.5550 | 0.05267 | $2.77\times10^{-3}$ | 3.0904 | 12 |
| 0.80 | 7.973 | 0.6400 | 0.10737 | $1.15\times10^{-2}$ | 4.0644 | 16 |
| 1 | 8.859 | 1.0000 | 1.0000 | 1.0000 | $\infty$ | sonsuz (durmaz) |

Not: $e_n=0.50$ satırı $h_1=0.25$, $h_5=0.25^5=9.77\times10^{-4}$; 1 mm altına 5. sekmede
($h_6=0.25^6=2.44\times10^{-4}$ m).
$e_n=0.745$ (tenis topu–sert zemin) $h_{12}=0.745^{24}=0.83$ mm; $e_n=0.65$ $h_9=0.65^{18}=0.43$ mm.
Kaynak [29]'daki $e=0.8$ örneğinde $T=4.064$ s; bizim hesap 4.0644 s. $e_n=1$ için (6.5) ıraksar;
enerji korunur, top sonsuza kadar aynı yükseklikte seker.

### 9.2 Eğik çarpışma: spinsiz noktasal model ile spinli model

Parametreler: $v=20$ m/s, $e_n=0.65$, $\mu=0.5$, $r_b=0.11$ m, $\alpha=2/5$; yüzey sabit ve
yatay. $\theta$ yüzeyden yukarı ölçülen çarpma açısıdır: $v_n=-v\sin\theta$, $v_t=v\cos\theta$.
Başlangıç özgül enerji $T=200$ J/kg (spin yok).

**Tablo 8.** 20 m/s eğik çarpışma: iki modelin karşılaştırması (tüm hızlar m/s, $\omega$ rad/s,
enerjiler J/kg).

| $\theta$ | Model | Rejim | $J_n$ | $J_t$ | $v_n^+$ | $v_t^+$ | $\omega^+$ | $D_n$ | $D_t$ | Toplam kayıp |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 30° | noktasal (spin yok) | kayma | 16.50 | $-8.25$ | 6.50 | 9.071 | — | 28.88 | 108.86 | 137.74 |
| 30° | spinli ($\alpha=2/5$) | **stick** | 16.50 | $-4.949$ | 6.50 | 12.372 | 112.47 | 28.88 | 42.86 | 71.73 |
| 15° | noktasal | kayma | 8.541 | $-4.271$ | 3.365 | 15.048 | — | 7.74 | 73.38 | 81.12 |
| 15° | spinli | kayma | 8.541 | $-4.271$ | 3.365 | 15.048 | 97.06 | 7.74 | 50.58 | 58.32 |
| 60° | noktasal | stick | 28.58 | $-10.00$ | 11.258 | 0 | — | 86.63 | 50.00 | 136.63 |
| 60° | spinli | **stick** | 28.58 | $-2.857$ | 11.258 | 7.143 | 64.94 | 86.63 | 14.29 | 100.91 |

Açıklamalar:

- **30°, noktasal:** $v_t=17.32>\mu J_n=8.25$ → kayma; $J_t=-8.25$, $v_t^+=9.071$.
  Enerji kaybı $137.74$ J/kg. **30°, spinli:** $|w_t|/K_t=17.32/3.5=4.949<8.25$ → stick;
  $J_t=-4.949$, $v_t^+=12.372=r_b\omega^+$ (yuvarlanma). Spin enerjisi $30.61$ J/kg;
  toplam kayıp $71.73$ J/kg. İki model arasındaki fark **%48** (137.7 vs 71.7 J/kg) ve yatay
  çıkış hızı farkı %27'dir: spin serbestliği, temas noktasının kaymasını daha küçük bir
  impulsla durdurur ve enerjinin bir kısmını dönmeye aktarır.
- **15°, spinli:** $|w_t|/K_t=5.520>\mu J_n=4.271$ → kayma; $J_t=-4.271$; $v_t^+=15.048$,
  $v_n^+=3.365$ ( $3.365/15.048=0.2236$; $\tan\theta^+=0.224$; yüzeyden 12.6°). Spin
  $97.06$ rad/s; kayma sürüyor ($w_t^+=4.372$ m/s).
- **60°, spinli:** $v_n=-17.32$; $J_n=28.58$; $\mu J_n=14.29$; $|w_t|/K_t=10/3.5=2.857<14.29$
  → stick; $J_t=-2.857$; $v_t^+=7.143$; $\omega=64.94$ rad/s; kayıp $100.91$ J/kg (normal
  kayıp baskın: 86.63).
- **İnce kabuk ($\alpha=2/3$) ile 30°:** $K_t=5/2$; $|w_t|/K_t=6.928<8.25$ → stick;
  $J_t=-6.928$; $v_t^+=10.392$; $\omega=94.48$ rad/s; $D_t=60.00$ J/kg; toplam kayıp
  $88.87$ J/kg. Katı küreye ($\alpha=2/5$) göre daha büyük $I$ daha küçük spin enerjisi
  ve daha büyük öteleme kaybı demektir.
- **Sürtünmesiz sınır ($\mu=0$), 30°:** $v_t=17.32$ değişmez; $v_n^+=6.50$; $\theta^+=
  \arctan(6.5/17.32)=20.6^\circ$; $\tan20.6^\circ=e_n\tan30^\circ=0.375$; hız $18.5$ m/s.
  (Yüzeyden ölçülen açı kuralı [41].)

### 9.3 Yörünge çarpması ve sekme: $h_0=100$ km, $v_0=7.0$ km/s yatay

Başlangıç $r_0=6471$ km, yatay hız 7.0 km/s; bu, 100 km irtifadaki dairesel hız 7.784 km/s'den
küçüktür, dolayısıyla başlangıç noktası apoje, periapsis içeridedir. Top yarıçapı $r_b=0.112$ m;
$R_c=6371.000112$ km; $e_n=0.65,\ \mu=0.5,\ \alpha=0.4$ (katı küre varsayımı; gerçek top bu
hızda parçalanır — bu bir model doğrulamasıdır).

**Tablo 9.** Yörünge çarpması: analitik ve sayısal.

| Büyüklük | Değer |
|---|---|
| Başlangıç $\varepsilon$ | $-37.097967$ MJ/kg |
| Başlangıç yörüngesi $a,e,r_p,r_a$ | 5372.268 km; 0.204519; 4273.536 km; 6471.000 km |
| Analitik $\nu_c$ (giriş) | $-159.8759^\circ$ |
| Analitik çarpışma zamanı | 321.324362172 s (5.3554 dk) |
| DOP853 olay zamanı (`rtol=1e-13`) | 321.324362171 s (fark $\sim10^{-10}$ s) |
| Çarpma hızı $v_c$ (Enerji formülü 2.4) | 7136.785 m/s |
| $v_t^-=h/R_c$ | 7109.873 m/s |
| $v_n^-$ (radyal, içe) | $-619.198$ m/s |
| Çarpma açısı (yatayın altında) | 4.9773° |
| $J_n$ | 1021.676 m/s |
| $\mu J_n$ | 510.838 m/s |
| $J_t^*=- (2/7)v_t^-$ | −2031.392 m/s (koni dışı → kayma) |
| $J_t$ | −510.838 m/s |
| $v_n^+$ | 402.479 m/s |
| $v_t^+$ | 6599.034 m/s |
| $\omega^+$ (büyüklük) | 11 402.64 rad/s ($\alpha=0.4$) |
| $w_t^+$ (kalan kayma) | 5321.94 m/s |
| $D_n$ | 0.110708 MJ/kg |
| $D_t$ | 3.175322 MJ/kg |
| Toplam kinetik değişim ($T^+-T^-$) | −3.286031 MJ/kg |
| Spin enerjisi $T_{\rm rot}$ | 0.3262 MJ/kg |
| Yeni yörünge $\varepsilon^+$ | −40.710192 MJ/kg |
| Yeni yörünge $a,e,r_p,r_a$ | 4895.585 km; 0.306916; 3393.053 km; 6398.118 km |
| Yeni yörünge periyodu | 56.815 dk |
| İkinci çarpmaya kadar süre | 269.457 s (4.491 dk) |
| İkinci çarpma $v_r,v_t,v$ | $-0.4025$; 6.5990; 6.6113 km/s |
| İkinci çarpma açısı | 3.490° (yatayın altında) |

Yorum: (i) Çarpma açısı $4.98^\circ$ olduğu için normal impuls ($1.02$ km/s) teğetsel hıza
göre küçüktür; sürtünme impulsu $\mu J_n=0.511$ km/s yatay hızı $7.11$ km/s'den $6.60$ km/s'ye
düşürür ve topa çok büyük bir spin verir ($1.14\times10^4$ rad/s; gerçek dışı, rijit küre
modelinin aşırı ucu). (ii) Normal enerji kaybı $0.111$ MJ/kg, teğetsel kayıp $3.175$ MJ/kg'dır:
sıyırmaya yakın çarpmalarda **sürtünme kaybı normal kaybından çok daha büyüktür**. (iii)
Spin enerjisi $0.326$ MJ/kg'lık kısmı depolar; yörünge enerjisi kaybı $3.612$ MJ/kg'dır
($=D_n+D_t+T_{\rm rot}$). (iv) Yeni yörüngenin periapsisi $3393$ km $<R_c$ olduğundan top
yeniden düşer; ikinci çarpmaya kadar geçen süre $269$ s'dir. Bu, §6.1'deki " $e_n>0$ ise
yine düşer" teoreminin sayısal örneğidir. (v) İkinci çarpma hızı $6.61$ km/s, birinciden
düşüktür; ardışık sekmelerle enerji azalır.

### 9.4 Dönen Dünya'da düşey düşüş: ekvator, atmosfersiz

$R=6371$ km, $\Omega=7.292115\times10^{-5}$ rad/s, ekvator yüzey hızı $u=\Omega a_e=465.10$ m/s
(hesapta küresel $R$ için $u=\Omega R=464.58$ m/s kullanılabilir; aşağıda $a_e$ kullanıldı).
Top: $r_b=0.11$ m, $\alpha=0.4$, $e_n=0.65$, $\mu=0.5$, çarpma $v_n=-10$ m/s (yaklaşık 5.1 m
yükseklikten düşüş). Topun spin başlangıcı sıfır.

**Tablo 10.** Dönen yüzeyde düşey düşüş (birim kütle; enerji J/kg).

| Durum | $v_t^-$ | $w_t^-$ | Rejim | $J_t$ | $v_t^+$ | $v_n^+$ | $\omega^+$ (rad/s) | $\Delta T$ | $uJ_t$ | $D_n+D_t$ |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| (A) Atmosfersiz, inertial çerçevede $v_t^-=0$ | 0 | −465.10 | kayma | +8.25 | +8.25 | 6.50 | −187.5 | **+90.23** | 3837.08 | 3746.85 |
| (B) Yüzeyle birlikte dönen $v_t^-=u$ | 465.10 | 0 | stick | 0 | 465.10 | 6.50 | 0 | −28.88 | 0 | 28.88 |
| (C) (A) fakat $e_n=1$ | 0 | −465.10 | kayma | +10.00 | +10.00 | 10.00 | −227.27 | +175.0 | 4651.0 | 4476.0 |

- **(A)** Topun inertial hızı sıfır, yüzey doğuya 465.10 m/s: bağıl kayma $-465.10$ m/s;
  $\mu J_n=8.25$ koni içinde kalarak çözülür (kayma), top doğuya 8.25 m/s ve spin kazanır.
  Yüzeyin yaptığı iş 3837 J/kg; sürtünmede 3718 J/kg, normalde 28.9 J/kg kaybolur; net
  kazanç 90.23 J/kg'dır. Bu, (4.9)'un sayısal doğrulamasıdır:
  $3837.08-3746.85=90.23$.
- **(B)** Atmosferli gerçek düşüşe yakın durum: hava topu yüzeyle birlikte döndürür; $\mathbf w_t=0$;
  sürtünme yok, spin yok; inertial kinetik enerji yalnızca normal kayıp kadar (−28.88 J/kg)
  azalır. Dönen çerçevede de normal kayıp aynıdır.
- **(C)** $e_n=1$ olsa bile sürtünme vardır ve $4476$ J/kg ısı üretir; top yine enerji kazanır
  (175 J/kg), fakat bu yüzey işinin yalnızca %3.8'idir.
- Not: Dünya'nın dönme enerjisi $\sim2\times10^{29}$ J; bir futbol topunun kazandığı
  $\sim39$ J ($m=0.43$ kg) gezegenin enerjisinde ölçülemeyecek kadar küçüktür, ama toplam
  açısal momentum korunumu tam olarak geçerlidir.

### 9.5 Oblate WGS84: yüzey, hız ve normal

Tablo 2'deki değerler WGS84 $a_e,c_p,\Omega$ ile (2.8)–(2.10)'dan hesaplandı. Ek örnekler:

- Ekvator–kutup yarıçap farkı $21.384686$ km; ortalama $R=6371$ km'ye göre ekvator $+7.137$ km,
  kutuplar −14.248 km.
- Periapsisi $6374$ km olan düzlemsel bir yörünge: ekvatorda yüzey 6378.137 km olduğundan
  $4.137$ km **içeride** (çarpar); $45^\circ$ jeosentrik enlemde yüzey 6367.418 km olduğundan
  $6.58$ km **dışarıda** (çarpma yok); kutupta 17.25 km dışarıda. Yani aynı periapsis, periapsis
  enlemine göre çarpar/çarp maz.
- $45^\circ$ jeosentrik enlemde normal, radyalden $0.1924^\circ$ kutba döner; geodetik enlem
  45.1924°. Jeodetik $45^\circ$ noktanın jeosentrik enlemi ise $44.8076^\circ$'dir (WGS84).
- Ekvator yörüngesinde $v_t=7.9$ km/s için normal sapma terimi $v_t\sin\delta\simeq26.5$ m/s;
  radyal hız sıfır olsa bile yüzeye göre normal hız sıfır olmayabilir. Bu nedenle oblate
  modelde teğetlik koşulu $v_r=0$ değil, $\mathbf v\cdot\mathbf n=0$'dır.

---

## 10. Python notları

Aşağıdaki kod parçaları bu notun denklemlerini doğrudan uygular; `numpy`, `scipy` gerekir.
Tüm hızlar m/s, konum m, açısal hız rad/s, enerji J/kg'dır.

### 10.1 Sabitler, olay fonksiyonları ve normal

```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

MU = 3.986004418e14          # m^3/s^2
R  = 6371.0e3                # kuresel ortalama yaricap [m]
RB = 0.11                    # futbol topu yaricapi [m]
AE = 6378137.0               # WGS84 ekvator
CP = 6356752.314245179       # WGS84 kutup
OM = np.array([0.0, 0.0, 7.2921150e-5])

def rhat(r):
    return r / np.linalg.norm(r)

def g_sphere(r, R=R, rb=RB):
    """Kure: merkez yuzeye degdiginde 0; iceride negatif."""
    return np.linalg.norm(r) - (R + rb)

def F_oblate(r, ae=AE, cp=CP):
    x, y, z = r
    return x*x/(ae*ae) + y*y/(ae*ae) + z*z/(cp*cp) - 1.0

def n_oblate(r, ae=AE, cp=CP):
    x, y, z = r
    g = np.array([2*x/(ae*ae), 2*y/(ae*ae), 2*z/(cp*cp)])
    return g / np.linalg.norm(g)

def g_oblate(r, rb=RB, ae=AE, cp=CP):
    """Birinci mertebe isaretli uzaklik: (F)/|grad F| - rb."""
    x, y, z = r
    F = F_oblate(r, ae, cp)
    grad = np.linalg.norm([2*x/(ae*ae), 2*y/(ae*ae), 2*z/(cp*cp)])
    return F/grad - rb          # yuzeyin rb disi: 0
```

### 10.2 Çarpışma (impuls) fonksiyonu

```python
def bounce(v, omega, r, n, u, e=0.65, mu=0.5, rb=RB, alpha=0.4):
    """Birim kutle impulsu; u = temas noktasindaki yuzey hizi.
    Donus: v2, omega2, bilgi sozlugu."""
    vc = v - rb*np.cross(omega, n)     # topun temas noktasi hizi
    w  = vc - u                        # bagil temas hizi
    vn = np.dot(w, n)                  # normal (iceri <0); = v.n
    wt = w - vn*n
    jn = -(1.0 + e)*vn                 # (birim kutle) normal impuls
    K  = 1.0 + 1.0/alpha
    wt_norm = np.linalg.norm(wt)
    if wt_norm < 1e-14:
        jt = np.zeros(3)
    else:
        jt_star = -wt / K              # kaymayi durduran impuls
        if np.linalg.norm(jt_star) <= mu*jn:
            jt = jt_star               # stick / rolling
        else:
            jt = -mu*jn * wt/wt_norm  # kayma
    v2 = v + jn*n + jt
    om2 = omega - np.cross(n, jt)/(alpha*rb)
    Dn = 0.5*(1.0 - e*e)*vn*vn
    Dt = -(np.dot(jt, wt) + 0.5*K*np.dot(jt, jt))
    dT = np.dot(u, jt) - Dn - Dt       # topun toplam kinetik degisimi
    info = dict(vn=vn, jn=jn, jt=jt, Dn=Dn, Dt=Dt, dT=dT,
                wt_after=wt + K*jt, K=K)
    return v2, om2, info
```

Kontrol listesi: `wt_after` stick'te ~0 olmalı; `Dt` ≥ 0; `dT` sabit yüzeyde `-(Dn+Dt)`;
`v2·n = -e*(v·n)`? Dikkat: spinli genel durumda `vn` bağıl hızdan gelir, yüzey hızı normal
bileşen içermediği için `v2·n = -e*(v·n)` yine sağlanır (spin terimi normal değildir).
`u` sıfır değilse `dT` içinde `u·jt` işareti doğru olmalıdır (yüzey topu doğuya hızlandırıyorsa
pozitif).

### 10.3 Olay tespiti ve sekme döngüsü (küresel, dönmeyen veya dönen)

```python
def rhs(t, y):
    # y = [x,y,z, vx,vy,vz, wx,wy,wz]
    r = y[:3]
    v = y[3:6]
    rn = np.linalg.norm(r)
    a = -MU*r/rn**3
    return np.r_[v, a, np.zeros(3)]

def hit_sphere(t, y):
    return g_sphere(y[:3])
hit_sphere.terminal = True
hit_sphere.direction = -1          # +'dan -'ye gecis: sadece giris

def bounce_loop(y0, tmax, e=0.65, mu=0.5, max_bounces=50, vthr=0.02,
                R=R, rb=RB, alpha=0.4, Omega=None):
    y = np.array(y0, float)        # [r(3), v(3), omega(3)]
    t = 0.0
    log = []
    for k in range(max_bounces):
        sol = solve_ivp(rhs, (t, tmax), y, events=hit_sphere,
                        dense_output=True, rtol=1e-11, atol=1e-9,
                        max_step=5.0)
        if sol.t_events[0].size == 0:
            return sol, log
        te = float(sol.t_events[0][0])
        ye = sol.y_events[0][0].copy()
        r, v, om = ye[:3], ye[3:6], ye[6:9]
        n = rhat(r)
        r_s = r - rb*n
        u = np.zeros(3) if Omega is None else np.cross(Omega, r_s)
        v2, om2, info = bounce(v, om, r, n, u, e, mu, rb, alpha)
        log.append(dict(t=te, t_min=te/60.0, **{k: info[k] for k in
                    ("vn","jn","Dn","Dt","dT")}, jt=info["jt"].copy()))
        if abs(info["vn"]) < vthr:
            break
        # topu yuzeyin cok az disina yerlestir, yeniden baslat:
        r2 = (R + rb + 1e-4) * n      # kure icin radyal; oblate icin n ile
        y = np.r_[r2, v2, om2]
        t = te
    return None, log
```

Notlar:

- `hit_sphere` başlangıçta $g=0$ ise olay $t=0$'da tetiklenir; bu nedenle topu yüzeyin
  $10^{-4}$ m üstünden başlatmak veya `direction=-1` ile ilk teması atlamak gerekir.
- `y` içinde $\boldsymbol\omega$ serbest uçuşta sabittir; `rhs` onun türevini sıfır verir.
  Spin yalnızca temas noktası hızında ve impuls güncellemesinde kullanılır.
- Dönen gezegen için `Omega=OM` verilir; `u = Omega × (r - rb*n)` kullanılır. Eksenel simetrik
  küre/oblate için olay fonksiyonu ($g$) dönmeye bağlı değildir.
- `sol.status == 1` olay nedeniyle durmayı, `sol.status == 0` $t_{\max}$'a ulaşmayı belirtir
  [33]; `sol.t_events` boş olabilir (grazing veya hiç çarpma yok).
- `max_step` çok büyükse kısa bir sıçramada iki kesişim olabilir; olay kaçabilir [33].

### 10.4 Sabit adımlı RK4 + `brentq` (SciPy olay kullanmadan)

```python
def rk4_step(f, t, y, h):
    k1 = f(t, y); k2 = f(t+h/2, y+h*k1/2)
    k3 = f(t+h/2, y+h*k2/2); k4 = f(t+h, y+h*k3)
    return y + h*(k1 + 2*k2 + 2*k3 + k4)/6

def advance(f, t0, y0, tau, nsub=8):
    h = tau/nsub
    y = np.array(y0, float); t = t0
    for _ in range(nsub):
        y = rk4_step(f, t, y, h); t += h
    return y

# adim icinde g isaret degistiriyorsa:
def find_hit(f, t0, y0, dt, event):
    def F(tau):
        return event(t0+tau, advance(f, t0, y0, tau))
    return brentq(F, 0.0, dt, xtol=1e-12, rtol=1e-14)
```

`brentq` sürekli fonksiyonun işaret değiştirdiği [a,b] aralığında güvenli yakınsama garantisi
verir [34]. Daha isabetli bir kök için `advance` içindeki `nsub` artırılır veya Hermite
kübik interpolasyonu kullanılır. Olay bulunduktan sonra:

```python
tau = find_hit(rhs, t, y, dt, lambda tt, yy: np.linalg.norm(yy[:3])-R_c)
ye = advance(rhs, t, y, tau)
# konumu yuzeye yansit, bounce() uygula, t += tau, yeni durumla devam et
```

### 10.5 Testler ve beklenen sayılar

```python
# --- Test 1: duz zemin, dikey dusus, e=0 ve e=1 ---
def rhs_flat(t, y):
    return np.r_[y[3:6], [0.0, 0.0, -9.81], np.zeros(3)]

def hit_flat(t, y): return y[2]       # z = 0 (top merkezi duzlemi)
hit_flat.terminal = True
hit_flat.direction = -1

for e in (0.0, 0.65, 0.745, 1.0):
    y0 = np.array([0, 0, 1.0, 0, 0, 0, 0, 0, 0.0])
    sol = solve_ivp(rhs_flat, (0, 10), y0, events=hit_flat,
                    rtol=1e-11, atol=1e-10, max_step=0.01)
    te = sol.t_events[0][0]; ye = sol.y_events[0][0]
    v2, om2, info = bounce(ye[3:6], ye[6:9], ye[:3],
                           np.array([0,0,1.0]), np.zeros(3),
                           e=e, mu=0.0, rb=RB, alpha=0.4)
    print(e, "t_hit=", te, "vz^-=", ye[5], "vz^+=", v2[2],
          "Dn=", info["Dn"], "dT=", info["dT"])
```

Beklenen ($H=1$ m, $g=9.81$ m/s², $v^-=4.4294$ m/s; `rb` yalnızca rutin için, $\mu=0$):

| $e$ | $t_{\rm hit}$ (s) | $v_z^-$ (m/s) | $v_z^+$ (m/s) | $D_n$ (J/kg) |
|---:|---:|---:|---:|---:|
| 0 | 0.4516 | −4.4294 | 0 | 9.807 |
| 0.65 | 0.4516 | −4.4294 | 2.879 | 5.665 |
| 0.745 | 0.4516 | −4.4294 | 3.300 | 4.365 |
| 1 | 0.4516 | −4.4294 | 4.4294 | 0 |

Buradaki $D_n$ değerleri $v=4.429$ m/s içindir; Tablo 7'deki 28.875 J/kg vb. $v_n=10$ m/s
(varsayımsal hızlı çarpma) içindir. `vz^+` (m/s) $=e\,|v_z^-|$; enerji kaybı
$D_n=9.81(1-e^2)$ J/kg.

Test 2: enerji korunumu ve spinli model.

```python
# egik carpisma, 20 m/s, 30 derece, e=.65, mu=.5
v = np.array([20*np.cos(np.radians(30)), 0, -20*np.sin(np.radians(30))])
v2, om2, info = bounce(v, np.zeros(3), np.array([0,0,0.11]),
                       np.array([0,0,1.0]), np.zeros(3),
                       e=0.65, mu=0.5, rb=0.11, alpha=0.4)
# beklenen: vn=-10, jn=16.5, jt=-4.9487, vt+=12.3718, om=112.47 rad/s,
# Dn=28.875, Dt=42.857, dT=-71.732 J/kg
```

Test 3: analitik Kepler zamanı (bu notun §9.3'ü).

```python
# y0 = [R+100e3, 0, 0, 0, 7000, 0, 0, 0, 0]
# DOP853 + hit_sphere: t_event = 321.324362171 s
# Kepler: 321.324362172 s; fark < 1e-9 s
```

Test 4: oblate normal.

```python
r = 6367418.0*np.array([np.cos(np.radians(45)), 0,
                        np.sin(np.radians(45))])
n = n_oblate(r)
# n'nin jeodetik enlemi = 45.1924 deg; radyalden sapma 0.1924 deg
```

### 10.6 Uygulama notları

1. Parametreleri tek bir sözlükte tutun:
   `{'e':0.65,'mu':0.5,'rb':0.11,'alpha':2/3,'R':6.371e6,'Omega':OM}`; "spin kapalı"
   modunda `alpha=1e12` (K→1) veya ayrı `spin=False` dalı kullanın.
2. Her olayda `(t, vn, jn, jt, Dn, Dt, dT, wt_after, v_after, omega_after)` kaydını
   CSV/JSON'a yazın; enerji kapanışını otomatik kontrol edin.
3. "Sekme kapalı" modu: ilk temasta `terminal=True` ile durun, impuls uygulamayın, çarpma
   raporunu yazın. "Sekme açık, e=0": ilk temasta normal impulsu uygular; `vthr` altında
   kaldığı için döngü biter; top yüzeyde kabul edilir.
4. "Yüzey yansıtma" sonrası topu $g=0$'ın biraz üstüne koyun ($10^{-6}$–$10^{-4}$ m); aksi
   hâlde olay tekrar $t=0$'da tetiklenir.
5. `solve_ivp` çalışırken `events` listesine birden fazla olay koyabilirsiniz (ör. yüzey,
   atmosfer girişi, itki başlangıcı); her olayın `terminal` ve `direction` özniteliğini ayrı
   ayarlayın [33][35].
6. Yüksek hızlı çarpma/çok büyük spin durumunda $w_t$ ve $\omega$ büyüklüklerini birim
   kontrolünden geçirin; $r_b\omega$ hız birimidir, $\omega$ rad/s'dir.

---
## 11. Parametre tablosu: restitüsyon ve sürtünme

### 11.1 Normal restitüsyon $e_n$

**Tablo 11.** Yayınlanmış $e_n$ değerleri. "Hesap" sütunu, kaynakta verilen düşüş/yükselme
yüksekliğinden $e_n=\sqrt{h/H}$ (hava sürüklemesi ihmal) ile çıkarılmıştır.

| Çift / top–yüzey | Koşul | $e_n$ | Kaynak |
|---|---|---:|---|
| Futbol (outdoor, size 5) – metal plaka | 2.00 m düşüş, 1.35–1.55 m sekme, 20°C | 0.82–0.88 | [5] (hesap) |
| Futbol – metal plaka | 5°C, min 1.25 m | $\ge0.79$ | [5] (hesap) |
| Futsal – metal plaka | 2.00 m düşüş, 0.55–0.65 m | 0.52–0.57 | [5] (hesap) |
| Futbol – suni çim (FIFA Quality Pro) | 2.00 m düşüş, 0.60–0.85 m | 0.55–0.65 | [6] (hesap) |
| Futbol – suni çim (FIFA Quality) | 2.00 m düşüş, 0.60–1.00 m | 0.55–0.71 | [6] (hesap) |
| Futbol – suni çim (model) | 2 m düşüş, beton karşılaştırması | 0.65 (beton 0.825) | [7] |
| Futbol – doğal çim | açılı sekme deneyi (COR) | 0.56–0.76 | [10] |
| Tenis – sert zemin (beton) | 254 cm düşüş, 135–147 cm sekme | 0.728–0.759 | [8] (hesap) |
| Tenis – çim | 254 cm düşüş; $e=\sqrt{BB}$ | 0.568–0.660 | [9] |
| Masa tenisi – çelik blok | 30.5 cm düşüş, 24–26 cm | 0.887–0.923 | [1] (hesap) |
| Masa tenisi – ahşap | 1.3–1.7 m düşüş | 0.74–0.79 | [12] |
| Basketbol – parke | 1800 mm düşüş, 1035–1085 mm | 0.758–0.776 | [1] (hesap) |
| Beyzbol – tın (skinned infield) | 31–40 m/s | 0.51–0.56 | [50] |
| Beyzbol – doğal çim | 31–40 m/s | 0.36–0.40 | [50] |
| Çelik – çelik (kuru, ADAMS) | malzeme tablosu | 0.80 | [16] |
| Çelik – çelik (tipik) | ders notu | 0.50–0.80 | [17] |
| Çelik – çelik (ölçüm) | Yüksek enerjili öğütme deneyi | 0.88 | [18] |
| Cam – cam | ders notu | 0.93–0.95 | [17] |
| Kurşun – kurşun | ders notu | 0.12–0.18 | [17] |
| Ahşap – ahşap | ders notu | 0.40–0.60 | [17] |
| Süpertop – sert zemin (yatay COR/β) | eğik sekme | 0.76 (β) | [25] |
| Golf – çim | rijit model fiti (2 saha) | $r\approx0.54$ ve $0.26$; $\mu\approx1.0$ | [42] (fit) |

**Hız, sıcaklık ve nem bağımlılığı.**

- Futbol topu: normal çarpma hızlarında ($\le22$ m/s) ortalama $e_n=0.73\pm0.02$ (0°C) ve
  $0.82\pm0.03$ (40°C); sıcaklık artınca malzeme yumuşar, $e_n$ artar [11].
- Masa tenisi: $e_n$ artan çarpma hızıyla azalır; 1.4–20.2 m/s aralığında yaklaşık
  $0.019$/(m/s) düşüş [13].
- Tenis topu: COR artan hızla azalır [8][14]; "iyi büyük toplar" için $e_y$ tipik olarak
  0.5–0.8 aralığındadır ve hızla hafifçe düşer [14].
- 316 paslanmaz çelik–316, M50–Armalon, bakır–bakır çiftlerinde COR, sıcaklık ve çarpma hızı
  **azaldıkça** artar; sert çelik M50–4340 çiftinde bu etki zayıftır [15]. Yani $e_n$ tek bir
  malzeme sabiti değildir; aynı çiftin çarpması hız/sıcaklıkla değişir [15][12][42].
- FIFA'nın 2 m düşüş testinde hava direnci çarpma hızını teorik 6.264 m/s'nin %98–99.5'ine
  düşürür; hava ihmal edilerek $e=\sqrt{h/H}$ hesaplanırsa gerçek $e_n$ ~%1 daha büyüktür [5].

### 11.2 Coulomb sürtünme katsayısı $\mu$

**Tablo 12.** Yayınlanmış sürtünme katsayıları (statik/dinamik ayrımı kaynakta varsa
belirtilmiştir).

| Çift | Koşul | $\mu$ | Kaynak |
|---|---|---:|---|
| Çelik – çelik (kuru) | $\mu_s$ / $\mu_k$ | 0.70 / 0.57 | [16] |
| Çelik – çelik (yağlı) | $\mu_s$ / $\mu_k$ | 0.23 / 0.16 | [16] |
| Futbol topu – deri | kayma, 63.6 N, 15 mm/s | 0.37–0.62 (ort. 0.45) | [19] |
| Futbol topu – SBR kauçuk mat | dinamik | 0.78 | [20] |
| Futbol topu – ahşap | düşük yük, düşük hız | 0.50–0.83 | [53] |
| Tenis topu – çim | kızak, 111 N | 0.59–0.76 | [9] |
| Krampon – doğal çim | çeviri (translation) | 0.64–0.72 | [21] |
| Krampon – dolgulu suni çim | çeviri | 0.76–0.85 | [21] |
| Futbol – çim (öneri) | doğrudan ölçüm yok; model | 0.4–0.6 (tahmin) | [19][20][21] |
| Futbol – toprak (analog) | doğrudan yok; benzer yüzey | — | [50] (analog) |

Notlar: (a) $\mu$ sabit değildir; normal kuvvet, kayma hızı, nem ve yüzey dokusuyla
değişir; futbol topu–deri ölçümlerinde 10 kg yük altında 0.37–0.62 aralığı, aynı toplarda
hızın ve kuvvetin değişmesiyle değişebilir [19]. (b) Suni çim krampon ölçümleri top–çim
ölçümü değildir; top–çim için doğrudan kayma $\mu$'sü yaygın değildir, bu nedenle simülasyonda
$0.4$–$0.6$ aralığı "makul mühendislik varsayımı" olarak işaretlenmelidir. (c) Futbol–kauçuk
temasında $\mu=0.78$ ölçülmüştür [20]; top–deri 0.37–0.62 [19]; top–ahşap 0.50–0.83 [53].
Çim, kauçuktan daha düşük, deriye yakın bir $\mu$ verebilir.

### 11.3 Simülasyon için önerilen varsayılanlar

**Tablo 13.** Proje için başlangıç parametreleri (spin isteğe bağlı; $\alpha$ topun
eylemsizlik oranı).

| Uygulama | $e_n$ | $\mu$ | $r_b$ (m) | $\alpha$ | Dayanak / not |
|---|---:|---:|---:|---:|---|
| Futbol – doğal çim | 0.65 | 0.5 | 0.110 | 2/3 | [6][7][10][19][20]; $\mu$ tahmin |
| Futbol – sert zemin / kaya | 0.80 | 0.5 | 0.110 | 2/3 | [5][7]; metal 0.82–0.88 |
| Futbol – metal plaka | 0.85 | 0.5 | 0.110 | 2/3 | [5] (0.82–0.88) |
| Tenis – sert zemin | 0.745 | 0.6 | 0.0335 | 2/3 | [8]; $\mu$ tahmin |
| Tenis – çim | 0.62 | 0.65 | 0.0335 | 2/3 | [9] |
| Çelik küre – çelik plaka | 0.80 | 0.57 | 0.02–0.05 | 2/5 | [16] |
| Futbol – çim, *spin yok* modu | 0.65 | 0.5 | 0.110 | 1 (K=1) | §4 modeli |

> **Uyarı.** Tablo 13'teki $\mu=0.5$ (futbol–çim) ve tenis–sert $\mu=0.6$ **ölçüm değil**,
> literatürdeki top–deri/kauçuk ve krampon–çim aralıklarına dayanan seçimlerdir; yayınlanmış
> bir top–çim ölçümü bu notun taramasında bulunamadı. Hata analizinde $\mu$'yü 0.3–0.8
> aralığında taramak gerekir.

---

## 12. Formül tablosu (hızlı başvuru)

**Tablo 14.** Bu notun ana formülleri. $\mathbf J_n,\mathbf J_t$ birim kütle impulsudur;
$\mathbf J_n=J_n\mathbf n$; $\alpha=I/(mr_b^2)$; $K_t=1+1/\alpha$.

| Konu | Formül | Denk. |
|---|---|---|
| Küre temas fonksiyonu | $g(\mathbf r)=\lvert\mathbf r\rvert-(R+r_b)$ | (2.1) |
| Oblate yüzey | $F=x^2/a_e^2+y^2/a_e^2+z^2/c_p^2-1$; $\mathbf n=\nabla F/\lvert\nabla F\rvert$ | (2.7)–(2.9) |
| Oblate radyal yarıçap | $\varrho_s(\varphi)=[\cos^2\varphi/a_e^2+\sin^2\varphi/c_p^2]^{-1/2}$ | (2.8) |
| Çarpma hızı/bileşenleri | $v_c^2=v_0^2+2\mu(1/R_c-1/r_0)$; $v_t=h/R_c$; $v_n=-\sqrt{v_c^2-v_t^2}$ | (2.4) |
| Çarpma açısı | $\tan\theta_{\rm down}=\lvert v_n\rvert/v_t$ | (2.5) |
| Analitik zaman | $\cos\nu_c=(p/R_c-1)/e$; $M=E-e\sin E$; $\Delta t=(M_c-M_0)/n$ | (2.11) |
| Temas noktası hızı | $\mathbf v_c=\mathbf v-r_b\boldsymbol\omega\times\mathbf n$ | (3.2) |
| Bağıl hız | $\mathbf w=\mathbf v_c-\mathbf u$; $w_n=v_n=\mathbf v\cdot\mathbf n$; $\mathbf w_t=\mathbf w-w_n\mathbf n$ | (3.4) |
| Normal impuls | $J_n=-(1+e_n)v_n^-$; $v_n^+=-e_nv_n^-$ | (4.1)–(4.2) |
| Normal kayıp | $D_n=\tfrac12(1-e_n^2)(v_n^-)^2$ | (4.3) |
| Coulomb konisi | $\lvert\mathbf J_t\rvert\le\mu J_n$ | (4.4) |
| Kayma impulsu | $\mathbf J_t=-\mu J_n\mathbf w_t/\lvert\mathbf w_t\rvert$ | (4.5) |
| Etkin kütle | $K_t=1+1/\alpha$; $\Delta\mathbf w_t=K_t\mathbf J_t$ | (5.2)–(5.3) |
| Durdurma impulsu | $\mathbf J_t^*=-\mathbf w_t/K_t$ (katı küre: $-\tfrac27\mathbf w_t$) | (5.4) |
| Spin güncellemesi | $\boldsymbol\omega^+=\boldsymbol\omega^--\dfrac{1}{\alpha r_b}\mathbf n\times\mathbf J_t$ | (5.5) |
| Stick koşulu | $\lvert\mathbf w_t\rvert/K_t\le\mu J_n$; spin yok küre: $\tan\theta\le\tfrac72\mu(1+e_n)$ | (5.6)–(5.7) |
| Hız güncellemesi | $\mathbf v^+=\mathbf v^-+J_n\mathbf n+\mathbf J_t$ | (5.8) |
| Teğetsel kayıp | $D_t=-(\mathbf J_t\cdot\mathbf w_t^-+\tfrac12K_t\lvert\mathbf J_t\rvert^2)$ | (5.10) |
| Enerji muhasebesi | $\Delta T_{\rm ball}=\mathbf u\cdot\mathbf J_t-D_n-D_t$ | (4.9)/(5.11) |
| Gezegen enerjisi | $\Delta E_{\rm gez}=-\mathbf u\cdot\mathbf J_t$; $\Delta T_{\rm ball}+\Delta E_{\rm gez}=-D\le0$ | (4.10) |
| Dönen çerçeve | $E_{\rm rot}=E-\Omega L_z$ azalmaz | (4.11)–(4.12) |
| Yeni yörünge | $h^+=R_cv_t^+$; $\varepsilon^+=\tfrac12\lvert\mathbf v^+\rvert^2-\mu/R_c$; $a^+=-\mu/(2\varepsilon^+)$; $e^+=\sqrt{1+2\varepsilon^+(h^+)^2/\mu^2}$ | (6.1)–(6.2) |
| Yeniden düşüş | $e_n>0\Rightarrow v_r^+>0\Rightarrow r_p^+<R_c$ → tekrar çarpar | §6.1 |
| Düz zemin | $h_n=He_n^{2n}$; $T=\sqrt{2H/g}\,(1+e_n)/(1-e_n)$; $D=H(1+e_n^2)/(1-e_n^2)$ | (6.4)–(6.6) |
| Yüzeyden açı | $\tan\theta^+=e_n\tan\theta^-$ ($\mu=0$) | [41] |
| Dönen yüzey işi | $\Delta T_{\rm ball}=\mathbf u\cdot\mathbf J_t-D$; $u=\Omega a_e$ ekvatorda | §4.4, 6.3 |
| Etkin yerçekimi | $g_{\rm eff}\simeq g-v_t^2/R$; $h'\simeq(v_n^+)^2/(2g_{\rm eff})$ | §6.2 |
| Sıyırma normal hızı | $\lvert v_n\rvert\simeq\sqrt{\mu(1+3e)/r_p^3}\,\Delta r$ (grazing) | (2.6) |

---

## 13. Sınırlamalar, tuzaklar ve proje önerileri

**Modelin sınırları.**

1. **Anlık, rijit, noktasal temas.** Gerçek çarpmada temas süresi milisaniye mertebesindedir;
   bu süre içinde top ve yüzey şekil değiştirir. Normal ve
   teğetsel deformasyonlar birbiriyle bağlıdır; sabit $e_n$ ve sabit $\mu$ bu süreci temsil
   etmez [43][45][47].
2. **Enerji kaybı mekanizmaları.** Normal kayıp, malzeme içi histerezis, titreşim, ses ve
   plastik deformasyondur [15][22]; teğetsel kayıp sürtünme ısısı ve deformasyondur. Bu not
   bunları tek bir $D_n+D_t$ içinde toplar; sıcaklık artışı, ses ve titreşim ayrı
   çıkarılmaz.
3. **Tangential compliance ve slip reversal.** Rijit Coulomb modeli, $\beta=0$ için bile
   yalnızca "kayma veya yuvarlanma" verir; gerçek toplarda grip-slip, micro-slip ve spin
   tersinmesi görülür [23][45]. Süpertop, golf topu ve hızlı tenis vuruşları için $\beta$
   ve/veya zaman-bağımlı temas modeli gerekir [26][42][43].
4. **Hız bağımlılığı.** $e_n$ ve $\mu$ hız, sıcaklık, nem ve normal yükle değişir
   [11][13][14][15][19][20]. Sabit parametreli model, yüksek hızlı çarpmalarda sistematik
   hata verir.
5. **Yuvarlanma sonrası.** Top yüzeyde yuvarlanmaya başladığında impuls modeli biter; artık
   yuvarlanma direnci, arazi pürüzü ve topun şekli devreye girer. Bu not yalnızca çarpışma
   anını modeller; temas sonrası yuvarlanma not 08/11'in konusudur.
6. **Oblate yüzey.** WGS84 ortalama elipsoidi gezegenin gerçek topoğrafyası değildir; yerel
   yükseklik ve eğim, özellikle sıyırma sınırında kararı değiştirir. $J_2$'li çekim alanında
   yörünge de presesyon yapar; bu notun analitik çarpışma zamanı katı küre + merkezi çekim
   içindir, oblate/J2 için sayısal olay tespiti gerekir (not 07, 11).
7. **Atmosfer.** Sürüklenme, kaldırma, Magnus, şok ve ablasyon kapsam dışıdır; yalnızca
   niteliksel etki ve (7.1) verilmiştir (not 08).
8. **Yüksek hızlı çarpışmalar.** 7 km/s mertebesindeki çarpmada herhangi bir spor topu
   buharlaşır/parçalanır; §9.3'teki örnek yalnızca yazılımın matematiksel doğrulamasıdır,
   fiziksel bir top değildir. Bu tür hızlarda malzeme dayanımı, erozyon ve çoklu parçalanma
   modellenmelidir.
9. **İki cisim yaklaşımı.** Gezegen kütlesi sonlu alınırsa her sekmede gezegen de hafifçe
   hızlanır; toplam momentum ve açısal momentum korunur. Spor topu/gezegen oranı için düzeltme
   $m/M\sim10^{-22}$'dir; küçük asteroitlerde ($m/M$ daha büyük) önemsiz değildir.

**Uygulamadaki tuzaklar.**

- $\theta$'yı bir yerde yüzeyden, başka yerde normalden ölçmek; $e_n$'i tüm hıza değil yalnızca
  normal bileşene uygulamak [41].
- $e_n$'i $e_n^2$ ile karıştırmak: enerji $e_n^2$ ile, hız $e_n$ ile ölçeklenir.
- $\mathbf w_t$ yerine $\mathbf v_t$ kullanmak (spinli top veya dönen yüzeyde hata).
- Dönen yüzeyde $\mathbf u$'yu unutmak veya yanlış yönde (batıya) almak; sağ el kuralı
  $\boldsymbol\Omega\times\mathbf r_s$ doğuya.
- Oblate yüzeyde normali radyal almak; 45°'de 0.192° sapma, 7.9 km/s'de 26 m/s hata.
- Olayı $t=0$'da top yüzeydeyken tetiklemek; $g=0$ başlangıçta olay üretir.
- Kısa sıçramada `max_step`'i büyük tutup olayı kaçırmak; Zeno döngüsüne girmek.
- Impuls sonrası konumu yüzeye yansıtmamak; topun yüzeyin altında başlaması.
- $e_n=1$ ve $\mu>0$'da enerjinin korunacağını sanmak ($\mu>0$ teğetsel enerjiyi kaybettirir).
- Yüzeyi dönen çerçevede "hareketsiz" sanıp inertial hızları kullanmak; $u=\Omega a_e$'yi
  unutmak.

**Proje için öneriler (öncelik sırasıyla).**

1. Çekirdek: küresel gezegen + olay tabanlı impuls modeli; $\mathbf v,\boldsymbol\omega$
   durumu; $e_n,\mu$ sabit; "spin kapalı/açık" anahtarı; enerji/açısal momentum kaydı.
2. Spinli modelde $\alpha$ parametresi; futbol için $2/3$, tenis için $2/3$; testlerde $2/5$.
3. Dönen gezegen: $\mathbf u=\boldsymbol\Omega\times\mathbf r_s$; yüzey hızı ve dönen çerçeve
   enerji kaydı; Jacobi kontrolü.
4. Oblate seçenek: WGS84 $a_e,c_p$; $F$/$G$ olayı; normal $\nabla F$; ekvator şişkinliği
   testi.
5. Sekme modu: ardışık olaylar, `max_bounces`, $v_{\rm thr}/h_{\rm thr}$, Zeno kırıcı; sonuç
   tablosu (her sekmede $t,h,v,\omega$).
6. Test seti: düz zemin $e=0$, $e=1$, $e=0.65$; eğik 30°/15°; §9.3 Kepler zamanı; dönen
   ekvator düşüşü; oblate 45° normali; enerji kapanışı.
7. Daha ileri: $\beta$ (tangential restitution), hız bağımlı $e_n(v_n)$, temas süresi/Hertz
   modeli, atmosfer sürüklemesi (not 08) ve itki (not 09) ile birleştirme.

---

## Kaynaklar

> Aşağıdaki URL'ler 2026-12-27'de okundu. Kategoriler: ansiklopedi/ders notu, resmî standart,
> dergi/makale, yazılım belgesi, açık ders. Kitap atıfları yalnızca ileri okuma içindir;
> bu notta doğrudan sayfa/denklem atfı yapılmadı.

**Ansiklopedi / referans**

1. Wikipedia, *Coefficient of restitution* (Newton restitüsyon yasası; $0\le e\le1$; ITTF 24–26 cm → 0.887–0.923, FIBA 0.758–0.776). https://en.wikipedia.org/wiki/Coefficient_of_restitution
2. Wikipedia, *Jacobi integral* (dönen çerçevede $E-\Omega L_z$; CR3BP; Jacobi sabiti). https://en.wikipedia.org/wiki/Jacobi_integral
3. Wikipedia, *Earth ellipsoid* (oblate elipsoid; WGS84 $a_e,c_p,1/f$; 21.385 km fark). https://en.wikipedia.org/wiki/Earth_ellipsoid
4. Wikipedia, *Earth's rotation* (ekvator hızı ~465.2 m/s; 45°'de ~1184 km/h; kutupta sıfır). https://en.wikipedia.org/wiki/Earth%27s_rotation

**Resmî standart / test yöntemi**

5. FIFA, *FIFA Quality Programme for Footballs — Test Manual, Version 1.2* (2.00 m düşüş; outdoor $e$ 1.35–1.55 m; futsal 0.55–0.65 m; hava düzeltmesi). http://www.omnia-intl.it/eng_FIFA_Quality_Programme_for_Football_Test_Manual_Version1_2.pdf
6. FIFA, *FIFA Quality Programme for Football Turf — Test Manual II: Test Requirements* (2026) (düşey top sekmesi: Quality Pro 0.60–0.85 m; Quality 0.60–1.00 m). https://bekogr.se/wp-content/uploads/2026/06/Turf-Test-Manual-II-v29.pdf

**Dergi / konferans / rapor**

7. *Novel Methodology for Football Rebound Test Method*, Sensors **20**(6), 1688 (2020) (2.00 m düşüş; beton 0.825, suni çim 0.65). https://www.mdpi.com/1424-8220/20/6/1688
8. *Coefficient of Restitution of a Tennis Ball*, ISJOS **1**(1) (2008) (254 cm → 135–147 cm; $e=0.728$–$0.759$, hava ihmal). http://isjos.org/pdfs/ISJOS_v1_p2.pdf
9. Ebdon et al., *Interspecific comparisons of C3 turfgrass for tennis use: II. Investigation of ball friction, ball bounce, and associated factors in replicated grass courts*, Crop Science (2021) (tenis–çim COR 0.568–0.660; COF 0.594–0.760). https://acsess.onlinelibrary.wiley.com/doi/full/10.1002/csc2.20277
10. *Soccer Ball Interactions on Wet and Dry Turfgrasses at Various Mowing Heights* (University of Tennessee, 2024) (futbol–çim COR %56–76; kuru %56–69). https://trace.tennessee.edu/entities/publication/2ae24bec-7464-40d9-ba50-18f611c3b24f
11. N. Wiart, J. Kelley, D. James, T. Allen, *Effect of temperature on the dynamic properties of soccer balls*, Proc. IMechE Part P **225**(4), 189–198 (2011) ($e_n=0.73\pm0.02$ 0°C; $0.82\pm0.03$ 40°C, $\le22$ m/s). https://journals.sagepub.com/doi/abs/10.1177/1754337111411644
12. *Coefficient of restitution of sports balls: A normal drop test*, IOP Conf. Ser.: Mater. Sci. Eng. **36**, 012038 (2012) (masa tenisi–çelik/ahşap değerleri). https://iopscience.iop.org/article/10.1088/1757-899X/36/1/012038/pdf
13. *Impact Velocity and Coefficient of Restitution of a Table Tennis Ball*, ISJOS **15** (2022) (COR hızla lineer azalır; 0.019/(m/s)). http://isjos.org/pdfs/ISJOS_v15_p2.pdf
14. *Tennis physics, anyone?*, Physics Today **61**(9), 84 (2008) (çoğu spor topu $e_y$ 0.5–0.8; hızla hafif düşer). https://pubs.aip.org/physicstoday/article/61/9/84/413456/Tennis-physics-anyone-After-a-tennis-ball-lands-on
15. *Influence of Temperature and Impact Velocity on the Coefficient of Restitution*, NASA Technical Memorandum 106485 / ARL-MR-135 (1994) (COR'un sıcaklık ve hıza bağlılığı; 316 SS, M50, bakır). https://ntrs.nasa.gov/citations/19950004401
16. *Material Contact Properties Table* (MSC ADAMS; kuru çelik–çelik $\mu_s=0.70$, $\mu_k=0.57$, $e=0.80$; yağlı 0.23/0.16). https://atc.sjf.stuba.sk/files/mechanika_vms_ADAMS/Contact_Table.pdf
17. *Applied Mechanics II, Dynamics — Lecture 17: Ch. 15, Sec. 4–7* (tipik $e$: çelik–çelik 0.5–0.8, ahşap 0.4–0.6, kurşun 0.12–0.18, cam 0.93–0.95). https://albertsk.org/wp-content/uploads/2013/08/ho2_scee271-ch15-sec4-7.pdf
18. *Determination of the coefficient of restitution upon contact…*, IOP J. Phys.: Conf. Ser. **2131**, 032087 (2021) (çelik–çelik $R=0.88$; çelik–alüminyum 0.46). https://iopscience.iop.org/article/10.1088/1742-6596/2131/3/032087/pdf
19. A. M. Tan, Y. Weizman, F. Alam, F. K. Fuss, *The Coefficient of Friction of Soccer Balls*, Proceedings **49**(1), 92 (2020) (top–deri COF 0.37–0.62; ortalama 0.45; slip-stick). https://www.mdpi.com/2504-3900/49/1/92
20. R. Verhelst, P. Verleysen, J. Degrieck, S. Rambour, G. Schoukens, *Finite element modelling and experimental study of oblique soccer ball bounce*, J. Sports Sci. (2011) (top–SBR kauçuk $\mu=0.78$; $\mu<0.6$ sürekli kayma, $\mu>0.6$ yuvarlanma/spin tersinmesi). https://doi.org/10.1080/02640414.2011.587443
21. F. Vachon, *Influence of sole material and configuration on three types of European football surfaces*, ISSS (krampon–doğa çim 0.64–0.72; dolgulu suni çim 0.76–0.85). https://www.isss-sportsurfacescience.org/downloads/documents/G616R0ZADF_Sole_Mat_Friction_Vachon.pdf
22. R. Cross, *The bounce of a ball*, Am. J. Phys. **67**, 222–227 (1999) (dinamik histerezis; tenis, beyzbol, golf, süpertop, çelik bilye). https://pubs.aip.org/aapt/ajp/article/67/3/222/1055278/The-bounce-of-a-ball
23. R. Cross, *Grip-slip behavior of a bouncing ball*, Am. J. Phys. **70**, 1093 (2002) (gerçek toplar yuvarlanmaz; grip-slip; spin beklenenden büyük). https://pubs.aip.org/aapt/ajp/article/70/11/1093/1045550/Grip-slip-behavior-of-a-bouncing-ball
24. R. Cross, *Bounce of a spinning ball near normal incidence*, Am. J. Phys. **73**, 914 (2005) ($e_x$ tanımı; spinli topun eğik sekmesi; süpertop). https://www.physics.sydney.edu.au/~cross/PUBLICATIONS/31.%20Spin.pdf
25. R. Cross, *Measurements of the horizontal coefficient of restitution for a superball and a tennis ball*, Am. J. Phys. **70**, 482 (2002) (süpertop yatay COR 0.76; tenis topu değişken). https://pubs.aip.org/aapt/ajp/article/70/5/482/1055820/Measurements-of-the-horizontal-coefficient-of
26. R. Cross, *Impact behavior of a superball*, Am. J. Phys. **83**, 238 (2015) (geri spinle geri sekme, spin tersinmesi; sürtünme kuvveti geçmişi). https://pubs.aip.org/aapt/ajp/article-abstract/83/3/238/1057893
27. R. L. Garwin, *Kinematics of an Ultraelastic Rough Ball*, Am. J. Phys. **37**, 88 (1969) (tam pürüzlü elastik top; 3/7, 10/7; spin tersinmesi). https://rlg.fas.org/superball.pdf
28. Illustrated Physics, *The ball that comes back from under the table* ($\mathbf v'=\mathbf v-\tfrac27(1+\beta)\mathbf u$; $\tfrac57$; eşikler $\tfrac74$ ve $\tfrac72\mu(1+e)$; enerji). https://illustrated-physics.com/essays/the-ball-that-comes-back-from-under-the-table
29. Illustrated Physics, *The bounces that add up to a stop* (geometrik seri; $e=0.8$, 1 m → 4.064 s; Zeno). https://www.illustrated-physics.com/essays/the-bounces-that-add-up-to-a-stop
30. *How long does it take a bouncing ball to bounce an infinite number of times?*, Phys. Educ. **39**, F16 (2004) (toplam süre; seri). https://iopscience.iop.org/article/10.1088/0031-9120/39/1/F16/pdf
31. LibreTexts, *Classical Mechanics* (Tatum), §5.2 *Bouncing Balls* ($h=h_0(1+e^2)/(1-e^2)$; $t=t_0(1+e)/(1-e)$). https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Classical_Mechanics_(Tatum)/05%3A_Collisions/5.02%3A_Bouncing_Balls
32. MFlowCode, *Moving-Body Kinematics and Wall Collisions* (küre-duvar rijit gövde Coulomb modeli; kayma $v_t'=v_t-\mu(1+e)|v_n|$; stick $v_t'=\tfrac57v_t$; koşul $\tan\theta\ge3.5\mu(1+e)$). https://mflowcode.github.io/documentation/validation_moving_kinematics.html
33. SciPy, *scipy.integrate.solve_ivp* (events, terminal, direction; işaret değişimi; adımda birden çok geçiş uyarısı). https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html
34. SciPy, *scipy.optimize.brentq* (Brent yöntemi; işaret değiştiren aralık; xtol/rtol). https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.brentq.html
35. SciPy kaynak kodu, *scipy/integrate/_ivp/ivp.py* (olay denkleminin `brentq` ile çözülmesi; `direction`, `terminal`). https://github.com/scipy/scipy/blob/main/scipy/integrate/_ivp/ivp.py
36. OpenStax, *University Physics Vol. 1*, §9.2 *Impulse and Collisions* (impuls-momentum teoremi $\mathbf J=\Delta\mathbf p$). https://openstax.org/books/university-physics-volume-1/pages/9-2-impulse-and-collisions
37. OpenStax, *University Physics Vol. 1*, §9.4 *Types of Collisions* (elastik, inelastik, tamamen inelastik). https://openstax.org/books/university-physics-volume-1/pages/9-4-types-of-collisions
38. MIT OpenCourseWare 8.01SC, *Classical Mechanics*, Ch. 15 *Collision Theory* (restitüsyon; enerji kaybı $\tfrac12\mu(v_{rel}^2)(1-e^2)$). https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter15.pdf
39. Cambridge DAMTP, *Chapter 5: Impulses and Collisions* (Newton restitüsyon yasası; momentum korunumu; enerji kaybı). https://www.damtp.cam.ac.uk/user/reh10/lectures/ia-dyn-chapter5.pdf
40. MIT OpenCourseWare 16.07 Dynamics, *Lecture 9: Linear Impulse and Momentum; Collisions* (eğik çarpışmada teğetsel momentum korunumu; normalde restitüsyon). https://ocw.mit.edu/courses/16-07-dynamics-fall-2009/a867999737497c79fd8ffe97641c503f_MIT16_07F09_Lec09.pdf
41. OpenEngineering, *Oblique Impact* (ECOR1034) (restitüsyon yalnızca normal doğrultuda; $\tan\theta_2=e\tan\theta_1$; yüzeyden ölçülen açı). https://openengineering.ca/ecor1034/impulse-and-momentum/lessons/07-oblique-impact.html
42. S. W. Biber, K. M. Jones, A. R. Champneys, R. Green, R. Szalai, *Measurements and linearized models for golf ball bounce*, arXiv:2302.02758 (2023) (rijit sürtünmeli model; fit $r\approx0.54/0.26$, $\mu\approx1.0$; tangential/spin hataları). https://arxiv.org/abs/2302.02758
43. S. W. Biber, A. R. Champneys, R. Szalai, *Analysis of point-contact models of the bounce of a hard spinning ball on a compliant frictional surface*, arXiv:2208.11685 (2022) (rijit model kayma tersinmesini yakalayamaz; tangential compliance şart). https://arxiv.org/abs/2208.11685
44. H. Hayakawa & H. Kuninaka, *Theory of the inelastic impact of elastic materials*, arXiv:cond-mat/0312005 (2003) (normal/eğik çarpışma teorileri; Walton & Maw karşılaştırması; $e,\mu$ hız/açıya bağlı). https://arxiv.org/abs/cond-mat/0312005
45. N. Maw, J. R. Barber, J. N. Fawcett, *The oblique impact of elastic spheres*, Wear **38**, 101–114 (1976) (Hertz teması; stick/slip bölgeleri; rijit gövde yaklaşımının orta açılarda yetersizliği). https://public.websites.umich.edu/jbarber/Wear1976.pdf
46. learn.physics-simulation.org, *Rigid Body Collisions* (impuls tabanlı çarpışma; $\mathbf u=\mathbf v+\boldsymbol\omega\times\mathbf r$; etkin kütle; sürtünme impulsu). https://learn.physics-simulation.org/examples/rigid_body_collision.html
47. R. M. Brach, *Formulation of rigid body impact problems using generalized coefficients*, Int. J. Eng. Sci. **36**(1), 61–71 (1998) (küre–duvar; $2/7$; enerji kaybı $\tfrac12m(1-e_n^2)v_n^2+\tfrac12m\tfrac27(\mu/\mu_0)(2-\mu/\mu_0)v_t^2$). https://www.brachengineering.com/content/publications/IntJEngSci-1998-Ray-Brach.pdf
48. *Contact and Friction Simulation for Computer Graphics* (SIGGRAPH 2021 course notes) (Coulomb konisi $|\boldsymbol\lambda_t|\le\mu\lambda_n$; slip/stick ayrımı). https://siggraphcontact.github.io/assets/files/SIGGRAPH21_friction_contact_notes.pdf
49. MathWorks, *Simulation of Bouncing Ball* (Zeno; sonsuz sekmenin sonlu toplam süresi; analitik durma zamanı). https://www.mathworks.com/help/simulink/slref/simulation-of-a-bouncing-ball.html
50. *An Apparatus to Evaluate the Pace of Baseball Field Playing Surfaces* (Pennbounce, 2007) (beyzbol–tın/çim COR değerleri). https://plantscience.psu.edu/research/centers/ssrc/documents/pennbounce.pdf/@@download/file/pennbounce.pdf
51. R. Cross, *Generation of ball spin* (University of Sydney web demonstration) (süpertop $e_x\approx0.6$; çoğu top $e_x\approx0.1$–0.2). https://www.physics.usyd.edu.au/~cross/SPIN%20GENERATION/Spin%20Generation.htm
52. OpenStax, *University Physics Vol. 1*, §10.5 *Calculating Moments of Inertia* (katı küre $I=\tfrac25mR^2$; ince kabuk için standart sonuç $\tfrac23mR^2$). https://openstax.org/books/university-physics-volume-1/pages/10-5-calculating-moments-of-inertia
53. L. Alaways & N. Krumenacker, *Determining Friction Coefficients for Round Balls by Using Center-of-Pressure*, Procedia Engineering **34**, 491–495 (2012) (futbol topu–ahşap/deri COF; [19]'da özetlenen değerler). https://doi.org/10.1016/j.proeng.2012.04.084

> **Standart kitaplar (ileri okuma, doğrudan sayfa atfı yapılmadı):** H. D. Curtis, *Orbital
> Mechanics for Engineering Students*; D. A. Vallado, *Fundamentals of Astrodynamics and
> Applications*; R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*;
> W. J. Stronge, *Impact Mechanics*; R. M. Brach, *Mechanical Impact Dynamics*.

---

> **Not.** Bu notta öne sürülen her önemli iddia ya yukarıdaki erişilebilir kaynaklardan en
> az biriyle desteklenmiş ya da bu notta açıkça türetilmiştir. Kaynaklardan alınan deneysel
> değerlerin belirsizliği ve geçerlilik koşulları ilgili tabloda belirtilmiştir. Sayısal
> örnekler §1'deki sabitlerle bu notun kendi hesabıdır; yuvarlama nedeniyle son haneler
> farklı olabilir.
