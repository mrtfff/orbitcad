# 01 — Gravitasyon Temelleri (Gravitation Foundations)

> **Proje:** Gezegen etrafında yatay/eğik fırlatılan nesnenin yörüngesi — fizik/matematik araştırma + hesap aracı
> **Dosya:** `arastirma/01-gravitasyon-temelleri.md`
> **Erişim tarihi:** 2026-12-27 (aşağıdaki tüm URL'ler bu tarihte okundu)
> **Durum:** Derin araştırma notu. Türetmeler + sayısal doğrulama + Python uygulama notları. Prototip kodu değil.
> **Bağlantılı dosyalar:** 02 (iki-cisim denkliği), 03 (Kepler/zaman), 04 (fırlatma), 05 (kaçış/SOI), 06 (dönen çerçeve), 07 (J2/basıklık), 12 (küçük cisimler)

## 0. Yönetici özeti (TL;DR)

1. **Yasa:** $\mathbf{F}_{12}=-G\,m_1m_2\,(\mathbf{x}_1-\mathbf{x}_2)/|\mathbf{x}_1-\mathbf{x}_2|^3$; nokta kütleler ve **örtüşmeyen küresel simetrik** cisimler için tamdır. Alan ve potansiyel **süperpoze** olur (skaler toplam).
2. **$G$ = 6.67430(15)×10⁻¹¹ m³ kg⁻¹ s⁻²** (CODATA 2022; bağıl standart belirsizlik 2.2×10⁻⁵). Ölçümler arası saçılma hâlâ büyük: $G$ "en zor ölçülen" temel sabit; buna karşılık **$\mu=GM$** çok daha kesin (IAU nominal değerleri tanım gereği tam).
3. **Kabuk teoremi:** küresel simetrik bir cismin dışında alan nokta kütle gibidir; içinde yalnızca **$m(r)$** (yarıçap içinde kalan kütle) çeker: $g(r)=-Gm(r)/r^2$. Düzgün kürede $g\propto r$ (harmonik), kabuk içinde $g=0$ ama **potansiyel $-GM/R$ sabit ve sıfır değil**.
4. **Yüzey çekimi:** $g=GM/R^2=\tfrac{4}{3}\pi G\rho R$. $R,M,g,\rho$ dörtlüsünden **herhangi ikisi** diğer ikisini belirler (tam bağlantılı girdi; hangi ikisinin "birincil" olduğu tanımlanmalı).
5. **Hızlar:** $v_c=\sqrt{\mu/r}$, $v_{\rm esc}=\sqrt{2\mu/r}=\sqrt2\,v_c$; yüzeyde $v_c=\sqrt{gR}$. **Potansiyel enerji negatiftir** ($U(\infty)=0$ referansı); özgül potansiyel $-\mu/r$, özgül enerji $\varepsilon=v^2/2-\mu/r$.
6. **Bağlanma enerjisi:** düzgün küre için $U=-\tfrac{3}{5}GM^2/R$ (Dünya: $-2.24\times10^{32}$ J, 37.5 MJ/kg). Asteroitlerde gözlenen **2.2 saatlik spin bariyeri** bu ölçekten çıkar: $P_{\rm crit}=\sqrt{3\pi/(G\rho)}\approx2.09$ h ($\rho=2500$ kg/m³).
7. **Küre içi serbest düşme:** $\ddot r=-\tfrac{4}{3}\pi G\rho\,r$ → basit harmonik hareket; Dünya için tam tur 84.3 dk, **tünel geçişi 42.2 dk** (gerçek yoğunluk profiliyle 38 dk, Klotz 2015).
8. **Dönme/basıklık köprüsü:** ekvatorda merkezkaç $\omega^2R$ (Dünya 0.0339 m/s², $g$'nin %0.35'i); kutuplarda sıfır. Gerçek ekvator $g$'sini (9.780) açıklamak için **J₂ terimi** gerekir (+0.016 m/s²). Ayrıntı → dosya 06/07.

---

## 1. Notasyon ve birimler

| Sembol | Anlam | SI birimi |
|---|---|---|
| $G$ | Newton çekim sabiti | m³ kg⁻¹ s⁻² |
| $\mu = GM$ | standart çekim parametresi (gravitational parameter) | m³ s⁻² |
| $M,\ m$ | çeken (merkez) / test kütlesi | kg |
| $R$ | cisim yarıçapı (hangi yarıçap? §4.3) | m |
| $\rho$ | ortalama (veya yerel) yoğunluk | kg m⁻³ |
| $m(r)$ | $r$ yarıçapı içinde kalan kütle | kg |
| $g$ | çekim ivmesi (alan büyüklüğü) | m s⁻² |
| $\Phi$ | çekim potansiyeli (birim kütle başına enerji) | m² s⁻² = J kg⁻¹ |
| $U$ | toplam çekim potansiyel enerjisi | J |
| $v_c,\ v_{\rm esc}$ | dairesel (dolansal) hız, kaçış hızı | m s⁻¹ |
| $\omega,\ T$ | açısal hız, periyot | rad s⁻¹, s |
| $J_2$ | ikinci zonla harmonik katsayısı (basıklık) | boyutsuz |

**Konvansiyon:** Bu notta vektörler kalın ($\mathbf{x}$), birim vektör şapkalı ($\hat{\mathbf{r}}$), skaler büyüklükler italik. Potansiyel için $\Phi\le 0$ ve $\Phi(\infty)=0$ seçilir (bu tamamen bir **referans seçimidir**; sadece farklar fizikseldir [16]). "Yukarı" ve "aşağı" terimleri kullanılmaz; "dışa/içe radyal" kullanılır.

---

## 2. Newton'un evrensel çekim yasası

### 2.1 Skaler ve vektörel form

İki nokta kütle için (skaler): [14]

$$F=\frac{G\,m_1m_2}{r^2}.$$

Vektörel form (1'in konumu $\mathbf{x}_1$, 2'nin konumu $\mathbf{x}_2$, $\mathbf{r}=\mathbf{x}_1-\mathbf{x}_2$, $r=|\mathbf{r}|$):

$$\mathbf{F}_{12}=-G\,m_1m_2\,\frac{\mathbf{x}_1-\mathbf{x}_2}{|\mathbf{x}_1-\mathbf{x}_2|^3}
=-G\,\frac{m_1m_2}{r^2}\,\hat{\mathbf{r}},\qquad \hat{\mathbf{r}}=\frac{\mathbf{x}_1-\mathbf{x}_2}{r}.$$

- İşaret: kuvvet **çekicidir**; $\mathbf{F}_{12}$ daima 1'i 2'ye doğru çeker. OpenStax biçimi $\mathbf{F}_{12}=+Gm_1m_2\hat{\mathbf{r}}_{12}/r^2$ ile $\hat{\mathbf{r}}_{12}$'yi 1'den 2'ye yönlendirir [14]; iki yazım aynı şeydir, **üniter vektörün yönü kadar işaret konvansiyonu da açıkça tanımlanmalıdır**.
- Newton'un üçüncü yasası: $\mathbf{F}_{21}=-\mathbf{F}_{12}$ [14].
- Kütleçekimi **merkezî (central) kuvvettir** (kuvvet iki kütleyi birleştiren doğru boyunca) → **muhafazakârdır** (conservative), potansiyel tanımlanabilir [19].

**Alan (field) kavramı:** $\mathbf{g}(\mathbf{x})\equiv\mathbf{F}/m$; kütle $M$ orijinde ise [15][20]

$$\mathbf{g}(\mathbf{x})=-\frac{GM}{r^2}\hat{\mathbf{r}},\qquad \mathbf{F}(\mathbf{x})=-G\,\frac{Mm}{|\mathbf{x}-\mathbf{x}_0|^3}(\mathbf{x}-\mathbf{x}_0),$$

ve potansiyel $\Phi=-GM/r$ ile $\mathbf{g}=-\nabla\Phi$ [20][19]. Alan çizgileri radyal içe doğru; yoğunluk $1/r^2$ ile azalır — bu, **3B uzayda akının $4\pi r^2$ küresine yayılmasının geometrik sonucudur** [14]. (2B'de $1/r$, 1B'de sabit olurdu; $\Phi$'nin logaritmik/doğrusal olması bu yüzden 3B'ye özgüdür.)

### 2.2 Süperpozisyon (superposition)

Kütleçekimi **süperpozisyon ilkesine** uyar [19]: birden çok kaynak için

$$\mathbf{g}(\mathbf{x})=-G\sum_i m_i\,\frac{\mathbf{x}-\mathbf{x}_i}{|\mathbf{x}-\mathbf{x}_i|^3},
\qquad
\Phi(\mathbf{x})=-G\sum_i\frac{m_i}{|\mathbf{x}-\mathbf{x}_i|},$$

sürekli dağılım için $\Phi(\mathbf{x})=-G\int \rho(\mathbf{x}')\,d^3x'/|\mathbf{x}-\mathbf{x}'|$. **Alanlar vektör olarak, potansiyeller skaler olarak toplanır.** Bu, kabuk teoreminin ispatının temelidir (küre = kabukların toplamı).

Diferansiyel (alan) formu: $\nabla\cdot\mathbf{g}=-4\pi G\rho$; potansiyel için **Poisson denklemi** $\nabla^2\Phi=4\pi G\rho$ [30][20]. Boş uzayda $\nabla^2\Phi=0$ (Laplace).

> **Tuzak (self-interaction):** Bir cisim kendi alanından kuvvet görmez; toplamda $\mathbf{F}=\sum_{i<j}$ çiftler bir kez sayılır. Enerji hesaplarında bu yüzden $\tfrac12$ çarpanı çıkar: $U=\tfrac12\int\rho\Phi\,dV$.

### 2.3 Geçerlilik alanı ve uç durumlar

| Durum | Durumun geçerliliği |
|---|---|
| Nokta kütleler | **Tam.** ($r\to0$'da $\Phi\to-\infty$: tekillik; gerçek cisimlerde $r<R$'de iç çözüm kullanılır) |
| Küresel simetrik, örtüşmeyen cisimler | **Tam** (dış bölgede); $r$ merkezden merkeze [14][19] |
| Küresel olmayan cisimler, $r\gg$ boyut | Yaklaşık; hata $\sim (R/r)^2$ mertebesinde (kuadrupol) → J₂, §3.5 |
| Örtüşen/uzun cisimler (çubuk, disk, halka) | Nokta-kütle yasası **yanlış**; $F\propto1/r^2$ değil [29] |
| Görelilik | Newton limiti: $v/c\ll1$ **ve** $\lvert \Phi\rvert /c^2\ll1$ [20]. Dünya: $GM/(Rc^2)=6.96\times10^{-10}$; Güneş: $2.12\times10^{-6}$ |
| Güneş Sistemi gözlemleri | Newton yasası gezegen yörüngelerini yüksek doğrulukla verir; **her uzay aracı** Newton ile gönderildi; sapmalar: Merkür günberi, ışık sapması [18] |
| Laboratuvar/yerel testler | Poisson denklemi Güneş Sistemi ölçeğinde ~$10^{-9}$ doğrulukla test edilmiş [20] |

**Uç durum / dikkat:** (i) $G$ sabit varsayımı: kütleçekimin evrensel olduğu ve bileşime bağlı olmadığı kabul edilir [14]; (ii) Newton yasası **anlık etki** (action-at-a-distance) varsayar; GR'de dalgalar $c$ ile yayılır [18] — proje kapsamı iki-cisim Newton olduğundan bu notta GR yalnızca sınır olarak anılır.

### 2.4 $G$ sabiti — CODATA 2022

| Büyüklük | Değer |
|---|---|
| $G$ | **6.674 30 × 10⁻¹¹ m³ kg⁻¹ s⁻²** |
| Standart belirsizlik $u(G)$ | 0.000 15 × 10⁻¹¹ m³ kg⁻¹ s⁻² |
| Bağıl standart belirsizlik | **2.2 × 10⁻⁵** (22 ppm) |
| Kısaltılmış yazım | 6.674 30(15) × 10⁻¹¹ |
| Kaynak | CODATA 2022 önerilen değerleri [1][3] |

- CODATA 2022 değerleri, 31 Aralık 2022'ye kadar mevcut tüm deneysel ve teorik veriyi kullanan bir **en küçük kareler uyumudur (least-squares adjustment)** [3].
- CODATA 2022 sayfası değeri "Source: 2022 CODATA" etiketiyle verir [1]; bu değer 2018 önerisiyle de aynıdır (6.674 30(15)×10⁻¹¹) — bu notta 2018 değeri ayrıca doğrulanmadı.
- **Standart yerçekimi ivmesi** $g_n=9.80665$ m s⁻² **tanım gereği tamdır** (1901 CGPM; CODATA 2022'de "exact") [2][33]. Bu, *ölçülen* yerel $g$ (9.82 civarı) ile **karıştırılmamalıdır**.
- Cavendish (1798) burulma terazisiyle $G$'yi ölçtü ve **Dünya'nın kütlesini** hesapladı [14][15].

**Neden "en zor sabit"?** 2017 tarihli gözden geçirme: "birçok açıdan doğru ölçülmesi en zor temel sabit"; son 30 yılda 12'den fazla hassas ölçüm var, ancak noktaların saçılması kendi belirsizliklerinden **çok daha büyük** (Birge oranı ~5); o tarihte bağıl belirsizlik 4.7×10⁻⁵ idi [4]. 2026'da NIST'te BIPM burulma düzeneğinin replikasyonu $G=6.67387(38)\times10^{-11}$ (bağıl 5.7×10⁻⁵) verdi; bu, BIPM değerinden 2.5×10⁻⁴ bağıl olarak **düşük** [5]. Yani ölçümler hâlâ tam örtüşmüyor; CODATA 2022 belirsizliği (22 ppm) bu saçılmayı yansıtır ve pratikte $G$'ye 22 ppm'den daha iyi güvenilmemelidir.

**Kritik sonuç — $G$ yerine $\mu=GM$:** $G\times M$ çarpımının bağıl belirsizliği, $G$'ninki kadardır (22 ppm). Oysa gezegen kütle-parametresi $\mu$ yörünge/uzayaracı izlemesinden doğrudan, çok daha kesin ölçülür; IAU 2015 Res. B3, "$G$ hâlihazırda en az kesin belirlenmiş sabitlerden biridir; oysa $GM_\odot$ çarpımının hatası beş büyüklük mertebesi (~10⁵ kat) daha küçüktür" diyerek **nominal ($GM$) değerlerini tanım gereği tam** ilan etmiştir [6]:

| Nominal sabit | Değer (tam) |
|---|---|
| $(GM)_\odot^{\rm N}$ | 1.327 124 4 × 10²⁰ m³ s⁻² |
| $(GM)_{\rm E}^{\rm N}$ | **3.986 004 × 10¹⁴ m³ s⁻²** |
| $(GM)_{\rm J}^{\rm N}$ | 1.266 865 3 × 10¹⁷ m³ s⁻² |
| $R_{\rm eE}^{\rm N},\ R_{\rm pE}^{\rm N}$ | 6.378 1 × 10⁶ m ; 6.356 8 × 10⁶ m |
| $R_{\rm eJ}^{\rm N},\ R_{\rm pJ}^{\rm N}$ | 7.149 2 × 10⁷ m ; 6.685 4 × 10⁷ m |

NASA Fact Sheet'in $GM$ değerleri bu nominal değerlerle uyumludur (Dünya 0.39860×10⁶ km³/s² = 3.9860×10¹⁴; Jüpiter 126.687×10⁶ = 1.26687×10¹⁷; Mars 0.042828×10⁶ = 4.2828×10¹³; Ay 0.00490×10⁶ = 4.90×10¹²) [8][9][10][11].

> **Araç için karar:** iç hesapta **$\mu$ birincil** tutulur; $M$, $\mu/G$ olarak *türetilir* ve $G$'nin belirsizliği yalnızca "M (kg)" sütununda görünür. Böylece $g,v_c,v_{\rm esc}$, 22 ppm'lik $G$ hatasından kurtulur.

---

## 3. Kabuk teoremi (shell theorem)

### 3.1 İki teorem (Newton, Principia, 1687)

1. **Dışarıdan:** küresel simetrik bir cisim, dışarıdaki bir noktayı, tüm kütlesi **merkezde toplanmış** gibi çeker [29][21].
2. **İçeriden:** ince, küresel simetrik bir kabuk, içindeki bir noktaya **net kuvvet uygulamaz** [29][21].

**İspat fikri (geometrik, iç nokta):** İç noktadan, iki karşıt yöne katı açısı $d\Omega$ olan bir koni çizilir. Kabuğu $dA_1,dA_2$'de keser: $dA_1/r_1^2=dA_2/r_2^2=d\Omega$ → $dm_1/r_1^2=dm_2/r_2^2=\sigma d\Omega$. Bu iki parçanın kuvvetleri eşit büyüklükte, zıt yönde → **iptal**. Tüm çiftler için geçerli → net alan sıfır [24][21].

**İspat (Gauss):** $\oint_S\mathbf{g}\cdot d\mathbf{A}=-4\pi G\,M_{\rm enc}$ [30]; küresel simetrik $r$ yarıçaplı küresel yüzeyde alan sabit büyüklükte ve radyaldir → $4\pi r^2 g(r)=-4\pi G M(<r)$. Bu, **Gauss yasası ile Poisson denkleminin** doğrudan sonucudur [21]. Not: $G$'nin önündeki 4π, SI'daki tanımdan değil, $\nabla^2(1/r)=-4\pi\delta(\mathbf{x})$ kimliğinden gelir.

### 3.2 İnce kabuk (yarıçap $R$, kütle $M$, kütle alansal yoğunluk $\sigma=M/4\pi R^2$)

$$\mathbf{g}=\begin{cases}0, & r<R,\\[2pt]-\dfrac{GM}{r^2}\hat{\mathbf{r}}, & r>R,\end{cases}
\qquad
\Phi=\begin{cases}-\dfrac{GM}{R}, & r\le R\ \ (\text{sabit}),\\[6pt] -\dfrac{GM}{r}, & r\ge R.\end{cases}$$

- **En sık yapılan hata:** "alan sıfır → potansiyel de sıfır" değil! Kabuk içinde $\Phi=-GM/R$ **sabittir ama sıfır değildir** [19]. (Elektrostatikteki iletken küre kabuğuyla birebir aynı durum [19].)
- $r=R$'de $\Phi$ süreklidir; $\mathbf{g}$ içeride $0$, dışarıda $GM/R^2$ olduğundan yüzeyde **sıçrar** (sonlu kalınlıkta bir kabukta geçiş sürekli olur).
- Neden $r<R$ için 0: dışarıdaki tüm kabuklar için **$M_{\rm enc}=0$**. Bu, **herhangi bir küresel simetrik dış kabuk katmanı için de doğrudur** (aynı merkezli halka/kabuklar) [19][25].

### 3.3 Düzgün yoğunluklu küre ($\rho=$ sabit, $r\le R$)

Küre = sonsuz ince kabukların toplamı; dışarıdaki nokta için tüm kabuklar nokta kütle gibi → **dış alan** $-GM/r^2$ (kütle dağılımı ne olursa olsun, küresel simetrikse) [19][29].

İç bölge: $m(r)=\rho\tfrac43\pi r^3=M\,(r/R)^3$; kabukların dışındakiler etkisiz:

$$\mathbf{g}(r)=-\frac{G\,m(r)}{r^2}\hat{\mathbf{r}}
=-\frac{GM}{R^3}\,\mathbf{r}=-\frac{4}{3}\pi G\rho\,\mathbf{r}\qquad(r\le R).$$

$$\Phi(r)=-\frac{GM\left(3R^2-r^2\right)}{2R^3}=\frac{2\pi G\rho}{3}\left(r^2-3R^2\right)\qquad(r\le R).$$

[23]

Kontrol noktaları: $\Phi(0)=-\tfrac{3GM}{2R}$ (merkez), $\Phi(R)=-GM/R$ (yüzey; ikisi de sürekli [23]); $\Delta\Phi=\Phi(R)-\Phi(0)=+\tfrac{GM}{2R}$ (yani $GM/(2R)$ derinlik kazancı). $g(r)$ alanı $r$'de doğrusal → **basit harmonik hareket**, $r=R$'de maksimum.

### 3.4 Genel küresel simetrik $m(r)$ (küresel simetrik ama düzgün olmayan yoğunluk)

$$\rho=\rho(r)\ \Rightarrow\ m(r)=4\pi\int_0^r \rho(r')\,r'^2\,dr',\qquad M\equiv m(R).$$

$$\boxed{\ \mathbf{g}(r)=-\frac{G\,m(r)}{r^2}\,\hat{\mathbf{r}}\ }\qquad\text{ve}\qquad
\boxed{\ \Phi(r)=-G\int_r^\infty\frac{m(r')}{r'^2}\,dr'=-G\left[\frac{m(r)}{r}+\int_r^\infty 4\pi\rho(r')\,r'\,dr'\right]\ }$$

(kısmî integral; ikinci yazım Bovy'nin küresel potansiyel formudur [21]). $r\ge R$ ise $m(r)=M$ → Kepler; $\Phi=-GM/r$.

- Yorum: **$r$ içindeki her kabuk nokta kütle gibi katkı verir, $r$ dışındaki her kabuk sıfır alan verir** — ama dış kabukların **sabit potansiyel katkısı** kalır (yukarıdaki ikinci terim).
- Dünya gibi katmanlı cisimlerde bu tam geçerli (yoğunluk $\rho(r)$): $g(r)$ önce artar (yoğun çekirdek), sonra azalır. **Düzgün modelin verdiği $g(r)\propto r$ gerçek Dünya'da yanlıştır.**
- $r<R$ için kaçış hızı (küresel simetrik dağılım, dış sınır $R$): enerji korunumu ile
  $$v_{\rm esc}^2(r_{\rm start})=2\left[\Phi(\infty)-\Phi(r_{\rm start})\right]=2G\int_{r_{\rm start}}^\infty \frac{m(r')}{r'^2}dr'.$$
  Düzgün küre için bu $\;v_{\rm esc}^2(r)=\dfrac{GM}{R^3}(3R^2-r^2)\;$ verir; $r=R$'de $\sqrt{2GM/R}$, $r=0$'da $\sqrt{3GM/R}$ (merkezden kaçış yüzeyden $\sqrt{1.5}=1.2247\times$ kolaydır). Dünya: 11.186 → 13.70 km/s (merkezden, düzgün modelle).

### 3.5 Küresel olmayan şekiller neden sapma yaratır (J₂'ye köprü)

Küresel simetrik olmayan bir dış alan, çok kutuplu (multipole) açılım gerektirir. Uzunluk ölçeği $R$, referans yarıçap; $(r,\theta)$ küresel koordinat ( $\theta$ = kutup açısı / colatitude):

$$\Phi(r,\theta)=-\frac{GM}{r}\left[1-\sum_{n=2}^{\infty}J_n\left(\frac{R}{r}\right)^n P_n(\cos\theta)\right],\qquad
P_2(\cos\theta)=\tfrac12(3\cos^2\theta-1),$$

küresel simetrik terim $n=0$ (ve kütle merkezi seçildiyse $n=1$ yok). En büyük düzeltme ($n=2$) **basıklık**: oblate (ekvatorda şişkin) cisimlerde $J_2>0$ (Dünya 1082.63×10⁻⁶; Mars 1960.45×10⁻⁶; Jüpiter 14 736×10⁻⁶; Ay 202.7×10⁻⁶) [8][9][10][11][34]. $J_2$'nin potansiyel katkısı $u=+GMJ_2R^2P_2(\cos\theta)/r^3$; radyal çekim şiddeti:

$$g_r(r,\theta)=\frac{GM}{r^2}\left[1-3J_2\left(\frac{R}{r}\right)^2P_2(\cos\theta)\right] \Rightarrow
\begin{cases}\text{kutup: } \times\left[1-3J_2(R/r)^2\right]\\[2pt] \text{ekvator: } \times\left[1+\tfrac32 J_2(R/r)^2\right]\end{cases}$$

Buradaki işaretler belirleyicidir: J₂ düzeltmesi **ekvatorda çekimi artırır** ($+\tfrac32J_2(R/r)^2$) ve **kutuplarda azaltır** ($-3J_2(R/r)^2$); buna karşın kutup yarıçapı daha kısa olduğu için toplam kutup çekimi yine daha büyüktür. Sayısal kontrol §8.3'te: ekvatorda $GM/a^2+1.5J_2\,GM/a^2-\omega^2a=9.7803$, kutupta $GM/b^2\,[1-3J_2(a/b)^2]=9.8321$ m/s². Hızlı bir "elle" kontrol: kutup yarıçapı ekvatordan %0.34 kısa olduğundan $GM/b^2$, $GM/a^2$'den %0.67 büyüktür (9.8643 / 9.7983 = 1.0067). Ekvatorda bundan merkezkaç düşülür: 9.7983 − 0.0339 = 9.7644 — gerçek 9.7803 ile aradaki 0.0159 m/s² tam olarak J₂'den gelir.

- **Neden sapma?** İki mekanizma birleşir: (i) **şekil** (artık her kütle elemanının uzaklığı ve yönü aynı değil) ve (ii) **kütle yeniden dağılımı** (kütlenin ekvatora kayması kuadrupol momentini büyütür). Küresel simetride birbirini tam iptal eden vektör katkılar, simetri kırılınca tam iptal olmaz. Sonuç: $-\!GM/r$ terimine, $r^{-3}$ ile azalan bir **kuadrupol** terimi eklenir. Bunun yörünge tarafındaki gözlenen sonuçları yörünge düzleminin **presesyonu** ve kritik eğimdir → dosya **07**.
- **Uç durumlar:** halka/ince disk (küresel simetrik değil; merkezde alan sıfır, kenarlarda daha karmaşık); **off-center boşluk (cavity)**: düzgün küre − (kaydırılmış düzgün küçük küre) süperpozisyonuyla boşluk içinde **düzgün alan** $\mathbf{g}_{\rm cav}=\tfrac{4}{3}\pi G\rho\,\mathbf{d}$ ($\mathbf{d}$ = merkezden boşluk merkezine) bulunur (bu satırda türetildi; standart klasik sonuç). Tekillikten kaçınmak için N-gövde hesabında "softening" (Plummer): $\Phi=-GM/\sqrt{r^2+\epsilon^2}$ [21].

---

## 4. Yüzey çekimi, kütle, yarıçap, yoğunluk

### 4.1 Temel bağıntılar

$$g=\frac{GM}{R^2}=\frac{\mu}{R^2},\qquad
g=\frac{4}{3}\pi G\rho R\quad(\text{düzgün küre varsayımıyla}),\qquad
\rho=\frac{3M}{4\pi R^3}=\frac{3g}{4\pi G R}.$$

Üçüncü ifade ($g=\tfrac43\pi G\rho R$) yalnızca **düzgün yoğunluk** kabulüyle doğrudur; katmanlı bir gezegenin *ortalama* $\rho$'su için $g\neq\tfrac43\pi G\bar\rho R$ olur (fark: kütle merkezî yoğunlaşması). **Sayısal örnek:** Dünya için $GM/R^2=9.8203$; NASA'nın yuvarlanmış $\rho=5513$ kg/m³ değeriyle $\tfrac43\pi G\rho R=9.8195$ → göreli fark $-7.5\times10^{-5}$ (yani $g$'nin 4. anlamlı basamağı). NASA'nın $g_{\rm mean}=9.820$ değeri $GM/R^2$ ile uyumludur [8]; $\rho$ yuvarlaması $g$'ye bu kadar yansır, dolayısıyla $\rho$'yu $M,R$'den **hesaplayın**.

### 4.2 Tüm dönüşümler (hepsi birbirine bağlı girdi)

| Verilen | İstenen | Formül |
|---|---|---|
| $M,R$ | $g$ | $g=GM/R^2$ |
| $g,R$ | $M$ | $M=gR^2/G$ |
| $g,M$ | $R$ | $R=\sqrt{GM/g}$ |
| $\rho,R$ | $g$ | $g=\tfrac43\pi G\rho R$ (düzgün küre) |
| $g,R$ | $\rho$ | $\rho=3g/(4\pi GR)$ |
| $\rho,R$ | $M$ | $M=\tfrac43\pi\rho R^3$ |
| $M,\rho$ | $R$ | $R=\left(\tfrac{3M}{4\pi\rho}\right)^{1/3}$ |
| $M,\rho$ | $g$ | $g=G\left(\tfrac43\pi\rho\right)^{2/3}M^{1/3}$ |
| $g,R$ | $v_c,v_{\rm esc}$ | $v_c=\sqrt{gR}$, $v_{\rm esc}=\sqrt{2gR}$ |
| $\rho,R$ | $v_c,v_{\rm esc}$ | $v_c=R\sqrt{\tfrac43\pi G\rho}$, $v_{\rm esc}=R\sqrt{\tfrac83\pi G\rho}$ |
| $\rho$ | $t_{\rm dyn}$ | $t_{\rm dyn}=\sqrt{R^3/GM}=\left(\tfrac43\pi G\rho\right)^{-1/2}$ |

**Tutarlılık şartı:** $g=GM/R^2$ ile $g=\tfrac43\pi G\rho R$ ancak $\rho=3M/(4\pi R^3)$ ise birlikte geçerlidir. Araçta (R, M, g, ρ) dörtlüsünden **ikisi birincil** seçilmeli; diğer ikisi türetilmeli; kullanıcı üçüncü bir değer girerse "tutarsızlık uyarısı" (ör. yüzde fark) gösterilmelidir. Önerim: birincil çift **(R, μ)**; $g=\mu/R^2$, $\rho=3M/(4\pi R^3)$ türetilir; $G$ sadece $M$ (kg) gösterimi için kullanılır.

### 4.3 Geçerlilik ve "hangi yarıçap?"

| "Yarıçap" | Değer (Dünya) | Ne için |
|---|---|---|
| Ekvatoral $R_{\rm eq}$ | 6378.137 km | NASA ekvator $g$'si, IAU nominal $R_{\rm eE}^{\rm N}$; dönme etkili "yüzey" |
| Polar $R_{\rm pol}$ | 6356.752 km | kutup $g$'si; $J_2$ normalizasyonu |
| Hacimsel ortalama $R_{\rm vol}$ | **6371.000 km** | $GM/R^2$ → NASA $g_{\rm mean}$=9.820; $\rho$ ve $M$ hesabı; $R/R_\oplus$ oranı |
| IAU nominal ekvator $R_{\rm eE}^{\rm N}$ | 6378.1 km | Tanım gereği tam [6]; NASA $R_{\rm eq}$'dan 0.0058% küçük |

[8]'a göre bu üç yarıçap farklı "yerçekimi" tanımlarına yol açar: **mean 9.820, ekvator 9.780, kutup 9.832 m/s²**. Fact-sheet notu: tablodaki "Gravity" **ekvatorda, dönme etkisi dahil** değerdir; gaz devlerinde 1 bar seviyesindedir [12]. NASA oran tablosu da bu **ekvator** değerlerini kullanır (Ay 0.166, Mars 0.377, Jüpiter 2.36) [13].

---

## 5. Dairesel hız, kaçış hızı, potansiyel enerji

### 5.1 Dairesel (dolansal) hız

Dairesel yörüngede $GMm/r^2=mv^2/r$ [17]:

$$v_c(r)=\sqrt{\frac{GM}{r}}=\sqrt{\frac{\mu}{r}},\qquad T=2\pi\sqrt{\frac{r^3}{\mu}},\qquad \Omega=\frac{v_c}{r}=\sqrt{\frac{\mu}{r^3}}.$$

Yüzeyde: $v_c(R)=\sqrt{GM/R}=\sqrt{gR}$. **Dünya: 7.9098 km/s** (≈ "1. yörünge hızı"; yüzeyden hemen yörüngeye girmek için gereken hız). Bu bağıntı, küresel simetrik bir dağılımda dairesel hızın yalnızca $m(r)$'ye bağlı olduğunu gösterir: $v_c^2=Gm(r)/r$ [22].

### 5.2 Kaçış hızı (enerji türetmesi)

$U(\infty)=0$ referansıyla, yüzeyden $v_{\rm esc}$ ile atılan cisim sonsuzda duruyorsa toplam enerji 0 [16]:

$$\frac12 m v_{\rm esc}^2-\frac{GMm}{R}=0\ \Rightarrow\ v_{\rm esc}=\sqrt{\frac{2GM}{R}}=\sqrt{2gR}=\sqrt2\,v_c(R).$$

Eşitlik $m$'den bağımsızdır ve **her $r$ için** geçerlidir ($R\to r$) [16]. Dünya: 11.186 km/s [8] (yüzeyde); yörüngede $r\ge R$ ise $v_{\rm esc}\propto r^{-1/2}$. Kaçış hızı bir **enerji ölçütüdür**: sürtünmesiz ve çarpışmasız ortamda yönden bağımsızdır; belirleyici olan toplam enerjinin $\ge 0$ olmasıdır. Yüzeyden yatay atışta hız $v_{\rm esc}$'e ulaşırsa yörünge parabolik olur (odak merkezde; ayrıntı → 02/05).

### 5.3 Potansiyel enerji işareti ve referans noktası

$$U(r)=-\frac{GMm}{r},\qquad \Phi(r)=-\frac{GM}{r},\qquad \varepsilon=\frac{U}{m}=-\frac{\mu}{r}.$$

- **Neden negatif?** Kütleler yaklaşırken çekim işi **pozitif** yapar → sistemin potansiyel enerjisi **azalır**. $U(\infty)=0$ seçildiğinde, sonlu $r$'de $U<0$ olmak zorundadır [16]. (Enerjinin sıfırı nerede seçtiğiniz keyfîdir; farklar fizikseldir [16][19].)
- **Referans:** $r\to\infty$'da $\Phi\to0$ [16]; bu, yörünge problemlerinin standardıdır. Yüzey yakınındaki $mgh$ formülü, $h\ll R$ için $\Delta\Phi\approx g h$'nin özel hâlidir [19].
- **İşareti okuma:** $\varepsilon<0$ → bağlı (eliptik) yörünge; $\varepsilon=0$ → parabolik (kaçış sınırı); $\varepsilon>0$ → hiperbolik [32].
- **Özgül potansiyel** $-\mu/r$ ve **özgül enerji** $\varepsilon=v^2/2-\mu/r$; $\varepsilon=-\mu/(2a)$ (elips), $\varepsilon=v_\infty^2/2$ (hiperbol) [32]. (Ayrıntı → 02.)
- **Dünya yüzeyi:** $\Phi(R)=-62.56$ MJ/kg; yüzeyden sonsuza taşımak için gereken özgül enerji $+\mu/R=62.56$ MJ/kg (11.186 km/s hızın karşılığı). Enerji "derinliği" uydu bütçesinde belirleyicidir.

**Sık hata:** Özgül potansiyel $-\mu/r$ ile toplam enerji $-GMm/r$ karıştırılır; ayrıca $r$ **merkezden** ölçülür. Yüzeyden $h$ yükseklikte $\Phi=-\mu/(R+h)$; küçük $h$ için $\Phi(R+h)\approx-\mu/R+gh$ (birim kütle). Düzgün küre içinde ($r<R$) dış ifade **kullanılamaz**; §3.3'teki iç form geçerlidir.

---

## 6. Düzgün yoğunluklu kürenin kütleçekim bağlanma enerjisi

### 6.1 Türetme (kabuk kabuk kurma)

Cismi sonsuzdan malzeme getirip katman katman oluşturalım. Yarıçapı $r$, kütlesi $m(r)=\tfrac43\pi\rho r^3$ olan kısım hazırken $dr$ kalınlığında kabuk ($dm=4\pi r^2\rho\,dr$) eklenir; kabuğun şimdiki cisme potansiyeli $-Gm(r)/r$ [26][31]. Toplam:

$$U=-\int_0^R \frac{G\,m(r)}{r}\,dm
=-\int_0^R\frac{G}{r}\left(\frac{4}{3}\pi\rho r^3\right)\left(4\pi\rho r^2\,dr\right)
=-\frac{16}{15}\pi^2G\rho^2R^5
\ \xrightarrow{\ \rho=\frac{3M}{4\pi R^3}\ }\ 
\boxed{\ U=-\frac{3}{5}\frac{GM^2}{R}\ }$$

[31][26][27]. (Eşdeğer: $U=\tfrac12\int_0^R\rho\,\Phi(r)\,4\pi r^2dr$.) İnce kabuk için $U_{\rm shell}=-GM^2/(2R)$ [31]. **Bağlanma enerjisi** $B\equiv\lvert U\rvert>0$ (pozitif tanımlanır; sisteme verilmesi gereken enerji).

### 6.2 Neden önemli (asteroid/gezegen oluşumu)

| Konu | Bağlantı |
|---|---|
| **Hidrostatik denge** | Kendi çekimi, malzemenin basma dayanımını yenerse cisim küreselleşir; yarıçap $R$ büyüdükçe $\lvert U\rvert /M\propto GM/R\propto\rho R^2$ artar → büyük cisimler küresel, küçükler düzensiz. "İzostatik" küre bu notun varsayımıdır. |
| **Spin bariyeri (rubble pile)** | Yüzeyde merkezkaç = çekim: $\omega^2R=GM/R^2 \Rightarrow P_{\rm crit}=\sqrt{3\pi/(G\rho)}$; $\rho=2500$ kg/m³ için **2.09 h ≈ 2.2 h**; gözlenen "spin barrier" [35][37][36]. Bu, bağlanma enerjisinin *değil* yüzey çekim dengesinin ölçeğidir. |
| **Enerji karşılaştırması (dikkat!)** | Dönme enerjisi $E_{\rm rot}=\tfrac12 I\omega^2=\tfrac15 MR^2\omega^2$ (düzgün küre, $I=\tfrac25MR^2$). $E_{\rm rot}=\lvert U\rvert $ verirse $P=\sqrt{\pi/(G\rho)}\approx1.21$ h ($\rho=2500$). Bu, spin bariyerinden **farklı** ve daha kısa bir eşiktir: gözlenen bariyer **yüzey kütlesinin** kopma koşuludur, tüm cismin enerji dengesi değil. |
| **Parçalanma / gezegenek** | Gezegeneklerin çarpışma/rotasyonla parçalanması $\lvert U\rvert $ mertebesinde enerji ister; $\lvert U\rvert /(Mc^2)\sim4\times10^{-10}$ (Dünya) → kütle-enerji kaybı ihmal edilebilir [31]. (Roche gel-git parçalanması → 07; çarpışma/sekme → 10.) |
| **Yıldız/gezegen içi** | Kelvin–Helmholtz: kütleçekim büzülmesiyle açığa çıkan enerjinin yarısı ışınım, yarısı ısı (virial) [26]. |

### 6.3 Sayısal değerler (düzgün küre varsayımıyla, türetildi)

| Cisim | $\rho$ (kg/m³) | $\lvert U\rvert $ (J) | $\lvert U\rvert /M$ (MJ/kg) | $\lvert U\rvert /(Mc^2)$ |
|---|---|---|---|---|
| Dünya | 5513 | $2.242\times10^{32}$ | 37.54 | $4.18\times10^{-10}$ |
| Ay | 3344 | $1.244\times10^{29}$ | 1.69 | $1.88\times10^{-11}$ |
| Mars | 3934 | $4.865\times10^{30}$ | 7.58 | $8.43\times10^{-11}$ |
| Jüpiter | 1326 | $2.064\times10^{36}$ | 1087 | $1.21\times10^{-8}$ |

**Geçerlilik:** (i) düzgün yoğunluk → gerçek merkezî yoğunlaşmada katsayı $3/5$'ten **büyüktür** (|U| daha büyük); (ii) dönme ve manyetik alan yok sayılır; (iii) ince kabuk / içi boş cisimlerde tamamen farklı (kabuk: $GM^2/2R$); (iv) çok büyük cisimlerde GR düzeltmeleri (nötron yıldızı) Newton formülünü bozar.

---

## 7. Küre içinde serbest düşme ve tünel (klasik sonuçlar)

Düzgün küre içinde $r<R$: $\mathbf{g}=-\tfrac{GM}{R^3}\mathbf{r}$; radyal hareket $r(t)$:

$$\ddot r=-\frac{GM}{R^3}r=-\frac{4\pi G\rho}{3}\,r
\ \Rightarrow\ \omega=\sqrt{\frac{GM}{R^3}}=\sqrt{\frac{4\pi G\rho}{3}},\quad
T=2\pi\sqrt{\frac{R^3}{GM}}=\sqrt{\frac{3\pi}{G\rho}}$$

[23]. Bu, **basit harmonik harekettir**; genlikten bağımsızdır. Aynı $\omega$ dairesel yörünge için de geçerlidir ($v_c(r)=\omega r$, [23]).

**Dünya (düzgün model):** $t_{\rm dyn}=\sqrt{R^3/\mu}=805.5$ s (13.4 dk); $T=2\pi t_{\rm dyn}=84.35$ dk.
- Yüzeyden kendi ağırlığıyla düşüş: merkeze ulaşma $T/4=21.09$ dk; **karşı yüzeye varış $T/2=42.17$ dk ≈ 42 dk**.
- Merkezdeki hız: $v_{\max}=\sqrt{GM/R}=7.910$ km/s (= yüzeydeki $v_c$; enerji korunumundan $\Delta\Phi=GM/2R$).
- **Klotz (2015) [28]:** gerçek sismik verilerden çıkarılan yoğunluk profiliyle, düzgün modelin 42 dk'sı yerine **38 dk**; kısa/uzun çapraz yollarda uniform modelden 42→38 dk'ya interpole eder. Yani "42 dakika" **ölçek** sonucudur, gerçek Dünya'nın cevabı değildir.

**Düzgün olmayan $\rho(r)$:** genel halde $\ddot r=-G\,m(r)/r^2$; harmonik değildir, salınım periyodu genliğe bağlıdır. Kalitatif: merkezde yoğun gerçek Dünya'da $g(r)$ merkezden dışa doğru artar (düzgün modelde doğrusal), tünel süresi kısalır [28].

> **Geçerlilik:** (i) sürtünmesiz/vakum; (ii) dönmeyen küre (gerçek Dünya'da Coriolis → yan sapma; 06'ya bakın); (iii) tünel kütlesi/cismin kütlesi ihmal; (iv) tünel sonsuz ince. **Uç durum:** genlik $R$ (yüzeyden serbest düşüş) ile küçük genlik aynı periyodu verir [23]; tünel tam merkezden geçmiyorsa (kısa akor) periyot yine aynıdır (düzgün küre; Klotz'un "short trips 42 min" ifadesi [28]).

---

## 8. Dönme ve basıklığa köprü

### 8.1 Merkezkaç terimi

Dönen çerçevede kütleye etkiyen "görünür" merkezkaç ivme: $\mathbf{a}_{\rm cf}=\omega^2\,s\,\hat{\mathbf{s}}$, $s=r\cos\varphi$ (dönme eksenine uzaklık). Etkin potansiyel $\Phi_{\rm eff}=\Phi-\tfrac12\omega^2s^2$; etkin çekim $g_{\rm eff}=g-\omega^2 R\cos^2\varphi$. **Kutuplarda $s=0$ → merkezkaç yok**, ekvatorda en büyük [15]. (Dönen çerçeve türetimi → dosya 06.)

### 8.2 Dünya sayıları

- $\omega=2\pi/(86164.09\ {\rm s})=7.2921159\times10^{-5}$ rad/s [8][33].
- Ekvatorda $\omega^2R_{\rm eq}=0.03392$ m/s² = $g_n$'nin **%0.346'sı**.
- NASA: ekvator $g=9.780$, kutup $g=9.832$, ortalama $9.820$ m/s² [8]; yani **kutup–ekvator farkı 0.052 m/s² (%0.53)**.
- Küresel $g$'nin yüzeyde gözlenen toplam değişimi ~%0.7 (9.7639 Huascarán → 9.8337 Kuzey Buz Denizi) [33]. Bu değişim **dönme + basıklık + yükseklik + yerel yoğunluk** karışımıdır.

### 8.3 Basıklığın ayrı katkısı (J₂ ile birinci mertebe kontrol)

$1.5J_2(GM/a^2)=0.0159$ m/s². Bileşenler:

| Katman | Ekvator | Kutup |
|---|---|---|
| Nokta-kütle $GM/r^2$ ($r=a$ veya $b$) | 9.79828 | 9.86432 |
| J₂ (oblate) düzeltmesi | +0.01591 → 9.81420 | −0.03225 → 9.83207 |
| Merkezkaç $-\omega^2a$ | −0.03392 | 0 |
| **Toplam (birinci mertebe)** | **9.78028** | **9.83207** |
| NASA değeri [8] | 9.780 | 9.832 |

[8]'deki değerlerle 4 anlamlı basamakta örtüşür. **Ders:** "küre + dönme" modeli ekvatoru 9.798−0.034=9.764 verir; gerçek 9.780'dan **0.016 m/s² (0.16%)** sapar. Yani **basıklık, dönmenin yaklaşık yarısı kadar büyük bir düzeltmedir**; gerçekçi bir araçta göz ardı edilemez (mod 07).

**Enlem bağımlılığı (gözlem formülü):** GRS67/Helmert (International Gravity Formula 1967): [33]

$$g(\varphi)=9.780327\left(1+0.0053024\sin^2\varphi-0.0000058\sin^2 2\varphi\right)\ {\rm m\,s^{-2}}$$

(deniz seviyesi, elipsoid yüzeyi; WGS84 versiyonu da vardır [33]). $\varphi=45^\circ$'te 9.8062 m/s².

### 8.4 Diğer cisimler — boyutsuz dönme parametresi $q=\omega^2R^3/(GM)$

| Cisim | $\omega$ (rad/s) | $q$ | $\omega^2R_{\rm eq}$ (m/s²) | $\omega^2R_{\rm eq}/g_{\rm eq}$ | Basıklık $f=1-R_{\rm pol}/R_{\rm eq}$ |
|---|---|---|---|---|---|
| Dünya | 7.292×10⁻⁵ | 0.00346 | 0.03392 | 0.347% | 0.003353 |
| Mars | 7.088×10⁻⁵ | 0.00460 | 0.01706 | 0.46% | 0.00589 |
| Jüpiter | 1.759×10⁻⁴ | 0.0892 | 2.211 | 9.56% | 0.06487 |
| Ay | 2.662×10⁻⁶ | 7.6×10⁻⁶ | 1.23×10⁻⁵ | 0.0008% | 0.0012 |

(ω ve $R$ [8]-[11]'den; $q$, $f$ ve merkezkaç sütunları bu notta hesaplandı.) Jüpiter'in $q\approx0.09$ olması, gaz devinin neden gözle görülür basık (f=0.065, **%6.5**) olduğunu açıklar. Birinci mertebe akışkan-cisim (Clairaut/Maclaurin) teorisi $f\approx\tfrac54 q$ verir; Dünya için bu 0.00433 eder, gözlenen 0.00335'ten büyüktür (Dünya tam akışkan değil). Bu notta türetilmedi → dosya 07.

> **Köprü:** 06 dosyası dönen çerçevede hareket denklemleri (Coriolis, ekvatordan fırlatma avantajı, etkin kaçış hızı); **07** dosyası $J_2$ potansiyeli, yörünge presesyonu, kritik eğim, Maclaurin elipsoidi. Bu bölüm yalnızca "küre modeli nerede biter" sınırını çizer.

---

## 9. Sayısal örnekler: Dünya, Ay, Mars, Jüpiter

### 9.1 Yüzey ve kütle parametreleri (NASA Fact Sheets [7]; tekil sayfalar [8]–[11])

| | Dünya | Ay | Mars | Jüpiter |
|---|---|---|---|---|
| $M$ (10²⁴ kg) | 5.9722 | 0.07346 | 0.64169 | 1898.13 |
| $R_{\rm vol}$ (km) | 6371.0 | 1737.4 | 3389.5 | 69911 |
| $R_{\rm eq}$ (km) | 6378.137 | 1738.1 | 3396.2 | 71492 |
| $R_{\rm pol}$ (km) | 6356.752 | 1736.0 | 3376.2 | 66854 |
| $\rho$ (kg/m³) | 5513 | 3344 | 3934 | 1326 |
| $g_{\rm mean}=GM/R_{\rm vol}^2$ (m/s²) | 9.820 | 1.62 | 3.73 | 25.92 |
| $g_{\rm eq}$ (m/s²) | 9.780 | 1.62 | 3.69 | 23.12 |
| $g_{\rm pole}$ (m/s²) | 9.832 | — | 3.73 | 27.01 |
| $GM$ (10⁶ km³/s²) | 0.39860 | 0.00490 | 0.042828 | 126.687 |
| $v_{\rm esc}$ NASA (km/s) | 11.186 | 2.38 | 5.03 | 59.5 |
| $J_2$ (10⁻⁶) | 1082.63 | 202.7 | 1960.45 | 14736 |
| Dönme (h) | 23.9345 | 655.72 | 24.6229 | 9.9250 |

### 9.2 Bu nottan hesaplanan türev büyüklükler ($G=6.67430\times10^{-11}$)

| | Dünya | Ay | Mars | Jüpiter |
|---|---|---|---|---|
| $\rho_{\rm calc}=3M/(4\pi R_{\rm vol}^3)$ (kg/m³) | 5513.4 | 3344.0 | 3934.0 | 1326.2 |
| $g_{\rm calc}=GM/R_{\rm vol}^2$ (m/s²) | 9.8203 | 1.6243 | 3.7279 | 25.9203 |
| $v_c(R_{\rm vol})=\sqrt{GM/R_{\rm vol}}$ (km/s) | **7.910** | 1.680 | 3.555 | 42.57 |
| $v_{\rm esc}=\sqrt2\,v_c$ (km/s) | 11.186 | 2.376 | 5.027 | 60.20 |
| $\sqrt{2GM/R_{\rm eq}}$ (km/s) | 11.180 | 2.375 | 5.022 | **59.53** |
| $\lvert U\rvert =3GM^2/5R_{\rm vol}$ (J) | $2.242\times10^{32}$ | $1.244\times10^{29}$ | $4.865\times10^{30}$ | $2.064\times10^{36}$ |
| $T_{\rm shm}=2\pi\sqrt{R_{\rm vol}^3/GM}=2\pi t_{\rm dyn}$ (dk) | 84.35 | 108.31 | 99.85 | 171.98 |
| Merkezden kaçış $\sqrt{3GM/R_{\rm vol}}$ (km/s) | 13.70 | 2.91 | 6.16 | 73.73 |
| $\Phi(R_{\rm vol})=-GM/R_{\rm vol}$ (MJ/kg) | −62.56 | −2.82 | −12.64 | −1811 |

- NASA'nın $v_{\rm esc}$ değerleri Dünya/Ay/Mars için **$R_{\rm vol}$** ile, Jüpiter için **$R_{\rm eq}$** ile uyumludur (Jüpiter'de 60.20 değil 59.5). Yani "NASA kaçış hızı" tek bir yarıçap kuralına oturmuyor; araçta **$v_{\rm esc}$ her zaman $R$ ile birlikte raporlanmalı**.
- $GM$ (NASA) ile $M$ (NASA) tutarlıdır: $GM/G=M$ farkı Dünya'da −0.0006%, Ay'da −0.06% ($GM$ sadece 3 basamak verilmiş).

### 9.3 Birim dönüşümleri ve doğal ölçekler

| Dönüşüm | Değer |
|---|---|
| 1 km/s | $10^3$ m/s |
| 1 MJ/kg | $10^6$ m²/s² |
| 1 R⊕ (NASA hacimsel ortalama) | 6371.0 km; $6.3710\times10^6$ m |
| 1 R⊕ (IAU nominal ekvator) | 6378.1 km |
| 1 M⊕ | $5.9722\times10^{24}$ kg |
| 1 g⊕ (NASA ortalama) | 9.820 m/s² |
| $g_n$ (standart, CODATA) | 9.80665 m/s² (tam) |
| $GM_\oplus$ (IAU nominal) | $3.986004\times10^{14}$ m³/s² |
| **Hız ölçeği** $\sqrt{g_\oplus R_\oplus}$ | **7.910 km/s** (= Dünya yüzey $v_c$) |
| **Zaman ölçeği** $\sqrt{R_\oplus/g_\oplus}$ | **805.5 s** (= $t_{\rm dyn}$, Dünya) |

**Dünya katları (yukarıdaki tablolardan; hesap):**

| Oran | Dünya | Ay | Mars | Jüpiter |
|---|---|---|---|---|
| $M/M_\oplus$ | 1 | 0.0123 | 0.1074 | 317.83 |
| $R_{\rm eq}/R_{\rm eq,\oplus}$ | 1 | 0.2725 | 0.5325 | 11.209 |
| $R_{\rm vol}/R_{\rm vol,\oplus}$ | 1 | 0.2727 | 0.5320 | 10.973 |
| $\rho/\rho_\oplus$ | 1 | 0.6066 | 0.7136 | 0.2406 |
| $g/g_\oplus$ (mean) | 1 | 0.1654 | 0.3796 | 2.6395 |
| $v_c/v_{c,\oplus}$ (yüzey) | 1 | 0.2124 | 0.4494 | 5.382 |
| $\lvert U\rvert /\lvert U_\oplus\rvert $ | 1 | $5.55\times10^{-4}$ | $2.17\times10^{-2}$ | 9206 |
| $T_{\rm shm}/T_{\rm shm,\oplus}$ | 1 | 1.284 | 1.184 | 2.039 |

**Yarıçap oranı uyarısı:** NASA'nın oran tablosu **ekvator çapı** oranlarını verir (Ay 0.2724, Mars 0.532, Jüpiter 11.21) [13]; hacimsel ortalama yarıçap oranları ise 0.2727 / 0.5320 / 10.973'tür (Jüpiter'de %2 fark!). Araçta "R⊕ katı" kullanılacaksa **hangi R⊕** olduğu (ekvator 6378.137 km ya da hacimsel ortalama 6371.0 km) açıkça yazılmalıdır.

**Doğal birimler (öneri):** $\tilde r=r/R$, $\tilde t=t\sqrt{\mu/R^3}$, $\tilde v=v/\sqrt{\mu/R}$. O zaman $\tilde\mu=1$, $\tilde R=1$, $\tilde g=1$ ve $v_c=\sqrt{1/\tilde r}$, $v_{\rm esc}=\sqrt{2/\tilde r}$, $T=2\pi\tilde r^{3/2}$ olur. Simülasyonda sayılar $O(1)$ kalır (§11).

---

## 10. Formül özeti

| # | Formül | Anlam / sınır |
|---|---|---|
| F1 | $\mathbf{F}_{12}=-G m_1m_2(\mathbf{x}_1-\mathbf{x}_2)/\lvert \mathbf{x}_1-\mathbf{x}_2\rvert ^3$ | Nokta kütle / küresel simetrik dış alan [14] |
| F2 | $\mathbf{g}=-\sum Gm_i(\mathbf{x}-\mathbf{x}_i)/\lvert \mathbf{x}-\mathbf{x}_i\rvert ^3$ | Süperpozisyon [19] |
| F3 | $\nabla\cdot\mathbf{g}=-4\pi G\rho$, $\nabla^2\Phi=4\pi G\rho$ | Gauss/Poisson [30][20] |
| F4 | $\mathbf{g}(r)=-Gm(r)\hat{\mathbf r}/r^2$ | Küresel simetrik, her $r$ [21] |
| F5 | $\Phi(r)=-G\!\int_r^\infty m(r')r'^{-2}dr'$ | Genel küresel potansiyel [21] |
| F6 | Kabuk: $g=0\ (r<R)$; $\Phi=-GM/R$ | İçeride sabit potansiyel [19] |
| F7 | Küre içi: $g=GMr/R^3$; $\Phi=-GM(3R^2-r^2)/(2R^3)$ | Düzgün küre, $r\le R$ [23] |
| F8 | $g=GM/R^2=\tfrac43\pi G\rho R$ | Yüzey; ikincisi düzgün küre varsayımı |
| F9 | $\rho=3M/(4\pi R^3)=3g/(4\pi GR)$ | Ortalama yoğunluk [8] |
| F10 | $v_c=\sqrt{GM/r}=\sqrt{gR}$ (yüzey) | Dairesel hız [17] |
| F11 | $v_{\rm esc}=\sqrt{2GM/r}=\sqrt2\,v_c$ | Kaçış hızı [16] |
| F12 | $U=-GMm/r$; $\Phi=-GM/r$; $\varepsilon=v^2/2-\mu/r$ | $U(\infty)=0$ [16][32] |
| F13 | $U=-3GM^2/(5R)$ | Düzgün küre bağlanma enerjisi [31][26] |
| F14 | $\omega=\sqrt{GM/R^3}=\sqrt{4\pi G\rho/3}$; $T=\sqrt{3\pi/(G\rho)}$ | İç harmonik hareket [23] |
| F15 | $P_{\rm spin}=\sqrt{3\pi/(G\rho)}$ | Yüzey spin bariyeri [35] |
| F16 | $g_{\rm eff}=g-\omega^2R\cos^2\varphi$ | Dönme düzeltmesi [15] |
| F17 | $\Phi_{\rm ext}=-\frac{GM}{r}[1-J_2(R/r)^2P_2(\cos\theta)]$ | İlk basıklık terimi [34] |
| F18 | $v_{\rm esc}^2(r)=2G\int_r^\infty m(r')r'^{-2}dr'$ | İçeriden kaçış (düzgün küre: $\frac{GM}{R^3}(3R^2-r^2)$) |

---

## 11. Python uygulama notları (sayısal kararlılık ve tuzaklar)

### 11.1 Sabitler ve ölçek

- **$G$'yi yuvarlamayın.** `6.67e-11` kullanmak göreli **6.4×10⁻⁴ (%0.064)** hata verir; CODATA belirsizliğinin (2.2×10⁻⁵) ~29 katı. En az `6.67430e-11` yazın [1].
- **$\mu$'yu birincil saklayın.** `G * M` ile $g$ hesaplamak 22 ppm'lik belirsizlik taşır; oysa NASA/IAU'nun $GM$'si $10^{-9}$ mertebesi kesinliktedir [6]. Model: `mu` alanı; `G` sadece kg cinsinden $M$ yazdırmak için.
- **Kendiniz yazın veya `astropy`:** `astropy.constants.G` CODATA 2022'dir (`6.6743e-11`, belirsizlik `1.5e-15`) [38][39]; `const.G0 = 9.80665` da tanımlıdır [38].
- **Birimler:** iç hesap tamamen SI (m, kg, s). `km` girişini `* 1e3` ile çevirin; bu tek satırlık unutma $g$'de $10^6$, hızlarda $\sqrt{1000}\approx31.6$ kat hata demektir. Girdi şemasında birim etiketi zorunlu olsun (`R_km`, `R_m` gibi ayrı isimler kullanmayın; tek `R_m` + dönüştürücü).
- **float64 kullanın.** `float32`'te $GM_J=1.26687\times10^{17}$ için göreli hata ~$8\times10^{-9}$; `float32` yerçekimi alanı, `math` (double) fonksiyonları ise double'da çalışır → karışık hassasiyet sessiz hata üretir.

### 11.2 Sayısal olarak kararlı/kararsız işlemler

| İşlem | Durum | Öneri |
|---|---|---|
| $g=\mu/r^2$ | **Kararlı** (küçük kütlelerde de: $m=10^{12}$ kg → $\mu=66.7$ m³/s²; taşma/yuvarlatma yok) | Doğrudan kullanın |
| $G\,m$ (küçük $m$) | **Taşma/underflow yok** (double min normal 2.2×10⁻³⁰⁸); ama **22 ppm belirsizlik** var | $\mu$ biliniyorsa $G$'ye bölüp çarpmayın |
| $M^2$ (bağlanma enerjisi) | Kararlı ($10^{54}$ mertebesi; double max $1.8\times10^{308}$) | $U=-\tfrac35G M^2/R$ |
| $\Delta\Phi=\mu(1/R-1/r)$ | **Küçük $\Delta r$'de kayıp (cancellation)** | $\Delta\Phi=\mu\,(r-R)/(Rr)$ veya $g$-tabanlı ifade |
| $\varepsilon=v^2/2-\mu/r$ (parabol sınırı) | **Aşırı e≈1'de kayıp**: terimler ~$\mu/r$ iken fark ~$10^{-8}\mu/r$ olabilir, kayan nokta gürültüsü baskın | $\varepsilon=(v-v_{\rm esc})(v+v_{\rm esc})/2$; kaçış testi $v^2\ge2\mu/r$ ile |
| $1/r$ veya $1/r^2$ ($r\to0$) | **Tekillik** (simülasyonda $r\to0$ adımı patlar) | $r\ge R$ sınırı (çarpışma olayı) veya softening $\epsilon$ [21] |
| $v_c=\sqrt{\mu/r}$, $g=\mu/r^2$ ($r$ km girilmişse) | Sessiz hata: $v$ $\sqrt{1000}\approx31.6\times$, $g$ $10^6\times$ büyük çıkar | Birim testleri (aşağıdaki referans değerlerle) |
| $g$'yi $\rho$ üzerinden ($\tfrac43\pi G\rho R$) | **Sistematik**: NASA'nın yuvarlanmış $\rho$'su ile $g$ 75 ppm kayar | $\rho$'yu $M,R$'den hesaplayın; tutarlılık kontrolü |

### 11.3 Regresyon testi için "altın değerler" (bu nottan)

```text
G   = 6.67430e-11 m3 kg-1 s-2     (u_rel = 2.2e-5)   [1]
muE = 3.986004e14 m3 s-2                              [6]
RE  = 6371.0e3 m, ME = 5.9722e24 kg                   [8]

# Beklenen (tolerance ~1e-4 relative):
g_E   = muE/RE**2                       -> 9.8203      (NASA 9.820)
rho_E = 3*ME/(4*pi*RE**3)               -> 5513.4      (NASA 5513)
vc_E  = sqrt(muE/RE)                    -> 7909.7 m/s  (7.910 km/s)
vesc  = sqrt(2*muE/RE)                  -> 11186.2 m/s (11.186 km/s)
U_E   = 3*G*ME**2/(5*RE)                -> 2.2419e32 J
t_dyn = sqrt(RE**3/muE)                 -> 805.5 s
t_dyn = 1/sqrt(4/3*pi*G*rho_E)          -> 805.5 s   (aynı)
Tshm  = 2*pi*sqrt(RE**3/muE)            -> 5061.0 s    (84.35 dk)
t_half= pi*sqrt(RE**3/muE)              -> 2530.5 s    (42.17 dk)
w2Req = (2*pi/86164.0905)**2*6.378137e6 -> 0.03392 m/s2
```

Ek doğrulamalar: $v_{\rm esc}/v_c=\sqrt2$ (her $r$); $t_{\rm dyn}=\sqrt{3/(4\pi G\rho)}=1/\omega$ ve $T_{\rm shm}=2\pi t_{\rm dyn}$; ekvatorda $GM/a^2+1.5J_2\,GM/a^2-\omega^2a=9.7803$; kutupta $9.8321$ m/s².

### 11.4 Ölçekleme (dimensionless) ve entegrasyon

- Simülasyonda $R$ ve $t_{\rm dyn}$ birimleriyle çalışmak denklemleri tamsayılı hâle getirir: $\mathbf{x}''=-\mathbf{x}/|\mathbf{x}|^3$. Bu, RK4 adım seçimini ve hata toleransını **boyuttan bağımsız** yapar (küçük asteroit $\leftrightarrow$ Jüpiter aynı kod).
- Çıktıya geri dönüşüm: $r_{\rm m}=R\,\tilde r$, $v_{\rm m}=\sqrt{\mu/R}\,\tilde v$, $t_{\rm s}=t_{\rm dyn}\,\tilde t$.
- Küçük cisimde (ör. $R=500$ m, $\rho=2000$ kg/m³): $M=1.047\times10^{12}$ kg, $g=2.8\times10^{-4}$ m/s², $v_{\rm esc}=0.53$ m/s → **sayısal olarak sorun yok**, ama $G$ geniş bir aralıkta çarpan olduğundan $G$'yi CODATA değeriyle kullanmak yine en iyisi; gözlemlenen tek risk **birim karışıklığı**dır.
- Entegratör notu: enerji korunumu testinde $\varepsilon$'daki kayıp, RK4'ün hata seviyesinden ($\sim h^4$) küçükse test anlamsızlaşır; bu yüzden test toleransı adım büyüklüğüne bağlı olarak belirlenmelidir (→ dosya 11).

---

## 12. Birim ve örnek tablo (özet)

| Nicelik | Formül | Dünya | Ay | Mars | Jüpiter | Birim |
|---|---|---|---|---|---|---|
| Kütle $M$ | — | 5.9722×10²⁴ | 7.346×10²² | 6.4169×10²³ | 1.89813×10²⁷ | kg |
| Kütle parametresi $\mu$ | $GM$ | 3.986004×10¹⁴ | 4.90×10¹² | 4.2828×10¹³ | 1.26687×10¹⁷ | m³ s⁻² |
| Yarıçap $R_{\rm vol}$ | — | 6371.0 | 1737.4 | 3389.5 | 69911 | km |
| Yoğunluk $\rho$ | $3M/(4\pi R^3)$ | 5513 | 3344 | 3934 | 1326 | kg m⁻³ |
| Yüzey çekimi $g$ | $\mu/R^2$ | 9.820 | 1.624 | 3.728 | 25.92 | m s⁻² |
| Dairesel hız $v_c$ | $\sqrt{\mu/R}$ | 7.910 | 1.680 | 3.555 | 42.57 | km s⁻¹ |
| Kaçış hızı $v_{\rm esc}$ | $\sqrt{2\mu/R}$ | 11.186 | 2.376 | 5.027 | 60.20 | km s⁻¹ |
| Potansiyel $\Phi(R)$ | $-\mu/R$ | −62.56 | −2.82 | −12.64 | −1811 | MJ kg⁻¹ |
| Bağlanma enerjisi $\lvert U\rvert $ | $3GM^2/5R$ | 2.242×10³² | 1.244×10²⁹ | 4.865×10³⁰ | 2.064×10³⁶ | J |
| Dinamik süre $t_{\rm dyn}$ | $\sqrt{R^3/\mu}$ | 805.5 | 1034.2 | 953.6 | 1642 | s |
| Tünel yarım periyot | $\pi\sqrt{R^3/\mu}$ | 42.17 | 54.15 | 49.93 | 86.0 | dk |
| Dönme merkezkaç $\omega^2R_{\rm eq}$ | — | 0.03392 | 1.23×10⁻⁵ | 0.01706 | 2.211 | m s⁻² |

---

## 13. Açık noktalar ve doğrulanamayanlar

1. **"$G$ ölçümleri neden uyuşmuyor"** sorusunun fiziksel nedeni hâlâ açık [4][5]; bu notta $G$'nin CODATA değeri ve belirsizliği kullanılır, başka bir hipotez (zamana bağlı $G$, beşinci kuvvet) önerilmez.
2. CODATA 2022 raporunun (Rev. Mod. Phys. 97, 025002) $G$ bölümündeki "16 değerin belirsizliği 3.9 ile çarpıldı" ifadesi **tam metin okunmadı** (arama özeti); bu notta yalnızca NIST sayfası [1] ve Rothleitner–Schlamminger [4] kullanıldı.
3. **Gerçek Dünya'nın bağlanma enerjisi** (PREM yoğunluk profiliyle) bu notta hesaplanmadı; düzgün küre değeri ($2.242\times10^{32}$ J) alt sınırdır. Kaynak aranmalı (12 dosyası veya ayrı arama).
4. **Düzgün küre içinde "her akor aynı periyot"** sonucu, Klotz'un [28] "short trips 42 min" ifadesinden yorumlandı; ayrı bir klasik kaynak (ör. AJP "gravity train") ile teyit edilmeli (→ 04).
5. **Jüpiter kaçış hızı** NASA tablosunda 59.5 km/s (ekvator yarıçapıyla uyumlu); hacimsel ortalama yarıçapla 60.20 km/s çıkar. NASA'nın hangi yarıçapı kullandığı fact-sheet notlarında **açıkça yazmıyor** [12] — yorum bu notun hesabına dayanır.
6. **Ay için $q$ ve $\omega$** [8]–[11]'deki yuvarlanmış yıldız günü (655.72 h) kullanılarak hesaplandı; $10^{-6}$ mertebesi hassasiyet gerekmiyorsa yeterli.

---

## 14. Kaynakça (erişim: 2026-12-27)

**Sabitler / metroloji**
1. NIST CODATA — *Newtonian constant of gravitation* $G$ — https://physics.nist.gov/cgi-bin/cuu/Value?bg
2. NIST CODATA — *standard acceleration of gravity* $g_n$ — https://physics.nist.gov/cgi-bin/cuu/Value?gn
3. Mohr, Newell, Taylor, Tiesinga — *CODATA Recommended Values of the Fundamental Physical Constants: 2022* (arXiv:2409.03787) — https://arxiv.org/abs/2409.03787
4. Rothleitner & Schlamminger — *Invited Review Article: Measurements of the Newtonian constant of gravitation, G*, Rev. Sci. Instrum. 88, 111101 (2017) — https://pubs.aip.org/aip/rsi/article/88/11/111101/989937/ (NIST kopyası: https://www.nist.gov/publications/measurements-newtonian-constant-gravitation-g)
5. *Redetermination of the gravitational constant with the BIPM torsion balance at NIST*, Metrologia (2026) — https://iopscience.iop.org/article/10.1088/1681-7575/ae570f
6. IAU 2015 Resolution B3 (Mamajek et al., arXiv:1510.07674) — https://arxiv.org/abs/1510.07674 (https://arxiv.org/html/1510.07674v1)

**NASA Fact Sheets**
7. *Planetary Fact Sheet — Metric* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
8. *Earth Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
9. *Moon Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html
10. *Mars Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html
11. *Jupiter Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html
12. *Planetary Fact Sheet Notes* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/planetfact_notes.html
13. *Planetary Fact Sheet — Ratio to Earth Values* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/planet_table_ratio.html

**Ders kitapları / açık ders notları**
14. OpenStax, *University Physics Volume 1*, §13.1 Newton's Law of Universal Gravitation — https://openstax.org/books/university-physics-volume-1/pages/13-1-newtons-law-of-universal-gravitation
15. OpenStax, *University Physics Vol. 1*, §13.2 Gravitation Near Earth's Surface — https://openstax.org/books/university-physics-volume-1/pages/13-2-gravitation-near-earths-surface
16. OpenStax, *University Physics Vol. 1*, §13.3 Gravitational Potential Energy and Total Energy — https://openstax.org/books/university-physics-volume-1/pages/13-3-gravitational-potential-energy-and-total-energy
17. OpenStax, *University Physics Vol. 1*, §13.4 Satellite Orbits and Energy — https://openstax.org/books/university-physics-volume-1/pages/13-4-satellite-orbits-and-energy
18. OpenStax, *University Physics Vol. 1*, §13.7 Einstein's Theory of Gravity — https://openstax.org/books/university-physics-volume-1/pages/13-7-einsteins-theory-of-gravity
19. University of Southampton, PHYS2006, *Gravitation and Kepler's Laws* (bölüm 3 ders notu) — https://www.southampton.ac.uk/~stefano/courses/PHYS2006/chapter3.pdf
20. J. Bovy, *Dynamics and Astrophysics of Galaxies*, §2.1 Matter and the gravitational field — https://galaxiesbook.org/chapters/I-01.-Gravitation_1-Matter-and-the-gravitational-field.html
21. J. Bovy, *Dynamics and Astrophysics of Galaxies*, §2.2 Newton's shell theorems — https://galaxiesbook.org/chapters/I-01.-Gravitation_2-Spherical-systems:-Newton's-shell-theorems.html
22. J. Bovy, *Dynamics and Astrophysics of Galaxies*, §2.3 Circular velocity and dynamical time — https://galaxiesbook.org/chapters/I-01.-Gravitation_3-Circular-velocity-and-dynamical-time.html
23. J. Bovy, *Dynamics and Astrophysics of Galaxies*, §2.4.2 The homogeneous sphere — https://galaxiesbook.org/chapters/I-01.-Gravitation_4-Examples-of-spherical-potentials.html
24. NASA Glenn Research Center, *Gravitation Inside A Uniform Hollow Sphere* — https://www.grc.nasa.gov/www/k-12/Numbers/Math/Mathematical_Thinking/grvtysp.htm
25. HyperPhysics, *Gravity Force Inside a Spherical Shell* — http://hyperphysics.phy-astr.gsu.edu/hbase/Mechanics/sphshell2.html
26. ETH Zürich, *Astrophysics I — Solution 4* (kütleçekim bağlanma enerjisi türetmesi) — https://ethz.ch/content/dam/ethz/special-interest/phys/particle-physics/cosmologygroup-dam/Courses/astrophysics-1/Solution4_HS2016.pdf
27. D. Boal (SFU), *Physics 120, Chapter 4: Bound Systems / Binding Energy* — https://www.sfu.ca/~boal/120text/chap4.pdf
28. A. R. Klotz, *The Gravity Tunnel in a Non-Uniform Earth*, Am. J. Phys. 83, 231 (2015); arXiv:1308.1342 — https://arxiv.org/abs/1308.1342

**Ansiklopedi / derleme (tali kaynak; doğrulama için kullanıldı)**
29. Wikipedia, *Shell theorem* — https://en.wikipedia.org/wiki/Shell_theorem
30. Wikipedia, *Gauss's law for gravity* — https://en.wikipedia.org/wiki/Gauss%27s_law_for_gravity
31. Wikipedia, *Gravitational binding energy* — https://en.wikipedia.org/wiki/Gravitational_binding_energy
32. Wikipedia, *Specific orbital energy* — https://en.wikipedia.org/wiki/Specific_orbital_energy
33. Wikipedia, *Gravity of Earth* — https://en.wikipedia.org/wiki/Gravity_of_Earth
34. Wikipedia, *Geopotential spherical harmonic model* — https://en.wikipedia.org/wiki/Geopotential_spherical_harmonic_model
35. Pravec & Harris, *Fast and Slow Rotation of Asteroids*, Icarus 148, 12 (2000) — https://www.sciencedirect.com/science/article/abs/pii/S0019103500964820
36. Scheeres, *Asteroid Interiors and Morphology*, Asteroids IV (2015) bölümü — http://benoit.carry.free.fr/publication/refereed/2015-AsteroidsIV-Scheeres.pdf
37. *Critical spin periods of sub-km-sized cohesive rubble-pile asteroids*, MNRAS 502, 5277 (2021) — https://academic.oup.com/mnras/article/502/4/5277/6136260

**Yazılım**
38. `astropy.constants` belgeleri (CODATA 2022 varsayılan) — https://docs.astropy.org/en/stable/constants
39. `astropy/constants/codata2022.py` (G = 6.67430e-11, u = 1.5e-15) — https://github.com/astropy/astropy/blob/main/astropy/constants/codata2022.py

---

*Not: Bu dosya `arastirma/00-PLAN.md` kapsamındaki 01 numaralı başlıktır. Sayısal türev değerler bu notta Python ile hesaplanmıştır (float64); kaynaklı olmayan sayılar "hesaplandı" etiketiyle işaretlenmiştir. Başka dosya değiştirilmedi.*
