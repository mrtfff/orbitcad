# 04 — Yatay/Eğik Fırlatma, Newton'ın Topu ve Yörüngeye Giriş Koşulları

> Araştırma notu · proje: gezegen etrafında atılan cismin yörüngesi
> Tarih: 2026-12-27 · Tüm URL'ler 2026-12-27'de okundu
> Bağımlı notlar: 02 (iki-cisim denklemi), 03 (Kepler elemanları), 05 (kaçış/hiperbolik),
> 06 (dönen gezegen), 07 (J2), 08 (atmosfer), 09 (itki), 10 (çarpma/sekme), 11 (sayısal yöntemler)
>
> Kapsam: sabit (dönmeyen), küresel, atmosfersiz, iki-cisim gezegen; noktasal cisim.
> Bu notta dönme yalnızca kısa bir "köprü" olarak geçer (ayrıntı 06), basıklık 07'de, atmosfer 08'dedir.

---

## 0. Bir bakışta

- Fırlatma durumu $\mathbf r_0=r_0\hat{\mathbf u}$ ve $\mathbf v_0=v_0[\cos\gamma(\sin A\,\hat{\mathbf e}+\cos A\,\hat{\mathbf n})+\sin\gamma\,\hat{\mathbf u}]$ ile kurulur; $\gamma$ ufuktan yukarı eğim (flight path angle), $A$ kuzeyden doğuya azimuttur.
- Yörünge şekli üç sayıdan çıkar: $\varepsilon=\tfrac{v_0^2}{2}-\tfrac{\mu}{r_0}$, $h=r_0v_0\cos\gamma$ ve $p=h^2/\mu$. Enerji hıza ve yarıçapa bağlıdır, açıya **bağlı değildir**; açı yalnızca $h$'yi (dolayısıyla $e$'yi) değiştirir [5][10][11].
- $\gamma=0$ (tam yatay) atışta fırlatma noktası **daima bir apsis**tir: $v_0<v_c$ ise apoapsis, $v_0>v_c$ ise periapsis. Bu yüzden $r_p=r_0x/(2-x)$, $x\equiv r_0v_0^2/\mu$ ($x<1$ için) ve $r_p/r_0=(1-e)/(1+e)$ olur; popüler " $r_p/r_0=1/(1+e)$ " ifadesi yalnızca $e=0$ (dairesel) durumda doğrudur.
- Yörüngenin yüzeye değmemesi için $r_p\ge R$ gerekir. Bu koşul, kapalı formda
  $\cos^2\gamma\ \ge\ R[\,2\mu(1-R/r_0)+Rv_0^2\,]/(r_0^2v_0^2)$ eşitsizliğine indirgenir (Türetme 5.1).
- Aynı $r_0$'da yörüngeye girmenin **en düşük hızı** yatay atıştadır:
  $v_{\min}=\sqrt{2\mu R/[r_0(r_0+R)]}$; yüzeyde ($r_0=R$) bu $v_{\min}=\sqrt{\mu/R}=v_c(R)\approx7.91$ km/s'ye eşittir. Yani yüzeyden yalnızca **tam yatay** fırlatma yörünge sınırına ulaşabilir; $\gamma>0$ olan her atış yüzeye çarpar.
- Dik atış ($\gamma=90^\circ$) $h=0$ verir: radyal, dejenere bir yörünge; dairesel yörünge **değildir** ve $v<\sqrt{2\mu/r_0}$ ise çıkıp geri düşer, $v>\sqrt{2\mu/r_0}$ ise kaçar [12].
- Newton'ın topu (Principia 1687'deki *kurşun gülle* anlatımı; 1728 *A Treatise of the System of the World*'deki ünlü şekil): hız artarken menzil artar → dünyayı saran elips → dairesel yörünge → odak merkezde elips → parabolik/hiperbolik kaçış [1][2][3][4].
- Yüzeyde $v_c=\sqrt{\mu/R}\approx7.9098$ km/s, $v_{\rm esc}=\sqrt{2\mu/R}\approx11.186$ km/s [8][17]; pratikte atmosfer, arazi ve itki kayıpları yüzünden LEO'ya çıkmak için $\Delta v\approx9.4$ km/s gerekir [14].
- Menzil: kısa atışlarda $R_{\rm flat}=v_0^2\sin2\theta/g$ [7]; eğrilik düzeltmesi birinci mertebede $s\approx R_{\rm flat}\,[1+v_0^2\cos^2\theta/(gR)]$ ($v_0^2\cos^2\theta\ll gR$). Büyük hızlarda tam çözüm konik + Kepler denklemidir (Bölüm 8); örn. $v_0=7$ km/s, $\theta=45^\circ$ için düzlemsel 4 990 km'ye karşı gerçek orbital menzil 7 287 km'dir (%46 fark).
- Yörünge düzlemi azimut ve enlemden belirlenir: $\cos i=\sin A\cos\phi$ [18]; bir enlemden doğrudan ulaşılabilen en küçük eğim $|\phi|$'dir. $\gamma=90^\circ$'de $h=0$ olduğundan eğim tanımsızdır.

---

## 1. Semboller, birimler, varsayımlar

**Tablo 1.** Semboller (SI; sonuç tablolarında km, km/s, dk kullanılmıştır).

| Sembol | Anlam |
|---|---|
| $\mu=GM$ | Gezegenin kütle çekim parametresi |
| $M,\ R$ | Gezegen kütlesi, referans (ortalama) yarıçap |
| $h$ | Fırlatma platformunun yüzeyden yüksekliği (irtifa) |
| $r_0=R+h$ | Merkezden fırlatma noktasına uzaklık |
| $\hat{\mathbf u},\hat{\mathbf e},\hat{\mathbf n}$ | Yerel **Up / East / North** (ENU) birim vektörleri |
| $\phi,\ \lambda$ | Fırlatma enlemi (jeosentrik, küre için), boylamı |
| $v_0$ | Fırlatma hızı (ataletsel çerçevede; dönmeyen gezegende yüzeye göre hızla aynıdır) |
| $\gamma$ | Uçuş yolu açısı / fırlatma yükseltisi: yerel yataydan yukarı açı; $0^\circ$=tam yatay, $90^\circ$=dik |
| $A$ | Azimut: kuzeyden saat yönünde ölçülen yön ($0^\circ$=kuzey, $90^\circ$=doğu, $180^\circ$=güney) |
| $\beta$ | Bazı kaynaklarda azimut adı (OrbiterWiki: $\beta$) [18] |
| $\varepsilon$ | Özgül mekanik enerji [J/kg] |
| $h_{\rm ang}$ | Özgül açısal momentum $\lvert\mathbf r\times\mathbf v\rvert$ [m²/s] (irtifa $h$ ile karışmasın) |
| $p,\ e,\ a$ | Yarı-latus rektum, dışmerkezlik, yarı-büyük eksen |
| $r_p,\ r_a$ | Periapsis ve apoapsis yarıçapları |
| $x$ | Boyutsuz hız karesi: $x\equiv r_0v_0^2/\mu=(v_0/v_c(r_0))^2$ |
| $i$ | Yörünge eğimi (ekvator düzlemiyle açı) |
| $\nu$ | Gerçek anomali (periapsisten ölçülür) |
| $\mathbf\Omega=\omega\,\hat{\mathbf z}$ | Gezegenin dönme vektörü |

