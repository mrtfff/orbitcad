---
title: "05 — Kaçış Hızı, Parabolik ve Hiperbolik Yörüngeler, v∞ ve Etki Küresi (SOI)"
date: 2026-12-27
tags: [arastirma, orbita, kacis-hizi, hiperbol, parabol, v_infinity, soi, hill, patched-conic]
status: tamam
kaynak_tarama: "SearXNG arama motorları zaman aşımına düştü; yedek websearch + doğrudan sayfa okuma (Wikipedia API 'action=raw', arXiv, NASA, üniversite ders notları), 2026-12-27"
---

# 05 — Kaçış Hızı, Parabolik/Hiperbolik Yörüngeler, v∞ ve Etki Küresi (SOI)

> **Kapsam.** Enerji kriteriyle kaçış hızı $\varepsilon\ge0$ ve $v_{\rm esc}(r)=\sqrt{2\mu/r}$; yön bağımsızlığı ve
> yönün yörünge tipini belirlemesi; dönen gezegende etkin kaçış hızı (kısa, ayrıntı `06`); parabolik yörünge
> ($e=1$, $a\to\infty$, $p=2r_p$, Barker); hiperbolik yörünge ($e>1$, $a<0$, $\varepsilon>0$, $v_\infty$,
> asimptot, sapma açısı $\delta$, çarpışma parametresi $b$, etki kesiti); hiperbolik Kepler denklemi ve uçuş
> süresi; Hill küresi ve Laplace etki küresi (SOI), patched-conic; "yörüngeden çıkış"ın iki ayrı tanımı; LEO'dan
> kaçış $\Delta v$; sayısal tablolar; Python notları.
> **Proje bağlamı:** Gezegen etrafında yatay/eğik fırlatılan nesne (saf 2-cisim Newton modeli; opsiyonel dönme/basıklık).
>
> **Sembol uyarısı.** Bu notta $\mu\equiv G(m_1+m_2)$ **yerçekimi parametresi**dir (indirgenmiş kütle için $m_{\rm r}$).
> $\varepsilon$ ve $h$ **özgül** (birim kütle başına) enerji ve açısal momenttir. Hiperbolde $a<0$ yazımı korunur;
> bazı kaynaklar (ör. Weber [13]) $a>0$ alıp formülde $|a|$ kullanır — karıştırmayın.
>
> **Erişim tarihi:** 2026-12-27. Tüm URL'ler bu tarihte okundu; atıf numaraları `[n]` son bölümdedir.
> **İlgili notlar:** `01-gravitasyon-temelleri.md`, `02-iki-cisim-yorunge-denkligi.md`,
> `03-kepler-elemanlari-zaman.md`, `04-firlatma-newton-topu.md`, `06-donen-gezegen-cerceve.md`,
> `09-itti-roket-oberth.md`, `11-sayisal-yontemler-dogrulama.md`.

---

## 0. Semboller ve birimler

| Sembol | Anlam | Birim (SI / pratik) |
|---|---|---|
| $\mu$ | Yerçekimi parametresi $G(m_1+m_2)$ | m³/s² / km³/s² |
| $r,\ \mathbf r$ | Merkezden uzaklık, konum | m / km |
| $v$ | Hız büyüklüğü; $\mathbf v$ vektör | m/s / km/s |
| $\varepsilon=\tfrac12v^2-\mu/r$ | Özgül mekanik enerji | m²/s² / km²/s² |
| $h=\lvert\mathbf r\times\mathbf v\rvert$ | Özgül açısal momentum | m²/s / km²/s |
| $e$ | Dışmerkezlik | — |
| $a$ | Yarı-büyük eksen (elipste $>0$, hiperbolde $<0$, parabolde $\infty$) | m / km |
| $p=h^2/\mu=a(1-e^2)$ | Yarı-latus rektum | m / km |
| $b$ | Çarpışma parametresi (= hiperbolün yarı-küçük ekseni) | m / km |
| $r_p$ | Periapsis yarıçapı | m / km |
| $\nu,\ \nu_\infty$ | Gerçek anomali; asimptotun gerçek anomalisi | rad |
| $\delta$ | Sapma (dönme) açısı | rad |
| $v_\infty,\ C_3=\ v_\infty^2$ | Hiperbolik artık hız; karakteristik enerji | m/s / km/s |
| $H,\ M_h$ | Hiperbolik anomali; hiperbolik ortalama anomali | rad |
| $\gamma$ | Uçuş yolu açısı (yerel yataydan) | rad |
| $v_{\rm esc}(r)$ | Kaçış hızı | m/s / km/s |
| $m,\ M$ | Küçük (gezegen) ve büyük (yıldız) kütle | kg |
| $A$ ($a_p$) | Gezegenin yıldız etrafındaki yörünge yarıçapı | m / km |
| $r_{\rm SOI}$, $r_{\rm H}$ | Laplace etki küresi; Hill küresi yarıçapı | m / km |

---

## 1. Kısa özet (proje için çıkarımlar)

1. **Kaçış eşiği saf bir enerji işaretidir:** cisim ancak ve ancak $\varepsilon=\tfrac12v^2-\mu/r\ge0$ ise
   kaçar; buradan $v_{\rm esc}(r)=\sqrt{2\mu/r}=\sqrt2\,v_c(r)$ çıkar [1][11][12].
2. Kaçış hızı **hız büyüklüğüne** bağlıdır, yöne değil [1]. Yön ise **hangi kaçış yörüngesine** girileceğini
   belirler: $h=0$ (tam radyal) ⇒ düz çizgi (dejenere "radyal hiperbol"); $h\ne0$ ⇒ eğri parabol/hiperbol.
3. $v=v_{\rm esc}$, $h\ne0$ ⇒ $e=1$, $a=\infty$, $C_3=0$: **parabol**. $v>v_{\rm esc}$, $h\ne0$ ⇒ $e>1$, $a<0$: **hiperbol**.
4. Parabol: $p=h^2/\mu=2r_p$ ⇒ $r_p=h^2/(2\mu)$; $r(\nu)=r_p\sec^2(\nu/2)$; her noktada $v=\sqrt{2\mu/r}$
   (yani o noktanın kaçış hızı) [3].
5. Hiperbol: $\varepsilon=\mu/(2|a|)>0$, $v_\infty=\sqrt{2\varepsilon}=\sqrt{\mu/|a|}=\sqrt{v_0^2-v_{\rm esc}^2(r_0)}$;
   $C_3=v_\infty^2$ [2][10][13].
6. Hiperbolde $e^2=1+2\varepsilon h^2/\mu^2=1+(b\,v_\infty^2/\mu)^2$; $b=h/v_\infty$ (sonsuzdaki açısal momentum);
   $r_p=|a|(e-1)=-a(e-1)$ [2][13].
7. Asimptot: $\nu_\infty=\arccos(-1/e)\in(90^\circ,180^\circ)$; sapma açısı $\delta=2\arcsin(1/e)=2\arctan\!\big(\mu/(b v_\infty^2)\big)$
   [2][20]. $\delta\to180^\circ$ $b\to0$'da (tam geri sıçrama), $\delta\to0$ $b\to\infty$'da.
8. **Etki kesiti:** hedef yarıçapı $r_p^{\min}$ için $b^2=r_p^2\!\left(1+\dfrac{2\mu}{r_p v_\infty^2}\right)$, yani
   $\sigma=\pi b^2$ "yerçekimi odaklaması" faktörü $1+v_{\rm esc}^2(r_p)/v_\infty^2$ kadar büyür [8].
   Dünya için $v_\infty=12.5$ km/s: $b_{\min}\approx8.55\times10^3$ km $=1.34\,R_\oplus$ [2] (bu notta doğrulandı).
9. Zaman: hiperbolde $M_h=e\sinh H-H=\sqrt{\mu/|a|^3}(t-t_p)$ [2][15]; parabolda Barker
   $t-t_p=\tfrac12\sqrt{p^3/\mu}\,(D+\tfrac13D^3)$, $D=\tan(\nu/2)$ [3].
   "Sonsuza kaçış süresi" her iki durumda da sonsuzdur; fark: hiperbolde $r\simeq v_\infty t$ (sabit hız),
   parabolda $r\propto t^{2/3}$ (hız $\to0$). **Bu yüzden pratik bir "kaçtı" kriteri şarttır.**
10. **SOI bir fiziksel sınır değildir**; patched-conic yaklaşımında hangi iki-cisim modelinin daha az yanlış
    olduğunu söyleyen bir **konvansiyondur** [5][16]. Üçüncü cisim yoksa (saf 2-cisim) SOI **tanımsızdır**.
11. İki ayrı yarıçap: **Hill** $r_{\rm H}=A\,(m/3M)^{1/3}$ ("gezegen uydu tutabilir mi?") [6];
    **Laplace SOI** $r_{\rm SOI}=A\,(m/M)^{2/5}$ ("hangi iki-cisim modeli daha az yanlış?") [5][14][17].
    Dünya için: $r_{\rm H}\approx1.496\times10^6$ km, $r_{\rm SOI}\approx9.24\times10^5$ km, oran $0.62$
    (hesaplandı; kaynak değerleri 1.47–1.50 ve 0.924–0.929 milyon km [5][6][16][17]).
12. Dünya SOI'si Ay yörüngesini (384 400 km) rahatça içerir; **Ay'ın SOI'si ≈66 200 km** [16][17] ve NASA
    Artemis I'de Orion "Ay'ın etki küresini" 66 100 km civarında terk etti (lunar irtifa 39 993 mi = 64 362 km;
    $+R_{\rm Ay}$ ⇒ 66 099 km) [22] — bağımsız doğrulama.
