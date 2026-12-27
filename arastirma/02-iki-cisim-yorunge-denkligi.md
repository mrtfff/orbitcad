---
title: "02 — İki-Cisim Problemi, Hareket İntegralleri ve Yörünge Denklemi"
date: 2026-12-27
tags: [arastirma, orbita, iki-cisim, kepler, dismerkezlik, vis-viva]
status: tamam
kaynak_tarama: "SearXNG + doğrudan sayfa okuma (2026-12-27)"
---

# 02 — İki-Cisim Problemi, Hareket İntegralleri ve Yörünge Denklemi

> **Kapsam.** İki nokta kütlenin Newton çekimi altındaki bağıl hareketi; hareket sabitleri (özgül enerji,
> özgül açısal momentum, dışmerkezlik / Laplace–Runge–Lenz vektörü); yörünge denkleminin türetilmesi;
> konik sınıflandırması; vis-viva; hız bileşenleri ve uçuş yolu açısı; $(r_0,v_0)$'dan yörünge elemanları;
> perifokal çerçeve; impulsun etkisi; uç durumlar ve tekillikler; sayısal örnek; Python notları.
> **Proje bağlamı:** Gezegen etrafında yatay/eğik fırlatılan nesne (saf 2-cisim Newton modeli).
>
> **Sembol uyarısı.** Bu notta $\mu \equiv G(m_1+m_2)$ **yerçekimi parametresi**dir; indirgenmiş kütle
> $m_{\rm r}$ ile gösterilir. (Bazı kitaplar indirgenmiş kütleyi $\mu$ ile yazar — karıştırmayın.)
>
> **Erişim tarihi:** 2026-12-27. Tüm URL'ler bu tarihte okundu; kaynak numaraları `[n]` son bölümdedir.
> **İlgili notlar:** `01-gravitasyon-temelleri.md`, `03-kepler-elemanlari-zaman.md`,
> `04-firlatma-newton-topu.md`, `05-kacis-hiperbolik-soi.md`, `06-donen-gezegen-cerceve.md`,
> `07-basiklik-j2.md`, `09-itti-roket-oberth.md`, `11-sayisal-yontemler-dogrulama.md`.

---

## 0. Semboller ve birimler

| Sembol | Anlam | Birim (SI / pratik) |
|---|---|---|
| $m_1,m_2$ | İki cismin kütleleri ($m_1$: merkez/gezegen, $m_2$: uydu/top) | kg |
| $M=m_1+m_2$ | Toplam kütle | kg |
| $m_{\rm r}$ | İndirgenmiş kütle $=m_1m_2/M$ | kg |
| $\mathbf r=\mathbf r_2-\mathbf r_1$ | Bağıl konum (merkezden uyduya) | m / km |
| $\mathbf v=\dot{\mathbf r}$ | Bağıl hız | m/s / km/s |
| $\mu=G(m_1+m_2)$ | Yerçekimi parametresi | m³/s² / km³/s² |
| $h=\lvert\mathbf h\rvert$, $\mathbf h=\mathbf r\times\mathbf v$ | Özgül açısal momentum | m²/s / km²/s |
| $\varepsilon$ | Özgül mekanik enerji | m²/s² / km²/s² |
| $\mathbf e$ | Dışmerkezlik vektörü; $\mathbf e=\mathbf A/(\mu m_{\rm r})$ (LRL vektörünün ölçeklenmişi) | boyutsuz |
| $e=\lvert\mathbf e\rvert$ | Dışmerkezlik | boyutsuz |
| $p=h^2/\mu$ | Yörünge parametresi (yarı-latus rektum) | m / km |
| $a$ | Yarı-büyük eksen (elipste $>0$, hiperbolde $<0$) | m / km |
| $\nu$ | Gerçek anomali (periapsisten ölçülür) | rad |
| $\gamma$ | Uçuş yolu açısı (yerel yataydan yukarı $+$) | rad |
| $r_p,\ r_a$ | Periapsis / apoapsis yarıçapları | m / km |
| $i,\Omega,\omega$ | Eğim, çıkan düğümün sağ açıklığı, periapsis argümanı | rad |
| $\hat{\mathbf P},\hat{\mathbf Q},\hat{\mathbf W}$ | Perifokal çerçeve birim vektörleri | — |

Dikkat: $\varepsilon$ ve $h$ "özgül"dür, yani **indirgenmiş kütleye bölünmüş** enerji ve açısal momenttir
[18][19]. İki-cisim sisteminin toplam enerjisi (kütle merkezi çerçevesinde) $E=m_{\rm r}\varepsilon$'dur.

---

## 1. Kısa özet (proje için çıkarımlar)

1. Bağıl hareket tek bir denklemdir: $\ddot{\mathbf r}=-\mu\,\mathbf r/r^3$, $\mu=G(m_1+m_2)$ [1][8][11]. Gezegen + top
   için $m_{\rm top}/M_\oplus\lesssim10^{-22}$ olduğundan $\mu\approx GM_\oplus$ [8][30][31].
2. Üç korunumlu vardır: özgül enerji $\varepsilon=\tfrac12v^2-\mu/r$, özgül açısal momentum
   $\mathbf h=\mathbf r\times\mathbf v$, dışmerkezlik vektörü $\mathbf e=(\mathbf v\times\mathbf h)/\mu-\hat{\mathbf r}$ [1][8][12].
3. Yörünge bir koniktir: $r(\nu)=p/(1+e\cos\nu)$, $p=h^2/\mu$ [1][8][19][21]. $e<1$ elips, $e=1$ parabol,
   $e>1$ hiperbol; $e=0$ dairesel [8][14][17].
4. Enerji yalnızca yarı-büyük ekseni belirler: $\varepsilon=-\mu/(2a)$; $a>0$ elips, $a\to\infty$ parabol,
   $a<0$ hiperbol [2][17][18].
5. Hız vis-viva ile verilir: $v^2=\mu(2/r-1/a)$ [2][8][17]. Bileşenler
   $v_r=(\mu/h)e\sin\nu$, $v_\theta=(\mu/h)(1+e\cos\nu)$; uçuş yolu açısı
   $\tan\gamma=v_r/v_\theta=e\sin\nu/(1+e\cos\nu)$ [2][8][24][25].