**Varsayımlar ve sayısal referanslar.** Küresel, dönmeyen, atmosfersiz, noktasal iki-cisim. Dünya için
$\mu=398\,600.4418\ {\rm km^3/s^2}$ (IAU nominal $GM_E$), $R=6371.0$ km (NASA hacimsel ortalama yarıçap),
ekvator yarıçapı $6378.137$ km, kutup yarıçapı $6356.752$ km, ortalama yüzey çekimi $9.820$ m/s²,
kaçış hızı $11.186$ km/s [17]; standart $g_0=9.80665$ m/s² ayrı bir tanımdır [8].
Bu notta "hesap" etiketi taşıyan tüm sayılar, bu $\mu,R$ ile okuyanın kendisinin yeniden üretebileceği
kapalı formüllerden çıkarılmıştır; dönme/basıklık/atmosfer yoktur. Konunun ileri okuma kitapları: Curtis [27]
ve Vallado [28] (künyeleri Kaynaklar'da; bu notta sayfa/denklem numarası atfı yapılmadı).

---

## 2. Fırlatma geometrisi

### 2.1 Merkezli konum ve irtifa

Dönmeyen küresel gezegende yüzey noktası $\mathbf r_s=R\hat{\mathbf u}$ ve

$$\mathbf r_0=(R+h)\,\hat{\mathbf u}=r_0\hat{\mathbf u},\qquad r_0=R+h . \tag{2.1}$$

**Elipsoid notu.** Basık (oblate) bir gezegende $\hat{\mathbf u}$ jeodezik enlemin dış normalidir ve
$\mathbf r_s$ elipsoid üzerindedir; bu durumda $r_0=|\mathbf r_s+h\hat{\mathbf u}|\ne R+h$ olur (ekvatorda
$r_0=R_e+h$, kutuplarda $R_p+h$; ara enlemlerde arada). Projedeki `launch_point()` tam olarak bunu yapar [29].
Bu notun tüm tabloları küresel $R=6371$ km içindir; Dünya'nın basıklığı yarıçapı ekvatorda +7.1 km, kutupta
−14.2 km değiştirir, yani hızları ~%0.1 mertebesinde etkiler (bkz. Bölüm 12.1'deki sayısal örnek).

### 2.2 Yerel çerçeve (ENU)

$\hat{\mathbf z}$ dönme ekseni, $\hat{\mathbf x}$ ekvator düzleminde referans boylam ($\lambda=0$) olsun.
Enlem $\phi$, boylam $\lambda$ için:

$$\hat{\mathbf u}=\begin{pmatrix}\cos\phi\cos\lambda\\ \cos\phi\sin\lambda\\ \sin\phi\end{pmatrix},\quad
\hat{\mathbf e}=\begin{pmatrix}-\sin\lambda\\ \cos\lambda\\ 0\end{pmatrix},\quad
\hat{\mathbf n}=\begin{pmatrix}-\sin\phi\cos\lambda\\ -\sin\phi\sin\lambda\\ \cos\phi\end{pmatrix}. \tag{2.2}$$

$\hat{\mathbf u}\perp\hat{\mathbf e}$, $\hat{\mathbf u}\perp\hat{\mathbf n}$, $\hat{\mathbf e}\times\hat{\mathbf n}=\hat{\mathbf u}$
(sağ el kuralı). "Yerel yatay düzlem" $\hat{\mathbf e},\hat{\mathbf n}$ düzlemidir.
$\lambda=0$ seçilirse $\hat{\mathbf u}=(\cos\phi,0,\sin\phi)$ ve $\hat{\mathbf n}=(-\sin\phi,0,\cos\phi)$.
Bu üçlü, projedeki `local_frame()` fonksiyonunun birebir aynısıdır [29].

### 2.3 Fırlatma yönü ve hız vektörü

Azimut $A$ kuzeyden saat yönünde olduğundan yerel yataydaki birim yön
$\sin A\,\hat{\mathbf e}+\cos A\,\hat{\mathbf n}$'dir (kuzey $A=0$ → $\hat{\mathbf n}$; doğu $A=90^\circ$ → $\hat{\mathbf e}$).
Yükselti $\gamma$ ile:

$$\hat{\mathbf d}=\cos\gamma\,(\sin A\,\hat{\mathbf e}+\cos A\,\hat{\mathbf n})+\sin\gamma\,\hat{\mathbf u},\qquad
\mathbf v_0=v_0\hat{\mathbf d}. \tag{2.3}$$

$\gamma=0$ yatay, $\gamma=90^\circ$ dik, $\gamma<0$ aşağı. **Konvansiyon uyarısı:** bazı kaynaklar $\gamma$ yerine
"elevation" $\theta$ der; bazıları azimutu doğudan kuzeye ölçer. Projede `azimuth_deg` kuzeyden saat yönü, `elevation_deg`
ufuktan yukarıdır [29].

### 2.4 Açısal momentum ve enerji (ilk sonuçlar)

$$\mathbf h_{\rm ang}=\mathbf r_0\times\mathbf v_0,\qquad
h_{\rm ang}=|\mathbf h_{\rm ang}|=r_0v_0\cos\gamma, \tag{2.4}$$

çünkü $\mathbf r_0$ ile $\mathbf v_0$ arasındaki açı $90^\circ-\gamma$'dir. Dikey bileşen $\mathbf r_0$'a paralel
olduğundan momente katkı vermez; momenti üreten tek şey **teğetsel bileşen** $v_0\cos\gamma$'dır.

$$\varepsilon=\frac{v_0^2}{2}-\frac{\mu}{r_0}=\frac{\mu}{r_0}\Big(\frac{x}{2}-1\Big),\qquad
x\equiv\frac{r_0v_0^2}{\mu}=\Big(\frac{v_0}{v_c(r_0)}\Big)^2,\qquad v_c(r_0)\equiv\sqrt{\frac{\mu}{r_0}}. \tag{2.5}$$

Enerji yalnızca $v_0$ ve $r_0$'a bağlıdır; $\gamma$ ve $A$ enerjiye girmez. Sonuç:
$\varepsilon<0\iff v_0<\sqrt{2\mu/r_0}$ bağlı (eliptik), $\varepsilon=0$ parabolik, $\varepsilon>0$ hiperbolik [5][10][11].

**Yatay hız bileşenlerinden gerçek anomali.** $\mathbf e$-vektörü
$\mathbf e=\frac{1}{\mu}(\mathbf v\times\mathbf h_{\rm ang})-\frac{\mathbf r}{r}$ olduğundan
$\mathbf r_0\cdot\mathbf e$ ve $\mathbf v_0$ ile:

$$e\cos\nu_0=\frac{p}{r_0}-1=x\cos^2\gamma-1,\qquad
e\sin\nu_0=\frac{h_{\rm ang}}{\mu}\,v_r=x\sin\gamma\cos\gamma, \tag{2.6}$$

yani $e\sin\nu_0=(h_{\rm ang}/\mu)\,v_r=\dfrac{r_0v_0\cos\gamma}{\mu}\,v_0\sin\gamma=x\sin\gamma\cos\gamma$.
Eşdeğer biçimde uçuş yolu açısı $\tan\gamma=\dfrac{v_r}{v_\theta}$ [19] ve
$\tan\gamma=\dfrac{e\sin\nu}{1+e\cos\nu}$.

### 2.5 Dönen gezegen (kısa köprü — ayrıntı 06)

Dönen çerçevede (yüzeye göre) verilen hız $\mathbf v_{\rm rel}$ ise ataletsel hız

$$\mathbf v_{\rm in}=\mathbf v_{\rm rel}+\boldsymbol\Omega\times\mathbf r_0,\qquad
\boldsymbol\Omega\times\mathbf r_0=\omega r_0\cos\phi\,\hat{\mathbf e}\quad(\text{küre}). \tag{2.7}$$

Ekvator sakini için $|\boldsymbol\Omega\times\mathbf r_0|=\omega R_e\approx465.1$ m/s'dir [8];
bu yüzden doğuya fırlatma "$+0.465$ km/s bedava hız" kazandırır, batıya fırlatma aynı miktarı alır.
Dünya'dan doğuya ekvatoral fırlatmada kaçış için yüzeye göre hız ~10.735 km/s'e düşer (11.2−0.465) [8].
Projede `speed_frame="surface"` (varsayılan) bu $\boldsymbol\Omega\times\mathbf r_0$ terimini ekler,
`"inertial"` eklemez [29]. Dönen gezegende "yatay" kavramı hâlâ yerel yüzey normaline dik düzlemdir, ancak
$\boldsymbol\Omega\times\mathbf r_0$ düzlem içinde doğu-batı bileşeni ekler; yani **ataletsel** uçuş yolu açısı
$\gamma$ ile aynı olmayabilir. Bunun tüm ayrıntıları (merkezkaç, Coriolis, ekvatoral fırlatmanın avantajı)
06 no'lu nottadır.

---

## 3. Başlangıç durumundan yörünge elemanları

$\mathbf r_0,\mathbf v_0$ verildiğinde standart iki-cisim bağıntıları [5][10][11]:

$$p=\frac{h_{\rm ang}^2}{\mu}=\frac{r_0^2v_0^2\cos^2\gamma}{\mu}=r_0x\cos^2\gamma ,\tag{3.1}$$

$$e=\sqrt{1+\frac{2\varepsilon h_{\rm ang}^2}{\mu^2}}
=\sqrt{1+x(x-2)\cos^2\gamma},\qquad
a=-\frac{\mu}{2\varepsilon}=\frac{r_0}{2-x}. \tag{3.2}$$

İkinci eşitlik kontrolü: $2\varepsilon h_{\rm ang}^2/\mu^2=(v_0^2-2\mu/r_0)r_0^2v_0^2\cos^2\gamma/\mu^2=x(x-2)\cos^2\gamma$.
Yarıçaplar (her konik için):

$$r_p=\frac{p}{1+e},\qquad r_a=\frac{p}{1-e}\ (e<1),\qquad
r_p=a(1-e),\quad r_a=a(1+e)\quad(\text{elips}).\tag{3.3}$$

**Dikkat:** $v_0$ ve $r_0$ sabitken $a$ (dolayısıyla $\varepsilon$) $\gamma$'dan bağımsızdır; $\gamma$ artışı $h_{\rm ang}$, $p$ ve $e$'yi
değiştirir. Yani $v_0$ sabitken $\gamma$ büyüdükçe (eliptik dalda) $e$ büyür, $r_p$ küçülür, $r_a$ büyür (§6.1'de sayısal tablo).

**Tablo 2.** Yatay atışta ($\gamma=0$) sınıflandırma; $x=r_0v_0^2/\mu$.

| Durum | $\varepsilon$ | $e$ | $a$ | Apsis konumu | Sonuç |
|---|---|---|---|---|---|
| $0<v_0<v_c$ | $<0$ | $1-x\in(0,1)$ | $r_0/(2-x)$ | $r_a=r_0$ (fırlatma apoapsis) | elips, $r_p<r_0$ |
| $v_0=v_c$ | $-\mu/2r_0$ | $0$ | $r_0$ | — | dairesel |
| $v_c<v_0<v_{\rm esc}$ | $<0$ | $x-1$ | $r_0/(2-x)$ | $r_p=r_0$ (fırlatma periapsis) | elips, $r_a>r_0$ |
| $v_0=v_{\rm esc}$ | $0$ | $1$ | $\infty$ | $r_p=r_0$ | parabol |
| $v_0>v_{\rm esc}$ | $>0$ | $>1$ | $<0$ | $r_p=r_0$ | hiperbol |
| $\gamma=90^\circ$ (her $v_0$) | her işaret | $1$ | $-\mu/(2\varepsilon)$ | $p=0$ ($r_p=0$) | radyal/dejenere; yörünge değil |

Kaynak bağıntılar: $e$ ve konik sınıflandırması [10][11], $\gamma=0$'da fırlatma noktasının apsis olması [1][5],
radyal durum [12]. Tablodaki $e$ ifadeleri $\gamma=0$ ve (3.2)'den gelir.

---

## 4. Yatay atış ($\gamma=0$): apsis teoremi ve $r_p/r_0$

### 4.1 Teorem: yatay atışta fırlatma noktası bir apsistir

$\gamma=0$ için (2.6)'da $e\sin\nu_0=0$; öyleyse $\nu_0=0$ ya da $\nu_0=\pi$:
$e\cos\nu_0=x-1$ işaretine göre $\nu_0=\pi$ ($x<1$) veya $\nu_0=0$ ($x>1$). Yani $\gamma=0$'da
hız tamamen teğettir ve yerçekimi ivmesi tam radyaldir; $\dot r=0$ olduğundan nokta bir apsistir.

- $x<1$ ($v_0<v_c$): fırlatma noktası **apoapsis**tir; $r_a=r_0$, $e=1-x$.
- $x>1$ ($v_0>v_c$): fırlatma noktası **periapsis**tir; $r_p=r_0$, $e=x-1$.

### 4.2 Türetme: $r_p$ ve $r_p/r_0$

$p=r_0x$ ve $a=r_0/(2-x)$ kullanılarak:

$$x<1:\quad r_p=a(1-e)=\frac{r_0}{2-x}\,x=\frac{r_0x}{2-x}=r_0\frac{1-e}{1+e}; \tag{4.1}$$

$$x>1:\quad r_a=a(1+e)=\frac{r_0}{2-x}\,x=\frac{r_0x}{2-x}=r_0\frac{1+e}{1-e}. \tag{4.2}$$

Her iki dalda da $r_p=r_0\dfrac{x}{2-x}$ (yalnızca $x<1$'de anlamlı; $x>1$'de $r_p=r_0$).
Ayrıca $x<1$ için $x=1-e$ olduğundan $r_p/r_0=(1-e)/(1+e)$.

**Popüler formülün düzeltmesi.** "$r_p/r_0=1/(1+e)$" genel olarak yanlıştır. Genel ve doğru halka:
$r_p/r_0=p/(r_0(1+e))=x\cos^2\gamma/(1+e)$; yatay atışta ($\cos^2\gamma=1$, $x=1-e$) konunca $(1-e)/(1+e)$ olur. "$1/(1+e)$" ancak $e=0$
(circular) durumunda $\approx1$ verir. "$r_p/r_0=1/(1+e)$" ifadesini kullanan bir hesap, $r_p/r_0$ için doğru
olan $(1-e)/(1+e)$ yerine $1/(1+e)$ yazdığından $r_p$'yi $1/(1-e)$ katı fazla tahmin eder; göreli hata
$e/(1-e)$'dir (örn. $e=0.36$ için +%56).

### 4.3 Dairesel hız ve sınır durumlar

$x=1$ ($v_0=v_c=\sqrt{\mu/r_0}$) → $e=0$, $r_p=r_a=r_0$, $p=r_0$: dairesel yörünge [5]. Periyot
$T=2\pi\sqrt{r_0^3/\mu}$ (OpenStax Denk. 13.8) [5]. $x\to2$ ($v_0\to v_{\rm esc}$) → $a\to\infty$, $e\to1$, parabol.
$x\to0$ → $a\to r_0/2$, $r_p\to0$, $r_a\to r_0$: yarı-büyük ekseni $r_0/2$ olan çok ince elips (pratikte yere çarpar).

### 4.4 Sayısal örnek — $h=400$ km'den yatay atış

$r_0=6771$ km, $v_c=7.6726$ km/s. Tablo, $v_0=k\,v_c$ için (hesap; formüller (3.1)–(3.3)):

**Tablo 3.** 400 km'den yatay atış (küresel Dünya). $a$ değerleri $r_0/(2-k^2)$.

| $k=v_0/v_c$ | $v_0$ (km/s) | $e$ | $r_p$ (km) | $r_a$ (km) | $T$ (dk) | Not |
|---|---|---|---|---|---|---|
| 0.80 | 6.138 | 0.3600 | 3 186.4 | 6 771.0 | 58.27 | yerin derininde periapsis |
| 0.90 | 6.905 | 0.1900 | 4 608.8 | 6 771.0 | 71.19 | yüzeye çarpar |
| 0.95 | 7.289 | 0.0975 | 5 568.0 | 6 771.0 | 80.38 | çarpar |
| 0.99 | 7.596 | 0.0199 | 6 506.8 | 6 771.0 | 89.72 | çarpar ($R=6371$ km) |
| 1.00 | 7.673 | 0.0000 | 6 771.0 | 6 771.0 | 92.41 | dairesel |
| 1.05 | 8.056 | 0.1025 | 6 771.0 | 8 317.6 | 108.69 | periapsis fırlatmada |
| 1.20 | 9.207 | 0.4400 | 6 771.0 | 17 411.1 | 220.52 | elips |
| $\sqrt2$ | 10.851 | 1.0000 | 6 771.0 | $\infty$ | — | parabolik kaçış |

Yorum: 400 km'den **yatay** atışta, $v_0<v_c$ iken periapsis fırlatma noktasının karşı tarafındadır ve
$v_0\lesssim v_{\min}=7.5549$ km/s (Tablo 5) ise $r_p<R$ olur; yani yüzeye çarpar. $v_0>v_c$ iken fırlatma
noktası periapstir, yörünge daima $r_0$'ın dışına çıkar, yüzeye değmez.

---

## 5. Yörüngeye giriş koşulu: $r_p\ge R$ ve kritik hızlar

### 5.1 Genel eşitsizliğin türetmesi

Yörüngenin gezegen yüzeyini (küre $r=R$) kesmemesi için yeter ve gerek koşul yüzey yarıçapının ötesinde
$r_p\ge R$'dir ($R$ yerine en yüksek arazi $R+h_{\rm terrain}$ ya da atmosfer sınırı $R+h_{\rm atm}$ konabilir;
§5.6). $p\ge R$ iken:

$$r_p\ge R \iff \frac{p}{1+e}\ge R \iff p-R\ \ge\ R e .\tag{5.1}$$

Her iki yan kare alınıp (5.1) ve (3.1)–(3.2) konursa ($u\equiv\cos^2\gamma$):

$$(r_0xu-R)^2\ \ge\ R^2\big[1+x(x-2)u\big]
\;\Longrightarrow\; u\Big[r_0^2x^2u-2r_0Rx-R^2x(x-2)\Big]\ge0 .$$

$u>0$ için köşeli parantez $\ge0$ olmalı:
$r_0^2x^2u\ge 2r_0Rx+R^2x(x-2)$; $x$'e bölüp $x=r_0v_0^2/\mu$ konursa

$$\boxed{\ \cos^2\gamma\ \ge\ \frac{R\left[\,2\mu\left(1-\dfrac{R}{r_0}\right)+Rv_0^2\,\right]}{r_0^2v_0^2}\ }\tag{5.2}$$

Elde edilir. $u$'nun $x$-biçimi: $u\ge[2r_0R+R^2(x-2)]/(r_0^2x)$. Kare alma, $p\ge R$ koşulunu gerektirir;
(5.2) sağlanınca zorunlu olarak $x\ge x_{\rm graze}=2R/(r_0+R)$ ve $p>R$ çıkar.

### 5.2 Maksimum yükselti açısı $\gamma_{\max}$

$$\gamma_{\max}(r_0,v_0)=\arccos\sqrt{\frac{R\left[2\mu(1-R/r_0)+Rv_0^2\right]}{r_0^2v_0^2}},\qquad
\frac{R}{r_0}=\rho . \tag{5.3}$$

Sınır durumlar (tümü (5.2)'den çıkar):

| Fırlatma hızı | Koşul | $\gamma_{\max}$ (400 km için) |
|---|---|---|
| $v_0=v_c$ | $\cos^2\gamma\ge\rho(2-\rho)$ | $3.39^\circ$ |
| $v_0=v_{\rm esc}$ | $\cos^2\gamma\ge\rho$ | $14.03^\circ$ |
| $v_0\to\infty$ | $\cos^2\gamma\ge\rho^2\Rightarrow \lvert\gamma\rvert\le\arccos\rho$ | $19.79^\circ$ (doygunluk) |

Yani 400 km'den 19.79°'den dik atarsanız **hiçbir hız** sizi yörüngeye sokamaz: hız ne olursa olsun yörünge
(hiperbol dahil) yüzeyin altına iner. Sebep geometriktir: düz bir doğrunun merkeze en yakın uzaklığı
$r_0\cos\gamma$'dir; $r_0\cos\gamma<R$ ise doğru küreye girer.

**Tablo 4.** 400 km'den fırlatmada hıza göre izinli en büyük yükselti (hesap, (5.3)).

| $v_0$ (km/s) | 7.50 | 7.673 | 7.80 | 8.00 | 8.50 | 9.00 | 10.00 | 10.851 | 11.50 |
|---|---|---|---|---|---|---|---|---|---|
| $\gamma_{\max}$ (°) | imkânsız | 3.39 | 4.83 | 6.39 | 8.93 | 10.60 | 12.82 | 14.03 | 14.79 |

7.50 km/s satırı "imkânsız", çünkü $v_{\min}=7.5549$ km/s'dir.

### 5.3 Verilen $\gamma$ için gereken en düşük hız

(5.2)'de eşitlik çözülürse ($c=\cos^2\gamma$):

$$\boxed{\ v_{\min}^2(\gamma)=\frac{2\mu R\,(1-R/r_0)}{c\,r_0^2-R^2}\ },\qquad
|\gamma|<\arccos(R/r_0),\qquad v_{\min}(0)=\sqrt{\frac{2\mu R}{r_0(r_0+R)}} .\tag{5.4}$$

Paydanın pozitif olması $|\gamma|<\arccos(R/r_0)$ verir; bu sınıra yaklaşırken $v_{\min}\to\infty$ (Tablo 7).
$c=0$ ($\gamma=90^\circ$) için payda negatiftir: **çözüm yok**. $r_0=R$ için $1-R/r_0=0$ → $v_{\min}=0$?
Hayır: $r_0=R$'de $c r_0^2-R^2=R^2(c-1)$; $c<1$ ise payda negatiftir, yalnızca $c=1$ ($\gamma=0$) sınırında
$0/0$ belirsizliği $v_c$'ye gider (aşağıdaki ayrı türetme). Yani **yüzeyden eğik atışla yörüngeye girilemez**.

### 5.4 Neden yatay en verimli?

- $\varepsilon$ yalnızca $v_0,r_0$'a bağlıdır (§3). Yörünge olması için $r_p\ge R$; (5.2)'de sol yan $\cos^2\gamma\le1$,
  dolayısıyla eşitsizliği en düşük $v_0$ ile sağlayan şey $\cos^2\gamma=1$ yani $\gamma=0$'dır.
- Dolayısıyla $r_0=R+h$'dan yörüngeye girmenin **mutlak en düşük hızı**

$$\boxed{\ v_{\min}^{\rm(en\ iyi)}=\sqrt{\frac{2\mu R}{r_0(r_0+R)}}\ },\qquad
\frac{v_{\min}}{v_c}=\sqrt{\frac{2R}{r_0+R}},\qquad
\frac{v_{\min}}{v_{\rm esc}}=\sqrt{\frac{R}{r_0+R}} .\tag{5.5}$$

- Yüzeyde ($r_0=R$): $v_{\min}=\sqrt{\mu/R}=v_c(R)$ — bilinen $7.9098$ km/s.
- 400 km'de: $v_{\min}=7.5549$ km/s, yani $v_c$'nin %98.5'i; yüzeyin 400 km üstünden **ince bir yörünge**
  (periapsis yüzeyde) için yeterlidir. Ama periapsis yüzeyde olduğundan atmosfer/arazi yüzünden gerçekte
  daha yüksek bir periapsis (ör. 100 km) gerekir; o zaman $R\to R+100$ km konur.
- Enerji argümanı: aynı $v_0<v_c$ için $\gamma>0$ daha büyük $e$ ve daha küçük $r_p$ verir (§6.1); yani yatay
  atış "en yörünge benzeri" olanıdır. Bu, "roketler neden önce dik kalkıp sonra yataya yatar?" sorusunun
  yörünge-mekaniği değil, **atmosfer + itki kaybı** cevabı olduğunu gösterir (§7.4).

### 5.5 Kritik hızlar ve irtifa

$$\text{dairesel: } v_c(r_0)=\sqrt{\mu/r_0}\ [5],\qquad
\text{kaçış: } v_{\rm esc}(r_0)=\sqrt{2\mu/r_0}=\sqrt2\,v_c(r_0)\ [6][5].\tag{5.6}$$

Kaçış hızının dairesel hızdan tam $\sqrt2$ kat (≈%41) büyük olması her yarıçapta doğrudur [5].
Bağlı bir yörüngede anlık hız periapsiste en büyük, apoapsiste en küçüktür [9].

**Tablo 5.** Dünya için irtifaya göre kritik hızlar (hesap; $\mu=398600.4418$ km³/s², $R=6371$ km; dönme yok).

| $h$ (km) | $r_0$ (km) | $v_c$ (km/s) | $v_{\rm esc}$ (km/s) | $v_{\min}=\sqrt{2\mu R/[r_0(r_0+R)]}$ (km/s) | $v_{\min}/v_c$ | $T_c$ (dk) | $\gamma_{\max}$ ($^\circ$, $v\to\infty$) |
|---|---|---|---|---|---|---|---|
| 0 | 6 371.0 | 7.9098 | 11.186 | 7.9098 | 1.0000 | 84.35 | 0 |
| 100 | 6 471.0 | 7.8484 | 11.099 | 7.8178 | 0.9961 | 86.34 | 10.09 |
| 400 | 6 771.0 | 7.6726 | 10.851 | 7.5549 | 0.9847 | 92.41 | 19.79 |
| 1 000 | 7 371.0 | 7.3537 | 10.400 | 7.0811 | 0.9629 | 104.97 | 30.19 |
| 20 200 (GPS) | 26 571.0 | 3.8732 | 5.4775 | 2.4088 | 0.6219 | 718.41 | 76.13 |
| 35 786 (GEO) | 42 157.0 | 3.0749 | 4.3486 | 1.5756 | 0.5124 | 1 435.70 | 81.31 |

OKUMA: $v_c$ irtifayla **düşer** (enerji bariyeri $v_{\rm esc}$ da düşer), fakat oraya çıkmak için harcanan
$\Delta v$ **artar** [13]. $v_{\min}/v_c$ oranı 400 km'de %98.5 iken GPS'te %62'ye, GEO'da %51'e iner; çünkü
yüksek irtifada "yüzeyi sıyıran" elips çok daha basık bir hıza izin verir ($r_a=r_0$, $r_p=R$).

### 5.6 Yüzeyin hemen üstünde: neden yalnızca yatay?

$r_0=R$ koyunca (5.2)'de $1-R/r_0=0$ → $\cos^2\gamma\ge R^2v_0^2/(R^2v_0^2)=1$, yani **yalnızca $\gamma=0$**
ve **$v_0\ge v_c$** ($v_0=v_c$'de $r_p=R$). $v_0>v_c$ ve $\gamma>0$ için fırlatma noktası periapsis değildir
($\tan\gamma\ne0$); periapsis $\nu_0$'dan sonra gelir ve $r_p<R$'dir. $v_0<v_c$ ve $\gamma\ge0$ için de
$r_p<R$. Yani **yüzeyden (h=0) herhangi bir $\gamma>0$ atışı yörüngeye girmez**.

Bu nedenle gerçek fırlatmalarda: (i) önce dikey/yükseltili tırmanışla atmosferden çıkılır (Kármán çizgisi 100 km;
ABD'de NASA/USAF/FAA "uzay sınırı" perigee ~80 km) [13], (ii) sonra yataya yakın bir "insertion" yanması
periapsiste yapılır. Projede de `altitude=0, elevation=0` konfigürasyonu yörünge tarafında sayısal olarak
anlamsızdır: yüzey yarıçapındaki farkı ölçmek için küçük bir clearance (ya da top yarıçapı) eklenir [29].

### 5.7 "Sıyırma" hızının türetmesi (özel durum, $\gamma=0$)

(5.2)'de $\gamma=0$ ve eşitlik: $r_0^2v_0^2=R[2\mu(1-R/r_0)+Rv_0^2]$
→ $v_0^2(r_0^2-R^2)=2\mu R(r_0-R)/r_0$ → $v_0^2(r_0-R)(r_0+R)=2\mu R(r_0-R)/r_0$
→

$$v_{\rm graze}=\sqrt{\frac{2\mu R}{r_0(r_0+R)}},\qquad
x=\frac{2R}{r_0+R}=\frac{2\rho}{1+\rho}. \tag{5.7}$$

Kontrol: $r_0=R$ → $x=1$ → $v_{\rm graze}=v_c$; $r_0\to\infty$ → $v_{\rm graze}\to0$ (çok uzaktan yatay
bırakılan bir cisim, çok ince bir elipsin apoapsisinde başlayıp yüzeyi sıyırabilir).

---

## 6. Eğik ve dik fırlatma

### 6.1 Sabit hızda $\gamma$'nın yörünge parametrelerine etkisi

$a=r_0/(2-x)$ **değişmez** (çünkü yalnızca $x$, yani $v_0$, belirler). (3.2)'de $e^2=1+x(x-2)\cos^2\gamma$:
$0<x<2$ (bağlı yörünge) için $x(x-2)<0$, öyleyse $\gamma$ büyüdükçe $\cos^2\gamma$ küçülür, $e^2$ büyür:
**daha basık elips**. $r_p=p/(1+e)=r_0x\cos^2\gamma/(1+e)$ azalır, $r_a=p/(1-e)$ artar.

**Tablo 6.** 400 km'den $v_0=8.00$ km/s (sabit) ile $\gamma$ değişimi (hesap; $a=7\,417.5$ km sabit).

| $\gamma$ (°) | $e$ | $r_p$ (km) | $r_a$ (km) | Durum |
|---|---|---|---|---|
| 0 | 0.0872 | 6 771.0 | 8 064.1 | yörünge |
| 2 | 0.0938 | 6 721.5 | 8 113.6 | yörünge |
| 4 | 0.1115 | 6 590.7 | 8 244.4 | yörünge |
| 6 | 0.1358 | 6 410.3 | 8 424.8 | yörünge (sınır 6.394°) |
| 6.39 | 0.1410 | 6 371.4 | 8 463.7 | sıyırma sınırına çok yakın |
| 8 | 0.1638 | 6 202.8 | 8 632.3 | yüzeye çarpar |
| 10 | 0.1937 | 5 980.7 | 8 854.4 | yüzeye çarpar |

**Tablo 7.** 400 km'den eğik fırlatmada gereken en düşük hız $v_{\min}(\gamma)$ (hesap, (5.4)).

| $\gamma$ (°) | 0 | 1 | 2 | 3 | 5 | 8 | 10 | 12 | 15 | 18 | 19 | 19.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $v_{\min}$ (km/s) | 7.555 | 7.565 | 7.595 | 7.647 | 7.818 | 8.287 | 8.800 | 9.572 | 11.717 | 18.477 | 27.480 | 44.985 |

$\gamma=19.79^\circ$'a ($\arccos(R/r_0)$) yaklaşırken $v_{\min}$ ıraksar. Tablo, "hız sınırına yakınken açı
serbestliği çok daralır" demektedir: $v_0=v_c$ için izin $\pm3.39^\circ$, $v_0=v_{\rm esc}$ için $\pm14.03^\circ$,
$v_0\to\infty$ için $\pm19.79^\circ$.

### 6.2 Dik atış ($\gamma=90^\circ$): neden yörünge değil?

$\gamma=90^\circ$ için $h_{\rm ang}=r_0v_0\cos90^\circ=0$. Açısal momentum sıfır olunca merkeze göre "alan hızı"
sıfırdır; hareket tek bir doğru üzerindedir (radyal yörünge). (3.2) her hız için $e=1$ verir: $v_0<v_{\rm esc}$
için **dejenere (radyal) elips**, $v_0=v_{\rm esc}$ için radyal parabol, $v_0>v_{\rm esc}$ için radyal hiperbol [12].
İki cisim bir doğru üzerinde yaklaşır/uzaklaşır; yörünge düzlemi ve eğim tanımsızdır.
Bu yüzden "dümdüz yukarı atılırsa yörünge olur" ifadesi yanlıştır; $h_{\rm ang}=0$ cismin merkez etrafında
dönmesini imkânsız kılar; dik atış ya geri düşer ya kaçar.

$v_0<v_{\rm esc}$ için radyal elips: $a=-\mu/(2\varepsilon)>0$, en uzak nokta $r_{\max}=2a$ (dejenere elipsin
$r_a=a(1+e)=2a$'sı). Yüzeye dönüş süresi tam periyottan kısadır: $E_0=\arccos(1-r_0/a)$ ile
$\Delta t=\big[2\pi-2E_0+2\sin E_0\big]/n$, $n=\sqrt{\mu/a^3}$ (tam dejenere periyot $T=2\pi/n$'dir; cisim
merkeze kadar gitmediği için $\Delta t<T$). $v_0=v_{\rm esc}$ radyal parabol; $v_0>v_{\rm esc}$ radyal hiperbol [12].

**Tablo 8.** Dünya yüzeyinden ($r_0=R$) dik atış (hesap).

| $v_0$ (km/s) | $\varepsilon$ (MJ/kg) | $a$ (km) | $r_{\max}=2a$ (km) | En yüksek nokta (km) | Yüzeye dönüş (dk) | Tam periyot $T$ (dk) |
|---|---|---|---|---|---|---|
| 5.000 | −50.06 | 3 980.8 | 7 961.7 | 1 590.7 | 22.89 | 41.66 |
| 7.9098 (=$\sqrt{\mu/R}$) | −31.29 | 6 371.0 | 12 742.0 | 6 371.0 | 69.02 | 84.35 |
| 11.186 (=$\sqrt{2\mu/R}$) | 0 | $\infty$ | $\infty$ | — | kaçar (sınır) | — |
| 11.5 | +3.56 | $<0$ | — | — | hiperbolik kaçar | — |

Dikkat: 7.9098 km/s **dik** atışla çıkan cisim 6 371 km yükseğe çıkar ve 69.02 dk sonra geri düşer; aynı hızı
**yatay** atsaydık yüzeyde dairesel yörüngeye girerdi. Aynı enerji, farklı açısal momentum: fark buradadır.

### 6.3 Yörüngeye giriş için teğetsel bileşen şartı

Yörüngeye girmek (dairesel/eliptik bağlı yörünge) için $h_{\rm ang}\ne0$ ve $v_0<v_{\rm esc}$ gerekir; $h_{\rm ang}=r_0v_0\cos\gamma$.
Yani hızın **teğetsel bileşeni** $v_0\cos\gamma>0$ olmalıdır; teğetsel bileşen küçüldükçe aynı $v_0$ için $r_p$ düşer
ve $r_p\ge R$ koşulu daha yüksek $v_0$ ister. "Dik bileşen yörünge kazandırmaz, sadece enerji harcar" cümlesinin
kesin hali: $\gamma$ büyürse $v_0$ sabitken $a$ aynı kalır, $e$ artar, $r_p$ azalır. Hiçbir $\gamma$ değeri
$\gamma=0$'dan daha düşük hızla yörünge vermez (§5.4).

---

## 7. Newton'ın topu (Newton's cannonball)

### 7.1 Kaynaklar ve kronoloji

- **Principia, 1687.** Motte'in İngilizce çevirisinde (burada 1846 Adee baskısı, Gutenberg #76404)
  Kitap I'in Tanımlar kısmında, Tanım V'ten sonra şu anlatım geçer [2]:

  > "If a leaden ball, projected from the top of a mountain by the force of gunpowder with a given velocity,
  > and in a direction parallel to the horizon, is carried in a curve line to the distance of two miles before
  > it falls to the ground; the same, if the resistance of the air were taken away, with a double or decuple
  > velocity, would fly twice or ten times as far. And by increasing the velocity, we may at pleasure increase
  > the distance to which it might be projected, and diminish the curvature of the line, which it might
  > describe, till at last it should fall at the distance of 10, 30, or 90 degrees, or even might go quite round
  > the whole earth before it falls; or lastly, so that it might never fall to the earth, but go forward into
  > the celestial spaces, and proceed in its motion in infinitum." [2]

  Çeviri: Bir kurşun gülle, bir dağın tepesinden barut kuvvetiyle ve ufka paralel fırlatıldığında, yere düşmeden
  önce **iki mil** uzaklıkta bir eğri çizer; hava direnci kaldırılsaydı, iki veya on kat hızla iki veya on kat
  uzağa uçardı. Hız artırılarak menzil 10, 30 veya 90 dereceye çıkarılabilir, hatta cisim yere düşmeden bütün
  yeryüzünü dolaşabilir ya da hiç düşmeyip göksel boşluklarda sonsuza kadar gidebilir.
  Not: "iki mil" **menzildir**, dağın yüksekliği değildir.
- **1728, *A Treatise of the System of the World* (De mundi systemate).** Newton'ın Principia için yazdığı daha
  popüler dilli ilk taslak 1728'de ölümünden sonra yayımlandı; İngilizce çevirisi de aynı yıl Londra'da
  F. Fayram tarafından basıldı [1][3][4]. Ünlü "dağdan top" şekli bu baskıdadır (Voyager Altın Plak'ta 110
  numaralı görüntü) [1][4].
- **1728 metninden iki cümle** (OCR'dan modernleştirilmiş; sayfa 5–7) [3]:
  > "let us suppose either that there is no air about the Earth, or at least that it is endowed with little or
  > no power of resisting ... bodies to be projected in the directions of lines parallel to the horizon from
  > greater heights, as of 5, 10, 100, 1000 or more miles, or rather as many semi-diameters of the Earth;
  > those bodies, according to their different velocity, and the different force of gravity in different
  > heights, will describe arcs either concentric with the Earth, or variously excentric, and go on revolving
  > through the heavens in those trajectories just as the Planets do in their orbs." [3]

  Çeviri: "Yer'in çevresinde hiç hava olmadığını ya da havanın çok az direnç gösterdiğini varsayalım… cisimler
  ufka paralel doğrultularda, 5, 10, 100, 1000 ya da daha fazla mil, ya da daha doğrusu Yer'in yarıçapı kadar
  yüksekliklerden fırlatılsın; bu cisimler hızlarına ve farklı yüksekliklerdeki çekim kuvvetine göre, ya Yer'e
  eşmerkezli ya da çeşitli biçimlerde dışmerkez yaylar çizecek ve gökyüzünde, tıpkı gezegenlerin kendi
  yörüngelerinde döndüğü gibi, bu yörüngelerde dönüp duracaklardır." [3]

  Bu pasaj "tower height" sorusunu doğrudan yanıtlar: Newton belirli bir kule yüksekliği vermez; 5–1000 mil
  (veya Dünya yarıçapları) mertebesinde yükseklikler düşünmeyi önerir. Hava direncinin yok sayılması da
  açıkça varsayımdır ("no air about the Earth").
- Aynı düşüncenin "küçük ay" versiyonu Principia Kitap III, Ön. IV'te de vardır: Ay'ı tutan kuvvetin,
  dağların tepesine neredeyse değecek kadar yakın "küçük bir ay"a etkiyen çekime eşit olduğu tartışılır [2].
- Eğitim amaçlı etkileşimli sürümler: PhET "Gravity and Orbits" (Güneş/Dünya/Ay/uzay istasyonunu oynatıp
  kütle çekimini kapatma) [22]; Weber State'in "Newton's Cannon" HTML5 simülasyonu (başlangıç hızı örn. 3000 m/s;
  1728'deki şekilden esinlenmiş) [23].

### 7.2 Hız merdiveni

Newton'ın metnindeki sıralama (ve bugünkü yörünge dili):

1. **Düşük hız** ($v_0\ll v_c$): mermi kısa bir parabolik yay çizer, yere düşer; menzil $v_0^2\sin2\theta/g$'ye
   yakındır [7]. (Şekil: küçük yaylar yüzeye yakın.)
2. **$v_0=v_c(r_0)$**: "dağdan fırlatıldığı dağa geri döner" [1][3]; dairesel yörünge (şekil: dağı çevreleyen).
3. **$v_c<v_0<v_{\rm esc}$**: odak noktası Yer'in merkezinde olan elips; fırlatma noktası periapsis, apoapsis
   yükselir [1].
4. **$v_0=v_{\rm esc}$**: parabol; $e=1$; yörünge açılır, cisim bir daha dönmez [1].
5. **$v_0>v_{\rm esc}$**: hiperbol; güneş sistemine gider [1].

### 7.3 Dünya yüzeyi için sayılar

$v_c(R)=\sqrt{\mu/R}=7.9098$ km/s, $v_{\rm esc}(R)=\sqrt{2\mu/R}=11.186$ km/s (NASA 11.2'ye yuvarlar) [8][17].
Yüzeyden (h=0) **tam yatay** fırlatma bu sınırın altında kalırsa (§5.6) yüzeye çarpar; yani "yörüngeye girmek"
için $h_{\rm top}>0$ ya da önce dik çıkıp sonra yatay hızlanmak gerekir. Teorik 7.9 km/s "sihirli hız" bir
referans değerdir; gerçek fırlatmada **tam yatay** kalkış da olamaz (yer, dağ, atmosfer).

### 7.4 Pratik nedenlerle 7.9 km/s'e ulaşılamaz

- **Atmosfer:** Yoğun hava sürtünmesi (sürükleme kaybı) ve ısınma; Newton'ın kendisi "hava yok" varsayımıyla
  başlamıştı [3]. Kármán çizgisi (100 km) ve ABD tanımı (~80 km perigee) "uzay" sınırıdır [13].
- **Yerçekimi kaybı:** Dikey/yükseltili uçuşun ilk dakikalarında yerçekimine karşı iş yapılır; bu, yörünge
  hızının "verimli" yatay kullanımını azaltır. Low Earth orbit'a ulaşmak için gereken $\Delta v$ yaklaşık
  **9.4 km/s**'den başlar (yörünge hızı ~7.8 km/s olsa da) [14].
- **Arazi/elipsoid:** Yerel yüzey bir küre değil; dağlar, fırlatma tesisleri, güvenlik sahaları; perigee
  yüzeyin + atmosferin belirli bir pay üzerinde tutulmalıdır [13].
- **İtki:** Tek bir impuls yok; sonlu yanma süresi (ayrıntı 09).

---

## 8. Menzil: düzlemsel formül, eğrilik düzeltmesi, orbital menzil

### 8.1 Düzlemsel (flat) yaklaşım

Yerel yüzey düz, $g$ sabit. Yatay $x=v_0\cos\theta\,t$, dikey $y=v_0\sin\theta\,t-\tfrac12gt^2$ →
$y=x\tan\theta-\frac{gx^2}{2v_0^2\cos^2\theta}$. $y=0$ ($x\ne0$) → uçuş süresi $t=2v_0\sin\theta/g$ ve [7]

$$R_{\rm flat}=\frac{v_0^2\sin2\theta}{g},\qquad \text{maksimum } \theta=45^\circ\ \text{($g$ sabit, düz zemin)}.\tag{8.1}$$

OpenStax bunu Denk. 4.26 olarak verir ve **yalnızca yatay düzlemde kalkış–iniş** için geçerli olduğunu vurgular [7].
Düzlemde $h=0$'dan **yatay** atış ($\theta=0$) menzil sıfırdır: kalkış anında yükseklik yoktur.

### 8.2 Eğrilik düzeltmesi (kapalı form ve açılım)

Yerel teğet düzleme göre küre yüzeyi $y_s(x)=-\big(R-\sqrt{R^2-x^2}\big)\approx-\dfrac{x^2}{2R}-\dfrac{x^4}{8R^3}-\cdots$.
İniş koşulu $y(x)=y_s(x)$:

$$x\tan\theta-\frac{gx^2}{2v_0^2\cos^2\theta}=-\frac{x^2}{2R}
\;\Rightarrow\;
x=\frac{v_0^2\sin2\theta}{g-\dfrac{v_0^2\cos^2\theta}{R}}
=\frac{R_{\rm flat}}{1-\dfrac{v_0^2\cos^2\theta}{gR}}. \tag{8.2}$$

Açılım: $s\simeq R_{\rm flat}\Big[1+\dfrac{v_0^2\cos^2\theta}{gR}+\Big(\dfrac{v_0^2\cos^2\theta}{gR}\Big)^2+\cdots\Big]$,
$g=\mu/R^2$. Küçük parametre $\epsilon_c\equiv v_0^2\cos^2\theta/(gR)$'dir; $\epsilon_c\ll1$ iken düzlemsel
yaklaşım geçerlidir. $\theta=45^\circ$'te $\epsilon_c$: 1.5 km/s → 0.018; 5 km/s → 0.20; 7 km/s → 0.39.
$\epsilon_c\to1$ ($v_0\cos\theta\to v_c$) yakınında açılım ıraksar; tam çözüm gerekir.

**Doğrulama (bu not).** $v_0=3000$ m/s, $\theta=45^\circ$: (8.1) 916.5 km; (8.2) 916.5/(1−0.07195)=987.6 km;
tam konik çözüm (§8.3) 985.5 km; (8.2) %7.75, tam %7.54 (Tablo 9). $v_0=1500$ m/s, $\theta=45^\circ$:
(8.1) 229.1, (8.2) 233.3, tam 233.3 km (hata %1.82; (8.2) %1.83). Görüldüğü gibi (8.2) küçük
$\epsilon_c$'de çok iyi, $\epsilon_c\gtrsim0.2$'de ise yetersizdir.

### 8.3 Tam çözüm: yüzeye iniş anı ve "orbital menzil"

Kalkış $\mathbf r_0=R\hat{\mathbf u}$ (küresel yüzey), hız $v_0$, yükselti $\theta=\gamma$ (kuzey/doğu bileşeni
düzlem içinde; azimutun menzile etkisi yoktur, düzlem döner). (3.1)–(3.3) ile $p,e,a$ bulunur. İniş yarıçapı $R$
için konik denklemi:

$$\frac{p}{R}=1+e\cos\nu_i\ \Rightarrow\ \cos\nu_i=\frac{p/R-1}{e}. \tag{8.3}$$

İki kök $2\pi-\nu_i$ ve $\nu_i$; kalkış gerçek anomalisi $\nu_0$'dan (2.6) **sonra** gelen ve **içe doğru**
($\dot r<0$) olan seçilir. Merkez açısı $\Delta\nu=\nu_i-\nu_0$ (uygun 2π katıyla) ve yüzey boyunca menzil

$$s=R\,\Delta\nu,\qquad \text{orbital menzil (arc range)}. \tag{8.4}$$

Uçuş süresi Kepler denkleminden:

$$\tan\frac{E}{2}=\sqrt{\frac{1-e}{1+e}}\tan\frac{\nu}{2},\qquad
M=E-e\sin E,\qquad
t=\frac{M_i-M_0}{n},\quad n=\sqrt{\frac{\mu}{a^3}}, \tag{8.5}$$

$M_i<M_0$ ise $M_i$'ye $2\pi$ eklenir. (Parabolik/hiperbolik iniş gereken durumlarda Barker/hip. Kepler; 03 ve 05'e bakınız.)

**Sıfır olmayan fırlatma yüksekliği.** $h>0$ ve $\gamma=0$ (yatay atış) durumunda $\nu_0=\pi$ (apoapsis) ve
(8.3) doğrudan $\Delta\nu=\nu_i-\pi$ verir; $t$ yine (8.5). Yukarıdaki (8.2) düzlemsel düzeltme formülü bu
durumda $\theta$'nın değil, başlangıç yüksekliğinin fonksiyonudur: $R_{\rm flat}=v_0\sqrt{2h/g}$.

### 8.4 Sayısal tablolar

**Tablo 9.** Yüzeyden ($h=0$) eğik atış, $R=6371$ km (hesap: (8.1), (8.3)–(8.5); DOP853 ile doğrulandı §8.6).

| $v_0$ (m/s) | $\theta$ (°) | $e$ | $r_p$ (km) | En yüksek (km) | Uçuş (s) | $\Delta\nu$ (°) | Orbital menzil (km) | Düzlemsel (km) | Hata (%) |
|---|---|---|---|---|---|---|---|---|---|
| 1 000 | 30 | 0.9880 | 38.4 | 12.9 | 103.3 | 0.803 | 89.3 | 88.2 | +1.2 |
| 1 000 | 45 | 0.9920 | 25.6 | 25.8 | 146.0 | 0.923 | 102.6 | 101.8 | +0.8 |
| 1 000 | 60 | 0.9960 | 12.8 | 38.6 | 178.5 | 0.796 | 88.5 | 88.2 | +0.4 |
| 3 000 | 30 | 0.8943 | 362.9 | 130.9 | 351.3 | 7.988 | 888.2 | 793.7 | +11.9 |
| 3 000 | 45 | 0.9309 | 237.3 | 256.4 | 489.7 | 8.863 | 985.5 | 916.5 | +7.5 |
| 3 000 | 60 | 0.9660 | 116.5 | 377.2 | 591.9 | 7.394 | 822.2 | 793.7 | +3.6 |
| 5 000 | 30 | 0.7214 | 1 109.2 | 481.5 | 785.6 | 27.756 | 3 086.4 | 2 204.7 | +40.0 |
| 5 000 | 45 | 0.8248 | 697.6 | 893.1 | 1 051.0 | 28.038 | 3 117.6 | 2 545.8 | +22.5 |
| 5 000 | 60 | 0.9166 | 332.1 | 1 258.6 | 1 232.5 | 21.762 | 2 419.9 | 2 204.7 | +9.8 |
| 7 000 | 30 | 0.5341 | 2 439.4 | 1 661.2 | 1 969.3 | 78.835 | 8 766.0 | 4 321.2 | +102.9 |
| 7 000 | 45 | 0.7235 | 1 447.5 | 2 653.1 | 2 348.4 | 65.534 | 7 287.0 | 4 989.7 | +46.0 |
| 7 000 | 60 | 0.8728 | 666.1 | 3 434.5 | 2 598.5 | 45.730 | 5 084.9 | 4 321.2 | +17.7 |

"En yüksek" = $r_a-R$ (yüzeyden). Tablo 9'da $r_p<R$ olan satırlar "yörünge değil, balistik atış"tır; hepsi
inişte yüzeye değer. $v_0=7$ km/s'de en büyük menzil $\theta\approx25$–$30^\circ$'tedir (düz 45° değil);
eğrilik optimum açıyı aşağı çeker (hesap).

**Tablo 10.** 45° için hız ↑, düzlemsel hata (hesap; $g=9.8203$ m/s², $R=6371$ km).

| $v_0$ (m/s) | 1 000 | 1 500 | 3 000 | 5 000 | 6 000 | 7 000 |
|---|---|---|---|---|---|---|
| $R_{\rm flat}$ (km) | 101.8 | 229.1 | 916.5 | 2 545.8 | 3 665.9 | 4 989.7 |
| Orbital menzil (km) | 102.6 | 233.3 | 985.5 | 3 117.6 | 4 891.3 | 7 287.0 |
| Hata (%) | +0.80 | +1.82 | +7.54 | +22.46 | +33.43 | +46.04 |
| (8.2) tahmini (%) | +0.81 | +1.83 | +7.75 | +24.97 | +40.39 | +64.36 |

**Tablo 11.** $v_0=7$ km/s, yüzeyden, açı taraması (hesap): menzilin açıya bağımlılığı.

| $\theta$ (°) | 15 | 30 | 45 | 60 | 75 |
|---|---|---|---|---|---|
| Orbital menzil (km) | 8 010.9 | 8 766.0 | 7 287.0 | 5 085.0 | 2 596.4 |
| Düzlemsel (km) | 2 494.8 | 4 321.2 | 4 989.7 | 4 321.2 | 2 494.8 |
| Hata (%) | +221.1 | +102.9 | +46.0 | +17.7 | +4.1 |

**Tablo 12.** Yüksekten **yatay** atış, $h=400$ km (hesap; $R_{\rm flat}=v_0\sqrt{2h/g}$; $\Delta\nu$ ve $t$ (8.3)–(8.5)).

| $v_0$ (m/s) | $e$ | $r_p$ (km) | $t$ (s) | $\Delta\nu$ (°) | Orbital menzil (km) | $R_{\rm flat}$ (km) |
|---|---|---|---|---|---|---|
| 1 000 | 0.9830 | 58.0 | 302.9 | 2.67 | 296.8 | 285.4 |
| 3 000 | 0.8471 | 560.4 | 326.6 | 8.63 | 960.0 | 856.3 |
| 5 000 | 0.5753 | 1 825.3 | 397.4 | 17.51 | 1 947.2 | 1 427.1 |
| 6 000 | 0.3885 | 2 982.2 | 485.8 | 25.69 | 2 856.4 | 1 712.5 |
| 7 000 | 0.1676 | 4 826.8 | 753.4 | 46.51 | 5 171.3 | 1 997.9 |
| 7 500 | 0.0445 | 6 194.2 | 1 661.1 | 110.40 | 12 276.0 | 2 140.6 |

Son satır: $v_0=7.5$ km/s, sıyırma sınırı $7.5549$ km/s'nin hemen altındadır; yörünge neredeyse yüzeyi sıyırır
ve menzil 12 276 km'ye (110.4°'lik merkez açı) çıkar. $R_{\rm flat}$ burada tamamen anlamsızdır (düzlem
$h=400$ km'yi düz bir plaka saysaydı cisim 2 141 km'de "yere" inerdi).

**Okuma.** Düzlemsel yaklaşım yalnızca $\epsilon_c\ll1$ iken güvenilirdir (bu notun (8.2)'siyle: ~1 km/s'lik bir
mermi için hata %1'in altında);
%10 hataya 3 km/s civarında ulaşılır; yörünge hızına yaklaşan atışlarda düzlem tamamen çöker. Bu yüzden proje
"hızlı balistik" ile "yörünge" arasında tek bir ayrım çizgisi koymamalı, $v_0/v_c$ ile hata oranını raporlamalıdır.

### 8.5 Örnek hesap (adım adım): $v_0=7$ km/s, $\theta=45^\circ$, $h=0$

1. $x=r_0v_0^2/\mu=6371\cdot10^3\cdot4.9\cdot10^7/3.986004418\cdot10^{14}=0.78319$.
2. $\varepsilon=\mu/r_0(x/2-1)=62.584\cdot10^6\cdot(0.39159-1)=-38.065\cdot10^6$ J/kg; $a=-\mu/(2\varepsilon)=5235.8$ km.
3. $e=\sqrt{1+x(x-2)\cos^245^\circ}=\sqrt{1+0.78319(-1.21681)(0.5)}=0.72354$; $p=r_0x\cos^245^\circ=2494.8$ km.
4. $r_p=p/(1+e)=1447.5$ km, $r_a=p/(1-e)=9024.1$ km (yörünge Yer'in içine girer; balistik atış).
5. (2.6): $e\cos\nu_0=x\cos^2\gamma-1=-0.60841$, $e\sin\nu_0=x\sin\gamma\cos\gamma=0.39159$ → $\nu_0=147.233^\circ$.
6. (8.3): $\cos\nu_i=(p/R-1)/e=(0.39153-1)/0.72354=-0.84094$ → $\nu_i=147.233^\circ$ veya $212.767^\circ$;
   içe doğru olan $\nu_i=212.767^\circ$ ($\Delta\nu=65.534^\circ$).
7. Menzil $s=R\Delta\nu=6371\cdot1.14378=7287.0$ km.
8. (8.5): $E_0=\arccos[(1-r_0/a)/e]=107.437^\circ=1.87515$ rad; $M_0=E_0-e\sin E_0=1.18484$ rad ($67.886^\circ$).
   $E_i=252.563^\circ=4.40804$ rad; $M_i=E_i-e\sin E_i=5.09834$ rad ($292.114^\circ$).
   $\Delta M=M_i-M_0=3.91350$ rad; $n=\sqrt{\mu/a^3}=1.66645\cdot10^{-3}$ s⁻¹;
   $t=\Delta M/n=2348.40$ s.

(Radyan kullanmak zorunludur; $M$ dereceyle verilirse $\sin$ içine derece girmelidir. Bu örnekte
$T=2\pi/n=3770.4$ s $\approx62.84$ dk'dır — balistik atışın "tam yörünge periyodu", ki cisim bu süreden çok
önce yüzeye çarpar.)

### 8.6 Doğrulama: analitik Kepler vs sayısal integrasyon (DOP853)

Aşağıdaki dört durumda (8.3)–(8.5) analitik çözümü ile `scipy.integrate.solve_ivp` (DOP853, `rtol=1e-11`,
`atol=1e-3`, `max_step=5` s, olay: $|\mathbf r|-R$ sıfırı, `direction=-1`) karşılaştırıldı (bu not, 2026-12-27):

| Durum | $t$ analitik (s) | $t$ DOP853 (s) | $\Delta\nu$ analitik (°) | $\Delta\nu$ DOP853 (°) |
|---|---|---|---|---|
| $v_0=7000$ m/s, $\theta=45^\circ$, $h=0$ | 2348.403 | 2348.403 | 65.5338 | 65.5338 |
| $v_0=5000$ m/s, $\theta=45^\circ$, $h=0$ | 1050.975 | 1050.975 | 28.0376 | 28.0376 |
| $v_0=3000$ m/s, $\theta=30^\circ$, $h=0$ | 351.284 | 351.284 | 7.9881 | 7.9881 |
| $v_0=7500$ m/s, $\theta=0^\circ$, $h=400$ km | 1661.091 | 1661.091 | 110.4006 | 110.4006 |

Fark $10^{-6}$ mertebesindedir; analitik formüllerin ve olay tespitinin doğruluğu için iyi bir regresyon testidir.

---

## 9. Yüksek irtifadan fırlatma ve diğer gezegenler

### 9.1 Yörünge hızının irtifayla düşüşü

Tablo 5'te görüldüğü gibi $v_c\propto r_0^{-1/2}$. Pratik referanslar:

**Tablo 13.** Tipik Dünya yörüngeleri (hesap; yarıçap = $R+h$ (küresel) veya verilen $r_0$).

| Yörünge | $h$ (km) | $r_0$ (km) | $v_c$ (km/s) | $T$ | Kaynak/not |
|---|---|---|---|---|---|
| Yüzey (teorik) | 0 | 6 371 | 7.910 | 84.35 dk | [1] ve hesap |
| LEO (ISS) | ~400 | ~6 771 | 7.673 | 92.41 dk (15.58 tur/gün) | OpenStax örn. 13.12: ISS 400 km [5] |
| GPS (MEO) | ~20 200 | ~26 571 | 3.873 | 11.97 sa (günde 2 tur) | GPS.gov [25], NASA [26] |
| GEO | 35 786 (ekvatoral) | 42 164 | 3.075 | 23.934 sa = yıldız günü | Wikipedia GEO 3.07 km/s [15]; Stanford [21] |
| LEO 200 km | 200 | 6 571 | 7.79 | — | Wikipedia LEO [14] |
| LEO 1500 km | 1 500 | 7 871 | 7.12 | — | Wikipedia LEO [14] |

GEO yarıçapı Wikipedia'da 35 786 km irtifa / 42 164 km merkez yarıçapı ve 3.07 km/s hız olarak verilir [15];
Stanford ders notu 42 164.2 km ve 3.07 km/s der [21]. Tablo 5'te küresel $R=6371$ ile $h=35\,786$ km
kullanıldığı için $r_0=42\,157$ km çıkar (3.0749 km/s); ekvatoral $R_e$ ile 42 164 km (3.0747 km/s) olur.
Fark önemsizdir ama kaynaklardaki farkı bilmek gerekir.

### 9.2 Diğer gezegenler

**Tablo 14.** Yüzeyde dairesel hız ve kaçış hızı (hesap: $v_c=\sqrt{\mu/R}$, $v_{\rm esc}=\sqrt{2\mu/R}$;
$\mu=GM$ ve $R$ (hacimsel ortalama yarıçap) NASA'nın cisme özel fact sheet'lerinden [17][30][31][32]).

| Cisim | $M$ (10²⁴ kg) | $R$ (km) | $\mu=GM$ (km³/s²) | $v_c$ (km/s) | $v_{\rm esc}$ (km/s) | NASA/JPL $v_{\rm esc}$ (km/s) |
|---|---|---|---|---|---|---|
| Dünya | 5.9722 | 6 371.0 | 398 600 | 7.910 | 11.186 | 11.186 [17] |
| Ay | 0.07346 | 1 737.4 | 4 902.8 | 1.680 | 2.376 | 2.38 [30] |
| Mars | 0.64169 | 3 389.5 | 42 828 | 3.555 | 5.027 | 5.03 [31] |
| Jüpiter | 1 898.13 | 69 911 | 126 687 000 | 42.569 | 60.202 | 60.20 [32]; 59.5 [16] |

Notlar:
(i) Yarıçaplar **hacimsel ortalama** yarıçaptır. Jüpiter için ekvator yarıçapı $R=71\,492$ km alınırsa
$v_c=42.096$, $v_{\rm esc}=59.532$ km/s olur; NASA'nın özet "Planetary Fact Sheet" tablosundaki 59.5 değeri bu
yarıçapla (71 492 km) uyumludur [16]. JPL'nin ortalama yarıçapla verdiği 60.20 km/s [33] ile Wikipedia'nın
60.20'si [8] bu yüzden farklı görünür; fark fiziksel değil, referans yarıçap farkıdır.
(ii) Mars'ta ekvator yarıçapı 3396.19 km kullanılırsa $v_c=3.551$, $v_{\rm esc}=5.022$ km/s; ortalama yarıçap
3389.5 km ile 3.555/5.027. NASA 5.03'ü ortalama yarıçapla verir [31].
(iii) Jüpiter bir gaz devidir; $R=69\,911$ km hacimsel ortalama yarıçaptır, katı bir yüzey yoktur.
(iv) Mars'ta $v_c=3.555$ km/s, Dünya'nın %45'i; Ay'da 1.680 km/s (Dünya'nın %21'i). "Kaçış = $\sqrt2\times$dairesel"
oranı her cisimde aynıdır.

### 9.3 "Yüksekten fırlatma" ve enerji bariyeri

Tablo 5'ten görüldüğü gibi $v_{\rm esc}$ irtifayla azalır; örn. 400 km'de 10.851, GPS'te 5.478, GEO'da
4.349 km/s. Yine de yukarı çıkmak enerji ister: kaçış için toplam mekanik enerji sıfırdır,
$K=\tfrac12mv_{\rm esc}^2$ ve $U=-m\mu/r_0$ için $K+U=0$ [6]. Yüksekte dolaşmak daha yavaştır; ama oraya
çıkmak (ilk hız + potansiyel enerji kazanımı) daha pahalıdır. "Yörünge hızı yüksekte daha düşük; ama oraya
çıkmak daha pahalı" özeti doğrudur [13].

---

## 10. Yörünge düzlemi, azimut ve enlem

### 10.1 Türetme: $\cos i=\sin A\cos\phi$

Yörünge düzlemi $\hat{\mathbf u}$ ve $\mathbf v_0$'ın gerdiği düzlemdir; normali
$\mathbf n_p\propto\hat{\mathbf u}\times\mathbf v_0$. (2.2)–(2.3) ile ve $\hat{\mathbf u}\times\hat{\mathbf u}=0$:

$$\hat{\mathbf u}\times\hat{\mathbf d}
=\cos\gamma\Big[\sin A\,(\hat{\mathbf u}\times\hat{\mathbf e})+\cos A\,(\hat{\mathbf u}\times\hat{\mathbf n})\Big]
=\cos\gamma\Big[\sin A\,\hat{\mathbf n}-\cos A\,\hat{\mathbf e}\Big]. \tag{10.1}$$

$\hat{\mathbf n}$'nin $\hat{\mathbf z}$ bileşeni $\cos\phi$, $\hat{\mathbf e}$'nin $\hat{\mathbf z}$ bileşeni 0'dır.
Öyleyse $\mathbf h_{\rm ang}$'nin $\hat{\mathbf z}$ bileşeni $r_0v_0\cos\gamma\sin A\cos\phi$; büyüklüğü ise
$r_0v_0\cos\gamma$ (§2.4). Eğim $i$, düzlem normali ile $\hat{\mathbf z}$ arasındaki açı olduğundan:

$$\boxed{\ \cos i=\frac{h_z}{h_{\rm ang}}=\sin A\cos\phi\ }\qquad(\gamma\ne90^\circ). \tag{10.2}$$

$\gamma$ denklemin her iki yanından sadeleşir: **yükselti açısı yörünge eğimini değiştirmez** (dikey atış hariç,
$h_{\rm ang}=0$, eğim tanımsız). Bu, projedeki `launch_state()` içindeki
`acos(sin(az)*cos(lat))` formülüyle aynıdır [29].

### 10.2 Sonuçlar

- $A=90^\circ$ (doğu): $\cos i=\cos\phi\Rightarrow i=\phi$ (prograde); $A=270^\circ$ (batı):
  $i=180^\circ-\phi$ (retrograde). (Azimut tanımı: kuzeyden ölçülen açı [20].)
- $A=0$ veya $180^\circ$ (kuzey/güney): $i=90^\circ$ (kutupsal yörünge) — her enlemden.
- Bir enlemden doğrudan ulaşılabilen eğimler: $|i-90^\circ|\le90^\circ-|\phi|$, yani $i\in[|\phi|,\,180^\circ-|\phi|]$.
  En küçük eğim $|\phi|$'dir; bundan küçük eğim için "dogleg" yanal manevra gerekir [18][24].
- Dönme ekseni etrafında dönüş yapan gezegende yörünge düzleminin düğüm çizgisi (RAAN), fırlatma **zamanı/boylamı**
  ile belirlenir; enlem–eğim bağıntısı bundan bağımsızdır [18].

**Tablo 15.** Örnekler (hesap, (10.2)).

| Enlem $\phi$ | $A=45^\circ$ | $A=90^\circ$ (doğu) | $A=135^\circ$ | $A=270^\circ$ (batı) |
|---|---|---|---|---|
| 0° (ekvator) | 45.00 | 0.00 | 45.00 | 180.00 |
| 28.5° (Cape Canaveral) | 51.58 | 28.50 | 51.58 | 151.50 |
| 45.9° (Baykonur) | 60.52 | 45.90 | 60.52 | 134.10 |
| 51.6° | 63.95 | 51.60 | 63.95 | 128.40 |

Cape Canaveral'dan ISS'in $i=51.6^\circ$ yörüngesine çıkmak için $A=44.98^\circ$ ya da $135.02^\circ$ gerekir;
OrbiterWiki örneği bu iki çözümü ve neden kuzeydoğu rotasının seçildiğini verir [18]. Baykonur (45.9°) için
aynı eğim $A=63.20^\circ$ veya $116.80^\circ$ verir [18]. Doğuya (A=90°) fırlatmada eğim = enlem olur;
fırlatma sahası enleminden daha küçük eğimli yörüngeye doğrudan çıkılamaz [18][24]. Pratikte dönme hızı
(§2.5) düzlemi ve azimutu değiştirmez ama fırlatma penceresi ve düğüm çizgisini etkiler (ayrıntı 06).

---

## 11. Formül özeti

| # | Formül | Koşul/not | Kaynak |
|---|---|---|---|
| 1 | $\mathbf r_0=r_0\hat{\mathbf u}$, $r_0=R+h$ | küre; elipsoid için §2.1 | [29] |
| 2 | $\hat{\mathbf d}=\cos\gamma(\sin A\,\hat{\mathbf e}+\cos A\,\hat{\mathbf n})+\sin\gamma\,\hat{\mathbf u}$ | ENU, $A$ kuzeyden | [29] |
| 3 | $h_{\rm ang}=r_0v_0\cos\gamma$, $\varepsilon=v_0^2/2-\mu/r_0$ | her konik | [5][10][11] |
| 4 | $a=-\mu/(2\varepsilon)=r_0/(2-x)$ | $x=r_0v_0^2/\mu$ | [10][11] |
| 5 | $p=r_0x\cos^2\gamma$, $e=\sqrt{1+x(x-2)\cos^2\gamma}$ | tüm konikler | [10][11] |
| 6 | $r_p=p/(1+e)$, $r_a=p/(1-e)$ | $e<1$ için $r_a$ | [10][11] |
| 7 | $e\cos\nu_0=x\cos^2\gamma-1$, $e\sin\nu_0=x\sin\gamma\cos\gamma$ | başlangıç gerçek anomalisi | [19] $\tan\gamma=v_r/v_\theta$ |
| 8 | $\gamma=0$: $e=\lvert x-1\rvert$; $r_p=r_0x/(2-x)$ ($x<1$), $r_p=r_0$ ($x\ge1$) | yatay atış | [1][5] |
| 9 | $\cos^2\gamma\ge R[2\mu(1-R/r_0)+Rv_0^2]/(r_0^2v_0^2)$ | $r_p\ge R$ | Türetme 5.1 |
| 10 | $v_{\min}(\gamma)=\sqrt{2\mu R(1-R/r_0)/(r_0^2\cos^2\gamma-R^2)}$ | $\gamma<\arccos(R/r_0)$ | (5.4) |
| 11 | $v_{\min}=\sqrt{2\mu R/[r_0(r_0+R)]}$ | en iyi: $\gamma=0$ | (5.5) |
| 12 | $v_c=\sqrt{\mu/r_0}$, $v_{\rm esc}=\sqrt{2\mu/r_0}=\sqrt2v_c$ | dairesel/kaçış | [5][6] |
| 13 | $R_{\rm flat}=v_0^2\sin2\theta/g$ | düz zemin, $g$ sabit, $v_0^2\cos^2\theta\ll gR$ | [7] |
| 14 | $s\simeq R_{\rm flat}[1+v_0^2\cos^2\theta/(gR)+\cdots]$ | eğrilik düzeltmesi 1. mertebe | (8.2) |
| 15 | $\cos\nu_i=(p/R-1)/e$, $\Delta\nu=\nu_i-\nu_0$, $s=R\Delta\nu$ | iniş; kök seçimi $\dot r<0$ | (8.3)-(8.4) |
| 16 | $t=[M_i-M_0]/n$, $n=\sqrt{\mu/a^3}$ | elips; radyan | [5] |
| 17 | $\cos i=\sin A\cos\phi$ | $\gamma\ne90^\circ$ | [18] |
| 18 | $\mathbf v_{\rm in}=\mathbf v_{\rm rel}+\boldsymbol\Omega\times\mathbf r_0$ | dönen gezegen (06) | [29] |

---

## 12. Python notları

### 12.1 Mevcut `orbit_tool` ile başlangıç durumu ve elemanlar

`arac/orbit_tool/launch.py` ve `elements.py` bu notun formüllerini uygular [29]. Küçük bir kullanım örneği:

```python
from orbit_tool.presets import get_preset
from orbit_tool.launch import LaunchConfig, launch_state
from orbit_tool.elements import orbit_elements

p = get_preset("Dünya")          # oblate: R_e = 6378.137 km kullanır, omega != 0
cfg = LaunchConfig(altitude=400e3, latitude_deg=0.0, longitude_deg=0.0,
                   azimuth_deg=90.0, elevation_deg=0.0,
                   speed=7672.6, speed_frame="inertial")
r0, v0, meta = launch_state(p, cfg)
el = orbit_elements(r0, v0, planet=p)
print(meta["r0_m"], meta["inclination_deg"])
print(el.e, el.rp, el.ra, el.period)
```

Bu örnekte `Dünya` preset'i basık olduğu için ekvatorda $r_0=6378.137+400=6778.14$ km çıkar; bu yarıçapta
dairesel hız $\sqrt{\mu/r_0}=7668.56$ m/s'dir. 7672.6 m/s (küresel $R=6371$ km için) verilince
$e=1.05\cdot10^{-3}$ ve $r_p=6778.14$, $r_a=6792.44$ km elde edilir (denendi). Küresel tabloları
kullanacaksanız ya `Planet`'i oblate=0 yapın ya da hızı $r_0$'a göre yeniden hesaplayın.

- `launch_state`: top merkezi = yüzey + `altitude` + `ball_radius` + `1e-6` m; `speed_frame="surface"` ise
  $\boldsymbol\Omega\times\mathbf r_0$ ekler; `meta` içinde `inclination_deg` (10.2) ve `r0_m` döner.
- `orbit_elements`: `e`, `rp`, `ra`, `period`, `flight_path_angle`, `conic` ("circular"/"elliptic"/.../"radial")
  alanlarını verir. $\gamma=90^\circ$ atışı `conic="radial"`, `rp=0`, `ra=None` olarak işaretlenir [29].

### 12.2 Olay tespiti (yüzeye çarpma)

```python
import numpy as np
from scipy.integrate import solve_ivp

mu, R = 3.986004418e14, 6.3710e6

def rhs(t, y):
    r = y[:3]
    rn = np.linalg.norm(r)
    return np.concatenate([y[3:], -mu * r / rn**3])

def surface(t, y):
    return np.linalg.norm(y[:3]) - R      # r - R = 0
surface.terminal, surface.direction = True, -1   # ilk içe geçişte dur

sol = solve_ivp(rhs, (0, 2.0e4), np.r_[r0, v0], events=surface,
                rtol=1e-11, atol=1e-3, max_step=5.0)
t_imp = sol.t_events[0][0]
r_imp = sol.y_events[0][0][:3]
```

Tuzaklar:
- $h=0,\gamma=0,v_0<v_c$ koyarsanız olay $t=0$'da tetiklenir (cisim başlar başlamaz $r=R$'dir) [29].
  Bu yüzden ya $h>0$ kullanın ya da `_CLEARANCE_EPS` gibi küçük bir boşluk ekleyin (proje bunu `ball_radius` ve
  `1e-6` m ile yapar). $v_0=v_c$ ve $h=0$ da aynı sorunu yaşar.
- Olay fonksiyonunda `direction=-1` şarttır; aksi halde yüzeyden çıkış da (varsa) olay sayılır.
- Başlangıçta $r_0$ yüzeye çok yakınsa `max_step`'i küçültün; yoksa ilk adımda yüzeyin altına "atlanabilir".
- Periapsis olayı: $\dot r=0\Rightarrow \mathbf r\cdot\mathbf v=0$, `direction=0` (işaret değişimi) ile
  terminal olmayan bir olay olarak izlenebilir; $r_p$'yi doğrulamak için iyidir.
- Analitik karşılaştırma: `orbit_tool.simulate._time_to_radius()` ve DOP853 olayı aynı sonucu vermelidir (§8.6).

### 12.3 Parametre taraması (yörüngeye giriş haritası)

```python
import math
mu, R = 3.986004418e14, 6.3710e6
r0 = R + 400e3
vg = math.sqrt(2*mu*R/(r0*(r0+R)))         # 7554.93 m/s
gmax = math.degrees(math.acos(R/r0))       # 19.79 deg

def vmin(gamma_deg):
    c = math.cos(math.radians(gamma_deg))**2
    den = c*r0**2 - R**2
    return math.inf if den <= 0 else math.sqrt(2*mu*R*(1 - R/r0)/den)

for g in [0, 2, 5, 10, 15, 19, 19.5]:
    print(g, vmin(g))

# kritik kontrol: rp'yi elemanlardan doğrudan hesapla
import numpy as np
def rp(v, gamma_deg):
    g = math.radians(gamma_deg)
    r = np.array([r0, 0, 0.0]); vv = np.array([v*math.sin(g), v*math.cos(g), 0.0])
    h = np.cross(r, vv); eps = vv @ vv / 2 - mu / r0
    ev = np.cross(vv, h)/mu - r/r0
    e = np.linalg.norm(ev); p = (h @ h)/mu
    return p/(1+e)
print(rp(vg, 0.0) - R)        # ~0
print(rp(vmin(10)*1.0001, 10) - R)  # ~>0
```

`vmin()` (5.4) ile `rp()` (3.1)-(3.3) bağımsız kodlardır; aynı sonucu vermelidir (bu not:
$v_{\min}(10)=8.80017$ km/s, $v_{\min}(5)=7.81835$ km/s, $v_g=7.55493$ km/s; $v_{\min}(10)$ ile $r_p-R\approx0$,
$1.0001\,v_{\min}(10)$ ile $r_p-R\approx+211$ m).

Tarama için öneriler:
- $(h,\gamma,v_0)$ ızgarası; her noktada $r_p-R$ ve $r_p-(R+h_{\rm atm})$ işaretlerini raporlayın.
- $x=r_0v_0^2/\mu$ ile normalize edin; tablolar evrenselleşir.
- Sonuç sınıfları: `impact` ($r_p<R$), `grazing` ($|r_p-R|<\epsilon$), `orbit`, `escape` ($\varepsilon\ge0$).
- $\gamma=90^\circ$ satırını ayrı işaretleyin (`radial`); $h_{\rm ang}=0$ nedeniyle "eğim" ve "$r_p$" anlamsızdır.

### 12.4 Doğrulama checklist'i

1. Enerji korunumu: $\varepsilon(t)=\tfrac12v^2-\mu/r$ sabit (RK4/DOP853'te $10^{-9}$ rel).
2. Açısal momentum: $|\mathbf r\times\mathbf v|$ sabit; yönü sabit (düzlem değişmez).
3. $r_p$: elemanlardan $p/(1+e)$ ile sayısal yörünge üzerindeki minimum $|\mathbf r|$ karşılaştır.
4. $\gamma=0$ teorem testi: fırlatma anında $\mathbf r\cdot\mathbf v=0$ ve $r$ ekstremum.
5. $v_c$ testi: $\gamma=0, v_0=v_c(r_0)$ verince $e<10^{-10}$.
6. Analitik iniş zamanı–DOP853 olayı (§8.6).

---

## 13. Tuzaklar ve yaygın yanlışlar

1. **"$v_c$ sabit 7.9 km/s'dir."** Yalnızca yüzeye yakın (≈6378–6371 km) içindir; irtifayla $\sqrt{\mu/r_0}$ kadar
   düşer: 400 km'de 7.67, GPS'te 3.87, GEO'da 3.07 km/s [14][15].
2. **"Yatay atışta $r_p/r_0=1/(1+e)$."** Yanlış (yalnızca $e=0$ doğru). Doğrusu $(1-e)/(1+e)$ ($v_0<v_c$);
   $v_0>v_c$'de $r_p=r_0$ (§4.2). $1/(1+e)$, $r_p$'yi $1-e$ kadar fazla verir.
3. **"$r_0=R$'de $\gamma>0$ ile yörüngeye girilir."** Girilmez; (5.2) $\gamma=0$'ı zorunlu kılar (§5.6).
   "Dünya'dan eğik atışla uyduya girilir" cümlesi ancak önce atmosfer dışına çıkıldıktan sonraki yanmayı
   gizlediği için kabul edilebilirdir.
4. **"Dik atışla yörünge."** $h_{\rm ang}=0$; radyal düşüş/kaçış; yörünge değildir [12].
5. **"$v_0\ge v_c(r_0)$ gerekir."** Eğik değil ama yatay atışta da $v_0<v_c$ ile yörünge mümkündür: sıyırma
   hızı $v_{\rm graze}=\sqrt{2\mu R/[r_0(r_0+R)]}<v_c$ (§5.4); yeter ki $r_p\ge R$ olsun.
6. **"Enerji açıya bağlıdır."** $\varepsilon$ yalnızca $v_0$ ve $r_0$'a bağlıdır; açı $h_{\rm ang}$'yi değiştirir (§3).
7. **"Eğik fırlatma daha verimlidir."** Verimlilikten kasıt "daha az hızla yörünge" ise yanlış: en verimli
   $\gamma=0$'dır (§5.4). Gerçek roketlerin dikey kalkması atmosfer/yerçekimi kaybındandır, yörünge mekaniği
   değil (§7.4).
8. **"Kaçış için $v_{\rm esc}=\sqrt2\,v_c$ her yerde aynıdır."** Oran sabittir ama ikisi de aynı $r_0$'a göredir;
   yüzeydeki 11.2 km/s, 400 km'de 10.85 km/s'dir [5][6][8].
9. **"$i=A$" veya "$i=\phi$".** Doğrusu $\cos i=\sin A\cos\phi$; doğu fırlatmada $i=\phi$, yükseklik açısı
   eğimi değiştirmez [18].
10. **"Menzil formülü $R=v_0^2\sin2\theta/g$ her hızda geçerlidir."** Yalnızca düz zemin + $g$ sabit +
    $\epsilon_c\ll1$ için [7]; 3 km/s'te %10, 7 km/s'te %46 hata (§8.4).
11. **"Newton'ın dağı belirli bir yüksekliktir / iki mil kule yüksekliğidir."** "İki mil" *menzildir* [2];
    dağ yüksekliği için Newton 5–1000 mil ya da Dünya yarıçapları der [3].
12. **Dönme terimini unutmak.** `speed_frame="surface"` ile `inertial` karıştırılırsa 0.465 km/s'lik (ekvatorda)
    bir hata oluşur; tüm hızların ataletsel çerçevede olduğundan emin olun [8][29].
13. **Radyan/derece karışması.** Kepler denklemi $M=E-e\sin E$ radyanla çalışır (§8.5).
14. **Elipsoid yarıçap.** `get_preset("Dünya")` ekvatorda 6378.137 km kullanır; tablodaki 6371 km ile
    karıştırıldığında $e\sim10^{-3}$ gibi sürekli sapmalar çıkar (§12.1).

---

## 14. Açık noktalar / doğrulanmamış iddialar

- Newton'ın 1728 şeklindeki harf etiketlerinin tamamı ve şeklin ölçeği bu notta tek tek
  incelenmedi; metin açıktır: şekil şematik, dağ yüksekliği 5–1000+ mil mertebesi [3]. Şeklin yüksek çözünürlüklü
  taraması Smithsonian'dan alınabilir [4].
- Principia'nın **1687 birinci baskısında** (Latince) Tanım V sonrası "kurşun gülle" pasajının tam lafzı
  burada Motte çevirisi (1846 Adee baskısı) üzerinden verildi; birinci baskı Latin lafzı karşılaştırılmadı.
  "1687" atfı Principia'nın ilk baskı yılına ilişkindir.
- "Newton'ın topu" ifadesinin literatürde yaygınlaşması ve 1728 şeklinin Voyager Altın Plak'ta 110 numaralı
  görüntü olması Wikipedia'dan alındı [1]; NASA'nın Altın Plak listesi sayfasında bu görüntünün doğrudan
  açıklaması bu not için okunmadı.
- Tablo 9'daki "en büyük menzil $\theta\approx25$–$30^\circ$" sonucu bu notun sayısal taramasıdır; ders kitabı
  kaynağı taranmadı. Düzlemsel $45^\circ$ kuralının eğrilikle nasıl kaydığına dair türetilmiş bir kapalı form
  da verilmedi (sadece sayısal gözlem).
- Dünya'nın gerçek yüzeyi, J2, atmosfer ve itki kayıpları bu notun dışındadır (07–09, 06).

---

## 15. Kaynaklar

[1] Wikipedia — *Newton's cannonball* — https://en.wikipedia.org/wiki/Newton%27s_cannonball (erişim 2026-12-27; şekil, 1728 *De mundi systemate*, Voyager 110, hız merdiveni)
[2] Isaac Newton — *Newton's Principia: The Mathematical Principles of Natural Philosophy*, İngilizce çev. Andrew Motte, yay. N. W. Chittenden (New York: Daniel Adee, 1846), Project Gutenberg e-kitap #76404 — https://www.gutenberg.org/ebooks/76404 (metin: https://www.gutenberg.org/cache/epub/76404/pg76404-images.html; "leaden ball ... top of a mountain" pasajı, Kitap I, Tanımlar bölümü (Tanım V'ten sonra); "little moon" pasajı, Kitap III, Ön. IV)
[3] Isaac Newton — *[De mundi systemate. English.] A treatise of the system of the world. Translated into English.* London: F. Fayram, 1728 — Internet Archive tam metin — https://archive.org/details/bim_eighteenth-century_de-mundi-systemate-eng_newton-sir-isaac_1728 (OCR: https://archive.org/download/bim_eighteenth-century_de-mundi-systemate-eng_newton-sir-isaac_1728/bim_eighteenth-century_de-mundi-systemate-eng_newton-sir-isaac_1728_djvu.txt; "no air about the Earth", "5, 10, 100, 1000 or more miles", "return to the mountain")
[4] Smithsonian Libraries — "Newton's cannonball from A treatise of the system of the world", Image ID SIL-SIL33-120-01 — https://library.si.edu/image-gallery/100299 ("Newton, Isaac. 1728. ... London: printed for F. Fayram"; "No Copyright - United States")
[5] OpenStax — *University Physics Volume 1*, §13.4 Satellite Orbits and Energy — https://openstax.org/books/university-physics-volume-1/pages/13-4-satellite-orbits-and-energy (Denk. 13.7 $v_{\rm orbit}=\sqrt{GM_E/r}$, Denk. 13.8 $T=2\pi\sqrt{r^3/GM_E}$, kaçışın $\sqrt2$ katı; Örn. 13.12 ISS 400 km)
[6] OpenStax — *University Physics Volume 1*, §13.3 Gravitational Potential Energy and Total Energy — https://openstax.org/books/university-physics-volume-1/pages/13-3-gravitational-potential-energy-and-total-energy (Denk. 13.6 $v_{\rm esc}=\sqrt{2GM/R}$; "R herhangi bir başlangıç noktası olabilir")
[7] OpenStax — *University Physics Volume 1*, §4.3 Projectile Motion — https://openstax.org/books/university-physics-volume-1/pages/4-3-projectile-motion (Denk. 4.26 $R=v_0^2\sin2\theta_0/g$, "valid only for launch and impact on a horizontal surface")
[8] Wikipedia — *Escape velocity* — https://en.wikipedia.org/wiki/Escape_velocity (Dünya 11.186 km/s; Ay 2.38, Mars 5.03, Jüpiter 60.20; ekvatorda dönme 465 m/s, doğuya fırlatmada ~10.735 km/s)
[9] Wikipedia — *Orbital speed* — https://en.wikipedia.org/wiki/Orbital_speed (yörünge hızı tanımı, apsislerde maks/min; gezegen hızları)
[10] Wikipedia — *Specific orbital energy* — https://en.wikipedia.org/wiki/Specific_orbital_energy ($\varepsilon=v^2/2-\mu/r=-\mu/2a$)
[11] Wikipedia — *Vis-viva equation* — https://en.wikipedia.org/wiki/Vis-viva_equation ($v^2=GM(2/r-1/a)$)
[12] Wikipedia — *Radial trajectory* — https://en.wikipedia.org/wiki/Radial_trajectory (h=0; radyal eliptik/parabolik/hiperbolik, $e=1$ dejenere)
[13] Wikipedia — *Orbital spaceflight* — https://en.wikipedia.org/wiki/Orbital_spaceflight (perigee ~80 km sınırı, Kármán 100 km, ~7.8 km/s; yüksek yörünge yavaş ama $\Delta v$ büyük)
[14] Wikipedia — *Low Earth orbit* — https://en.wikipedia.org/wiki/Low_Earth_orbit (LEO'da hız ~7.8 km/s; 200 km'de 7.79, 1500 km'de 7.12 km/s; LEO $\Delta v$ ~9.4 km/s)
[15] Wikipedia — *Geostationary orbit* — https://en.wikipedia.org/wiki/Geostationary_orbit (35 786 km; 3.07 km/s)
[16] NASA NSSDCA — *Planetary Fact Sheet (Metric)* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/ (kütle, çap, çekim, kaçış hızı: Dünya 11.2, Ay 2.4, Mars 5.0, Jüpiter 59.5 km/s)
[17] NASA NSSDCA — *Earth Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html (ortalama yarıçap 6371.000 km, ekvator 6378.137 km, kutup 6356.752 km, $GM=0.39860\cdot10^6$ km³/s², kaçış 11.186 km/s, yüzey çekimi 9.820 m/s²)
[18] OrbiterWiki — *Launch Azimuth* — https://www.orbiterwiki.org/wiki/Launch_Azimuth (azimut tanımı; $\cos i=\cos\phi\sin\beta$; Cape Canaveral 28.5°, ISS 51.6° → 44.98°/135.02°; Baykonur 63.20°; en küçük eğim = enlem)
[19] A. Nanjangud vd. — *Orbital Elements (Part 1), Introduction to Spacecraft Dynamics* — http://www.angadhn.com/SpacecraftDynamics/orbital-mechanics/Lecture5/Lecture5.html (uçuş yolu açısı $\tan\gamma=v_r/v_\theta$)
[20] Utah State University, MAE 5540 — *What Happens at Launch?* (PDF) — http://mae-nas.eng.usu.edu/MAE_5540_Web/propulsion_systems/section1/section1.3_Appendix.pdf (azimut = kuzeyden açı; Az=90° ve enlem ilişkisi örnekleri)
[21] Stanford University, AA284a — *Lecture 7: Launch Trajectories* (A. Karabeyoglu, 2019) — https://web.stanford.edu/~cantwell/AA284A_Course_Material/Karabeyoglu%20AA%20284%20A%20Lectures/AA284a_Lecture7.pdf (GEO 42 164.2 km, 3.07 km/s; LEO alt sınırı 200 km; SSO 97.4°)
[22] PhET Interactive Simulations — *Gravity and Orbits* — https://phet.colorado.edu/en/simulations/gravity-and-orbits (Güneş/Dünya/Ay/uzay istasyonu; kütle çekimi kapatma; yörünge değişimi)
[23] Weber State University — *Newton's Cannon* (HTML5) — https://physics.weber.edu/schroeder/software/NewtonsCannon.html (1728 şeklinden esinlenen simülasyon, başlangıç hızı örn. 3000 m/s)
[24] B. Weber — *Orbital Mechanics & Astrodynamics*, "Plane Change Maneuvers" — https://orbital-mechanics.space/orbital-maneuvers/plane-change-maneuvers/ (fırlatma enleminin yörünge eğimine etkisi, düzlem değişimi)
[25] GPS.gov — *Space Segment* — https://www.gps.gov/space-segment (MEO ~20 200 km, günde iki tur)
[26] NASA — *GPS* — https://www.nasa.gov/directorates/somd/space-communications-navigation-program/gps/ (20 200 km, 12 saat, 55° eğim, altı düzlem)
[27] Elsevier — *Orbital Mechanics for Engineering Students*, 5. baskı (H. D. Curtis) — https://shop.elsevier.com/books/orbital-mechanics-for-engineering-students/curtis/978-0-443-29015-2 (ders kitabı; bu notta doğrudan alıntı yapılmadı, ileri okuma)
[28] FEUP, *Introduction to Astrodynamics* (kaynakça) — https://villate.org/courses/astrodynamics/index.html (Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, Microcosm Press, 2013, ISBN 978-1881883180 künyesi)
[29] Proje içi kod: `arac/orbit_tool/launch.py` (`LaunchConfig`, `launch_state`, `local_frame`, `launch_point`), `arac/orbit_tool/elements.py` (`orbit_elements`), `arac/orbit_tool/constants.py` (`EARTH_MEAN_RADIUS`, `EARTH_MU`, `EARTH_OMEGA`), `arac/orbit_tool/presets.py` — 2026-12-27 itibarıyla okundu.
[30] NASA NSSDCA — *Moon Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html (kütle 0.07346·10²⁴ kg, ortalama yarıçap 1737.4 km, $GM=0.00490\cdot10^6$ km³/s², kaçış 2.38 km/s)
[31] NASA NSSDCA — *Mars Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html ($GM=0.042828\cdot10^6$ km³/s², ortalama yarıçap 3389.5 km, ekvator 3396.19 km, kaçış 5.03 km/s)
[32] NASA NSSDCA — *Jupiter Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html ($GM=126.687\cdot10^6$ km³/s², ortalama yarıçap 69 911 km, ekvator 71 492 km, kaçış 59.5 km/s)
[33] NASA/JPL Solar System Dynamics — *Planetary Physical Parameters* — https://ssd.jpl.nasa.gov/planets/phys_par.html (Dünya $R_{eq}=6378.1366$, $R_{mean}=6371.0084$ km, kaçış 11.19; Mars 3396.19, 3389.50, 5.03; Jüpiter 71 492, 69 911, 60.20 km/s; kütleler)

> Not: "Hesap" etiketli tüm sayılar yukarıdaki [5],[6],[10],[11] ve bu notun
> türetmeleriyle, $\mu=398600.4418$ km³/s², $R=6371$ km, $G=6.67430\cdot10^{-11}$ SI alınarak üretildi;
> DOP853 karşılaştırması (Bölüm 8.6) `scipy` ile yapıldı.

---

## Ek A — Bir bakışta "hangi açı, hangi hız?" (400 km örneği)

| Senaryo | $\gamma$ | Gereken $v_0$ (km/s) | Sonuç |
|---|---|---|---|
| Sıyıran yörünge | 0° | 7.5549 | $r_p=R$ (atmosfersiz) |
| Dairesel | 0° | 7.6726 | $r_p=r_a=6771$ km |
| Dairesel hızda izinli bant | $\pm3.39^\circ$ | 7.6726 | $r_p\ge R$ |
| Kaçış hızında izinli bant | $\pm14.03^\circ$ | 10.851 | $r_p\ge R$, parabol |
| Dikey | 90° | 10.851 | radyal parabol; yörünge değil |

## Ek B — Terimler (TR/EN)

| TR | EN | Not |
|---|---|---|
| Yükselti / uçuş yolu açısı | elevation / flight path angle ($\gamma$) | ufuktan yukarı |
| Azimut | launch azimuth ($A$) | kuzeyden saat yönü |
| Yerel ENU çerçevesi | local East-North-Up frame | up = yerel düşey |
| Periapsis / apoapsis | periapsis / apoapsis (perigee/apogee) | Dünya için perigee/apogee |
| Yarı-latus rektum | semi-latus rectum ($p$) | $p=a(1-e^2)$ |
| Sıyıran yörünge | grazing orbit | $r_p=R$ |
| Eğrilik düzeltmesi | curvature correction | düzlem → küre |
| Orbital menzil | arc range / orbital range | yüzey boyunca $R\Delta\nu$ |
| Kaçış hızı | escape velocity | $\sqrt{2\mu/r_0}$ |