13. **"Yörüngeden çıkış" iki farklı eşiktir:** (a) enerji eşiği $\varepsilon\ge0$ (anlık, durum vektöründen);
    (b) SOI sınırını geçme (bir **olay**, zaman içinde). Bu ikisi farklı zamanlarda aşılır ve birbirini
    gerektirmez: $\varepsilon<0$ olduğu hâlde apojiti SOI'yi aşan bir elips mümkündür (bu notta örnek:
    $v_0=0.999v_{\rm esc}$ ⇒ $r_a=3.38\times10^6$ km $=3.66\,r_{\rm SOI}$); $\varepsilon>0$ olduğu hâlde cisim
    günlerce SOI içinde kalır ($v_\infty=3$ km/s ⇒ SOI'ye varış 3.11 gün).
14. Araçta **iki ayrı bayrak** raporlanmalı: `energy_escape` (durumdan, anında) ve `soi_exit` (olay zamanı).
    "Kaçtı" etiketi SOI çıkışına değil, **$\varepsilon\ge0$ + çarpışma yok** koşuluna bağlanmalı; SOI çıkışı
    yalnızca "model değişti" bilgisidir (patched-conic) — ayrıntı §7.
15. LEO'dan kaçış $\Delta v=(\sqrt2-1)v_c\approx3.2$ km/s (400 km'de 3.18, 200 km'de 3.23 km/s) [1][12];
    küçük bir fazlalık büyük $v_\infty$ üretir (11.2 km/s yüzey hızına +0.4 km/s ⇒ $v_\infty\approx3.02$ km/s) [1] —
    Oberth etkisi, ayrıntı `09`.
16. Yıldızsız "gezengenek" için SOI formülü **tanımsızdır** (referans $M,A$ yok). Çözüm: (i) kullanıcı
    varsayımsal bir yıldız $(M,A)$ verirse $r_{\rm SOI}$ hesaplanır; (ii) verilmezse sabit kullanıcı yarıçapı
    $kR$ ile "rapor eşiği" tanımlanır; (iii) fizikte son sınır Galaksi gelgit alanıdır (Dünya kütlesi için
    $\sim3.7\times10^3$ AU, hesaplandı) — §6.6.

---

## 2. Kaçış hızı

### 2.1 Enerji kriteri $\varepsilon\ge0$

Özgül enerji $\varepsilon=\tfrac12 v^2-\mu/r$ korunur [1][9]. Cismin $r\to\infty$'a gidebilmesi için
$\varepsilon<0$ olan durumda (elips) erişilebilir en büyük yarıçap $r_a=a(1+e)<\infty$'dır; $r\to\infty$ ancak
$\varepsilon\ge0$'da mümkündür [1][9]:

$$
\boxed{\;\varepsilon=\frac{v^2}{2}-\frac{\mu}{r}\ \ge\ 0\ \Longleftrightarrow\ v\ \ge\ v_{\rm esc}(r)\equiv\sqrt{\frac{2\mu}{r}}\;}
\label{eq:esc}
$$

Sınır durumunda ($\varepsilon=0$) cisim sonsuzda **sıfır hızla** durur; $\varepsilon>0$ ise sonsuzda
$v_\infty^2=2\varepsilon$ artık hızıyla gider [1][2].

**İş integraliyle eşdeğer türetme (öğretim için):** yüzeyden $r_0$'dan sonsuza birim kütle başına yapılan iş
$W=\int_{r_0}^{\infty} (GM/r^2)\,dr=GM/r_0$; kinetik enerji $\tfrac12v_0^2$ en az bu kadar olmalı ⇒
$v_0=\sqrt{2GM/r_0}=\sqrt{2gr_0}$ [1][11]. (Wikipedia bu türetmede $W=GmM/r_0$ yazar; kütle sadeleşir.)

Yüzey formu ve "g" formu: $\mu=g(R)R^2$ olduğundan

$$
v_{\rm esc}(R)=\sqrt{\frac{2\mu}{R}}=\sqrt{2g(R)\,R},\qquad
v_{\rm esc}(r)=\sqrt{\frac{2g(R)\,R^2}{r}}=\sqrt{2g(R)R}\,\sqrt{\frac{R}{r}} .
$$

Bu notta kullanılan Dünya değerleri ($R=6371$ km, $\mu=398600.4418$ km³/s²): $v_c=\sqrt{\mu/R}=7.9098$ km/s,
$v_{\rm esc}=11.1861$ km/s — NASA'nın 11.186 km/s değeriyle birebir [1][24]. **Kütle sadeleşir:** kaçış hızı
cismin kütlesine bağlı değildir [11]; bağlı olan şey, gereken *enerji* $E=m\varepsilon$'dur.

### 2.2 Neden "hız" adı daha doğru?

Enerji kriteri (§2.1'deki kutulu denklem) yalnızca $\lvert\mathbf v\rvert$'yi içerir; yön yoktur. Bu yüzden "kaçış hızı" aslında bir
**kaçış sürati**dir (escape speed): herhangi bir doğrultuda $\lvert v\rvert\ge v_{\rm esc}$ ise enerji eşiği
aşılmıştır [1]. Ancak (i) yörünge **çarpışmadan** kaçmalıdır (periapsis gezegen yüzeyinin/atmosferin dışında),
(ii) yön, **hangi** kaçış yörüngesine girileceğini ve sonsuzdaki hızın yönünü belirler [1].

**Yüzeyden tam kaçış hızıyla eğik fırlatmanın ince noktası (bu notta türetildi).** Yarıçap $r_0$'da, hız
$v_{\rm esc}$ ve uçuş yolu açısı $\gamma$ (yerel yataydan) ile fırlatılırsa $h=r_0v_{\rm esc}\cos\gamma$,
$p=h^2/\mu=2r_0\cos^2\gamma$ ve $e=1$ olduğundan

$$
r_p=\frac{p}{1+e}=r_0\cos^2\gamma<R\ \ (\gamma\ne0).
$$

Yani "tam kaçış hızı, eğik" kombinasyonunda yörüngenin periapsisi yüzeyin **altına** düşer (geçmiş kolda;
gelecekte çarpışma yoktur çünkü fırlatma noktası $\nu_0=2\gamma$'dadır ve $\nu$ artar). Fiziksel olarak
gerçekleştirilebilir yörünge için ya $\gamma=0$ (teğetsel, $r_p=r_0$) ya da $v>v_{\rm esc}$ gerekir.
Bu, "çarpışma olmadıkça yön serbesttir" ifadesinin gerçek sınırıdır.

### 2.3 Yön bağımsızlığı **ve** yönün yörünge tipini belirlemesi

Dışmerkezlik kimliği (bkz. `02`, `03`)

$$
e^2=1+\frac{2\varepsilon h^2}{\mu^2},\qquad h=rv\cos\gamma
$$

Bu kimlik, yönü ($h$) enerjiyle birleştiren tek denklemdir. Sonuçlar:

| Koşul | $h=0$ (radyal) | $h\ne0$ |
|---|---|---|
| $\varepsilon<0$ ($v<v_{\rm esc}$) | radyal elips (düşer/döner; $e=1$ **dejenere**) [4] | elips, $e<1$ |
| $\varepsilon=0$ ($v=v_{\rm esc}$) | radyal parabol, $p=0$ [3][4] | parabol, $e=1$, $p=h^2/\mu$ |
| $\varepsilon>0$ ($v>v_{\rm esc}$) | **radyal hiperbol**: düz çizgi, $e=1$, $b=0$ [2][4] | hiperbol, $e>1$ |

**Kritik tuzak:** $e$ tek başına sınıflandırmaya yetmez — $h=0$ olduğunda $\varepsilon$ ne olursa olsun
$e=1$'dir [4] ("Her ne kadar dışmerkezlik 1 ise de bu parabolik yörünge değildir"). Sınıflandırma **enerjiyle**
(yani $\varepsilon$ veya $a$) yapılmalı; $e$ yalnızca $h\ne0$ için tip ayırt eder. Bu, araçtaki
`classify()` fonksiyonunun (§11) ilk kuralıdır.

İkinci nokta: yön, **sonsuzdaki hızın yönünü** belirler. Periapsisten teğetsel (prograde) yapılan parabolik
fırlatmada periapsis $\nu=0$'da, asimptot $\nu_\infty=\pi$'de olduğundan sonsuzdaki hareket doğrultusu
fırlatma yönüne **diktir**; $v>v_{\rm esc}$ olduğunda bu açı $\nu_\infty<180^\circ$'dir ve asimptotlardan
biriyle verilir ("kaçış yönünü seçmek istiyorsanız ivmelendirmenin zamanlaması kritiktir") [1]. Bu yüzden
yörünge tipi için yön önemsiz, **nereye kaçtığı** için önemlidir.

### 2.4 Fırlatma yüksekliğine göre kaçış hızı

$v_{\rm esc}(r)=v_{\rm esc}(R)\sqrt{R/r}$. Dünya'da ($R=6371$ km; hesaplandı):

| İrtifa $h$ (km) | $r$ (km) | $v_{\rm esc}(r)$ (km/s) | $v_c(r)$ (km/s) | Not |
|---|---|---|---|---|
| 0 | 6371 | 11.186 | 7.910 | yüzey, hacimsel ortalama $R$ [1][24] |
| 100 | 6471 | 11.099 | 7.848 | Kármán hattı |
| 200 | 6571 | 11.015 | 7.788 | tipik LEO; $\Delta v$=3.226 km/s |
| 400 | 6771 | 10.851 | 7.673 | ISS; $\Delta v$=3.178 km/s |
| 1000 | 7371 | 10.400 | 7.354 | |
| 2000 | 8371 | 9.759 | 6.900 | |
| 10 000 | 16 371 | 6.978 | 4.934 | |
| 35 786 | 42 157 | 4.349 | 3.075 | GEO |

**Dikey fırlatmada erişilen tepe (enerji kullanımı için):** $x=v/v_{\rm esc}$ oranıyla dikey fırlatılan cisim
$h=r_0x^2/(1-x^2)$ yükseklikte döner [1] — $x=0.999$ için $h\approx3.38\times10^6$ km, yani Dünya SOI'sinin
**3.66 katı**; oysa enerji hâlâ negatiftir (§7.3).

### 2.5 Dönen gezegende etkin kaçış hızı (kısa; ayrıntı `06`)

Dönme, merkezî kaçış hızını **değiştirmez**; değişen şey **yüzeye göre** gereken hızdır. Ekvatorda doğuya
(prograde) fırlatmada yüzey zaten $\omega R$ hızı verir:

$$
\boxed{\;v_{\rm rel,\pm}(\varphi)=\sqrt{\frac{2\mu}{R}}-\omega R\cos\varphi\;}
\qquad
\begin{cases}+:&\text{batıya (retrograde)}\\ -:&\text{doğuya (prograde)}\end{cases}
$$

Dünya: $\omega R_{\rm eq}=0.4651$ km/s ⇒ doğuya 10.721 km/s, batıya 11.651 km/s (Wikipedia 11.2 km/s
yuvarlamasıyla 10.735 / 11.665 verir [1]). Yüzey hızı $\cos\varphi$ ile düştüğü için fırlatma alanları
ekvatora yakın seçilir [1]. Tam (dönen-çerçeve) tedavi — merkezkaç terimi, Jacobi integrali, enlem, basıklık —
`06`'da; burada $-\omega^2R^2$ mertebesi Dünya'da $(0.465/11.186)^2\approx0.17\%$ kadardır (hesaplandı;
dönen-çerçeve/Jacobi hesabı doğuya $10.705$ km/s verir, türetme `06`'ya).

### 2.6 Kaçış hızı ne *değildir* (yanlış anlamalar)

- "Yörüngede kalmak için bu hızı sürekli tutmak gerekir" — **yanlış**: $v_{\rm esc}$ bir eşiktir; parabolik
  yörüngede hız her noktada o noktanın kaçış hızına *eşittir* ve giderek azalır, enerji korunur [1].
- "$v<v_{\rm esc}$ ise asla yükselemez" — **yanlış**: $r_a$ büyük olabilir (§7.3), yalnız $r_a<\infty$'dır.
- "Yüzeyden 11.2 km/s'lik bir $\Delta v$ gerekir" — **yanlış**: atmosfer + yerçekimi kaybı; pratikte önce
  park yörüngesi (LEO'da $\Delta v\approx3.2$ km/s) [1][12], ayrıntı `08`, `09`.
- "Kaçış hızı cisim kütlesine bağlıdır" — **yanlış**: $m$ sadeleşir [11].

---

## 3. Parabolik yörünge ($e=1$, $\varepsilon=0$)

### 3.1 Parametreler

$e=1$ ⇒ $a=\infty$ (çünkü $\varepsilon=-\mu/(2a)=0$), $C_3=v_\infty^2=0$ [3]. Yörünge denklemi

$$
r(\nu)=\frac{p}{1+\cos\nu}=\frac{p}{2}\sec^2\frac{\nu}{2},\qquad p=\frac{h^2}{\mu}.
$$

Periapsis ($\nu=0$) $r_p=p/(1+1)=p/2$, dolayısıyla

$$
\boxed{\;p=2r_p,\qquad r_p=\frac{h^2}{2\mu}\;}
$$

[3][13]. $r_p$ ile $h$ arasındaki bu bağıntı parabolü belirleyen tek "boy" parametresidir; $a$ yoktur.

### 3.2 Geometri

Kartezyen (odak merkezde, perifokal eksen $x$): $x=r\cos\nu=p-r$ ⇒ $y^2=p^2-2px$. Tepe noktası
(vertex) $x=p/2=r_p$; tepeyi orijin alıp $X=p/2-x$ yazınca

$$
y^2=2pX \qquad(\text{yani } y^2=4a_{\rm geom}X,\ a_{\rm geom}=p/2=r_p)
$$

standart parabol elde edilir: odak uzaklığı $r_p$, doğrultman (directrix) odaktan $p$ uzaklıkta, tepeye
$r_p$ uzaklıkta karşı taraftadır. $\nu\to\pm\pi$ iken $r\to\infty$: parabol iki koluyla sonsuza açılır ve
**geri dönmez** [3].

### 3.3 Hız

Her noktada $v=\sqrt{2\mu/r}=\sqrt2\,v_c(r)$: parabolik yörünge **tanım gereği** o noktanın kaçış hızıyla
hareket eder [1][3]. Vis-viva: $v^2=\mu(2/r-1/a)=\mu(2/r-0)$.

### 3.4 Zaman: Barker denklemi

$D\equiv\tan(\nu/2)$ ile $r=r_p(1+D^2)$ ve (ayrıntı `03`, türetme [17])

$$
\boxed{\;t-t_p=\frac12\sqrt{\frac{p^3}{\mu}}\left(D+\frac{D^3}{3}\right)
=\sqrt{\frac{2r_p^3}{\mu}}\left(D+\frac{D^3}{3}\right)\;}
$$

[3]. Kapalı çözüm (Cardano): $z=\sqrt[3]{3M_p+\sqrt{1+9M_p^2}}$, $D=z-1/z$. Asimptotik olarak
($D\to\infty$): $r\simeq r_pD^2$ ve $t\simeq\tfrac{\sqrt2}{3}\,r^{3/2}/\sqrt\mu$, yani **$r\propto t^{2/3}$** —
hız $\to0$. Bu yüzden parabolik "kaçış" pratikte son derece yavaştır (§5.4).

### 3.5 Radyal parabol ($h=0$)

$r=(9\mu t^2/2)^{1/3}$ ($t=0$ yarıçapın $0$ olduğu hipotetik an) [3][4]; hız her an o noktanın kaçış hızıdır.
Cismin ortalama hızı, $t$ anındaki hızının 1.5 katıdır [3].

---

## 4. Hiperbolik yörünge ($e>1$, $a<0$)

### 4.1 Parametreler

$e>1$ ve $\varepsilon>0$ ⇒ $a=-\mu/(2\varepsilon)<0$. Toplu hâlde:

$$
p=a(1-e^2)=\frac{h^2}{\mu}>0,\qquad
r_p=a(1-e)=|a|(e-1),\qquad
r_a=a(1+e)<0\ (\text{sanal kol}),\qquad
b=|a|\sqrt{e^2-1}
$$

[2][13]. $b$ aynı zamanda **çarpışma parametresidir** (sonsuzdaki yörüngenin merkezden dik uzaklığı) ve
geometrik olarak hiperbolün yarı-küçük eksenidir [2][21]:

$$
\boxed{\;b=h/v_\infty,\qquad b=|a|\sqrt{e^2-1}=r_p\sqrt{\frac{e+1}{e-1}}\;}
$$

(Birinci eşitlik: asimptotta $\lvert\mathbf r\times\mathbf v\rvert=b\,v_\infty$ ve $h$ korunduğu için $h=bv_\infty$;
ikincisi $r_p=|a|(e-1)$ ve $b^2=r_p^2(e+1)/(e-1)$ cebiridir [2][21].)

### 4.2 Enerji, $v_\infty$ ve $C_3$

$$
\boxed{\;\varepsilon=\frac{\mu}{2|a|}>0,\qquad
v_\infty=\sqrt{2\varepsilon}=\sqrt{\frac{\mu}{|a|}},\qquad
C_3\equiv v_\infty^2\;}
$$

[2][10][13]. Enerji tanımından, bir noktadaki $(r_0,v_0)$'dan:

$$
\boxed{\;v_\infty^2=v_0^2-\frac{2\mu}{r_0}=v_0^2-v_{\rm esc}^2(r_0)\;}
$$

[1][2][13]. Eşdeğer biçimde $v^2(r)=v_{\rm esc}^2(r)+v_\infty^2$ (hiperbolün her noktasında), yani
$v^2=\mu(2/r+1/|a|)$ [2][13]. $C_3$ "karakteristik enerji" adıyla görev tasarımında kullanılır: fırlatma
aracının enerji kapasitesinin ölçüsüdür [10][13].

**Küçük fazlalık, büyük $v_\infty$:** $v_{\rm esc}=11.2$ km/s olan yerde $11.6$ km/s ⇒
$v_\infty=\sqrt{11.6^2-11.2^2}\approx3.02$ km/s [1]. Tersine: $v_\infty\to0$ iken neredeyse hiç enerji
fazlası yoktur ve cisim parabolik hızla "sürünür".

### 4.3 $v_\infty$ için $\Delta v$ tablosu (LEO 400 km, $r_p=6771$ km; hesaplandı)

$v_0=\sqrt{v_{\rm esc}^2+v_\infty^2}$, $\Delta v=v_0-v_c$ ($v_c=7.6726$, $v_{\rm esc}=10.8507$ km/s):

| $v_\infty$ (km/s) | $v_0$ (km/s) | $\Delta v$ (dairesel yörüngeden, km/s) | SOI'ye varış (gün) |
|---|---|---|---|
| 0 (parabol) | 10.851 | 3.178 | 7.76 |
| 0.5 | 10.862 | 3.190 | 7.17 |
| 1 | 10.897 | 3.224 | 6.03 |
| 2 | 11.033 | 3.361 | 4.19 |
| 3 | 11.258 | 3.585 | 3.11 |
| 5 | 11.947 | 4.275 | 2.01 |
| 8 | 13.481 | 5.808 | 1.30 |

Okuma: $v_\infty$'yi 0'dan 3 km/s'ye çıkarmak $\Delta v$'yi yalnızca 0.41 km/s artırır, ama SOI'ye varış
süresini 7.76 günden 3.11 güne indirir (ve 1 AU'ya varışı ~43 yıldan ~1.6 yıla düşürür — hesaplandı).

### 4.4 Asimptot, $\nu_\infty$ ve sapma açısı $\delta$

Asimptotta $r\to\infty$: $1+e\cos\nu_\infty=0$ ⇒

$$
\nu_\infty=\arccos\!\left(-\frac1e\right)\in(90^\circ,180^\circ),\qquad
e=-\frac{1}{\cos\nu_\infty}
$$

[2][13][17]. İki asimptot arasındaki açı $2\theta_\infty=2\nu_\infty$; gelen ve giden hız vektörleri
arasındaki **sapma açısı** $\delta$:

$$
\boxed{\;\delta=2\nu_\infty-\pi=2\arcsin\!\frac1e,\qquad
\tan\frac\delta2=\frac1{\sqrt{e^2-1}}=\frac{\mu}{b\,v_\infty^2}\;}
$$

[2][20]. Son eşitlik $e^2-1=(b v_\infty^2/\mu)^2$'den gelir (§2.3'teki kimlik ve $h=bv_\infty$); parçacık fiziğindeki
Rutherford/coulomb saçılma formülünün aynısıdır [20]. Ayrıca $e=1+r_pv_\infty^2/\mu$ olduğundan

$$
\delta=2\arcsin\!\left(\frac{\mu}{\mu+r_pv_\infty^2}\right)
$$

(yani sapma yalnız $r_p$ ve $v_\infty$'a bağlıdır). Sınırlar: $b\to0$ ⇒ $e\to1^+$ ⇒ $\delta\to180^\circ$ (cisim
"geri döner"); $b\to\infty$ ⇒ $e\to\infty$ ⇒ $\delta\to0$. $e=\sqrt2$ ⇒ $\delta=90^\circ$ (asimptotlar dik) [2].

### 4.5 Hızın sonsuzdaki yönü

Sonsuzda hız vektörünün yönü, çıkan asimptotun yönüdür: periapsis doğrultusundan $\nu_\infty$ kadar döner ve
büyüklüğü $v_\infty$'dır [2][13]. Periapsisten teğetsel fırlatmada (prograde) bu doğrultu, periapsis
doğrultusuna göre $\nu_\infty$'dir; bu yüzden $\nu_\infty\in(90^\circ,180^\circ)$ olduğundan yön her zaman
"geriye doğru" eğimlidir. Özetle: iki-cisim aşaması bittiğinde $v_\infty$ vektörünün büyüklüğü korunur,
yönünü hiperbolün çıkan asimptotu belirler.

### 4.6 Etki kesiti ve çarpışma parametresi

$r_p$ ile $b$ arasındaki bağıntı (Wikipedia'nın "en yakın yaklaşma" formülü [2]):

$$
r_p=\frac{\mu}{v_\infty^2}\left(\sqrt{1+\left(\frac{b v_\infty^2}{\mu}\right)^2}-1\right)
\quad\Longleftrightarrow\quad
\boxed{\;b^2=r_p^2\left(1+\frac{2\mu}{r_p v_\infty^2}\right)=r_p^2\left(1+\frac{v_{\rm esc}^2(r_p)}{v_\infty^2}\right)\;}
$$

(bu notta cebirsel ters çevirme; [2] ile tutarlı). Fiziksel yorum: **yerçekimi odaklaması** [8] — hedefin
etkin kesit alanı $A_{\rm eff}=\pi b^2$, geometrik $\pi r_p^2$ alanını $1+v_{\rm esc}^2/v_\infty^2$ katı büyütür
[8]; $v_\infty\to0$'da odaklama faktörü ıraksar (düşük hızlı cisimler neredeyse tamamen "yapışır").

Sayısal örnekler (Dünya, $R=6371$ km; hesaplandı):

| $v_\infty$ (km/s) | $b_{\min}$ (km) | $b_{\min}/R_\oplus$ | $e_{\max}$ | $\delta_{\max}$ | $\sigma=\pi b_{\min}^2$ (km²) | $\sigma/(\pi R^2)$ |
|---|---|---|---|---|---|---|
| 3 | 24 595 | 3.860 | 1.144 | 121.9° | $1.90\times10^9$ | 14.9 |
| 5 | 15 612 | 2.451 | 1.400 | 91.2° | $7.66\times10^8$ | 6.0 |
| 12.5 | 8 550 | 1.342 | 3.497 | 33.2° | $2.30\times10^8$ | 1.80 |
| 20 | 7 300 | 1.146 | 7.393 | 15.5° | $1.67\times10^8$ | 1.31 |

Son sütun, yerçekimi odaklamasının kesiti kaç kat büyüttüğünü gösterir: yavaş cisimde 15 kat, hızlı cisimde
1.3 kat. ($b_{\min}$ bu notta $b=R\sqrt{1+2\mu/(Rv_\infty^2)}$ ile hesaplandı.)

**Kaynaklı örnek (Wikipedia [2]):** dış Güneş Sistemi'nden gelen bir kuyruklu yıldız $v_\infty\approx12.5$ km/s
ile Dünya'ya yaklaşırsa çarpışmadan kaçmak için $b\ge8.6\times10^3$ km, yani $R_\oplus$'nin %34 fazlası
gerekir; Jüpiter için ($R\approx70\,000$ km, $v_\infty\approx5.5$ km/s) $b\ge7.7\times10^5$ km $\approx11R_J$.
Bu notun hesabı: 12.5 km/s için $b_{\min}=8\,550$ km = $1.342R_\oplus$ (R=6371 ile), 6400 km yuvarlamasıyla
8 580 km — kaynakla uyumlu.

**Sapma sınırı (flyby tasarımı):** $r_p\ge R$ kısıtı altında en büyük sapma $e_{\max}=1+Rv_\infty^2/\mu$ ile
$\delta_{\max}=2\arcsin(1/e_{\max})$; bir sapan (gravity assist) manevrasının heliosentrik hız değişimi
$\Delta v_{\rm GA}=2v_\infty\sin(\delta/2)$'dir (sapan çerçevesinde hız büyüklüğü korunur, yön döner [17][21]).
Dünya için: $v_\infty=3,5,12.5,20$ km/s ⇒ $\Delta v_{\rm GA,max}=5.2,\ 7.1,\ 7.1,\ 5.4$ km/s (hesaplandı) —
~7 km/s civarında bir tavan; hem çok yavaş hem çok hızlı cisimler daha az sapar.

### 4.7 Radyal hiperbol ($h=0$)

$b=0$, $e=1$ (dejenere), yörünge düz çizgi; hız her an o noktanın kaçış hızından büyüktür [2][4]. Zaman
için radyal Kepler çözümü ($w\equiv1/x_0-v_0^2/(2\mu)<0$):

$$
t(x)=\frac{\sqrt{(|w|x)^2+|w|x}-\ln\!\left(\sqrt{|w|x}+\sqrt{1+|w|x}\right)}{\sqrt{2\mu|w|^3}},
\qquad |w|=\frac{v_\infty^2}{2\mu}
$$

[4]. Asimptotik olarak $t\simeq x/v_\infty$ — düz çizgide SOI'ye varış en hızlı durumdur.

---

## 5. Hiperbolde zaman: hiperbolik Kepler denklemi

### 5.1 Denklem ve değişkenler

Yörünge denkleminin hiperbolik parametrizasyonu (`03` §4.3, türetme [15]):

$$
r=|a|(e\cosh H-1),\qquad
\tan\frac\nu2=\sqrt{\frac{e+1}{e-1}}\tanh\frac H2,\qquad
\boxed{\;M_h\equiv e\sinh H-H=\sqrt{\frac{\mu}{|a|^3}}\,(t-t_p)\;}
$$

[2][13][15]. $M_h$, $H$'nin kesin monoton fonksiyonudur: $dM_h/dH=e\cosh H-1\ge e-1>0$; her $M_h\in\mathbb R$
için **tek** kök vardır. $H=0$ periapsis, $H\to\pm\infty$ asimptotlardır ($\nu\to\pm\nu_\infty$).

**Yarıçaptan süreye (kapalı form):** $r$ verilirse
$H=\operatorname{arcosh}\!\big((r/|a|+1)/e\big)$ ve

$$
\boxed{\;t(r)-t_p=\sqrt{\frac{|a|^3}{\mu}}\Big[e\sinh H-H\Big]\;}
$$

Bu, araçtaki "SOI'ye varış süresi" hesabının temelidir (kod §11). Büyük $r$ için
$t\simeq \dfrac{r}{v_\infty}-\dfrac{\mu}{v_\infty^3}\ln\dfrac{2r}{|a|e}$ (bu notta asimptotik açılım; sayısal
kontrol: $v_\infty=3$ km/s, $r=924\,416$ km ⇒ asimptotik 2.95 gün, tam 3.11 gün).

### 5.2 Sayısal çözüm

$M_h(H)=e\sinh H-H$ için Newton: $H_{k+1}=H_k-\dfrac{e\sinh H_k-H_k-M_h}{e\cosh H_k-1}$; başlangıç
$H_0=\operatorname{arsinh}(M_h/e)$ (büyük $M_h$ için $H_0\approx\ln(2M_h/e)$). Monotonluk sayesinde yakınsama
globaldir. Çok büyük $M_h$'de $\sinh/\cosh$ taşmasına karşı $H$ yerine $\ln$ ölçekli yazım veya `mpmath`
kullanılabilir (bkz. `03` §5.2, `11`).

### 5.3 Parabol: Barker (özet)

$e=1$ limitinde yukarıdaki $M_h$ gösterimi $H\to0$ ile tekil olur; onun yerine Barker kullanılır (§3.4) [3].
Araçta: `e` veya $\lvert\varepsilon\rvert$ toleransı ile parabol/hiperbol ayrımı yapılmalı (bkz. §11.3).

### 5.4 "Kaçış süresi" ne demektir? (bu not için önemli)

- **$r\to\infty$'a varma süresi:** hem parabolda hem hiperbolde **sonsuzdur** ($t\to\infty$ ancak $r\to\infty$).
- **Fark:** hiperbolde $r\simeq v_\infty t$ (hız sabit $v_\infty$'a yaklaşır; 1 AU'ya sonlu sürede varılır);
  parabolda $r\propto t^{2/3}$ ($v\to0$; 1 AU'ya ~43 yıl, hesaplandı).
- Dolayısıyla "$t_{\rm SOI}$" (SOI yarıçapına varış süresi) anlamlı bir **sonlu** sayıdır ve "kaçış" için
  pratik ölçüt olarak kullanılabilir; "sonsuza kaçış süresi" ise kullanılmamalıdır. Raporlarken
  "SOI'ye varış süresi", "10 SOI'ye varış", "$v_\infty$" ayrı ayrı verilmeli.

**Tablo: Dünya'dan (400 km, teğetsel) SOI'ye ve ötesine varış süreleri (hesaplandı, $r_{\rm SOI}=924\,416$ km)**

| Yörünge | $v_0/v_{\rm esc}$ | $v_\infty$ (km/s) | SOI (gün) | 10 SOI (gün) | 100 SOI (gün) |
|---|---|---|---|---|---|
| parabol | 1.000 | 0 | 7.76 | 243 | — |
| hiperbol | 1.001 | 0.485 | 7.20 | — | — |
| hiperbol | 1.01 | 1.538 | 4.93 | — | — |
| hiperbol | 1.05 | 3.474 | 2.76 | — | — |
| hiperbol | 1.2 | 7.198 | 1.44 | — | — |
| hiperbol (referans) | — | 3.0 | 3.11 | 34.8 | 355 |

Parabolün $r\propto t^{2/3}$ ölçeği tabloda görülüyor: 10 kat uzaklık $10^{2/3}\approx4.6$ kat değil, çok daha
fazla süre (7.76 → 243 gün), çünkü $r_{\rm SOI}/r_p\approx136$ yalnızca "orta" asimptotik rejimdedir.

---

## 6. Etki küresi / SOI

### 6.1 Neden var?

Patched-conic yaklaşımı, $n$-cisim problemini iki-cisim parçalarına böler: cisim bir gezegenin "etki küresi"
içindeyken yalnız o gezegenin çekimi, dışındayken yalnız yıldızın çekimi kullanılır; sınırda konum ve hız
süreklidir [7]. Gezegeni terk eden cisim $v_\infty$ ile çıkar ve bu, heliosentrik yörüngenin başlangıç hızıdır
($\mathbf v_{\rm helio}=\mathbf v_{\rm planet}+\mathbf v_\infty$) [7]. Bu yaklaşım Lagrange noktalarını
modellemez ve bazı görevlerde yetersizdir [7].

### 6.2 Hill küresi

Dairesel restricted üç-cisim probleminde (gezegen $m$, yıldız $M$, uzaklık $A$, açısal hız
$\Omega=\sqrt{GM/A^3}$) gezegen–yıldız doğrusu üzerindeki test cismi için kuvvet dengesi:

$$
\frac{Gm}{r_{\rm H}^2}-\frac{GM}{(A-r_{\rm H})^2}+\Omega^2(A-r_{\rm H})=0
$$

$r_{\rm H}/A\ll1$ için binom açılımı: $m/r_{\rm H}^2-3M r_{\rm H}/A^3\approx0$ ⇒

$$
\boxed{\;r_{\rm H}=A\left(\frac{m}{3M}\right)^{1/3}\;}
$$

[6]. Anlamı: **gezegenin, yıldızın gelgit alanına karşı bir uyduyu tutabileceği** en dış bölge; baş-terimde
$L_1$ ve $L_2$'nin uzaklığıdır [6][16]. Elips yörüngede $r_{\rm H}$ gerçek anomaliyle değişir, en büyük
değer apoapsiste, en küçük periapsiste; uydu kararlılığı için **periapsisteki** değer alınmalıdır [6]. Hill
küresi bir "uçurum" değildir: Wikipedia bunu bir "yaklaşım" olarak niteler ve büyük uzaklıklarda geri-yönlü
(prograde'e göre daha geniş) kararlı bölgeler bulunduğunu, radyasyon basıncı/Yarkovsky gibi etkilerin
cismi kürenin dışına itebildiğini yazar [6]. (Yaygın "yarıçapın yarısı" pratik kuralı bu notta bir kaynakla
doğrulanmadı; araçta Hill küresi yalnızca ölçek bilgisi olarak kullanılmalı.)

### 6.3 Laplace etki küresi (SOI)

Laplace'ın ölçütü: aynı cismin hareketini iki farklı çerçevede yazıp **pertürbasyon/ana ivme** oranlarını
karşılaştır [5][14][16][17]:

- Gezegene göre (gezegen merkezli çerçeve): ana ivme $Gm/r^2$, pertürbasyon yıldızın gelgit ivmesi
  $G M r/A^3$ ⇒ $\chi_{\rm p}\approx\dfrac{M}{m}\dfrac{r^3}{A^3}$.
- Yıldıza göre (heliosentrik çerçeve): ana ivme $GM/A^2$, pertürbasyon gezegenin ivmesi $Gm/r^2$ ⇒
  $\chi_{\rm s}\approx\dfrac{m}{M}\dfrac{A^2}{r^2}$.

Hangisi küçükse o model daha az yanlıştır; sınır $\chi_{\rm p}=\chi_{\rm s}$ [5][14][16]:

$$
\frac{M}{m}\frac{r^3}{A^3}=\frac{m}{M}\frac{A^2}{r^2}\quad\Longrightarrow\quad
\boxed{\;r_{\rm SOI}=A\left(\frac{m}{M}\right)^{2/5}\;}
$$

**Asferik düzeltme:** daha kesin hesap $\theta$ açısına bağlıdır [5][16]:
$r_{\rm SOI}(\theta)\approx A(m/M)^{2/5}(1+3\cos^2\theta)^{-1/10}$; katsayı eksen doğrultusunda
$4^{-1/10}=0.871$, dik doğrultuda 1 — %13 değişim, sınır zaten bir konvansiyon olduğu için atılır [5][16];
yön ortalaması $\overline{r}_{\rm SOI}=0.9431\,A(m/M)^{2/5}$ [5]. (Ayrıca "eşit çekim kuvveti" yarıçapı
$A\sqrt{m/M}$ bu değerlerin çok içindedir: Dünya için 2.59×10⁵ km, hesaplandı — yanlış ölçüt.)

**Not: "etkinlik küresi" (sphere of activity) ve onun özel bir hâli olan Chebotarev küresi**, Hill ve Laplace
SOI'den ayrı kavramlardır; Souami vd. bu dördünü açıkça ayırır ve Hill ile Laplace'ın sık sık yanlışlıkla
aynı sanıldığını yazar [18].
Terminoloji kaynağa göre değişir; araçta **hangi tanımın kullanıldığı yazılmalıdır**.

### 6.4 Farklar tablosu

| | Hill küresi $r_{\rm H}$ | Laplace SOI $r_{\rm SOI}$ |
|---|---|---|
| Sorduğu soru | Gezegen yıldızın gelgitine karşı uydu tutabilir mi? | Hangi iki-cisim modeli (gezegen/yıldız) daha az yanlış? |
| Tanım | Restricted 3-cisimde $L_1,L_2$ (baş-terim) + kararlılık | İki pertürbasyon oranının eşitliği |
| Formül | $A(m/3M)^{1/3}$ | $A(m/M)^{2/5}$ |
| Üstel | $1/3$ | $2/5$ |
| Dünya ($A=$1 AU) | $1.496\times10^6$ km (yayın: 1.47–1.50 [6]) | $9.244\times10^5$ km (yayın: 0.924–0.929 [5][16][17]) |
| Oran $r_{\rm SOI}/r_{\rm H}$ | — | $\approx0.62$ (Dünya; Jüpiter 0.91, Merkür 0.51 — hesaplandı) |
| Patched-conic'te kullanılır mı? | Hayır (bazen kaba alternatif) | **Evet, standart** [7][14][16] |
| Kararlılık iddiası | Evet ("tutunma") | Hayır; dinamik bir sınır değil [16] |

### 6.5 SOI'nin keyfiliği

- Wikipedia: SOI formülü **üç-cisim (veya daha çok) sistem gerektirir** ve $M\gg m$ olmalıdır; iki-cisim
  problemine indirgenince tanım yoktur [5].
- Ders notu: "sınır zaten bir konvansiyon" [16]; ölçüt iki yaklaşımın *göreli* hatalarını eşitler, gerçek bir
  geçiş yüzeyi değildir [16].
- Laplace SOI gezegenin yarıçapından (Dünya için $145\,R_\oplus$) çok büyüktür. Sınırda gezegenin çekim ivmesi
  yıldızınkinin yalnızca $(m/M)^{1/5}$ katı kadardır (Dünya için $\approx7.9\%$; [16]'daki ortak $Q$ değeri);
  yani SOI "gezegenin kütleçekimi baskın" bölgesi **değildir**, yalnızca hangi yaklaşımın daha iyi olduğunu
  söyler.
- Daha dinamik tanımlar mümkün: Cavallari vd. SOI'yi Jacobi sabiti $C$ ve cismin konum/hızına bağlı,
  patched-conic hatasını en aza indiren bir optimizasyon olarak tanımlar [19]; yani SOI sabit bir sayı değil,
  yörüngeye bağlı bir yarıçaptır [19].
- Patched-conic'in kendisi de bir yaklaşımdır: sınırda hız süreksiz değildir ama "gerçek" yörünge sürekli
  değişen bir üç-cisim yörüngesidir; SOI geçişinde konum/hız "yapıştırılır" [7], bu yapıştırma bir hata
  üretir (bu hata düzeltilebilir: SOI yarıçapı optimize edilerek [19]).

### 6.6 Yıldızı olmayan "gezengenek" (rogue planet): SOI nasıl tanımlanır?

$r_{\rm SOI}=A(m/M)^{2/5}$ ve $r_{\rm H}=A(m/3M)^{1/3}$ formülleri bir **çift** $(M,A)$ ister. Yıldızsız
(tek başına, yıldız etrafında dönmeyen) bir gezengenek için bu çift yoktur; dolayısıyla **SOI fiziksel olarak
tanımsızdır**. Araçta üç yol:

1. **Varsayımsal referans yıldız:** kullanıcı $(M,A)$ verirse formüller doğrudan uygulanır ve "referans
   yıldıza göre SOI" etiketiyle raporlanır (ör. Güneş + 1 AU ⇒ Dünya için 924 416 km).
2. **Kullanıcı tanımlı sabit yarıçap:** $r_{\rm SOI}=kR$ (ör. $k=100$ veya $k=145$: Dünya'nın SOI/yarıçap
   oranı). Bu bir **rapor eşiği**dir, fizik değeri yoktur; "SOI" adı yerine `report_radius` denmeli.
3. **"Sonsuzda kaçış" yorumu:** yalnız enerji eşiği ($\varepsilon\ge0$) raporlanır; "kaçtı" etiketi
   $\varepsilon\ge0$ ve çarpışma yok koşuluna bağlanır. "Ne zaman kaçtı?" sorusu için sabit bir kaç kat
   yarıçap ($r>10R$, $r>100R$) veya $t_{\rm rep}$ verilir.

Fiziksel olarak yıldızsız bir gezengenek için bile **sonlu bir gelgit sınırı** vardır: Galaksi'nin gelgit
alanı. $\Omega=v_c/R_0$ (ör. 220 km/s / 8 kpc = $8.8\times10^{-16}$ s⁻¹) ile
$r_t\approx(Gm/3\Omega^2)^{1/3}$: Dünya kütlesi için $\sim3.7\times10^3$ AU, Jüpiter kütlesi için
$\sim2.5\times10^4$ AU (hesaplandı; Güneş için aynı formül 2.55×10⁵ AU verir; Wikipedia Hill tablosundaki
"Güneş'in Hill küresi ~230 000 AU (kararsız)" değeriyle mertebe uyumlu [6]). Bu ölçek, "gezengenek uydusu"
tartışmalarında kullanılabilir; gezegen sisteminin kendi iç yapısı için önemsizdir.

### 6.7 Güneş sistemi gezegenleri: SOI ve Hill değerleri

(Aşağıdaki tablo bu notta hesaplandı: [23]'teki yarı-büyük eksen ve kütle oranlarıyla,
$r_{\rm SOI}=A(m/M_\odot)^{2/5}$, $r_{\rm H}=A(m/3M_\odot)^{1/3}$. Son sütun yayın değerleri: [5][16][17].)

| Cisim | $A$ (10⁶ km) | $m/M_\odot$ | $r_{\rm SOI}$ (10⁶ km) | $r_{\rm H}$ (10⁶ km) | $r_{\rm SOI}/r_{\rm H}$ | Yayınlanan SOI (10⁶ km) |
|---|---|---|---|---|---|---|
| Merkür | 57.9 | $1.66\times10^{-7}$ | 0.112 | 0.221 | 0.51 | 0.112–0.117 [5][16] |
| Venüs | 108.2 | $2.45\times10^{-6}$ | 0.616 | 1.011 | 0.61 | 0.615–0.616 [5][16] |
| Dünya | 149.6 | $3.00\times10^{-6}$ | **0.924** | **1.496** | 0.62 | 0.925–0.929 [5][16][17] |
| Mars | 227.9 | $3.23\times10^{-7}$ | 0.577 | 1.084 | 0.53 | 0.578–0.579 [5][16] |
| Jüpiter | 778.6 | $9.55\times10^{-4}$ | 48.2 | 53.1 | 0.91 | 48.1–48.2 [5][16] |
| Satürn | 1433.5 | $2.86\times10^{-4}$ | 54.8 | 65.5 | 0.84 | 54.5–54.6 [5][16] |
| Uranüs | 2872.5 | $4.36\times10^{-5}$ | 51.8 | 70.1 | 0.74 | 51.9–52.0 [5][16] |
| Neptün | 4495.1 | $5.15\times10^{-5}$ | 86.4 | 115.8 | 0.75 | 86.2–86.9 [5][16] |
| **Ay** (Dünya'ya göre) | 0.3844 | $1.23\times10^{-2}$ | **0.0662** | 0.0615 | 1.08 | 0.0643–0.0662 [5][16][17] |

Notlar:
- Ay için oran $>1$: küçük kütle oranında $r_{\rm SOI}$ Hill'den büyük çıkabilir (2/5 üssü daha yavaş küçülür) —
  bu, iki kavramın farklı soruları yanıtladığının kanıtıdır; Hill tablosunda Ay'ın $r_{\rm H}$'si
  57 910 km (periapsis) ile 64 638 km (apoapsis) arasında değişir (dışmerkezlik yüzünden) [6].
- Hill tablosu (Wikipedia, dışmerkezlik dahil, JPL DE405) Dünya için 1.4714×10⁶ km, Mars 0.9827, Jüpiter
  50.57, Satürn 61.63, Uranüs 66.78, Neptün 115.03 [6] — bizim $A$ ile hesabımız yayın değerlerinden %1–10 yüksek (fark çoğunlukla
dışmerkezlik ve $A$'nın seçimi); Mars'ta
  dışmerkezlik ($e\approx0.093$) $r_{\rm H}$'yi periapsiste $(1-e)$ çarpanıyla 0.983×10⁶ km'ye düşürür, yayın
  değeri budur.
- **Bağımsız kontrol (NASA Artemis I):** Orion, 22 Kasım 2022'de Ay'ın etki küresini "lunar altitude 39 993
  mil" = 64 362 km'de terk etti [22]; $+R_{\rm Ay}\approx1737$ km ⇒ merkezden 66 099 km, hesabımızdaki
  66 184 km ve kaynaklardaki 66 171–66 200 km ile %0.1 uyumlu [16][17].
- Wikipedia'nın SOI tablosu "Earth + Moon" için 0.929×10⁶ km, Ay için 0.0643×10⁶ km verir [5]; Ay için fark
  dışmerkezlik ve kütle seçimidir. Araçta **değerler $A,m,M$ ile birlikte raporlanmalı**.

### 6.8 Hangi yarıçapı kullanmalı? (proje kararı)

- Patched-conic / "bu iki-cisim modeli nerede biter?" ⇒ **Laplace SOI** [7][14][16].
- "Gezegen ne kadar uzağa uydu tutabilir?" ⇒ **Hill** [6].
- "Bunların ikisi de bir konvansiyon" ⇒ araçta varsayılan **kapalı** olmalı; kullanıcı hangi tanımı
  kullanacağını seçmeli, etiket net olmalı (`laplace_soi`, `hill`, `fixed:kR`).

---

## 7. "Yörüngeden çıkış"ın iki ayrı tanımı

### 7.1 Tanım A: enerji eşiği

$$
\varepsilon\ge0\ \Longleftrightarrow\ v\ge v_{\rm esc}(r)
$$

**Anlıktır**: durum vektöründen $(r,v)$ tek adımda hesaplanır, ileride bir olay gerekmez. Bağlı olmayı
"yörüngede kalmak" olarak tanımlar; $v>v_{\rm esc}$ ⇒ $e>1$ (veya radyal hiperbol) [1][9]. Gezegen merkezli
2-cisim modelinde kesin ve modele bağlı değildir.

### 7.2 Tanım B: SOI sınırını geçme

$r(t)>r_{\rm SOI}$ (veya $r(t)>r_{\rm H}$). Bu **bir olaydır**: zaman entegrasyonu gerektirir, bir yarıçap
seçimine bağlıdır (SOI/Hill/sabit) ve patched-conic'te "model değişimi" demektir [7]. Dünya'da bu eşik
924 416 km (SOI) veya 1.496×10⁶ km (Hill).

### 7.3 İki eşik neden farklı zamanlarda aşılır?

**Tablo (Dünya, $r_0=6771$ km, teğetsel fırlatma; hesaplandı)**

| $v_0/v_{\rm esc}$ | $v_0$ (km/s) | $\varepsilon$ (km²/s²) | $a$ (10³ km) | $e$ | $r_a$ (10³ km) | $v_\infty$ (km/s) | $t_{\rm SOI}$ (gün) | Yorum |
|---|---|---|---|---|---|---|---|---|
| 0.990 | 10.742 | −1.172 | +170 | 0.9602 | 333 | — | — | elips; SOI'ye hiç ulaşmaz |
| 0.999 | 10.840 | −0.1177 | +1694 | 0.9960 | **3380** | — | 253.9 (periyot) | **bağlı ama $r_a=3.66\,r_{\rm SOI}$** |
| 0.9999 | 10.8500 | −0.0118 | +16928 | 0.9996 | **33850** | — | 8023 (periyot) | bağlı, $r_a=36.6\,r_{\rm SOI}$ |
| 1.000 | 10.851 | 0 | $\infty$ | 1 | $\infty$ | 0 | 7.76 | parabol |
| 1.0001 | 10.852 | +0.0000 | −16927 | 1.0004 | — | 0.153 | 7.70 | hiperbol, $v_\infty$ çok küçük |
| 1.001 | 10.862 | +0.1177 | −1692 | 1.0040 | — | 0.485 | 7.20 | hiperbol |
| 1.010 | 10.959 | +1.183 | −168 | 1.0402 | — | 1.538 | 4.93 | hiperbol |
| 1.200 | 13.021 | +25.9 | −7.69 | 1.880 | — | 7.198 | 1.44 | hiperbol |

Okuma:
- **$v=0.999v_{\rm esc}$:** $\varepsilon<0$ (asla "enerji kaçışı" yok), ama apojit SOI'nin 3.66 katına çıkar;
  254 günlük periyotla SOI'yi geçip geri döner. Gerçek 3-cisimde (Güneş gelgiti) böyle bir yörünge
  ayakta kalmaz: Hill küresinin dışına çıkan cisim "çalınır" [6]. Yani **SOI'yi geçmek bağlı olmayı
  bitirmez**, ama gerçekte yıldız etkisi devralır.
- **$v=1.001v_{\rm esc}$:** $\varepsilon>0$ (enerji kaçışı **anında** gerçekleşti), ama cisim 7.2 gün boyunca
  SOI içindedir. "Kaçtı mı?" sorusunun cevabı "enerji evet, konum henüz hayır".
- Dolayısıyla iki eşik farklı "zamanlar" üretir: enerji eşiği durum vektörüne bağlı, SOI eşiği yörüngeye
  bağlı; aralarında **hiçbir zorunlu sıralama yoktur**.

### 7.4 Araçta nasıl raporlanmalı (öneri)

| Alan | Kaynak | Tip | Anlam |
|---|---|---|---|
| `energy_escape` | $\varepsilon\ge0$ (ve $v>v_{\rm esc}$) | bool (anlık) | 2-cisim modelinde kalıcı olarak kaçar |
| `v_esc(r)`, `v_inf` | $\sqrt{2\mu/r}$, $\sqrt{2\varepsilon}$ | sayı | eşiğin ne kadar üstünde |
| `soi_radius`, `soi_kind` | `laplace`/`hill`/`fixed` | sayı + etiket | seçilen yarıçap ve tanımı |
| `soi_exit` | $r(t)\ge r_{\rm SOI}$ ilk geçişi | olay: $(t,\mathbf r,\mathbf v)$ | patched-conic model değişimi |
| `soi_exit_count` | aynı olayın kaç kez olduğu | tamsayı | elipste birden çok geçiş olabilir |
| `escaped` (etiket) | $\varepsilon\ge0$ **ve** çarpışma yok | türetilmiş | kullanıcıya "kaçtı" |

Kurallar:
1. "Kaçtı" etiketi **enerji** koşuluna bağlanmalı; SOI çıkışı yalnızca model geçişi olarak loglanmalı [7].
2. SOI çıkışı **olay tespiti** ile yakalanmalı (kök bulma, adımı kesmek), yalnızca örnekleme ile
   "en yakın adım" yeterli değildir (`11`).
3. $\varepsilon$ işareti toleransla yorumlanmalı: $\lvert\varepsilon\rvert\lesssim10^{-12}\mu/r$ ⇒ "kritik"
   (parabol) kabul edilip ayrı etiketlenmeli; yuvarlama hatası sahte hiperbol/elips üretebilir.
4. Elipslerde SOI geçişi **çift olay** olarak raporlanmalı ($r_{\max}>r_{\rm SOI}$ ise giriş/çıkış çiftleri).

---

## 8. Kaçış için gereken $\Delta v$ ve yakıt (kısa; ayrıntı `09`)

### 8.1 LEO'dan kaçış: $(\sqrt2-1)v_c$

Dairesel yörüngede $v_c=\sqrt{\mu/r}$; kaçış için $v_{\rm esc}=\sqrt2 v_c$ ⇒

$$
\boxed{\;\Delta v_{\rm esc}=( \sqrt2-1)\,v_c\approx0.41421\,v_c\;}
$$

[1][12]. Sayısal: 200 km için $v_c=7.788$, $\Delta v=3.226$ km/s; 400 km için $v_c=7.673$, $\Delta v=3.178$ km/s
(hesaplandı; Wikipedia "$\approx3.2$ km/s" der [1]). Yüzeyden doğrudan kaçış ise 11.186 km/s — ama atmosfer ve
yerçekimi kaybı nedeniyle pratikte uygulanmaz; önce park yörüngesi kullanılır [1]. Yakıt kütlesi için
roket denklemi $\Delta v= v_e\ln(m_0/m_f)$ → `09`: $\Delta v$'deki her fazlalık kütle oranını **üstel**
biçimde büyütür; bu yüzden "0.4 km/s fazlalık $v_\infty=3$ km/s" kozmetik olarak ucuz görünse de kütle
oranı açısından bedava değildir.

### 8.2 "Kaçış süresi" ve "kaçtı" kriteri

- Enerji sonsuza kadar sabit kalır; ne parabol ne hiperbol "durur". "Kaçış süresi" olarak raporlanacak
  nicelik: **verilen bir $r_{\rm rep}$ yarıçapına varış süresi** ($t(r_{\rm rep})$), §5.4.
- Pratik kriterler: $r>k\,r_{\rm SOI}$ (ör. $k=10$: 34.8 gün, $v_\infty=3$ km/s); ya da "$t_{\rm rep}$ sonunda
  $r$ ve $v$" ; ya da görev bağlamında "$v_\infty$ ve SOI çıkışı".
- "Güneş etkisinden kurtulma" farklı bir sorudur: Dünya'dan $v_\infty=3$ km/s ile çıkan cisim **Güneş etrafında
  eliptik** kalır (Yer'in yörüngesinden çıkmak için $v_\infty\approx\ge12$ km/s, yani heliosentrik kaçış
  $42.1$ km/s için Yer'in 29.8 km/s'ine ek ~12.3 km/s — hesaplandı; Wikipedia tablosu "At Earth, Sun's
  gravity $v_e=42.1$" [1]). Bu, "gezegen SOI'sinden çıkmak" ile "yıldız SOI'sinden çıkmak"ın farklı olduğunu
  gösteren en net örnektir.

---

## 9. Örnek tablolar

### 9.1 Yüzey kaçış hızları (NASA $GM$, $R$ ile hesaplandı [23][24]; yayın değerleri [1])

| Cisim | $R$ (km) | $\mu$ (10³ km³/s²) | $v_{\rm esc}$ (km/s) | $v_c$ (km/s) | $g$ (m/s²) | Wikipedia [1] |
|---|---|---|---|---|---|---|
| Güneş | 695 700 | 1.327×10⁸ | 617.7 | 436.8 | 274.2 | 617.7 |
| Merkür | 2 439.7 | 22 031.9 | 4.250 | 3.005 | 3.70 | 4.25 |
| Venüs | 6 051.8 | 324 858.6 | 10.361 | 7.327 | 8.87 | 10.36 |
| **Dünya** | 6 371.0 | 398 600.4 | **11.186** | 7.910 | 9.82 | 11.186 |
| **Ay** | 1 737.4 | 4 902.8 | **2.376** | 1.680 | 1.62 | 2.38 |
| Mars | 3 389.5 | 42 828.4 | 5.027 | 3.555 | 3.73 | 5.03 |
| Ceres | 469.7 | 62.628 | 0.516 | 0.365 | 0.28 | 0.516 |
| Jüpiter | 71 492 (ekv.) | 1.267×10⁸ | 59.53 (R_eq) | 42.1 | 24.79 | 60.20 ($R_{\rm vol}$ ile) |
| Satürn | 58 232 | 3.793×10⁷ | 36.09 | 25.52 | 11.19 | 36.09 |
| Uranüs | 25 362 | 5.794×10⁶ | 21.375 | 15.12 | 9.01 | 21.38 |
| Neptün | 24 622 | 6.835×10⁶ | 23.563 | 16.66 | 11.27 | 23.56 |
| Plüton | 1 188.3 | 869.6 | 1.210 | 0.855 | 0.62 | 1.23 |

Bu not: $v_{\rm esc}/v_c=\sqrt2$ daima; Jüpiter farkı yalnızca yarıçap seçimidir (ekvator $R$ ile 59.53;
NASA'nın $R_{\rm vol}$ değeri ile 60.20). **Araçta $v_{\rm esc}$ daima kullanılan $R$ ile birlikte
raporlanmalı.**

### 9.2 "Ses hızı" ile kısa karşılaştırma (bilgi amaçlı, hesaplandı)

| Yer | $v_{\rm esc}$ (km/s) | Ortam ses hızı (m/s) | Oran |
|---|---|---|---|
| Dünya yüzeyi | 11.19 | 340 (N₂/O₂, 288 K) | Mach ≈ 33 |
| Mars yüzeyi | 5.03 | ~227 (CO₂, 210 K) | Mach ≈ 22 |
| Venüs yüzeyi | 10.36 | ~425 (CO₂, 737 K) | Mach ≈ 24 |
| Ay | 2.38 | ortam yok (vakum) | — |

Yorum: "kaçış hızı ses hızının ~20–35 katıdır" — yani atmosfer içinde doğrudan bu hıza ulaşmak akustik
olarak tekil (şok, ısınma) [1]. Not: bu tablo yalnızca ölçek sezgisi içindir; ses hızı sıcaklık/bileşime
bağlıdır.

---

## 10. Formül özet tablosu

| # | Nicelik | Formül | Not / kaynak |
|---|---|---|---|
| G1 | Kaçış hızı | $v_{\rm esc}(r)=\sqrt{2\mu/r}=\sqrt{2g(R)R^2/r}=\sqrt2\,v_c$ | [1][11][12] |
| G2 | Enerji kriteri | $\varepsilon=\tfrac12v^2-\mu/r\ge0$ | [1][9] |
| G3 | $v_\infty$ (enerjiden) | $v_\infty=\sqrt{2\varepsilon}=\sqrt{v_0^2-v_{\rm esc}^2(r_0)}$ | [1][2][13] |
| G4 | Enerji–$a$ | $\varepsilon=-\mu/(2a)$; hiperbolde $a<0$, $\varepsilon=\mu/(2\lvert a\rvert)$ | [2][9] |
| G5 | $v_\infty$–$a$ | $v_\infty=\sqrt{\mu/\lvert a\rvert}$, $C_3=v_\infty^2$ | [2][10] |
| G6 | $e$–$\varepsilon,h$ | $e^2=1+2\varepsilon h^2/\mu^2$ | [2][13] |
| G7 | Parabol | $e=1$, $a=\infty$, $p=2r_p=h^2/\mu$, $r_p=h^2/(2\mu)$ | [3] |
| G8 | Parabol hızı | $v=\sqrt{2\mu/r}$ | [3] |
| G9 | Hiperbol parametreleri | $r_p=\lvert a\rvert(e-1)$, $b=\lvert a\rvert\sqrt{e^2-1}=r_p\sqrt{(e+1)/(e-1)}$ | [2][13] |
| G10 | Çarpışma parametresi | $b=h/v_\infty$, $e^{2}=1+(b v_\infty^2/\mu)^2$ | [2][13][21] |
| G11 | $e$–$r_p,v_\infty$ | $e=1+r_pv_\infty^2/\mu$ | [2] |
| G12 | Asimptot | $\nu_\infty=\arccos(-1/e)$ | [2][13][17] |
| G13 | Sapma açısı | $\delta=2\arcsin(1/e)=2\arctan(\mu/(b v_\infty^2))$, $\tan\frac\delta2=\frac{\mu}{bv_\infty^2}$ | [2][20] |
| G14 | $r_p$–$b$ | $r_p=\frac{\mu}{v_\infty^2}\big(\sqrt{1+(b v_\infty^2/\mu)^2}-1\big)$ | [2] |
| G15 | Etki kesiti | $b^2=r_p^2\big(1+\frac{2\mu}{r_pv_\infty^2}\big)$, $\sigma=\pi b^2$ | [2][8] |
| G16 | Odaklama | $\sigma=\pi r_p^2(1+v_{\rm esc}^2(r_p)/v_\infty^2)$ | [8] |
| G17 | Sapan $\Delta v$ | $\Delta v_{\rm GA}=2v_\infty\sin(\delta/2)$ | [17][21] |
| G18 | Hiperbolik Kepler | $M_h=e\sinh H-H=\sqrt{\mu/\lvert a\rvert^3}(t-t_p)$ | [2][15] |
| G19 | İlişki | $r=\lvert a\rvert(e\cosh H-1)$; $\tan\frac\nu2=\sqrt{\frac{e+1}{e-1}}\tanh\frac H2$ | [2][13] |
| G20 | Barker | $t-t_p=\tfrac12\sqrt{p^3/\mu}(D+\tfrac13D^3)$, $D=\tan(\nu/2)$, $p=2r_p$ | [3] |
| G21 | Hill | $r_{\rm H}=A(m/3M)^{1/3}$ | [6] |
| G22 | Laplace SOI | $r_{\rm SOI}=A(m/M)^{2/5}$ | [5][14][16][17] |
| G23 | Asferik SOI | $r_{\rm SOI}(\theta)\propto(1+3\cos^2\theta)^{-1/10}$; ortalama 0.9431 | [5][16] |
| G24 | LEO kaçış $\Delta v$ | $\Delta v=(\sqrt2-1)v_c$ | [1][12] |
| G25 | Radyal parabol/hiperbol | $r=(9\mu t^2/2)^{1/3}$; $t(x)$ radyal Kepler [4] | [3][4] |
| G26 | Dönmede etkin | $v_{\rm rel}=\sqrt{2\mu/R}-\omega R\cos\varphi$ | [1]; `06` |

---

## 11. Python notları

### 11.1 Genel ilkeler

1. **Birim tutarlılığı:** $\mu$ [km³/s²] + $r$ [km] + $v$ [km/s] (Curtis/Vallado tarzı) yörünge işleri için
   pratiktir; her çıktıya birim etiketi koyun.
2. **Sınıflandırma enerjiyle:** $\varepsilon$ (veya $a$) ile; $e$'yi yalnız $h\ne0$ için kullan (§2.3).
3. **$a$ patlaması:** $\lvert\varepsilon\rvert\approx0$'da $a=-\mu/(2\varepsilon)$ ıraksar; $1/a=-2\varepsilon/\mu$
   ve $p=h^2/\mu$ daha kararlıdır; $e$'yi $e^2=1+2\varepsilon h^2/\mu^2$'den hesaplarken $\varepsilon\approx0$
   ve $h$ küçükse kayıp olur (e≈1): bu durumda $\lvert\mathbf e\rvert$ vektörü daha güvenli (`02`, `03`).
4. **Radial**: $\lvert h\rvert<10^{-12}rv$ ⇒ $e=1$ (dejenere), $p=0$, $r_p=0$; buna göre ayrı işlem yapın.
5. **$\operatorname{arcosh}$** argümanı yuvarlama yüzünden $<1$ olabilir: `np.arccosh(max(1.0, x))`.
6. **Hiperbolik Kepler:** $e\sinh H-H=M_h$ tek kök; Newton derivative $e\cosh H-1$ pozitif; başlangıç
   $H_0=\operatorname{arsinh}(M_h/e)$. Büyük $\lvert M_h\rvert$ ($>10^3$) için $\sinh$ taşmasına dikkat:
   $\lvert H\rvert>700$'de `float64` taşar; $H$ yerine $e^{H}$ ölçekli yazım veya log-form kullanın.
7. **Olay tespiti:** SOI geçişi `g(y)=‖r‖−r_SOI` olay fonksiyonu ile kök bulma (adım kesme) `11`'deki
   gibi; giriş/çıkış işaretine bakılır. $n$ turda birden çok geçiş olabilir.
8. **Doğrulama:** (i) $v^2\stackrel{?}{=}v_{\rm esc}^2+v_\infty^2$; (ii) $r_p\stackrel{?}{=}|a|(e-1)$;
   (iii) $b^2\stackrel{?}{=}r_p^2(1+2\mu/(r_pv_\infty^2))$; (iv) $\delta=2\arcsin(1/e)$ ile
   $2\arctan(\mu/(bv_\infty^2))$ aynı olmalı; (v) $t(r)$ ile RK4 entegrasyonu aynı sure vermeli.

### 11.2 Test edilmiş kod (bu notta çalıştırıldı, 2026-12-27)

```python
import numpy as np

def classify(mu, r, v, tol=1e-12):
    """2B/3B durum vektoru -> eps, h, e, tur, a, p, rp, v_inf.
    Tur karari ENERJI (eps) ile verilir; e tek basina yetmez (radyal)."""
    r = np.r_[np.asarray(r, float).ravel(), 0.0, 0.0][:3]
    v = np.r_[np.asarray(v, float).ravel(), 0.0, 0.0][:3]
    R, V = np.linalg.norm(r), np.linalg.norm(v)
    h = np.linalg.norm(np.cross(r, v))
    eps = 0.5 * V**2 - mu / R
    radyal = h < tol * R * V
    e = 1.0 if radyal else np.sqrt(max(0.0, 1.0 + 2 * eps * h**2 / mu**2))
    en = eps * R / mu                       # boyutsuz: eps/(mu/R)
    if en < -tol:      tur = "radyal-elips" if radyal else "elips"
    elif en <= tol:    tur = "radyal-parabol" if radyal else "parabol"
    else:              tur = "radyal-hiperbol" if radyal else "hiperbol"
    a = np.inf if abs(en) <= tol else -mu / (2 * eps)   # elipste >0, hiperbolde <0
    p = h**2 / mu
    rp = 0.0 if radyal else p / (1 + e)     # hiperbolde de rp = p/(1+e) gecerli
    v_inf = np.sqrt(2 * eps) if eps > 0 else 0.0
    return dict(tur=tur, eps=eps, h=h, e=e, a=a, p=p, rp=rp, v_inf=v_inf)

def v_esc(mu, r):         return np.sqrt(2 * mu / r)
def soi_laplace(a, m, M): return a * (m / M)**0.4
def hill(a, m, M):        return a * (m / (3 * M))**(1.0 / 3.0)

def hyp_anomaly(Mh, e, tol=1e-14, itmax=60):
    """e*sinh(H) - H = Mh  (monoton; tek kok; Newton)."""
    H = np.arcsinh(np.asarray(Mh, float) / e)
    for _ in range(itmax):
        d = -(e * np.sinh(H) - H - Mh) / (e * np.cosh(H) - 1.0)
        H = H + d
        if np.all(np.abs(d) <= tol * (1 + np.abs(H))):
            break
    return H

def hyp_time(mu, rp, v_inf, r):
    """Hiperbol: periapsisten r'ye (r>=rp) sure. |a|=mu/v_inf^2, e=1+rp v_inf^2/mu."""
    a_abs = mu / v_inf**2
    e = 1 + rp * v_inf**2 / mu
    H = np.arccosh(max(1.0, (r / a_abs + 1) / e))
    return np.sqrt(a_abs**3 / mu) * (e * np.sinh(H) - H)

def bark_time(mu, rp, r):
    """Parabol (p=2*rp): Barker; periapsisten r'ye sure."""
    p = 2 * rp
    nu = np.arccos(np.clip(p / r - 1, -1, 1)); D = np.tan(nu / 2)
    return 0.5 * np.sqrt(p**3 / mu) * (D + D**3 / 3)

def soi_event(t, y, soi):
    """RK4/dop853 olay fonksiyonu: g=0 -> SOI gecisi. g=|r|-r_SOI; g<'den '>' gecis = cikis."""
    return np.linalg.norm(y[:3]) - soi
```

Test çıktısı (Dünya, $\mu=398600.4418$, $r_0=6771$ km, teğetsel):

```
v_esc(400 km) = 10.850693
0.999  elips   e=0.99600 a= 1693596.8  v_inf=0
1.000  parabol e=1.00000 a=     inf   v_inf=0     t_SOI=7.765 gun (Barker)
1.001  hiperbol e=1.00400 a=-1691904.0 v_inf=0.485 t_SOI=7.204 gun
1.010  hiperbol e=1.04020 a= -168432.8 v_inf=1.538 t_SOI=4.926 gun
1.200  hiperbol e=1.88000 a=   -7694.3 v_inf=7.198 t_SOI=1.439 gun
SOI Dunya=924416 km | Hill Dunya=1496251 km | SOI Ay=66184 km
radyal (h=0): e=1.0 ama eps>0 -> "radyal-hiperbol"  (dogru siniflandirma)
hyp_anomaly([0.5,10,1e4], e=1.153) -> [1.1617, 3.1274, 9.7621]  => e*sinhH-H = [0.5, 10.0, 1e4] OK
```

### 11.3 Sık yapılan hatalar

- $e=1$ görüp "parabol" demek: $h=0$ ise radyal elips/hiperbol de $e=1$'dir [4].
- $a$'yı her yerde pozitif yazmak (Weber'in $a>0$ konvansiyonu) ve vis-viva'da işareti karıştırmak:
  $\mu(2/r-1/a)$'da $a<0$ ise $-1/a=+1/|a|$ [2][13].
- $\nu_\infty=\arccos(1/e)$ (işaret hatası): doğrusu $\arccos(-1/e)$; $e=\sqrt2$'de 90° kontrolü yapılmalı.
- $\delta$'yı dış (180°) açı sanmak: $\delta=2\nu_\infty-\pi$; $\delta=2\arcsin(1/e)$ [2].
- $b$'yi "periapsis" sanmak: $b$ çarpışma parametresidir (sonsuzdaki miss), $r_p\le b$'dir; $b=r_p$ yalnız
  $v_\infty\to\infty$ limitinde.
- SOI'yi "gezegen çekiminin üstün olduğu yer" sanmak: SOI'de gezegen çekimi yıldızınkinden küçüktür; SOI
  *göreli pertürbasyon* dengesidir [16].
- "SOI geçildi ⇒ kaçtı" saymak: $\varepsilon<0$ bir elips SOI'yi çok kez geçebilir (§7.3).
- "Sonsuza kaçış süresi"ni sonlu sanmak: $t(r\to\infty)\to\infty$; raporlanacak şey $t(r_{\rm rep})$'dir (§5.4).
- $\lvert w\rvert$ veya $v_\infty$'de $\varepsilon\le0$ iken karekök: `np.sqrt(max(0,2*eps))`.

---

## 12. Doğrulama kontrol listesi (bu not için)

- [x] $v_{\rm esc}(R_\oplus)=11.186$ km/s, $\sqrt{2}\,v_c$ ile ve NASA değeriyle birebir [1][24].
- [x] $\Delta v_{\rm LEO}=( \sqrt2-1)v_c$: 200 km 3.226, 400 km 3.178 km/s (hesaplandı) [1][12].
- [x] Hiperbol örneği ($v_\infty=3$, $r_p=6778$): $a=-44\,289$ km, $e=1.1530$,
  $\delta=120.29^\circ$, $\nu_\infty=150.14^\circ$, $b=25\,423$ km, $v_p=11.252$ km/s.
- [x] $\delta$ iki formülle aynı: $2\arcsin(1/e)$ ve $2\arctan(\mu/(bv_\infty^2))$ (fark $<10^{-13}$ rad).
- [x] $b_{\min}$ (Dünya, 12.5 km/s) $=8\,550$ km $=1.342R_\oplus$ — Wikipedia "%34" ile uyumlu [2].
- [x] $b^2=r_p^2(1+2\mu/(r_p v_\infty^2))$ cebiri: $v_\infty=5$, $b=15\,612$ ⇒ $r_p=6\,370.7$ km ($\approx R$) ✓.
- [x] SOI/Hill: Dünya 924 416 / 1 496 251 km (yayın 924 216 [17], 1.471–1.497×10⁶ [6][16]).
- [x] Ay SOI 66 184 km (yayın 66 171–66 200 [16][17]); NASA Artemis 66 099 km [22].
- [x] Hiperbolik Kepler Newton yakınsaması: $e\sinh H-H$ geri konduğunda $M_h$ birebir.
- [x] Barker: parabol $t_{\rm SOI}=7.7648$ gün; hiperbolde $v_\infty=0.001$ km/s ⇒ 7.76483 (süreklilik) ✓.
- [x] Radyal parabol $\to$ 1 AU 43 yıl, $v_\infty=3$ km/s $\to$ 1.6 yıl (hesaplandı; asimptotik formüllerle).
- [ ] (Sonraki notlar) RK4/dop853'te $\varepsilon,h$ korunumu ve SOI olay kökü → `11`; dönen gezegende tam
      düzenleme → `06`; $\Delta v$/kütle oranı → `09`.

---

## 13. Kaynaklar

> Erişim tarihi: **2026-12-27**. Numaralar metindeki `[n]` atıflarıyla birebir eşleşir.
> Bu oturumda SearXNG arama motorları (duckduckgo/google cse) zaman aşımına düştü; aramalar yedek
> websearch ile, sayfa okumaları `web_url_read` (Wikipedia `action=raw` dahil) ile yapıldı.

**Ansiklopedi (tali kaynak; formül ve tablo doğrulaması)**

1. Wikipedia — *Escape velocity* (formül, dönmeden kaçış, LEO, kaçış hızı tablosu). https://en.wikipedia.org/wiki/Escape_velocity
2. Wikipedia — *Hyperbolic trajectory* (parametre tablosu, $v_\infty$, $b$, $r_p$, asimptot, sapma, çarpışma örneği). https://en.wikipedia.org/wiki/Hyperbolic_trajectory
3. Wikipedia — *Parabolic trajectory* ($p=2r_p$, Barker, radyal parabol). https://en.wikipedia.org/wiki/Parabolic_trajectory
4. Wikipedia — *Radial trajectory* (radyal sınıflandırma, $e=1$ dejenere, radyal Kepler formülleri). https://en.wikipedia.org/wiki/Radial_trajectory
5. Wikipedia — *Sphere of influence (astrodynamics)* (Laplace $2/5$, tablo, asferik düzeltme, türetme). https://en.wikipedia.org/wiki/Sphere_of_influence_(astrodynamics)
6. Wikipedia — *Hill sphere* ($1/3$, türetme, dışmerkezlik, Güneş sistemi tablosu). https://en.wikipedia.org/wiki/Hill_sphere
7. Wikipedia — *Patched conic approximation* (tanım, süreklilik, $v_{\rm helio}=v_{\rm planet}+v_\infty$). https://en.wikipedia.org/wiki/Patched_conic_approximation
8. Wikipedia — *Gravitational focusing* ($\Delta^2/r_{\min}^2=2GM/(r_{\min}v^2)+1$, odaklama faktörü). https://en.wikipedia.org/wiki/Gravitational_focusing
9. Wikipedia — *Specific orbital energy* ($\varepsilon=-\mu/2a$, $2\varepsilon=v_\infty^2$). https://en.wikipedia.org/wiki/Specific_orbital_energy
10. Wikipedia — *Characteristic energy* ($C_3=\mu/|a|=v_\infty^2$). https://en.wikipedia.org/wiki/Characteristic_energy

**Açık ders notları / ders kitapları (doğrudan okundu)**

11. OpenStax, *University Physics Volume 1*, §13.3 — Gravitational Potential Energy and Total Energy ($v_{\rm esc}=\sqrt{2GM/R}$ türetmesi). https://openstax.org/books/university-physics-volume-1/pages/13-3-gravitational-potential-energy-and-total-energy
12. OpenStax, *University Physics Volume 1*, §13.4 — Satellite Orbits and Energy. https://openstax.org/books/university-physics-volume-1/pages/13-4-satellite-orbits-and-energy
13. B. Weber, *Orbital Mechanics & Astrodynamics* — Hyperbolic Trajectories ($e>1$): $\nu_\infty$, $\delta=2\sin^{-1}(1/e)$, $v_\infty=\sqrt{\mu/a}$, $v^2=v_{\rm esc}^2+v_\infty^2$, $C_3$. https://orbital-mechanics.space/the-orbit-equation/hyperbolic-trajectories/
14. B. Weber — Sphere of Influence ($r_{\rm SOI}=R(m_p/m_s)^{2/5}$ türetmesi). https://orbital-mechanics.space/interplanetary-maneuvers/sphere-of-influence/
15. MIT OpenCourseWare 16.346 Astrodynamics (R. Battin), Lecture 11 — *Hyperbolic Orbits* (PDF: $N=e\sinh H-H$, Lagrange denklemleri, $v_\infty$). https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/57c2248dc97c932cdb59def26cfd25c2_lec_11.pdf
16. D. Ghate, *Patched Conics* (ders slaytları, PDF): Laplace ölçütü türetmesi, "sınır bir konvansiyon", Dünya $r_{\rm SOI}=9.25\times10^5$ vs $r_{\rm H}=1.497\times10^6$ km, sayısal tablo (Ay 66 200 km). https://devendra-ghate.github.io/courses/sfm/sfm-slides/patched-conics.pdf
17. G. Tommei, S. Marò — *Lecture Notes of Space Mechanics* (University of Pisa, 2018–19): patched conic, SOI türetmesi, Dünya 924 216 km, Ay 66 171 km, Barker denklemi, sapan. https://people.unipi.it/tommei/wp-content/uploads/sites/124/2019/04/spacemechanics.pdf

**Araştırma makaleleri (arXiv) ve diğer açık kaynaklar**

18. D. Souami, J. Cresson, C. Biernacki, F. Pierret, "On the local and global properties of gravitational spheres of influence", MNRAS 496 (2020) 4287 — arXiv:2005.13059 ($R_{\rm Laplace}$, $R_{\rm Hill}$, Chebotarev küresi ayrımı). https://arxiv.org/abs/2005.13059
19. I. Cavallari, C. Grassi, G. F. Gronchi, G. Baù, G. B. Valsecchi, "A dynamical definition of the sphere of influence of the Earth", Commun. Nonlinear Sci. Numer. Simul. 119 (2023) 107091 — arXiv:2205.09340 (Jacobi sabitine bağlı dinamik SOI). https://arxiv.org/abs/2205.09340
20. Physics LibreTexts, *Graduate Classical Mechanics* (Fowler), §16.5 — Vectorial Derivation of the Scattering Angle ($\chi=2\arctan(k/(mbv_\infty^2))$). https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Graduate_Classical_Mechanics_(Fowler)/16%3A_Elastic_Scattering/16.05%3A_Vectorial_Derivation_of_the_Scattering_Angle
21. University of Cambridge, *Handout 11: Gravitational slingshot* (PDF): $d=l/\sqrt{e^2-1}$, $l=v_\infty^2d^2/GM$, sapan. https://www.inference.org.uk/teaching/dynamics/tex/slingshot.pdf

**NASA / resmî**

22. NASA Blogs, *Artemis I — Flight Day Eight: Orion Exits the Lunar Sphere Of Influence*, 23 Kasım 2022 (lunar altitude 39 993 mi = 64 362 km). https://blogs.nasa.gov/artemis/2022/11/23/artemis-i-flight-day-eight-orion-exits-the-lunar-sphere-of-influence
23. NASA NSSDC — *Planetary Fact Sheet* (yarı-büyük eksen, kütle, $GM$, $R$). https://nssdc.gsfc.nasa.gov/planetary/factsheet/
24. NASA NSSDC — *Earth Fact Sheet* ($v_{\rm esc}=11.186$ km/s, $R$, $GM$). https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html

**Kitap (bu notta doğrudan okunmadı; ileri okuma)**

25. G. Colasurdo, G. Avanzini, *Astrodynamics* (Sapienza Università di Roma) — Böl. 6 "Lunar trajectories", Table 6.1 Laplace SOI tablosu. http://dima.dima.uniroma1.it:8080/users/lss_mo/MATERIALE/AvanziniColasurdoAstrodynamics.pdf — **not: tam metin bu oturumda açılamadı (zaman aşımı); yalnız arama özetindeki tablo değerleri ikincil olarak görüldü, bu notta [16][17] ile doğrulandı.**
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, Elsevier/Butterworth-Heinemann, 2019 (hiperbol, patched conic, SOI).
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, Microcosm Press, 2013 (hiperbol, $v_\infty$, b-plane).
- R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, Dover, 1971 (§5.3 Hill/Laplace, §5.4 patched conic, s. 333–334 SOI).
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, Cambridge University Press, 1999 (Hill, Roche, üç-cisim).
- R. H. Battin, *An Introduction to the Mathematics and Methods of Astrodynamics*, AIAA, 1999 (16.346 ders kitabı; §11).

> **Not:** Kitaplardaki denklem numaraları baskıya göre değişir. Bu notta her sayısal iddia ya bir URL ile
> desteklenmiş ya da "hesaplandı" etiketiyle bu oturumda Python ile üretilmiştir (float64; $G$ gerekmedi,
> NASA $GM$ ve $R$'leri kullanıldı). Korsan arşiv kullanılmadı; erişilemeyen tek kaynak [25] idi ve
> değerleri bağımsız olarak doğrulandı.