6. $(r_0,v_0)$ verildiğinde elemanlar kapalı formülle çıkar: $h,p,\varepsilon,a,\mathbf e$, sonra
   $i,\Omega,\omega,\nu$ skaler/kutupsal çarpımlarla (2B'de $i,\Omega$ düşer, geriye $\varpi$ veya $\omega$ kalır) [9][15].
7. Tekillikler: $\mathbf h=0$ (radyal hareket, $p=0$ ve $r(\nu)$ kullanılamaz), $r\to0$ (çarpışma),
   $e\to0$ ($\omega,\nu$ tanımsız), $i\to0$ veya $\pi$ ($\Omega$ tanımsız), $\varepsilon=0$ ($a$ sonsuz) [14][23][26][27][29].
8. Düzlem sabittir: $\mathbf h$ sabit vektör olduğundan $\hat{\mathbf h}\cdot\mathbf r=0$ her zaman [1][11].
   Yalnızca düzlem dışı bir itki $\mathbf h$'yi, dolayısıyla düzlemi değiştirir; düzlem içi itki düzlemi korur [10].

---

## 2. İki-cisim problemi

Bu bölümün ana izleği MIT 16.346 (Battin) ders notlarıdır [1][2][4]; AER506 notları [8] aynı adımları
modern vektör gösterimiyle verir.

### 2.1 Newton denklemleri (mutlak çerçeve)

İki nokta kütle, yalnızca karşılıklı çekimle etkileştiğinde (eylemsiz çerçevede, $\mathbf r=\mathbf r_2-\mathbf r_1$):

$$
m_1\ddot{\mathbf r}_1=\frac{Gm_1m_2}{r^2}\,\hat{\mathbf r},\qquad
m_2\ddot{\mathbf r}_2=-\frac{Gm_1m_2}{r^2}\,\hat{\mathbf r},\qquad
\hat{\mathbf r}=\frac{\mathbf r}{r}.
\tag{2.1}
$$

Kütle merkezi $\mathbf R_{\rm cm}=(m_1\mathbf r_1+m_2\mathbf r_2)/M$ için $\ddot{\mathbf R}_{\rm cm}=0$: kütle merkezi
sabit hızla gider [1][8]. Göreli konumlar

$$
\mathbf r_1=\mathbf R_{\rm cm}-\frac{m_2}{M}\mathbf r,\qquad
\mathbf r_2=\mathbf R_{\rm cm}+\frac{m_1}{M}\mathbf r .
\tag{2.2}
$$

### 2.2 Bağıl hareket denklemi

(2.1)'in ilk denklemini $m_1$'e, ikincisini $m_2$'ye bölüp çıkarırsak $\mathbf R_{\rm cm}$ yok olur:

$$
\boxed{\ \ddot{\mathbf r}=-\frac{G(m_1+m_2)}{r^3}\,\mathbf r=-\frac{\mu}{r^3}\,\mathbf r\ },
\qquad \mu\equiv G(m_1+m_2).
\tag{2.3}
$$

Bu denklem, tek bir cismin merkezi kuvvet altındaki hareketiyle aynı biçimdedir; iki cismin toplam
kütlesi yalnızca $\mu$ içinde görünür. Kuvvet merkezîdir (tork sıfır), bu yüzden açısal momentum korunur
[1][11]. (2.3)'ün bileşenleri kartezyende $\ddot x+\mu x/r^3=0$ ve döngüsel $y,z$'dir [1].

### 2.3 İndirgenmiş kütle: eşdeğer tek-cisim problemi

$$
m_{\rm r}=\frac{m_1m_2}{m_1+m_2},\qquad \frac{1}{m_{\rm r}}=\frac{1}{m_1}+\frac{1}{m_2}.
\tag{2.4}
$$

Eşdeğer tek-cisim problemi: $m_{\rm r}\ddot{\mathbf r}=-(GMm_{\rm r}/r^3)\mathbf r$ ($M=m_1+m_2$).
Toplam enerji ve açısal momentum ayrışır [5][8]:

$$
E_{\rm top}=\frac12 M\lvert\dot{\mathbf R}_{\rm cm}\rvert^2+\underbrace{\frac12m_{\rm r}v^2-\frac{\mu m_{\rm r}}{r}}_{m_{\rm r}\varepsilon},
\qquad
\mathbf L_{\rm top}=\mathbf R_{\rm cm}\times M\dot{\mathbf R}_{\rm cm}+m_{\rm r}\,\mathbf h .
\tag{2.5}
$$

Kütle merkezi çerçevesinde $\mathbf R_{\rm cm}=0$: iki cisim de CM etrafında, kütleleriyle ters orantılı
yarıçaplarla ($r_1=\frac{m_2}{M}r$, $r_2=\frac{m_1}{M}r$) aynı $\mathbf r(t)$ çözümünü izler [5]. Bağıl
hareket, iki mutlak hareketten daha basittir ve dış bir eylemsiz çerçeve seçimine ihtiyaç duymaz [11].

### 2.4 Gezegen + top: neden $\mu\approx GM_{\rm gezegen}$?

Denklem (2.3)'te $\mu=G(M_{\rm gez}+m_{\rm top})$. Topun kütlesi $M_{\rm gez}$'e göre 22 mertebe küçüktür;
$\mu$'deki bağıl düzeltme $m_{\rm top}/M_{\rm gez}$'dir:

| Sistem (küçük cisim → büyük cisim) | $m$ (kg) | $M$ (kg) | $m/M$ | $\mu$'deki bağıl fark | Kaynak |
|---|---|---|---|---|---|
| 10 kg top → Dünya | $10$ | $5.9722\times10^{24}$ | $1.7\times10^{-24}$ | ihmal | [31] + hesap |
| 1000 kg sonda → 1 km çaplı asteroit ($\rho\approx2000$ kg/m³) | $10^3$ | $\sim1.0\times10^{12}$ | $\sim1\times10^{-9}$ | ihmal | kaba hesap |
| 1000 kg sonda → 10 m çaplı asteroit ($\rho\approx2000$ kg/m³) | $10^3$ | $\sim1.0\times10^{6}$ | $\sim1\times10^{-3}$ | %0.1 | kaba hesap |
| Ay → Dünya | $7.35\times10^{22}$ | $5.9722\times10^{24}$ | $1.23\times10^{-2}$ | %1.23 | [32] |
| Jüpiter → Güneş | — | — | $9.55\times10^{-4}$ | %0.095 | [30] (nominal $GM$ oranı) |

- **Top için:** $m_{\rm top}/M_\oplus \lesssim 10^{-22}$ ⇒ $\mu=GM_\oplus$ tamamen yeterlidir. Topun Dünya'yı
  çekmesi ($a_\oplus=Gm_{\rm top}/r^2\approx10^{-23}$ m/s²) hiçbir ölçülebilir etki yapmaz.
- **Pratik avantaj:** $\mu$ doğrudan ölçülür ve $G$'den çok daha iyi bilinir; IAU, $G$'nin belirsizliğinin
  $GM$ çarpımınınkinden beş mertebe büyük olduğunu not eder [30]. Dünya için nominal
  $(GM)_E=3.986004\times10^{14}$ m³/s² $=3.986004\times10^{5}$ km³/s² [30]; NASA föyü $0.39860\times10^{6}$
  km³/s² verir [31].
- **Ne zaman ihmal edilemez?** (i) Yörüngelenen cisim çok küçükse ve sonda ağırsa (küçük asteroit);
  (ii) iki kütle karşılaştırılabilirse: Ay–Dünya (%1.23), ikili yıldızlar, Plüton–Charon (ortak kütle merkezi
  her iki cismin dışında) [22]; (iii) yüksek hassasiyetli çözümlerde. Düzeltme basittir: $\mu=G(M+m)$ yazılır
  [8]. Simülatörde varsayılan $\mu=GM_{\rm gez}$; istenirse $+Gm_{\rm cisim}$ eklenir.

### 2.5 Modelin varsayımları ve sınırları

Geçerli olduğu durum: iki **nokta kütle** (ya da dışarıdan küresel simetrik kütle dağılımı — kabuk teoremi,
bkz. `01`), dış kuvvet yok (üçüncü cisim, sürükleme, itki yok), eylemsiz çerçeve, Newton çekimi (GR yok),
çarpışma yok ($r>R_{\rm gez}$) [6][22]. Gerçek gezegen etrafında bu varsayımları bozan etkiler başka
notlarda: gözlemci/gezegen dönmesi (`06`), basıklık $J_2$ (`07`), atmosfer (`08`), itki (`09`), çarpışma (`10`).
Gezegenin **içinde** ($r<R_{\rm gez}$) kabuk teoremi biter, alan farklıdır; ayrıca cisim yüzeye çarpar.

---

## 3. Hareket integralleri (sabitleri)

Merkezi kuvvet olduğundan **enerji** ve **açısal momentum** korunur; $1/r$ potansiyeli ayrıca **dışmerkezlik
vektörünü** de korur [1][8][12][20]. FAA el kitabı bir yörüngeyi bu iki büyüklükle (özgül mekanik enerji ve
özgül açısal momentum) çerçeveler [33].

### 3.1 Özgül açısal momentum ve alan hızı

$$
\mathbf h=\mathbf r\times\mathbf v,\qquad
\dot{\mathbf h}=\mathbf r\times\ddot{\mathbf r}
=\mathbf r\times\left(-\frac{\mu}{r^3}\mathbf r\right)=\mathbf 0 .
\tag{3.1}
$$

$\mathbf h$ hem büyüklük hem yön olarak sabittir [1][19]. $\mathbf r\cdot\mathbf h=0$ özdeşliği, hareketin
orijinden geçen ve normali $\hat{\mathbf h}$ olan **sabit bir düzlemde** kaldığını gösterir [1][11]. Bu,
"itki/pertürbasyon yoksa yörünge düzlemi sabittir" ifadesinin kaynağıdır.

Kutupsal koordinatta ($\mathbf r=r\hat{\mathbf r}$, $\mathbf v=\dot r\hat{\mathbf r}+r\dot\theta\hat{\boldsymbol\theta}$):

$$
h=r^2\dot\theta=\text{sabit},\qquad
dA=\tfrac12 r^2\,d\theta\ \Rightarrow\ \frac{dA}{dt}=\frac{h}{2}=\text{sabit}.
\tag{3.2}
$$

Yani $h$, taranan alanın iki katıdır (alan hızı $h/2$) ve Kepler'in ikinci yasası merkezi kuvvetin doğrudan
sonucudur [1][8][19].

### 3.2 Özgül mekanik enerji

$$
\varepsilon=\frac12v^2-\frac{\mu}{r}.
\tag{3.3}
$$

Türev:
$$
\dot\varepsilon=\mathbf v\cdot\ddot{\mathbf r}+\frac{\mu}{r^2}\dot r
=-\frac{\mu}{r^3}\mathbf r\cdot\mathbf v+\frac{\mu}{r^2}\dot r
=-\frac{\mu\dot r}{r^2}+\frac{\mu\dot r}{r^2}=0 .
\tag{3.4}
$$

Enerji, hızın **yönüne** değil, sadece büyüklüğüne ve $r$'ye bağlıdır [6]. Sonuçlar:
$\varepsilon<0$ bağlı (elips), $\varepsilon=0$ parabol (kaçış sınırı), $\varepsilon>0$ bağsız (hiperbol)
[6][18]. (2.5) ile toplam enerji $E=m_{\rm r}\varepsilon$'dur [18].

### 3.3 Dışmerkezlik vektörü (Laplace–Runge–Lenz vektörü)

Tanım [1][8][16]:

$$
\boxed{\ \mathbf e=\frac{\mathbf v\times\mathbf h}{\mu}-\frac{\mathbf r}{r}
=\frac{\mathbf v\times\mathbf h}{\mu}-\hat{\mathbf r}\ }.
\tag{3.5}
$$

**Korunumun türetimi.** $\mathbf h$ sabit olduğundan
$$
\frac{d}{dt}(\mathbf v\times\mathbf h)=\dot{\mathbf v}\times\mathbf h
=-\frac{\mu}{r^3}\,\mathbf r\times\mathbf h ,
\qquad
\mathbf r\times\mathbf h=\mathbf r\times(\mathbf r\times\mathbf v)
=\mathbf r(\mathbf r\cdot\mathbf v)-r^2\mathbf v .
$$
Böylece
$$
\frac{d}{dt}(\mathbf v\times\mathbf h)
=-\frac{\mu}{r^3}\left[\mathbf r(\mathbf r\cdot\mathbf v)-r^2\mathbf v\right]
=\mu\left[\frac{\mathbf v}{r}-\frac{\mathbf r(\mathbf r\cdot\mathbf v)}{r^3}\right],
$$
ve $\dfrac{d}{dt}\left(\dfrac{\mathbf r}{r}\right)=\dfrac{\mathbf v}{r}-\dfrac{\mathbf r(\mathbf r\cdot\mathbf v)}{r^3}$ olduğundan
$$
\dot{\mathbf e}=\frac{1}{\mu}\frac{d}{dt}(\mathbf v\times\mathbf h)-\frac{d}{dt}\left(\frac{\mathbf r}{r}\right)=\mathbf 0 .
\tag{3.6}
$$

Eşdeğer cebirsel biçim (vektör üçlü çarpımı $\mathbf v\times(\mathbf r\times\mathbf v)=v^2\mathbf r-(\mathbf r\cdot\mathbf v)\mathbf v$ ile) [16]:

$$
\mathbf e=\frac{(v^2-\mu/r)\,\mathbf r-(\mathbf r\cdot\mathbf v)\,\mathbf v}{\mu}.
\tag{3.7}
$$

**Yön:** $\mathbf e$ apse hattı boyunca, **periapsise doğru** bakar; $\mathbf e\cdot\mathbf h=0$ (yörünge
düzlemindedir) [16][20]. $e=0$ (dairesel) ise yönü belirsizdir; bu yüzden $e$ veya $\omega$ tek başına
neredeyse dairesel yörüngelerde kötü koşullanır; $\mathbf e$ vektörü daha sağlamdır [16].

**Büyüklük.**

$$
\lvert\mathbf v\times\mathbf h\rvert^2=v^2h^2\ (\mathbf v\perp\mathbf h),\qquad
(\mathbf v\times\mathbf h)\cdot\mathbf r=(\mathbf r\times\mathbf v)\cdot\mathbf h=h^2 .
$$
(3.5)'in karesi:
$$
e^2=\frac{v^2h^2}{\mu^2}-\frac{2h^2}{\mu r}+1
=1+\frac{2h^2}{\mu}\left(\frac{v^2}{2\mu}-\frac{1}{r}\right)
=1+\frac{2\varepsilon h^2}{\mu^2}.
\tag{3.8}
$$

$\varepsilon$ cinsinden:
$$
\varepsilon=\frac{\mu^2(e^2-1)}{2h^2}=-\frac{\mu^2(1-e^2)}{2h^2}.
\tag{3.9}
$$

**LRL vektörüyle ilişki.** Kütleli biçimde $\mathbf A=\mathbf p\times\mathbf L-m_{\rm r}k\,\hat{\mathbf r}$,
$k=Gm_1m_2=\mu m_{\rm r}$, $m=m_{\rm r}$ ve
$\mathbf e=\mathbf A/(m_{\rm r}k)=\mathbf A/(\mu m_{\rm r})$; büyüklüğü $A=m_{\rm r}ke$ ve
$A^2=m_{\rm r}^2k^2+2m_{\rm r}EL^2$ [20]. Bizim özgül $\mathbf e$'miz, bu vektörün $m_{\rm r}k$'ya
bölünmüş halidir.

### 3.4 Kaç bağımsız sabit var? (süperintegrallenebilirlik)

$\varepsilon$ (1) + $\mathbf A$ (3) + $\mathbf L$ (3) = 7 skaler nicelik, fakat $\mathbf A\cdot\mathbf L=0$ ve
$A^2=m^2k^2+2mEL^2$ bağıntıları yüzünden **5 bağımsız** sabit vardır [20]. Bu, 3 serbestlik dereceli sistem
için $2d-1=5$ tepe değerine eşittir: Kepler problemi **maksimal süperintegrallenebilirdir** [20].
Başlangıç durumu 6 sayıdır; 5 sabit + periapsis geçiş zamanı (faz) = 6 [20].

Korunum yasalarının simetri karşılıkları: enerji ↔ zaman ötelemesi, $\mathbf h$ ↔ uzay dönmeleri (SO(3)),
$\mathbf A$ ↔ $1/r$ potansiyeline özgü "gizli" dinamik simetri (kesişmiş SO(4)); Kepler dışı merkezi
potansiyellerde $\mathbf A$ korunmaz (ör. perihelion kayması) [20][28]. (Newton kütle çekimi için LRL
vektörünün varlığı, kapalı elips yörüngelerin neden kapalı kaldığının cebirsel açıklamasıdır.)

---

## 4. Yörünge denklemi ve konikler

### 4.1 Kutupsal denklemin türetimi (dışmerkezlik vektöründen)

(3.5)'in $\mathbf r$ ile iç çarpımı:

$$
\mathbf e\cdot\mathbf r
=\frac{(\mathbf v\times\mathbf h)\cdot\mathbf r}{\mu}-r
=\frac{(\mathbf r\times\mathbf v)\cdot\mathbf h}{\mu}-r
=\frac{h^2}{\mu}-r .
$$
$\mathbf e\cdot\mathbf r=er\cos\nu$ ($\nu$: $\mathbf e$ ile $\mathbf r$ arasındaki açı, periapsisten ölçülür) ve
$p\equiv h^2/\mu$ tanımıyla:

$$
er\cos\nu=p-r\ \Longrightarrow\
\boxed{\ r=\frac{p}{1+e\cos\nu}\ }.
\tag{4.1}
$$

[1][8][16][19]. Bu, odak noktası orijinde olan bir koniğin kutupsal denklemidir [21].

### 4.2 Alternatif türetme: Binet denklemi

(2.3)'ün radyal ve açısal bileşenleri $\ddot r-r\dot\theta^2=-\mu/r^2$ ve $r^2\dot\theta=h$'dir.
$u=1/r$, $\dot\theta=h u^2$ kullanılınca Binet denklemi çıkar:

$$
\frac{d^2u}{d\theta^2}+u=\frac{\mu}{h^2}
\quad\Longrightarrow\quad
u=\frac{\mu}{h^2}\left[1+e\cos(\theta-\theta_0)\right]
\ \Rightarrow\ r=\frac{p}{1+e\cos(\theta-\theta_0)},\quad p=\frac{h^2}{\mu}.
\tag{4.2}
$$

$\theta_0$, periapsis doğrultusudur (başlangıç koşullarından). Eksen periapsis yönünde seçilirse $\theta_0=0$.
(MIT 8.01SC Böl. 25 Ek 25A'da iki farklı türetme vardır [5].)

### 4.3 Konik geometrisi: odak, doğrultman, parametre

- **Odak (focus):** Kuvvet merkezi koniğin bir odağıdır [21]. $\mathbf e$ vektörü odaktan periapsise bakar.
- **Doğrultman (directrix):** $\nu=90^\circ$'de $r=p$; doğrultman apse hattına diktir ve odaktan $p/e$ uzaklıktadır.
  Odaktan uzaklık $r$ ile doğrultmana dik uzaklık $PN$ arasında $r=e\,PN$ (odak–doğrultman özelliği; $e$ "dışmerkezlik")
  [2]. Bu, Newton konik tanımıdır: $e=1$ parabol, $e<1$ elips, $e>1$ hiperbol.
- **Parametre (yarı-latus rektum):** $p=h^2/\mu$; $r(\pm90^\circ)=p$ [1]. Elipste $p=b^2/a=a(1-e^2)$ [1][8].
- Kartezyen biçimler (odak orijinde, periapsis $+x$): elips/hiperbol
  $\dfrac{(x+ea)^2}{a^2}+\dfrac{y^2}{a^2(1-e^2)}=1$ (hiperbolde $a<0$); parabol $y^2=2p(p/2-x)$ [2].
- (4.1)'den apsisler: $\cos\nu=+1\Rightarrow r_p=p/(1+e)$; $\cos\nu=-1\Rightarrow r_a=p/(1-e)$ (elips) [1].
  Parametre cinsinden $r_p=p/(1+e)$ her konikte geçerlidir ($e>1$ hiperbolde de).

### 4.4 Eksantrikliğin yörünge tipini belirlemesi

(3.8) ve (3.9) sayesinde $e$ ile $\varepsilon$'nun işareti aynı bilgiyi taşır ($e\ge0$):

| $e$ | $\varepsilon$ | $a$ | Yörünge | $r$ aralığı | Not |
|---|---|---|---|---|---|
| $e=0$ | $-\mu/(2a)$ | $a>0$ | Dairesel | sabit $r=a$ | $r_p=r_a=a$; $\mathbf e=\mathbf 0$, $\omega,\nu$ tanımsız [14] |
| $0<e<1$ | $\varepsilon<0$ | $a>0$ | Elips | $r_p\le r\le r_a$ | bağlı; periyot $T=2\pi\sqrt{a^3/\mu}$ [8] |
| $e=1$ | $\varepsilon=0$ | $a\to\infty$ | Parabol | $r\ge r_p=p/2$ | $v=\sqrt{2\mu/r}$; yörünge $\nu=\pm\pi$'de sonsuz [8] |
| $e>1$ | $\varepsilon>0$ | $a<0$ | Hiperbol | $r\ge r_p=p/(1+e)$ | $\nu_\infty=\arccos(-1/e)$; sapma $\delta=2\arcsin(1/e)$ [8] |
| $h=0$ | herhangi | $-\mu/(2\varepsilon)$ | Radyal (dejenere) | $r\ge0$ | konik değil, **doğru**; biçimsel $e=1$ ama parabol değil [23] |

$e$'nin tanımı gereği $e\ge0$; yön bilgisi $\mathbf e$ vektöründedir. $e$ ve $\varepsilon$ bağımsız değildir:
(3.8) her ikisini de $h$ üzerinden bağlar. Koniklerin temel terminolojisi giriş düzeyinde [34]'te özetlenir.

### 4.5 Apsis yarıçapları, $a$, $b$, $c$

$$
r_p=\frac{p}{1+e},\qquad r_a=\frac{p}{1-e}\ (e<1),\qquad
r_p+r_a=\frac{2p}{1-e^2}\equiv2a
\quad\Rightarrow\quad
\boxed{\ p=a(1-e^2)\ }.
\tag{4.3}
$$

Elips için [1][8]:

$$
r_p=a(1-e),\qquad r_a=a(1+e),\qquad
b=\sqrt{r_pr_a}=a\sqrt{1-e^2},\qquad c=ae,\qquad p=\frac{b^2}{a}.
\tag{4.4}
$$

Hiperbolde $e>1$, $a<0$: $r_p=a(1-e)=\lvert a\rvert(e-1)>0$, $r_a$ negatif çıkar (fiziksel değil; hiperbolün
apoapsisi yoktur), $p=a(1-e^2)=\lvert a\rvert(e^2-1)>0$ [2][8][17]. Dairede $e=0$: $r_p=r_a=a=p$.

### 4.6 $\varepsilon=-\mu/(2a)$ türevi

(4.1)'den $1+e\cos\nu=p/r$ ve (5.2)'deki $v^2=(\mu/h)^2(1+2e\cos\nu+e^2)$ kullanılırsa

$$
\begin{aligned}
\varepsilon
&=\frac{\mu^2}{2h^2}\left(1+2e\cos\nu+e^2\right)-\frac{\mu}{p}\left(1+e\cos\nu\right)\\
&=\frac{\mu^2}{2h^2}\left(1+2e\cos\nu+e^2-2-2e\cos\nu\right)
=\frac{\mu^2(e^2-1)}{2h^2}\\
&=-\frac{\mu^2(1-e^2)}{2h^2}=-\frac{\mu}{2a},
\end{aligned}
\tag{4.5}
$$

çünkü $h^2=\mu p=\mu a(1-e^2)$ [1][2][8][17][18]. Aynı sonuç periapsiste $v_p=h/r_p$ konarak da çıkar
(Wikipedia'daki türetme [17]); apsisde enerji hesabı en kısa yoldur.

### 4.7 Yörünge tipine göre $a$'nın anlamı

- **Elips ($a>0$):** büyük yarı eksen; $a=(r_p+r_a)/2$; ortalama uzaklığın ölçüsü. Bağlanma enerjisi
  (birim kütle başına) $\lvert\varepsilon\rvert=\mu/(2a)$; kaçmak için eklenmesi gereken enerji de budur [6][18].
- **Parabol ($\varepsilon=0$):** $a=\infty$, $1/a=0$. $a$ kullanışsızdır; **$p$ ve $e$ kullanılır** [8][17].
- **Hiperbol ($a<0$):** $\lvert a\rvert=r_p/(e-1)$; $\varepsilon=\mu/(2\lvert a\rvert)>0$;
  sonsuzdaki hız $v_\infty=\sqrt{2\varepsilon}=\sqrt{\mu/\lvert a\rvert}$ [3][8][17][18].
- **Daire ($a=r$):** $v_c=\sqrt{\mu/a}$; $\varepsilon=-\mu/(2a)$.

---

## 5. Hız: vis-viva, bileşenler, uçuş yolu açısı

### 5.1 Vis-viva denklemi ve eşdeğer biçimleri

(4.5) ile $\varepsilon=\tfrac12v^2-\mu/r$'yi $a$ cinsinden yazınca meşhur vis-viva:

$$
\boxed{\ v^2=\mu\left(\frac{2}{r}-\frac{1}{a}\right)\ }.
\tag{5.1}
$$

$\mu\approx GM$ (merkez kütle $M$) ve $a$'nın işareti aynı zamanda yörünge tipini verir: $a>0$ elips, $1/a=0$ parabol, $a<0$ hiperbol
[17]. Eşdeğer biçimler:

$$
\begin{aligned}
v^2&=\frac{2\mu}{r}+2\varepsilon
=\frac{2\mu}{r}-\frac{\mu}{a},\\
v^2&=\frac{\mu}{p}\left(1+2e\cos\nu+e^2\right)
=\left(\frac{\mu}{h}\right)^2\left(1+2e\cos\nu+e^2\right),\\
v^2&=v_\infty^2+\frac{2\mu}{r},\qquad v_\infty^2=2\varepsilon=\frac{\mu}{\lvert a\rvert}\quad(\text{hiperbol}),\\
v^2&=\frac{2\mu}{r}\quad(\text{parabol},\ \varepsilon=0),\\
v^2&=\frac{\mu}{r}\quad(\text{daire}),\qquad v_{\rm esc}^2=\frac{2\mu}{r}=2v_c^2 .
\end{aligned}
\tag{5.2}
$$

Kaçış hızının $\sqrt2\,v_c$ olması, aynı $r$'de dairesel hızın $\sqrt2$ katıdır [7][17].
Parabol limiti $a\to\infty$ ile vis-viva'dan çıkar [17]. (Vis viva, "yaşayan kuvvet" adı Newton'a kadar
giden tarihsel bir terimdir [17].)

### 5.2 Hız vektörü ve radyal/teğetsel bileşenler

Perifokal çerçevede ($\hat{\mathbf P}$ periapsis, $\hat{\mathbf Q}$ hareket yönünde $90^\circ$, $\hat{\mathbf W}=\hat{\mathbf h}$)
$\mathbf r=r(\cos\nu\,\hat{\mathbf P}+\sin\nu\,\hat{\mathbf Q})$ [13]. (4.1)'i türetirsek

$$
\dot r=\frac{pe\sin\nu}{(1+e\cos\nu)^2}\dot\nu
=\frac{r^2e\dot\nu\sin\nu}{p}
=\frac{he\sin\nu}{p}
=\frac{\mu}{h}e\sin\nu,
\qquad
r\dot\nu=\frac{h}{r}=\frac{\mu}{h}(1+e\cos\nu).
\tag{5.3}
$$

Buradan hız vektörü [2][13]:

$$
\mathbf v=\dot{\mathbf r}
=\frac{\mu}{h}\left[-\sin\nu\,\hat{\mathbf P}+(e+\cos\nu)\,\hat{\mathbf Q}\right],
\qquad
\boxed{\ v_r=\dot r=\frac{\mu}{h}e\sin\nu,\qquad
v_\theta=r\dot\nu=\frac{h}{r}=\frac{\mu}{h}(1+e\cos\nu)\ }.
\tag{5.4}
$$

Kontrol: $\hat{\mathbf r}=\cos\nu\hat{\mathbf P}+\sin\nu\hat{\mathbf Q}$,
$\hat{\boldsymbol\theta}=-\sin\nu\hat{\mathbf P}+\cos\nu\hat{\mathbf Q}$ ile
$v_r=\mathbf v\cdot\hat{\mathbf r}$, $v_\theta=\mathbf v\cdot\hat{\boldsymbol\theta}$ (5.4)'ü verir.
$v_\theta$ her zaman $\ge0$ (hareket açısal olarak hep aynı yönde); $v_r$ işaret değiştirir (dışa/içe) [24].
$v^2=v_r^2+v_\theta^2$ yazınca (5.2)'nin ikinci satırı çıkar.

### 5.3 Uçuş yolu açısı (flight path angle)

$\gamma$: hız vektörünün **yerel yataydan** ($\hat{\boldsymbol\theta}$, yani $\hat{\mathbf r}$'ye dik) yukarı
ölçülen açısı [25]. $\tan\gamma=v_r/v_\theta$ (Şekil 6.1, [24]); (5.4) ile

$$
\boxed{\ \tan\gamma=\frac{v_r}{v_\theta}=\frac{e\sin\nu}{1+e\cos\nu}\ }.
\tag{5.5}
$$

$$
\sin\gamma=\frac{e\sin\nu}{\sqrt{1+2e\cos\nu+e^2}},\qquad
\cos\gamma=\frac{1+e\cos\nu}{\sqrt{1+2e\cos\nu+e^2}},
\tag{5.6}
$$

Burada karekök $vh/\mu=\sqrt{1+2e\cos\nu+e^2}>0$'dır. Özellikler:

- Apsislerde $\sin\nu=0\Rightarrow\gamma=0$ (hız tam yatay); dairesel yörüngede her yerde $\gamma=0$ [24].
- $0<\nu<\pi$: dışa giden, $\gamma>0$; $\pi<\nu<2\pi$: içe giden, $\gamma<0$ [24].
- Elipste maksimum: $\cos\nu=-e$'de; $\tan\gamma_{\max}=e/\sqrt{1-e^2}$ (türev alınarak).
- Parabolde ($e=1$): $\tan\gamma=\sin\nu/(1+\cos\nu)=\tan(\nu/2)\Rightarrow\gamma=\nu/2$.
- Hiperbolde $\nu\to\nu_\infty$ iken $\lvert\gamma\rvert\to90^\circ$ (asemptot doğrultusu).
- $\gamma$ ile başlangıç fırlatma açısı (yataydan yukarı yükselim) aynı büyüklüktür: $v_r(0)=v_0\sin\gamma_0$,
  $v_\theta(0)=v_0\cos\gamma_0$ [proje bağlantısı: `04`].

### 5.4 Apsis hızları, dairesel ve kaçış hızları

$$
v_p=\frac{h}{r_p}=\sqrt{\frac{\mu}{p}}(1+e)=\sqrt{\frac{\mu}{a}\frac{1+e}{1-e}},\qquad
v_a=\frac{h}{r_a}=\sqrt{\frac{\mu}{p}}(1-e)=\sqrt{\frac{\mu}{a}\frac{1-e}{1+e}}\ (e<1),
\tag{5.7}
$$

[2][8]. Dairesel: $v_c=\sqrt{\mu/r}$, $T=2\pi\sqrt{r^3/\mu}$; kaçış: $v_{\rm esc}=\sqrt{2\mu/r}$ [7][17].
Ayrıca $v_\infty=\sqrt{2\varepsilon}=\sqrt{\mu/\lvert a\rvert}$ [8][18].

---

## 6. $(r_0,v_0)$ → yörünge elemanları

### 6.1 Düzlemsel (2B) formüller

$\mathbf r_0=(x,y)$, $\mathbf v_0=(v_x,v_y)$, $\mu$ verildiğinde (işaretli $h=h_z$):

$$
\begin{aligned}
r&=\sqrt{x^2+y^2},\quad v=\sqrt{v_x^2+v_y^2},\quad
v_r=\frac{xv_x+yv_y}{r},\quad
h=xv_y-yv_x,\quad p=\frac{h^2}{\mu},\\
\varepsilon&=\frac12v^2-\frac{\mu}{r},\qquad a=-\frac{\mu}{2\varepsilon}\ (\varepsilon\ne0),\\
\mathbf e&=\left(\frac{v_yh}{\mu}-\frac{x}{r},\ -\frac{v_xh}{\mu}-\frac{y}{r}\right),\qquad
e=\lvert\mathbf e\rvert,\\
\nu_0&=\operatorname{atan2}\!\big(\operatorname{sgn}(h)\,(e_x\,y-e_y\,x),\ e_x\,x+e_y\,y\big),\\
\gamma_0&=\operatorname{atan2}(v_r,\ v_\theta)=\operatorname{atan2}(v_r,\ h/r),\qquad
r_p=\frac{p}{1+e},\quad r_a=\frac{p}{1-e}\ (\ e<1\ ).
\end{aligned}
\tag{6.1}
$$

$\operatorname{atan2}$ kullanmak kadran sorununu önler; $\operatorname{sgn}(h)$ çarpanı $\nu$'nin
yörünge hareketi yönünde artmasını sağlar ($h<0$ ise $\nu$ saat yönünde artar). Düzlem normali
$\hat{\mathbf h}=\operatorname{sgn}(h)\hat{\mathbf z}$; $h>0$ prograde, $h<0$ retrograde (2B'de).

### 6.2 Uzaysal (3B) formüller

$\mathbf r,\mathbf v\in\mathbb R^3$ [9][15]:

$$
\begin{aligned}
\mathbf h&=\mathbf r\times\mathbf v,\quad h=\lvert\mathbf h\rvert,\quad
\hat{\mathbf h}=\mathbf h/h,\quad
\mathbf N=\hat{\mathbf z}\times\mathbf h,\quad N=\lvert\mathbf N\rvert,\quad \hat{\mathbf N}=\mathbf N/N,\\
p&=\frac{h^2}{\mu},\quad
\mathbf e=\frac{\mathbf v\times\mathbf h}{\mu}-\frac{\mathbf r}{r},\quad e=\lvert\mathbf e\rvert,\\
i&=\arccos\!\left(\frac{h_z}{h}\right)=\operatorname{atan2}\!\left(\sqrt{h_x^2+h_y^2},\,h_z\right),\\
\Omega&=\operatorname{atan2}(N_y,\,N_x),\\
\omega&=\operatorname{atan2}\!\left((\mathbf N\times\mathbf e)\cdot\hat{\mathbf h},\ \mathbf N\cdot\mathbf e\right)
\quad\bigl(=\operatorname{atan2}\!\bigl[(\hat{\mathbf N}\times\hat{\mathbf e})\cdot\hat{\mathbf h},\ \hat{\mathbf N}\cdot\hat{\mathbf e}\bigr]\bigr),\\
\nu&=\operatorname{atan2}\!\left((\mathbf e\times\mathbf r)\cdot\hat{\mathbf h},\ \mathbf e\cdot\mathbf r\right),\\
v_r&=\frac{\mathbf r\cdot\mathbf v}{r},\quad v_\theta=\frac{h}{r},\quad
\gamma_0=\operatorname{atan2}(v_r,v_\theta).
\end{aligned}
\tag{6.2}
$$

Açılar $[0,2\pi)$'ye sarılır; $i\in[0,\pi]$ [15]. Doğrulama: $i$ eğimi $\hat{\mathbf z}$ ile $\hat{\mathbf h}$
arasındadır; $\Omega$ düğümler doğrusunun $+X$'ten açısıdır; $\omega$ düğümden periapsise, $\nu$ periapsisten
konuma kadar **hareket yönünde** ölçülür [9][15].

**Perifokal çerçeve.** $\hat{\mathbf P}$ yörünge düzleminde periapsis yönünde, $\hat{\mathbf Q}=\hat{\mathbf h}\times\hat{\mathbf P}$
($90^\circ$ ileri), $\hat{\mathbf W}=\hat{\mathbf h}$ [13][14]. Bileşenler:

$$
\mathbf r_{\rm pf}=\frac{p}{1+e\cos\nu}
\begin{bmatrix}\cos\nu\\ \sin\nu\\ 0\end{bmatrix},
\qquad
\mathbf v_{\rm pf}=\frac{\mu}{h}
\begin{bmatrix}-\sin\nu\\ e+\cos\nu\\ 0\end{bmatrix}.
\tag{6.3}
$$

ECI'ye dönüş (3-1-3):

$$
\hat{\mathbf P}=
\begin{bmatrix}
c_\Omega c_\omega-s_\Omega s_\omega c_i\\
s_\Omega c_\omega+c_\Omega s_\omega c_i\\
s_\omega s_i
\end{bmatrix},\quad
\hat{\mathbf Q}=
\begin{bmatrix}
-c_\Omega s_\omega-s_\Omega c_\omega c_i\\
-s_\Omega s_\omega+c_\Omega c_\omega c_i\\
c_\omega s_i
\end{bmatrix},\quad
\hat{\mathbf W}=
\begin{bmatrix}
s_\Omega s_i\\ -c_\Omega s_i\\ c_i
\end{bmatrix},
\tag{6.4}
$$

$\mathbf r=\mathbf r_{\rm pf}\cdot(\hat{\mathbf P},\hat{\mathbf Q},\hat{\mathbf W})$; tersine dönüş $\Omega,i,\omega$
rotasyonlarının tersidir ($C_{PG}=C_3(\omega)C_1(i)C_3(\Omega)$ [9]). $\mathbf e$ vektörü $\hat{\mathbf P}$
doğrultusundadır.

### 6.3 Algoritma sırası (3B)

1. $r=\lvert\mathbf r\rvert$, $v=\lvert\mathbf v\rvert$, $v_r=\mathbf r\cdot\mathbf v/r$ [15].
2. $\mathbf h=\mathbf r\times\mathbf v$, $h=\lvert\mathbf h\rvert$; $h=0$ ise radyal (böl. 7).
3. $\varepsilon=\tfrac12v^2-\mu/r$; $\varepsilon\ne0$ ise $a=-\mu/(2\varepsilon)$; $p=h^2/\mu$.
4. $\mathbf e=(\mathbf v\times\mathbf h)/\mu-\hat{\mathbf r}$; $e=\lvert\mathbf e\rvert$.
5. $i=\arccos(h_z/h)$; $\mathbf N=\hat{\mathbf z}\times\mathbf h$; $N=\lvert\mathbf N\rvert$;
   $N\approx0$ ise ekvatoral (böl. 6.4); değilse $\Omega=\operatorname{atan2}(N_y,N_x)$.
6. $\omega$ (yukarıdaki atan2); $e\approx0$ ise $\omega$ tanımsız, argüman enlemi $u$ kullan.
7. $\nu$ (atan2); $e\approx0$ ise $\nu$ yerine $u$ (veya eş-ekvatoral durumda gerçek boylam) kullan.
8. $\gamma_0=\operatorname{atan2}(v_r,h/r)$; $r_p,p/(1+e)$; $r_a$ ($e<1$).

[9][15]. (Weber [15] aynı adımları Python koduyla verir ve örneğini bu nota göre doğrular; böl. 8.3.)

### 6.4 Tekil durumlar ve konvansiyonlar

- $e\to0$ (dairesel): periapsis yönü yoktur; $\omega,\nu$ ayrı ayrı tanımsızdır, fakat $u=\omega+\nu$
  (argüman enlemi, düğümden ölçülür) anlamlıdır [14][26][27].
- $i\to0$ veya $\pi$ (ekvatoral): düğüm doğrusu yoktur; $\Omega$ tanımsızdır; $\varpi=\Omega+\omega$
  (periapsis boylamı) kullanılır [26][27]; eş-ekvatoral daireselde gerçek boylam $\ell=\Omega+\omega+\nu$ [26].
- $e\approx1$ (parabolik): $a$ patlar; $p,e$ ile çalış [8][17][29].
- $h\approx0$ (radyal): $p=0$, (4.1) tanımsız; radyal formüller [23].
- Toleranslar: sayısal kodda "tam sıfır" testi yapılmaz; $e\lesssim10^{-10}$, $\lvert\mathbf h\rvert\lesssim10^{-10}r v$,
  $\sin i\lesssim10^{-10}$ gibi eşikler ve bu durumlarda belgeli konvansiyonlar kullanılır (Vallado Algoritma 9;
  SatKit [26] ve CSPICE [29] gibi). Flores–Fantino [27] standart algoritmanın tekillik ve doğruluk
  zayıflıklarını inceleyip iki iyileştirilmiş kod yolu önerir (hata iki mertebe azalır).

### 6.5 İtki (impuls) yörüngeyi nasıl değiştirir?

Ani $\Delta\mathbf v$ uygulanırsa $\mathbf r$ aynı kalır, $\mathbf v\to\mathbf v+\Delta\mathbf v$; yeni yörünge
yeni $(r_0,\mathbf v_0+\Delta\mathbf v)$ ile (6.2)'den yeniden hesaplanır [10]:

$$
\mathbf h'=\mathbf h+\mathbf r\times\Delta\mathbf v,\qquad
\varepsilon'=\varepsilon+\mathbf v\cdot\Delta\mathbf v+\tfrac12\lvert\Delta\mathbf v\rvert^2,\qquad
\mathbf e'=\frac{(\mathbf v+\Delta\mathbf v)\times\mathbf h'}{\mu}-\hat{\mathbf r}.
\tag{6.5}
$$

- **Düzlem içi itki** ($\Delta\mathbf v\perp\hat{\mathbf h}$): $\mathbf h$'nin yönü değişmez ⇒ yörünge düzlemi korunur;
  $\lvert\mathbf h\rvert$ ve $\varepsilon$ değişir [10].
- **Radyal itki** ($\Delta\mathbf v\parallel\mathbf r$): $\mathbf h$ hiç değişmez,
  $\Delta\varepsilon=v_r\Delta v+\tfrac12(\Delta v)^2$ (sadece $v_r=0$, ör. dairesel yörünge, ise $\tfrac12\Delta v^2$),
  $\Delta\mathbf e=(\Delta\mathbf v\times\mathbf h)/\mu$ (periapsis döner) [10].
- **Teğetsel itki** ($\Delta\mathbf v\parallel\mathbf v$): $\Delta\varepsilon=v\Delta v+\tfrac12(\Delta v)^2$;
  bir apsiste uygulanırsa yeni yörüngenin de apsisi aynı noktadadır: nokta $v'>v_c$ ise periapsis, $v'<v_c$ ise
  apoapsis olur (apse hattı ya korunur ya $180^\circ$ döner, Hohmann mantığı) [10].
- **Normal (düzlem dışı) itki**: $\mathbf h$'nin yönü değişir ⇒ eğim $i$ değişir. Dairesel yörüngede
  $\alpha$ kadar eğim değişimi için $\Delta v=2v\sin(\alpha/2)$; düğüm noktası dışında uygulanırsa $\Omega$ da
  değişir [10]. Bu, yörünge düzleminin **itki olmadan sabit**, itkiyle değiştirilebilir olduğunu gösterir.
- Uyarı: itki yokken dahi $J_2$ (ekvator basıklığı) yörünge düzlemini yavaşça döndürür (düğüm kayması);
  o zaman düzlem, osilatör elemanlar olarak zamanla değişir (bkz. `07`).

---

## 7. Uç durumlar ve tekillikler

| Durum | $\mathbf h$ | $\varepsilon$ | Biçimsel $e$ | $a$ | Kullanılabilir formüller | Tekil/bozuk formüller |
|---|---|---|---|---|---|---|
| Dairesel | $\ne0$ | $<0$ | $0$ | $r$ | $v_c=\sqrt{\mu/r}$, $r(\nu)=a$ | $\omega,\nu$ (e vektörü sıfır) |
| Elips | $\ne0$ | $<0$ | $(0,1)$ | $>0$ | hepsi | — |
| Parabol | $\ne0$ | $0$ | $1$ | $\infty$ | $p,e$, $v=\sqrt{2\mu/r}$ | $a=-\mu/(2\varepsilon)$; $r_a$ |
| Hiperbol | $\ne0$ | $>0$ | $>1$ | $<0$ | $p,e,v_\infty$ | $r_a<0$ (anlamsız) |
| Radyal ($h=0$) | $0$ | her | $1$ | $-\mu/(2\varepsilon)$ | $v_r$, $a$, $r_{\max}=2a$ ($\varepsilon<0$) | (4.1) $p=0\Rightarrow r(\nu)$ anlamsız [23] |
| Durgun ($v_0=0$) | $0$ | $-\mu/r_0$ | $1$ | $r_0/2$ | merkeze düşüş: $t_{\rm düş}=\frac{\pi}{2}\sqrt{\frac{r_0^3}{2\mu}}$ [23] | $\gamma_0$, $\nu_0$ tanımsız |
| $r\to0$ | — | $\to-\infty$ | — | — | — | $\mu/r^3$ patlar (çarpışma tekilliği) |
| Düşük hız, yatay ($v_0\ll v_c$) | $\ne0$ | $\approx-\mu/r_0$ | $\approx1$ | $\approx r_0/2$ | elips çözümü | $r_p<R_{\rm gez}$: yörünge gezegenin içinden geçer [21] |

Notlar:

1. **Radyal fırlatma:** $\mathbf v\parallel\mathbf r$. (i) $\varepsilon<0$: doğru üzerinde yükselir, $r_{\max}=2a$
   (dejenere elips; $r_p=0$, $r_a=2a$) ve geri düşer; (ii) $\varepsilon=0$: radyal parabol (kaçış);
   (iii) $\varepsilon>0$: radyal hiperbol (kaçar). $\mathbf e=(\mathbf v\times\mathbf h)/\mu-\hat{\mathbf r}=-\hat{\mathbf r}$,
   yani $\lvert\mathbf e\rvert=1$ **her zaman**; bu yüzden $e=1$ burada parabol değildir, sınıflandırma enerjiyle
   yapılır [23]. (4.1)'de $p=0$ olduğundan $r(\nu)$ kullanılamaz; $h=0$'da $p=h^2/\mu$'de bölme yoktur (sıfır çıkar)
   ama $\mathbf r/r$ belirsiz yönlüdür [23].
2. **Sıfır hız:** (6.1)/(6.2)'de $\mathbf h=0$, $e=1$; cismin sadece radyal düşüşü vardır; çarpışma kaçınılmazdır.
   Gerçek gezegende $r=R$'de yüzeye çarpar; noktasal modelde $r=0$'da tekillik [23].
3. **Düşük hızda yüzeye çarpma:** $\mathbf h$ küçüktür, $p$ küçük, $e\approx1$; $r_p\approx p/2\ll R_{\rm gez}$.
   Yörünge denkleminin çözümü matematiksel olarak vardır ama fiziksel değildir (gezegenin içinden geçer);
   gerçek hareket yüzeye çarpmayla biter [21]. Proje için "yörünge mi, çarpma mı?" ayrımı $r_p\gtrless R_{\rm gez}$
   ile yapılır (bkz. `04`).
4. **Teğetsel impuls:** apsiste $\Delta\mathbf v\parallel\mathbf v\Rightarrow \mathbf r\cdot\Delta\mathbf v=0$;
   $\Delta\mathbf h=\mathbf r\times\Delta\mathbf v\parallel\mathbf h$ (yön değişmez), $\Delta\varepsilon=v\Delta v+\tfrac12\Delta v^2$;
   $\mathbf e'=(\mathbf v'\times\mathbf h')/\mu-\hat{\mathbf r}$ aynı $\hat{\mathbf r}$ doğrultusunda kalır [10].
5. **Hangi ifadeler tekil?** $r=0$ ($\mu/r^3$); $h=0$ ($p=0$, $\nu$ ve "düzlem normali" tanımsız); $\varepsilon=0$
   ($a=\infty$); $e=0$ ($\omega,\nu$); $i=0,\pi$ ($\Omega$). Sayısal kodda bu noktalar **açıkça** ele alınmalıdır [26][27][29].

---

## 8. Sayısal örnek: Dünya yörüngesi

### 8.1 Girdiler

IAU nominal değerleri [30]: $\mu=GM_\oplus=3.986004\times10^{5}$ km³/s², $R_e=6378.1$ km.
$a_0$ (400 km yükseklik): $r_0=R_e+400=6778.1$ km. Dairesel hız ve periyot [7]:

$$
v_c=\sqrt{\mu/r_0}=7.6686\ {\rm km/s},\qquad
T_c=2\pi\sqrt{r_0^3/\mu}=5553.6\ {\rm s}=92.56\ {\rm min}.
$$

Kaçış hızı $v_{\rm esc}=\sqrt{2\mu/r_0}=10.8450$ km/s. Tüm durumlar $t=0$'da $r_0=(6778.1,0,0)$ km,
$\mathbf v_0=(v_0\sin\gamma_0,\ v_0\cos\gamma_0,\ 0)$ ile (6.1)/(6.2) kullanılarak hesaplandı
($\mu$ ve $R_e$ [30]; yöntem [9][15]).

### 8.2 Durum tablosu ($r_0=6778.1$ km)

| # | $v_0$ (km/s) | $\gamma_0$ | $\varepsilon$ (km²/s²) | $h$ (km²/s) | $e$ | $a$ (km) | $r_p$ (km) | $r_a$ (km) | $\nu_0$ (°) | Sonuç |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | $7.6686=v_c$ | 0° | $-29.404$ | 51 978.3 | 0 | 6778.1 | 6778.1 | 6778.1 | — | dairesel (400 km) |
| 2 | 7.800 | 0° | $-28.387$ | 52 869.2 | 0.03457 | 7020.8 | 6778.1 | 7263.5 | 0 | elips; apoje irtifası 885.4 km; $T=97.58$ min; $v_a=7.2787$ km/s |
| 3 | 9.000 | 30° | $-18.307$ | 52 830.1 | 0.59734 | 10 886.5 | 4383.6 | 17 389.4 | 86.83 | elips ama $r_p<R_e$: **yüzeye çarpar** |
| 4 | 10.8450 | 0° | $0$ | 73 508.5 | 1 | $\infty$ | 6778.1 | — | 0 | parabol (kaçış sınırı); $p=13\,556.2$ km $=2r_0$ |
| 5 | 11.500 | 30° | $+7.318$ | 67 505.1 | 1.19154 | $-27\,234.6$ | 5216.6 | — | 54.81 | hiperbol; $r_p<R_e$: çarpar; $v_\infty=3.826$ km/s |
| 6 | 5.000 | radyal ($\mathbf v\parallel\mathbf r$) | $-46.307$ | 0 | (1) | 4303.9 | 0 | 8607.8 | — | doğrusal yükseliş, 2229.7 km yükseklikte döner |
| 7 | 12.000 | radyal | $+13.193$ | 0 | (1) | $-15\,106.6$ | 0 | — | — | radyal hiperbol; $v_\infty=5.137$ km/s |

Kontrol: #2 için $e^2=1+2\varepsilon h^2/\mu^2$ eşitliği $<10^{-12}$ farkla doğrulandı;
#3 için $\tan\gamma=e\sin\nu/(1+e\cos\nu)=\tan30^\circ$ (girdi $\gamma_0=30^\circ$ geri çıktı).

Yorum: #3 kritik — 400 km'de 30° yükseklikle 9 km/s hızla fırlatılan cisim (yeterince büyük $v$ olsa bile)
periapsisi yerin altına düşer, çünkü dışa doğru hız bileşeni ($v_r>0$) başlangıç noktasını periapsisten
sonraya taşır. Gerçek yörünge için ya neredeyse yatay ($\gamma_0\approx0$) fırlatma ya da yeterli yükseklik
gerekir. Bu, "Newton topu" bölümünün (`04`) nicel özüdür.

### 8.3 3B doğrulama örneği (Weber [15])

$\mathbf r_0=(1000,5000,7000)$ km, $\mathbf v_0=(3,4,5)$ km/s, $\mu=3.986\times10^5$ km³/s².
(6.2) ile:

| Nicelik | Değer |
|---|---|
| $r,\ v$ | 8660.254 km, 7.0711 km/s |
| $\mathbf h$ | $(-3000,\ 16000,\ -11000)$ km²/s; $h=19646.883$ |
| $\varepsilon$ | $-21.0264$ km²/s² ⇒ $a=9478.58$ km |
| $\mathbf e$ | $(-0.4273,\ -0.5322,\ -0.6578)$; $e=0.94754$ |
| $i,\ \Omega,\ \omega,\ \nu$ | $124.048^\circ,\ 190.620^\circ,\ 303.091^\circ,\ 159.612^\circ$ |
| $p,\ r_p,\ r_a$ | $968.39$ km, $497.24$ km, $18\,459.9$ km |
| $v_r,\ v_\theta,\ \gamma_0$ | $6.6973$ km/s, $2.2686$ km/s, $71.29^\circ$ |

Yörünge eğik ($i=124^\circ>90^\circ$: retrograde) ve çok dışmerkezli; $r_p=497$ km $<R_e$ olduğundan
Dünya etrafında fiziksel değildir (yüzeye çarpar, [15]). (6.3)–(6.4) ile geri dönüş hatası $\sim10^{-11}$ km.

---

## 9. Formül özet tablosu

| Nicelik | Formül | Not / kaynak |
|---|---|---|
| Yerçekimi parametresi | $\mu=G(m_1+m_2)$ | [1][8][11] |
| Bağıl hareket | $\ddot{\mathbf r}=-\mu\mathbf r/r^3$ | [1][11] |
| İndirgenmiş kütle | $m_{\rm r}=m_1m_2/(m_1+m_2)$ | [5][8] |
| Özgül açısal momentum | $\mathbf h=\mathbf r\times\mathbf v$, $h=r^2\dot\theta$ | [1][19] |
| Alan hızı | $\dot A=h/2$ | [1][8][19] |
| Özgül enerji | $\varepsilon=\tfrac12v^2-\mu/r$ | [6][18] |
| Enerji–$a$ | $\varepsilon=-\mu/(2a)$ | [2][17][18] |
| Enerji–$e,h$ | $\varepsilon=\mu^2(e^2-1)/(2h^2)$; $e^2=1+2\varepsilon h^2/\mu^2$ | [8][18][20] |
| Dışmerkezlik vektörü | $\mathbf e=(\mathbf v\times\mathbf h)/\mu-\hat{\mathbf r}$ | [1][8][16] |
| Dışmerkezlik (cebirsel) | $\mathbf e=[(v^2-\mu/r)\mathbf r-(\mathbf r\cdot\mathbf v)\mathbf v]/\mu$ | [16] |
| LRL (kütleli) | $\mathbf A=\mathbf p\times\mathbf L-m_{\rm r}k\hat{\mathbf r}$, $k=Gm_1m_2$, $\mathbf e=\mathbf A/(m_{\rm r}k)$ | [20] |
| Parametre | $p=h^2/\mu=a(1-e^2)=b^2/a$ | [1][8] |
| Yörünge denklemi | $r(\nu)=p/(1+e\cos\nu)$ | [1][8][21] |
| Apsisler | $r_p=p/(1+e)=a(1-e)$; $r_a=p/(1-e)=a(1+e)$ | [1][8] |
| Vis-viva | $v^2=\mu(2/r-1/a)=2\mu/r+2\varepsilon$ | [2][17] |
| Hız bileşenleri | $v_r=(\mu/h)e\sin\nu$; $v_\theta=(\mu/h)(1+e\cos\nu)=h/r$ | [2][8][24] |
| Perifokal hız | $\mathbf v_{\rm pf}=(\mu/h)[-\sin\nu,\ e+\cos\nu,\ 0]$ | [2][13] |
| Uçuş yolu açısı | $\tan\gamma=v_r/v_\theta=e\sin\nu/(1+e\cos\nu)$ | [2][24][25] |
| Apsis hızları | $v_p=\sqrt{(\mu/a)(1+e)/(1-e)}$; $v_a=\sqrt{(\mu/a)(1-e)/(1+e)}$ | [8] |
| Dairesel / kaçış | $v_c=\sqrt{\mu/r}$; $v_{\rm esc}=\sqrt{2\mu/r}=\sqrt2\,v_c$ | [7][17] |
| Sonsuz hız | $v_\infty=\sqrt{2\varepsilon}=\sqrt{\mu/\lvert a\rvert}$ | [8][18] |
| Periyot (elips) | $T=2\pi\sqrt{a^3/\mu}$ | [8] (ayrıntı: `03`) |
| Hiperbol asimptotu | $\nu_\infty=\arccos(-1/e)$; sapma $\delta=2\arcsin(1/e)$ | [8] |
| İmpuls | $\mathbf h'=\mathbf h+\mathbf r\times\Delta\mathbf v$; $\varepsilon'=\varepsilon+\mathbf v\cdot\Delta\mathbf v+\tfrac12\Delta v^2$ | [10] |
| Düzlem değişimi | $\Delta v=2v\sin(\alpha/2)$ (dairesel, düğümde) | [10] |

---

## 10. Python uygulama notları

### 10.1 Genel kurallar

1. **Birim tutarlılığı:** $\mu$ [km³/s²] ile $r$ [km], $v$ [km/s] veya hepsi SI. Karıştırma en sık hata
   (1 km = 1000 m ⇒ 10⁹ kat hata). $r$'yi km, $v$'yi km/s tutmak (Curtis/Vallado tarzı) yörünge ölçekleri
   için pratiktir; çıktıları birim etiketli döndür.
2. **Vektör işlemleri:** `numpy.cross`, `numpy.dot`, `numpy.linalg.norm`. 2B girdiyi 3B'ye `np.r_[r,0]`
   ile yükselt; kod 2B/3B aynı kalır.
3. **Kadran:** `arccos` yerine mümkün olduğunca `atan2` kullan: $i=\operatorname{atan2}(\sqrt{h_x^2+h_y^2},h_z)$,
   $\Omega=\operatorname{atan2}(N_y,N_x)$, $\omega,\nu$ için (6.2)'deki üçlü çarpım biçimleri [26].
4. **$\arccos$ kırpma:** yine de kullanılacaksa `np.clip(x, -1.0, 1.0)`; yuvarlama hatası $\lvert x\rvert>1$
   yapabilir [27].
5. **Tekillik toleransı:** $e<10^{-10}$, $\lvert\mathbf h\rvert<10^{-10}rv$, $\lvert\mathbf N\rvert<10^{-10}h$;
   bu durumlarda $\omega=0$ ve $u$ / $\varpi$ / $\ell$ konvansiyonları [26][27].
6. **$e\approx0$'da $\mathbf e$ gürültüsü:** $\mathbf v\times\mathbf h/\mu$ ile $\hat{\mathbf r}$ neredeyse eşit
   olur (çıkarma kaybı). $\mathbf e$ vektörünü doğrudan hesapla, $e\lesssim10^{-10}$ ise $\mathbf e=\mathbf 0$
   kabul et; $e$'yi $\sqrt{1+2\varepsilon h^2/\mu^2}$'den hesaplamak $\varepsilon\approx-\mu/(2r)$ olan
   neredeyse dairesel yörüngelerde $1-$"küçük sayı" çıkarma kaybına açıktır. Hassas iş için eş-ekvatoral
   elemanlar veya yüksek duyarlı $e$ vektörü [16][27][29].
7. **$e\approx1$'de $a$:** $\lvert\varepsilon\rvert$ çok küçükse $a=-\mu/(2\varepsilon)$ patlar; $a$ yerine
   $1/a=2/r-v^2/\mu$ ($\alpha$), ya da $p=h^2/\mu$ kullan [8][17][29].
8. **$\gamma$:** `atan2(v_r, v_θ)`, `atan2(v_r, h/r)`; $v_\theta=h/r>0$ olduğundan kadran doğrudur.
9. **Doğrulama:** (i) $e^2\stackrel{?}{=}1+2\varepsilon h^2/\mu^2$; (ii) (6.3)–(6.4) ile durum vektörüne
   geri dönüş $\le10^{-9}$ relatif; (iii) $r(\nu_0)\stackrel{?}{=}r_0$; (iv) RK4/dop853 entegrasyonunda $\varepsilon,h$
   korunumu (bkz. `11`); (v) $r_p<R_{\rm gez}$ ise çarpışma uyarısı [15].

### 10.2 Örnek kod (test edildi)

```python
import numpy as np

TWOPI = 2.0*np.pi

def rv_to_coe(r, v, mu, tol=1e-10):
    """Durum vektoru -> klasik yorunge elemanlari.
    r [L], v [L/T], mu [L^3/T^2]; acilar radyan. 2B giris z=0 kabul edilir."""
    r = np.asarray(r, float).ravel()
    v = np.asarray(v, float).ravel()
    if r.size == 2: r = np.r_[r, 0.0]
    if v.size == 2: v = np.r_[v, 0.0]

    R = np.linalg.norm(r)
    V = np.linalg.norm(v)
    hvec = np.cross(r, v)
    h = np.linalg.norm(hvec)
    eps = 0.5*V*V - mu/R
    vr = np.dot(r, v)/R

    # --- radyal durum: h = 0 ---
    if h <= tol*R*V:
        a = -mu/(2.0*eps) if eps != 0.0 else np.inf
        return dict(kind="radial", eps=eps, h=0.0, e=1.0, evec=-r/R, a=a,
                    p=None, rp=None, ra=None, inc=None, raan=None,
                    argp=None, nu=None, vr=vr, vt=0.0,
                    gamma=np.arctan2(vr, 0.0))

    # --- genel durum ---
    a = -mu/(2.0*eps) if abs(eps) > tol*mu/R else np.inf
    p = h*h/mu
    evec = np.cross(v, hvec)/mu - r/R
    e = np.linalg.norm(evec)
    if e < 10.0*tol:
        evec = np.zeros(3); e = 0.0

    inc = np.arctan2(np.hypot(hvec[0], hvec[1]), hvec[2])      # [0, pi]
    nvec = np.cross([0.0, 0.0, 1.0], hvec)                     # dugum vektoru
    n = np.linalg.norm(nvec)
    equatorial = n <= tol*h
    raan = 0.0 if equatorial else np.arctan2(nvec[1], nvec[0]) % TWOPI

    if e > 0.0:                      # elips / hiperbol: periapsis e'den
        argp = (np.arctan2(evec[1], evec[0]) % TWOPI) if equatorial else \
               np.arctan2(np.dot(np.cross(nvec, evec), hvec)/h,
                          np.dot(nvec, evec)) % TWOPI
        nu = np.arctan2(np.dot(np.cross(evec, r), hvec)/h,
                        np.dot(evec, r)) % TWOPI
        kind = ("circle" if e < 10.0*tol else
                "parabola" if abs(e - 1.0) < 10.0*tol else
                "ellipse" if e < 1.0 else "hyperbola")
    else:                            # dairesel: omega=0; nu = u veya boylam
        argp = 0.0
        nu = ((np.arctan2(r[1], r[0]) % TWOPI) if equatorial else
              np.arctan2(np.dot(np.cross(nvec, r), hvec)/h,
                         np.dot(nvec, r)) % TWOPI)
        kind = "circle"

    rp = p/(1.0 + e)
    ra = p/(1.0 - e) if e < 1.0 else None
    return dict(kind=kind, eps=eps, h=h, e=e, evec=evec, a=a, p=p, rp=rp, ra=ra,
                inc=inc, raan=raan, argp=argp, nu=nu, vr=vr, vt=h/R,
                gamma=np.arctan2(vr, h/R))


def coe_to_rv(e, p, nu, inc, raan, argp, mu):
    """Klasik elemanlar -> durum vektoru (perifokal -> ECI)."""
    cO, sO = np.cos(raan), np.sin(raan)
    cw, sw = np.cos(argp), np.sin(argp)
    ci, si = np.cos(inc), np.sin(inc)
    P = np.array([cO*cw - sO*sw*ci, sO*cw + cO*sw*ci, sw*si])
    Q = np.array([-cO*sw - sO*cw*ci, -sO*sw + cO*cw*ci, cw*si])
    r0 = p/(1.0 + e*np.cos(nu))
    k = mu/np.sqrt(mu*p)                    # = mu/h
    r_pf = np.array([r0*np.cos(nu), r0*np.sin(nu), 0.0])
    v_pf = np.array([-k*np.sin(nu), k*(e + np.cos(nu)), 0.0])
    return r_pf[0]*P + r_pf[1]*Q, v_pf[0]*P + v_pf[1]*Q
```

Test (böl. 8.3): `rv_to_coe([1000,5000,7000],[3,4,5],3.986e5)` ⇒ $e=0.947541$, $i=124.048^\circ$,
$\Omega=190.620^\circ$, $\omega=303.091^\circ$, $\nu=159.612^\circ$, $a=9478.58$ km; `coe_to_rv` ile geri
dönüş hatası $\sim10^{-11}$ km. (2B: `rv_to_coe([6778.1,0],[0,7.8],398600.4)` ⇒ $e=0.03457$, $r_a=7263.5$ km.)

### 10.3 Sık yapılan hatalar

- `np.cross` 2B vektör dizisinde hata verir; önce 3B'ye yükselt.
- $\mu$ ile $m_{\rm r}$ (indirgenmiş kütle) karıştırmak; bu notta $\mu=G(m_1+m_2)$.
- $e$'yi (3.8)'den hesaplarken parabolik durumda ($\varepsilon\approx0$) karekök içi sıfıra çok yakındır;
  $e$ daima $\ge0$ seçilir, ayrıca işaret belirsizliği yoktur [8].
- $\nu$'yi `arccos` ile bulup kadranı unutmak (içe/dışa ayrımı $v_r$ işaretiyle verilir [9][15]).
- $r_a=p/(1-e)$'yi $e\ge1$'de hesaplamak (negatif/sonsuz); $r_a$ sadece elips içindir [8].

---

## 11. Doğrulama kontrol listesi (bu not için)

- [x] (3.8) $e^2=1+2\varepsilon h^2/\mu^2$: böl. 8.1–8.2 sayısal örnekte $<10^{-12}$ fark.
- [x] (5.1) vis-viva: her örnekte $v^2=\mu(2/r-1/a)$ yeniden üretildi (böl. 8.2, #2–#5).
- [x] (5.5) $\tan\gamma$: #3'te $\nu=86.83^\circ$ için $\gamma=30^\circ$ geri çıktı.
- [x] (6.2) 3B algoritma: Weber [15] örneği birebir üretildi (böl. 8.3), `coe_to_rv` geri dönüşü $\sim10^{-11}$ km.
- [x] (4.3) $p=a(1-e^2)$: #2'de $7012.41\stackrel{?}{=}7020.80\times(1-0.03457^2)$ ✓.
- [x] Radyal #6: $\lvert\mathbf e\rvert=1$, $r_{\max}=2a=8607.76$ km, $\varepsilon=-\mu/(2a)$ ✓ [23].
- [ ] (Sonraki notlar) RK4/DOP853'te $\varepsilon,h$ korunumu ve çarpışma olayı tespiti → `11`.

---

## 12. Kaynaklar

> Erişim tarihi: **2026-12-27**. Aşağıdaki 1–34 numaraları metindeki `[n]` atıflarıyla birebir eşleşir.

**Açık ders notları ve ders kitapları**

1. MIT OpenCourseWare, 16.346 Astrodynamics (R. Battin), Lecture 1 — *The Two Body Problem*. https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/6bf51b7353a4a3b2ec4c4819091e57c2_lec_01.pdf
2. MIT OCW 16.346, Lecture 2 — *The Two Body Problem Continued*. https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/dbce406df8d13e052f9229880ed96c02_lec_02.pdf
3. MIT OCW 16.346, Lecture 11 — *Hyperbolic Orbits*. https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/57c2248dc97c932cdb59def26cfd25c2_lec_11.pdf
4. MIT OCW 16.346 — *Lecture Notes* (dizin). https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/pages/lecture-notes/
5. MIT OCW 8.01SC Classical Mechanics, Bölüm 25 — *Celestial Mechanics* (PDF). https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter25new.pdf
6. OpenStax, *University Physics Volume 1*, §13.3 — Gravitational Potential Energy and Total Energy. https://openstax.org/books/university-physics-volume-1/pages/13-3-gravitational-potential-energy-and-total-energy
7. OpenStax, *University Physics Volume 1*, §13.4 — Satellite Orbits and Energy. https://openstax.org/books/university-physics-volume-1/pages/13-4-satellite-orbits-and-energy
8. B. Vatankhahghadim, AER506 (University of Toronto), Lecture 4 — *Orbital Mechanics*. https://vatankhahghadim.github.io/AER506/Notes/4%20-%20Orbital%20Mechanics.pdf
9. AER506, Lecture 5 — *Orbit Description & Determination*. https://vatankhahghadim.github.io/AER506/Notes/5%20-%20Orbit%20Description%20and%20Determination.pdf
10. AER506, Lecture 8 — *Orbital Manoeuvres*. https://vatankhahghadim.github.io/AER506/Notes/8%20-%20Orbital%20Manoeuvres.pdf
11. B. Weber, *Orbital Mechanics & Astrodynamics* — Relative Motion in the Two-Body Problem. https://orbital-mechanics.space/the-n-body-problem/two-body-relative-motion/
12. B. Weber — Energy Is Conserved In Orbital Motion. https://orbital-mechanics.space/constants-of-orbital-motion/energy-is-conserved-in-orbital-motion/
13. B. Weber — Perifocal Frame. https://orbital-mechanics.space/classical-orbital-elements/perifocal-frame/
14. B. Weber — Classical Orbital Elements. https://orbital-mechanics.space/classical-orbital-elements/classical-orbital-elements/
15. B. Weber — Classical Orbital Elements and the State Vector. https://orbital-mechanics.space/classical-orbital-elements/orbital-elements-and-the-state-vector/
16. Wikipedia — *Eccentricity vector*. https://en.wikipedia.org/wiki/Eccentricity_vector
17. Wikipedia — *Vis-viva equation*. https://en.wikipedia.org/wiki/Vis-viva_equation
18. Wikipedia — *Specific orbital energy*. https://en.wikipedia.org/wiki/Specific_orbital_energy
19. Wikipedia — *Specific angular momentum*. https://en.wikipedia.org/wiki/Specific_angular_momentum
20. Wikipedia — *Laplace–Runge–Lenz vector*. https://en.wikipedia.org/wiki/Laplace%E2%80%93Runge%E2%80%93Lenz_vector
21. Wikipedia — *Orbit equation*. https://en.wikipedia.org/wiki/Orbit_equation
22. Wikipedia — *Two-body problem*. https://en.wikipedia.org/wiki/Two-body_problem
23. Wikipedia — *Radial trajectory*. https://en.wikipedia.org/wiki/Radial_trajectory

**Açık ders siteleri / araç belgeleri / resmî kaynaklar**

24. A. Nanjangud vd., *Spacecraft Dynamics* — Orbital Elements (Part 1): hız bileşenleri ve uçuş yolu açısı. https://spacecraftdynamics.space-hq.org/orbital-mechanics/lecture5/lecture5
25. SatKit Docs — *Maneuver Coordinate Frames* (uçuş yolu açısı tanımı; Vallado §2.4'e atıf). https://satkit.dev/guide/maneuver_frames
26. SatKit Docs — *Keplerian Elements* (tekil durum konvansiyonları; Vallado Algoritma 9). https://satkit.dev/guide/kepler
27. R. Flores, E. Fantino, "Computing Classical Orbital Elements with Improved Efficiency and Accuracy", arXiv:2404.18141 (2024). https://arxiv.org/abs/2404.18141
28. M. Cariglia, E. S. Araújo, "Dynamical symmetries of the Kepler problem", arXiv:1309.6913 (2013). https://arxiv.org/abs/1309.6913
29. NAIF CSPICE — *oscelt_c* (osilatör elemanlar; sayısal zorluklar ve tekillikler). https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/cspice/oscelt_c.html
30. E. E. Mamajek vd., "IAU 2015 Resolution B3 on Recommended Nominal Conversion Constants for Selected Solar and Planetary Properties", arXiv:1510.07674 (nominal $(GM)_E=3.986004\times10^{14}$ m³/s², $R_{eE}=6.3781\times10^6$ m). https://arxiv.org/abs/1510.07674
31. NASA NSSDC, *Earth Fact Sheet* (kütle, yarıçap, $GM$). https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
32. NASA NSSDC, *Moon Fact Sheet* (Ay/Dünya kütle oranı 0.0123). https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html
33. FAA, *Understanding Orbits* (§4.1.3; özgül mekanik enerji ve özgül açısal momentum). https://www.faa.gov/sites/faa.gov/files/about/office_org/headquarters_offices/avs/III.4.1.3_Understanding_Orbits.pdf
34. R. A. Braeunig, *Orbital Mechanics* (konikler, yörünge elemanları; giriş düzeyi). http://www.braeunig.us/space/orbmech.htm

**Standart kitaplar (bu notta doğrudan okunmadı; atıf için)**

- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, Elsevier/Butterworth-Heinemann, 2019.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, Microcosm Press, 2013.
- R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, Dover, 1971.
- R. H. Battin, *An Introduction to the Mathematics and Methods of Astrodynamics*, AIAA, 1999 (MIT 16.346 ders kitabı).
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, Cambridge University Press, 1999.
- J. E. Prussing, B. A. Conway, *Orbital Mechanics*, Oxford University Press, 2013.

> **Not:** Kitaplardaki denklem numaraları baskıya göre değişir; bu notta her iddia, yukarıdaki
> erişilebilir açık kaynaklardan en az biriyle desteklenmiştir. Kitap atıfları ileri okuma içindir.
