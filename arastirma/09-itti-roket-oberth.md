---
title: "09 — İtki Modelleri: İmpuls, Sürekli İtki, Tsiolkovsky Denklemi, Yerçekimi Kaybı ve Oberth Etkisi"
date: 2026-12-27
tags: [arastirma, orbita, impuls, tsiolkovsky, roket-denkligi, surekli-itki, yercekimi-kaybi, steering-loss, oberth, dusuk-itki, iyon-itici]
status: tamam
kaynak_tarama: "SearXNG motorları (ddg/google) zaman aşımına düştü; yedek websearch + doğrudan sayfa/PDF okuma (OpenStax, NASA, MIT OCW, Stanford, arXiv, üniversite ders notları), 2026-12-27"
---

# 09 — İtki Modelleri: İmpuls, Sürekli İtki, Tsiolkovsky Denklemi, Yerçekimi Kaybı ve Oberth Etkisi

> **Kapsam.** Bu not projedeki iki itki modunu fiziğiyle kuruyor: (a) **impuls (ani) itki** — konum sabit,
> hız vektörü $\mathbf v\mapsto\mathbf v+\Delta\mathbf v$ atlar, sonrası serbest Kepler uçuşu; (b) **sürekli itki**
> (sabit itki ya da sabit ivme) — kütle $\dot m=-F/v_e$ ile azalır, yakıt bitince ($m=m_{\rm dry}$) serbest uçuşa
> geçilir. İçerik: roket denkleminin momentum korunumundan türetimi, $\Delta v=v_e\ln(m_0/m_1)=I_{sp}g_0\ln(m_0/m_1)$,
> efektif egzoz hızı ve $I_{sp}$ örnekleri, sürekli itki hareket denklemi
> $\ddot{\mathbf r}=-\mu\mathbf r/r^3+(F/m)\mathbf u+\mathbf a_D$, $T/W=F/(mg)$, sabit itki/sabit ivme entegrasyonu,
> yerçekimi kaybı $\int g\sin\gamma\,dt$ ve yönlendirme kaybı, Goddard problemi, Oberth etkisi
> $\Delta\varepsilon=\mathbf v\cdot\Delta\mathbf v+\tfrac12|\Delta\mathbf v|^2$, dairesel yörüngeden kaçış
> $\Delta v=(\sqrt2-1)v_c$, iki-impulslu Oberth manevrası, Hohmann-ile-kaçış, düşük itkili spiral kaçış
> ($\Delta v\to v_c$), sonlu yanma ve impuls limiti, sayısal örnekler, Python notları.
> **Proje bağlamı:** gezegen etrafında yatay/eğik fırlatılan cisim; saf 2-cisim Newton modeli + opsiyonel dönme,
> basıklık $J_2$ (07), atmosfer/sürükleme (08), çarpışma/sekme (10), sayısal yöntemler (11).
>
> **Sembol uyarısı.** $\mu\equiv G(m_1+m_2)$ **yerçekimi parametresi**dir; $\varepsilon=\tfrac12v^2-\mu/r$ **özgül
> mekanik enerji**dir (birim kütle başına, km²/s²). $\mathbf h=\mathbf r\times\mathbf v$ özgül açısal momenttir.
> Bu notta $v_e$ **efektif egzoz hızı**dır (km/s), $u$ gerçek (jet) egzoz hızıdır; $g_0=9.80665$ m/s² yalnızca
> $I_{sp}\leftrightarrow v_e$ birim dönüşümünde kullanılan **tanımlı standart** değerdir, yerel yerçekimi değildir [19].
> "İtki" (thrust) $F$ ile "impuls" (ani momentum değişimi, dürtü) karıştırılmamalıdır; ikisi ayrı büyüklüklerdir.
>
> **Erişim tarihi:** 2026-12-27. Tüm URL'ler bu tarihte okundu; atıflar `[n]` son bölümdeki numaralarla birebir eşleşir.
> **İlgili notlar:** `03-kepler-elemanlari-zaman.md` (Kepler, elemanlar), `04-firlatma-newton-topu.md` (fırlatma =
> tek impuls özel hali), `05-kacis-hiperbolik-soi.md` (kaçış, $v_\infty$, SOI), `06-donen-gezegen-cerceve.md` (dönen
> gezegen, dönen çerçeve), `08-atmosfer-suruklenme.md` (sürükleme), `10-carpisma-sekme.md`, `11-sayisal-yontemler-dogrulama.md`,
> `15-ileri-konular-iki-cisim-otesi.md` (düşük itki, Hohmann, bi-elliptik, yerçekimi yardımı).

---

## 0. Semboller ve birimler

| Sembol | Anlam | Birim (SI / pratik) |
|---|---|---|
| $\mu$ | Yerçekimi parametresi $G(m_1+m_2)$ | m³/s² / km³/s² |
| $\mathbf r,\ \mathbf v$ | Konum, hız (inertial çerçeve) | m, m/s / km, km/s |
| $r,\ v$ | Büyüklükler; $r=\lvert\mathbf r\rvert$, $v=\lvert\mathbf v\rvert$ | m / km; m/s / km/s |
| $\varepsilon=\tfrac12v^2-\mu/r$ | Özgül mekanik enerji | m²/s² / km²/s² |
| $\Delta\varepsilon$ | İmpulsun özgül enerjiye katkısı | m²/s² / km²/s² |
| $\mathbf h=\mathbf r\times\mathbf v$ | Özgül açısal momentum | m²/s / km²/s² |
| $a,\ e,\ r_p,\ r_a$ | Yarı-büyük eksen, dışmerkezlik, periapsis, apoapsis | m / km; — |
| $m$ | Anlık toplam kütle (kuru + yakıt) | kg |
| $m_0,\ m_1\equiv m_f$ | Başlangıç (ıslak) ve yanma sonu (kuru) kütle | kg |
| $m_{\rm dry},\ m_p$ | Kuru kütle; yakıt kütlesi $m_p=m_0-m_1$ | kg |
| $\dot m$ | Yakıt kütle akış hızı (pozitif) | kg/s |
| $F$ | İtki (thrust) kuvveti | N = kg·m/s² |
| $u,\ v_e$ | Gerçek jet egzoz hızı; **efektif** egzoz hızı | m/s / km/s |
| $I_{sp}$ | Özgül impuls (saniye) | s |
| $g_0$ | Standart yerçekimi (tanımlı) | 9.80665 m/s² |
| $g(r)$ | Yerel yerçekimi ivmesi $\mu/r^2$ | m/s² |
| $\mathbf u$ | İtki birim vektörü (itki yönü) | — |
| $a_T=F/m$ | İtki ivmesi | m/s² |
| $\mathbf a_D$ | Sürükleme ivmesi (08) | m/s² |
| $\alpha$ | İtki ile hız arasındaki açı | rad |
| $\gamma$ | Uçuş yolu açısı (yerel yataydan yukarı) | rad |
| $T/W$ | İtki/ağırlık oranı $F/(mg)$ | — |
| $w\equiv v_\infty/v_c$ | Boyutsuz hiperbolik artık hız (Oberth bölümü) | — |

**Varsayımlar.** (i) Merkezî gezegen küresel ve sabit; (ii) çerçeve inertial (dönen gezegen etkisi ayrı notta 06);
(iii) atmosfer varsayılan kapalı, açılırsa $\mathbf a_D$ eklenir; (iv) itki ideal: $v_e$ sabit, yakıt dışında kütle
atılmaz; (v) görelilik, $J_2$, üçüncü cisim, güneş basıncı yok; (vi) iki mod: impuls (anlık) ve sürekli itki.
Gerçek motorda $v_e$ atmosfer basıncına göre değişir (deniz seviyesi/vakum $I_{sp}$ farkı) [3]; bu notta sabit alınır,
gerekirse $\int v_e(t)(-dm/m)$ ile genelleştirilir.

---

## 1. Kısa özet (proje için çıkarımlar)

1. **İmpuls:** $\mathbf r^+=\mathbf r^-$, $\mathbf v^+=\mathbf v^-+\Delta\mathbf v$; konum değişmez, yörünge anında
   değişir [12][13]. Geçerlilik koşulu yanma süresinin yörünge periyodundan çok küçük olmasıdır: $t_b\ll T_{\rm orb}$ [15];
   kimyasal üst kademe yanmaları tipik olarak 0.5–10 dakikadır [4], LEO periyodu ~92.5 dakikadır.
2. İmpulsun özgül enerjiye katkısı $\Delta\varepsilon=\mathbf v^-\cdot\Delta\mathbf v+\tfrac12|\Delta\mathbf v|^2$;
   teğetsel prograde impuls için $\Delta\varepsilon=v\Delta v+\tfrac12\Delta v^2$, radyal impuls için (dairesel
   yörüngede) yalnızca $\tfrac12\Delta v^2$ [13][12][22]. Aynı büyüklükteki $\Delta v$, hızın büyük olduğu yerde
   çok daha fazla enerji kazandırır: **Oberth etkisi**.
3. **Tsiolkovsky:** $\Delta v_{\rm thrust}=v_e\ln(m_0/m_1)=I_{sp}g_0\ln(m_0/m_1)$, $m_0/m_1=e^{\Delta v/v_e}$,
   $m_p=m_0(1-e^{-\Delta v/v_e})$ [1][2][21]. Bu $\Delta v$ *itkinin sağladığı* hız değişimidir; dış kuvvetler
   (yerçekimi, sürükleme) varsa cismin gerçek hız değişimi farklıdır.
4. İtki ve akış: $F=\dot m v_e$, $\dot m=F/v_e$; $I_{sp}=v_e/g_0=F/(\dot m g_0)$ [3]. Değerler: kimyasal ~300–400 s
   (H₂/O₂ üst sınıfı ~450 s; RS-25 vakum 452.3 s) [27][29]; iyon iticiler 2500–4000 s, Hall 1500–3000 s [28].
5. Yerçekimi varsa $v(t)=v_e\ln(m_0/m(t))-\int_0^t g\,\sin\gamma\,dt'$; dikey atışta $\gamma=90^\circ$ ve
   $\Delta v_{\rm grav}=\int g\,dt\approx g t_b$ [1][4][7]. Sabit $g$'de dikey atış: $v_f=v_e\ln(m_0/m_1)-g t_b$ [4].
6. **Düşük $T/W$ pahalıdır:** $T/W\to1^+$ ise yanma süresi ve $\int g\,dt$ büyür; $F\to\infty$ ($t_b\to0$) limiti impuls
   modelidir [9][4]. Sayısal örnek (§9.1): $v_e=3$ km/s, $\Delta v_{\rm id}=3$ km/s dikey atışta $T/W=1.2$ için
   $t_b=161$ s, yerçekimi kaybı 1.58 km/s, net hız yalnızca 1.42 km/s; $T/W=10$ için kayıp 0.19 km/s.
7. Sürekli itki: $\ddot{\mathbf r}=-\mu\mathbf r/r^3+(F/m)\mathbf u+\mathbf a_D$, $\dot m=-F/v_e$; sabit itkide
   $m(t)=m_0-Ft/v_e$ (doğrusal), sabit ivmede $m(t)=m_0e^{-at/v_e}$ (üstel), $F(t)=m(t)a$ [9]. İkisinde de aynı
   $\Delta v$ için aynı yakıt kütlesi gider; fark yanma süresi ve yerçekimi kaybıdır.
8. Dairesel yörüngeden teğetsel tek impulsla kaçış: $\Delta v=(\sqrt2-1)v_c=0.4142\,v_c$ [13][10].
   $v_c=7.9$ km/s → **3.27 km/s**; 400 km'de ($v_c=7.6686$) → **3.176 km/s**; 200 km'de → **3.224 km/s** (bu notta hesaplandı).
   Ay'da 100 km dairesel yörüngeden → **0.677 km/s**; Ay yüzeyinden durgunluktan kaçış 2.38 km/s [20].
9. **Oberth iki-impuls manevrası** (önce geriye yakıp düşme, sonra periapsiste prograde yakma) yalnızca yüksek
   $v_\infty$ hedeflerinde tek impulsu yener; geçiş $v_\infty=v_{\rm esc}=\sqrt2\,v_c$, $\Delta v=v_c$ noktasındadır [11][15].
   "Sadece kaçmak" ($v_\infty=0$) için en ucuz yol dairesel yörüngede tek prograde impulsdur (her noktası periapsis).
10. **Hohmann ile kaçış:** önce $r_1\to r_2$ Hohmann, sonra $r_2$'de kaçış impulsu, doğrudan kaçıştan **daha pahalıdır**
    (ör. $r_2/r_1=2$: 0.4476 $v_{c1}$ vs 0.4142 $v_{c1}$; +%8.1); $r_2\to\infty$ limitinde eşitliğe döner. Asıl
    Hohmann hedefi $r_2=\infty$ alınırsa ikinci impuls sıfırdır: tek periapsis impulsu.
11. **Düşük itkili spiral:** yörünge hemen hemen dairesel kalacak şekilde sürekli teğetsel itkide
    $\Delta v\approx v_c$ (quasi-circular limit); impulsa göre oran $1/(\sqrt2-1)=\sqrt2+1=2.414$ [6]. Sabit ivme $a$ ile
    $t_{\rm esc}\approx v_c/a$; sonlu itkide sayısal olarak $\Delta v_{\rm esc}/v_c$ 1'e alttan yaklaşır
    (MIT tablosu: $\epsilon=10^{-2}$'de 0.7615, $10^{-5}$'te 0.9575) [6]. LEO 400 km'den 0.1 N, 1000 kg, $I_{sp}=3000$ s
    iyon iticiyle tam sayısal: $\Delta v\approx7.31$ km/s, süre **2.05 yıl**, yakıt **220 kg** (impulsla 3.18 km/s, 102 kg).
12. **Enerji kriteri:** kaçış $\varepsilon\ge0$; sürekli itkide $\dot\varepsilon=\mathbf v\cdot(\mathbf a_T+\mathbf a_D)$
    (yerçekimi terimi enerjide tamamen yok olur), $\dot h=\mathbf r\times(\mathbf a_T+\mathbf a_D)$ [22].
    Entegratörde olaylar: $m=m_{\rm dry}$ (itki kapanır, serbest uçuş), $\varepsilon=0$ (kaçış eşiği), $r=R$ (çarpışma, 10),
    SOI çıkışı (05). "İtki $\Delta v$" ile "gerçek hız değişimi" arayüzde ayrı gösterilmelidir.

---

## 2. İmpuls (ani) itki modeli

### 2.1 Tanım ve geçerlilik

Bir **impuls**, çok kısa bir sürede uygulanan sonlu momentum değişimi olarak modellenir. Matematiksel olarak
$t_0$ anında

$$
\mathbf r^+=\mathbf r^-, \qquad \mathbf v^+=\mathbf v^-+\Delta\mathbf v, \qquad
\Delta\mathbf v=\int_{t_0^-}^{t_0^+}\dot{\mathbf v}\,dt ,
$$

ve kütle impulsu anlık değişmez; yakıt tüketimi roket denklemiyle ayrıca hesaba katılır. Konum süreksizlik
göstermez; iki Kepler yörüngesi aynı $\mathbf r$ noktasında kesişir [12][13].

**Geçerlilik.** Gerçek yanma sonlu sürer. Blanco ve Mungan "impulslar yörünge periyodundan çok daha kısa sürelidir"
varsayar [15]; MIT 16.512 ders notu tipik yanma süresini "1 dakikanın altından ~10 dakikaya" verir ve
$t_b$ küçüldükçe yerçekimi kaybının küçüldüğünü gösterir [4]. Confraria yüksek itkili manevraları "birkaç dakika"
olarak tanımlar ve impuls yaklaşımının hatasını değerlendirir [14]. Bu nedenle:

- $t_b/T_{\rm orb}\lesssim 0.05$ ise impuls yaklaşımı iyi (LEO'da 92.5 dk periyoda karşı 4–5 dk yanma);
- $t_b/T_{\rm orb}\gtrsim 0.1$ ise yerçekimi/yönlendirme kaybı ve yörüngenin yanma sırasında değişmesi önemlidir
  (§7'de 400 km'den kaçış için $a_0=1$ m/s², $t_b=2000$ s = 0.36 periyot: gerekli $\Delta v$ impulsa göre %9.3 fazla);
- iyon itici gibi $T/W\sim10^{-5}$ sistemlerde **hiç** impuls değildir: spiral (§6.5, §9.6).

### 2.2 Hız ve enerji sıçraması

İmpulstan önce/sonra özgül enerji:

$$
\varepsilon^-=\tfrac12 v^-{}^2-\frac{\mu}{r}, \qquad
\varepsilon^+=\tfrac12\lvert\mathbf v^-+\Delta\mathbf v\rvert^2-\frac{\mu}{r}.
$$

Çıkarınca (konum aynı olduğundan potansiyel terim iptal olur):

$$
\boxed{\;\Delta\varepsilon=\varepsilon^+-\varepsilon^-=\mathbf v^-\cdot\Delta\mathbf v+\tfrac12\lvert\Delta\mathbf v\rvert^2\;}
$$

[22][13]. İki boyutlu yörünge düzleminde $\mathbf v^-=v_r\hat{\mathbf r}+v_\theta\hat{\boldsymbol\theta}$,
$\Delta\mathbf v=\Delta v_r\hat{\mathbf r}+\Delta v_\theta\hat{\boldsymbol\theta}$ ise

$$
\Delta\varepsilon
= v_r\Delta v_r+v_\theta\Delta v_\theta+\tfrac12(\Delta v_r^2+\Delta v_\theta^2).
$$

Özel hâller:

| İmpuls yönü | $\mathbf v\cdot\Delta\mathbf v$ | $\Delta\varepsilon$ | Yorum |
|---|---|---|---|
| Hıza paralel, prograde | $+v\,\Delta v$ | $v\Delta v+\tfrac12\Delta v^2$ | En büyük enerji kazancı; hızın yüksek olduğu yerde en etkili (Oberth) [22][13] |
| Hıza paralel, retrograde | $-v\,\Delta v$ | $-v\Delta v+\tfrac12\Delta v^2$ | Enerjiyi en hızlı düşüren yön; yörünge küçülür |
| Hıza dik (radyal, dairesel yörüngede) | $0$ | $\tfrac12\Delta v^2$ | Yalnızca ikinci mertebe kazanç; hız yönü değişir [12] |
| Keyfî, $\alpha$ açılı | $v\Delta v\cos\alpha$ | $v\Delta v\cos\alpha+\tfrac12\Delta v^2$ | $0<\cos\alpha<1$; maksimum $\alpha=0$ |

**Örnek (bu notta hesaplandı).** $v=7.9$ km/s'de 1 km/s'lik prograde impuls
$\Delta\varepsilon=7.9\cdot1+\tfrac12=8.4$ km²/s²; aynı impuls $v=3$ km/s'de
$3.0+0.5=3.5$ km²/s² verir. Enerji kazancı 2.4 katıdır; bu, Oberth etkisinin sayısal özüdür [22][13].

### 2.3 Yörünge elemanlarına etkisi

İmpulstan sonra $\mathbf v^+$ ve aynı $\mathbf r$ ile yeni yörüngenin sabitleri:

$$
\varepsilon^+=\tfrac12v^+{}^2-\frac{\mu}{r},\qquad
\mathbf h^+=\mathbf r\times\mathbf v^+,\qquad
h^+=\lvert\mathbf h^+\rvert,
$$

$$
\boxed{\;\frac{1}{a^+}=-\frac{2\varepsilon^{+}}{\mu}=\frac{2}{r}-\frac{v^{+2}}{\mu}\;}
\quad(\varepsilon^+<0\ \text{ise}),\qquad
\boxed{\;e^+=\sqrt{1+\frac{2\varepsilon^+ h^{+2}}{\mu^2}}\;}
$$

[12][13][10]. Sonuçlar:

- $\Delta\varepsilon>0$: $a$ büyür, $\varepsilon$ artar; $\varepsilon^+=0$ **parabolik** (kaçış), $\varepsilon^+>0$
  **hiperbolik** (kaçış + $v_\infty=\sqrt{2\varepsilon^+}$); $\varepsilon^+<0$ elips [10][5].
- $\mathbf h$ yönü değişirse (yörünge düzlemine dik bileşen $\Delta v_n\ne0$) yörünge düzlemi/eğim değişir; bu notta
  düzlemsel hareket varsayılır, düzlem değiştirme maliyeti 15'te.
- $e$ ve $a$ bilindikten sonra $r_p=a(1-e)$, $r_a=a(1+e)$ (elips); periapsis yönü $\mathbf e$ vektöründen
  $\mathbf e=\bigl[(v^2-\mu/r)\mathbf r-(\mathbf r\cdot\mathbf v)\mathbf v\bigr]/\mu$ (02).
- Yeni yörünge $\mathbf r$ noktasından geçer; iki yörüngenin kesişimi tam olarak impulslu noktadır [12].

### 2.4 Teğetsel ve radyal impuls: kapalı formlar

**Teğetsel impuls (bir apsiste).** $\mathbf r\perp\mathbf v$ ($v_r=0$) ve $\Delta\mathbf v$ hıza paralel olsun;
impuls noktası yeni yörüngenin de bir apsisi olur. $v'=v+\Delta v$, $h=rv'$ ve $\varepsilon=v'^2/2-\mu/r$ ile

$$
e=\left|\frac{rv'^2}{\mu}-1\right|,\qquad
a=\frac{r}{1-e}\ \ (\text{elips}),\qquad
\text{apsis: prograde ise periapsis, retrograde ise apoapsis.}
$$

*Türetme.* Aşağıdaki özdeşlik kullanılır:

$$
e^2=1+2\varepsilon h^2/\mu^2
=1+\frac{rv'^2}{\mu}\left(\frac{rv'^2}{\mu}-2\right)
=\left(\frac{rv'^2}{\mu}-1\right)^2 .
$$

Apsiste $rv'^2/\mu=1+e$ (periapsis) veya $1-e$ (apoapsis) olduğundan karekök işareti apsis tipine göre
seçilir. $\square$

**Dairesel yörüngeden teğetsel prograde impuls (en sık kullanılan özel hâl).** Başlangıçta $v_c=\sqrt{\mu/r}$:

$$
v'=v_c+\Delta v,\qquad
\boxed{\;e=\frac{rv'^2}{\mu}-1=\left(\frac{v'}{v_c}\right)^2-1\;},\qquad
a=\frac{r}{1-e}=\frac{r}{2-(v'/v_c)^2}.
$$

| $v'/v_c$ | $e$ | Yörünge | $\Delta v$ (daireselden) |
|---|---|---|---|
| $0<v'/v_c<1$ | $e=1-(v'/v_c)^2$ | Elips, impuls noktası apoapsis | $(1-v'/v_c)v_c$ (retrograde) |
| $1$ | $0$ | Dairesel | $0$ |
| $1<v'/v_c<\sqrt2$ | $0<e<1$ | Elips, impuls noktası periapsis | $(v'/v_c-1)v_c$ |
| $\sqrt2$ | $1$ | Parabol (kaçış) | $(\sqrt2-1)v_c=0.4142v_c$ |
| $>\sqrt2$ | $>1$ | Hiperbol, $r_p=r$ | $(v'/v_c-1)v_c$ |

**Radyal impuls (dairesel yörüngeden).** $\Delta\mathbf v=u\,\hat{\mathbf r}$: $\mathbf h$ değişmez
($\mathbf r\times\Delta\mathbf v=0$), $\Delta\varepsilon=\tfrac12u^2$ [12]. Dışmerkezlik:

$$
e^2=1+2\left(-\tfrac12v_c^2+\tfrac12u^2\right)\frac{r^2v_c^2}{\mu^2}
=\left(\frac{u}{v_c}\right)^2,
$$

yani

$$
\boxed{\;e=\frac{u}{v_c},\qquad \Delta\varepsilon=\tfrac12u^2\;}
$$

ve yeni periapsis, impuls noktasından **90° geriye** döner. Örnek: $u=v_c$ radyal impuls
$\varepsilon^+=-\tfrac12v_c^2+\tfrac12v_c^2=0$ yapar (parabolik kaçış sınırı; $e=1$, $h=rv_c$, $p=2r_p=r$).
Ne var ki bu, enerji için $\Delta\varepsilon=\tfrac12v_c^2$ karşılığında $\Delta v=v_c$ harcar; oysa teğetsel
kaçış impulsu aynı $\tfrac12v_c^2$ enerjiyi yalnızca $\Delta v=(\sqrt2-1)v_c=0.414v_c$ ile verir [12][13].
Radial yakma bu yüzden aynı enerji için 2.414 kat daha pahalıdır; "yönlendirme kaybı"nın impuls dilindeki
karşılığı budur.

### 2.5 Fırlatma = tek impulsun özel hâli

Yüzeyden (veya irtifadan) fırlatma, $t=0$'da $\mathbf r_0$ sabitken bir impuls uygulanmasının özel hâlidir:
$\mathbf v^-=\boldsymbol\Omega\times\mathbf r_0$ (dönen gezegen; 06) veya $0$ (sabit gezegen), sonra
$\mathbf v^+=\mathbf v^-+\Delta\mathbf v_{\rm launch}$. Böylece fırlatma sonrası tüm uçuş Kepler'dir (atmosfer kapalıysa);
$\Delta\mathbf v_{\rm launch}$'ın büyüklüğü ve yönü (uçuş yolu açısı $\gamma_0$, azimut) yörüngeyi belirler.

- Sabit gezegen, $\mathbf r_0=R\hat{\mathbf x}$, hız $v_0$ ve yerel yataydan $\gamma_0$ açısıyla:
  $v_r=v_0\sin\gamma_0$, $v_\theta=v_0\cos\gamma_0$,
  $h=Rv_0\cos\gamma_0$, $\varepsilon=\tfrac12v_0^2-\mu/R$,
  $e^2=1+2\varepsilon h^2/\mu^2$ [13]; $\gamma_0=0$ (yatay) için $e=\lvert Rv_0^2/\mu-1\rvert$ (04).
- Dairesel hız $v_c=\sqrt{\mu/R}$, kaçış hızı $v_{\rm esc}=\sqrt2\,v_c$; dikey atışta $\gamma_0=90^\circ$, $h=0$,
  yörünge dejenere radyal doğru (04, 02).
- Tek impulsluk fırlatma modeli ancak yanma süresi yörünge periyoduna göre kısa ve yerçekimi kaybı ihmal edilebilirse
  geçerlidir; gerçek fırlatmada yanma dakikalar sürer ve $\Delta v_{\rm grav}\sim1.5$–2.2 km/s mertebesindedir (§6, §9.1) [8][23].

---

## 3. Roket denklemi (Tsiolkovsky)

### 3.1 Momentum korunumundan türetim

Zaman $t$'de kütlesi $m$, inertial hızı $\mathbf v$ olan roket; $dt$ içinde $dm_e>0$ kütleli egzoz, rokete göre
geriye doğru $u$ hızıyla (yani inertial hızı $\mathbf v-u\,\hat{\mathbf v}$) atılsın. Roketin kütlesi $m-dm_e$,
hızı $\mathbf v+d\mathbf v$ olur. Sisteme dış kuvvet yoksa momentum korunur [1]:

$$
m\mathbf v=(m-dm_e)(\mathbf v+d\mathbf v)+dm_e(\mathbf v-u\,\hat{\mathbf v}).
$$

İkinci mertebe $dm_e\,d\mathbf v$ atılır ve $dm_e=-dm$ (roket kütlesi azalır) yazılırsa

$$
m\,d\mathbf v=-u\,dm\,\hat{\mathbf v}
\quad\Longrightarrow\quad
dv=-u\,\frac{dm}{m}
\quad\Longrightarrow\quad
\boxed{\;\Delta v=u\ln\frac{m_0}{m_1}\;}
$$

[1]. Dış kuvvet (dikey atışta yerçekimi $-mg\hat{\mathbf v}$) varsa $m\,dv=-u\,dm-mg\,dt$ olur:

$$
dv=-u\frac{dm}{m}-g\,dt
\quad\Longrightarrow\quad
\boxed{\;\Delta v=u\ln\frac{m_0}{m_1}-g\,t_b\;}
$$

[1][2]. Bu, "yerçekimi düzeltmeli roket denklemi"dir; son terim yanma süresine bağlıdır ve impuls limitinde
($t_b\to0$) kaybolur. NASA aynı denklemi $\Delta u=V_{eq}\ln(MR)-g_0t_b$ olarak verir [2]; OpenStax de
$\Delta v=u\ln(m_0/m)-g\Delta t$ yazar [1].

**Not:** Denklem 1-boyutludur (itki hız boyunca). İtki yönü hızdan farklıysa vektörel olarak
$m\dot{\mathbf v}=F\mathbf u+\mathbf F_{\rm ext}$ yazılır; roket denkleminin verdiği
$\int(F/m)dt=v_e\ln(m_0/m_1)$ skaler "itki $\Delta v$"sidir, cismin vektörel hız değişiminin üst sınırıdır
($\lvert\int(F/m)\mathbf u\,dt\rvert\le\int(F/m)dt$). Gerçek hız değişimi yerçekimi, sürükleme ve yönlendirme
kayıplarıyla azalır (§6).

### 3.2 İtki, kütle akışı, efektif egzoz hızı ve $I_{sp}$

Roket motorunun momentum akışından (nozzle çıkış basıncı $p_e$, ortam $p_0$, çıkış alanı $A_e$):

$$
F=\dot m\,u+A_e(p_e-p_0)
\quad\Longrightarrow\quad
\boxed{\;F=\dot m\,v_e,\qquad
v_e\equiv u+\frac{A_e(p_e-p_0)}{\dot m}\;}
$$

[3][2]. $v_e$ **efektif egzoz hızı**dır; basınç terimi nedeniyle gerçek jet hızından farklıdır ve deniz seviyesi ile
vakumda farklı $I_{sp}$ verir [3][24]. Tanımlar:

$$
\boxed{\;I_{sp}=\frac{F}{\dot m g_0}=\frac{v_e}{g_0}\;}\qquad\Longleftrightarrow\qquad v_e=I_{sp}g_0,\qquad
\boxed{\;\dot m=\frac{F}{v_e}\;}
$$

[3][24][21]. $I_{sp}$ birimi saniyedir (birim ağırlık akışı başına itki); $g_0=9.80665$ m/s² yalnızca birim
dönüşüm sabitidir [19][24].

**Örnek değerler (kaynaklı).**

| Teknoloji | $I_{sp}$ (s) | $v_e=I_{sp}g_0$ (km/s) | Kaynak |
|---|---|---|---|
| Kimyasal (tipik) | 300–400 | 2.94–3.92 | Gulczinski & Spores [27] |
| Kimyasal (H₂/O₂ üst sınıf) | ~450; RS-25 vakum 452.3 | 4.41–4.44 | L3Harris [29] |
| İyon itici (gridded) | 2500–4000 | 24.5–39.2 | Goebel–Katz–Mikellides [28] |
| Hall itici | 1500–3000 | 14.7–29.4 | Goebel–Katz–Mikellides [28] |
| Elektrikli iticiler (genel) | 1500–4000 | 14.7–39.2 | Gulczinski & Spores [27] |

### 3.3 Kütle oranı, yakıt kütlesi ve örnekler

Roket denkleminin tersi ve yakıt kütlesi:

$$
\boxed{\;\frac{m_0}{m_1}=e^{\Delta v/v_e}=e^{\Delta v/(I_{sp}g_0)}\;},\qquad
\boxed{\;m_p=m_0-m_1=m_0\left(1-e^{-\Delta v/v_e}\right)=m_1\left(e^{\Delta v/v_e}-1\right)\;}
$$

[21][26]. Kütle oranı $m_0/m_1$ ıslak/kuru kütledir; yapı+payload dahildir, yalnızca yakıt değildir [26].
$\Delta v$ $v_e$'nin $n$ katıysa kütle oranı $e^n$'dir: logaritma "cimridir" [9][26].

**Tablo: $\Delta v=3.2$ km/s için kütle oranı ve yakıt yüzdesi (bu notta hesaplandı).**

| $I_{sp}$ (s) | $v_e$ (km/s) | $m_0/m_1$ | Yakıt yüzdesi $1-e^{-\Delta v/v_e}$ |
|---|---|---|---|
| 300 | 2.942 | 2.97 | %66.3 |
| 320 | 3.138 | 2.77 | %63.9 |
| 450 | 4.413 | 2.06 | %51.3 |
| 3000 | 29.42 | 1.115 | %10.3 |

Bu tablo, kimyasal tek kademeli bir aracın LEO'dan kaçış için neden %64 yakıt taşıması gerektiğini, iyon iticinin
ise aynı $\Delta v$'yi %10 yakıtla yapabildiğini gösterir; ancak iyon iticinin itkisi çok küçüktür ve yanma süresi
yıllara çıkar (§9.6) [28][6]. Örnek: $\Delta v=3.176$ km/s, $I_{sp}=320$ s, $m_0=1000$ kg → $m_1=363$ kg, yakıt 637 kg.

### 3.4 Ağırlığın sabit olmadığı durum (değişken $g$ ve değişken $m$)

Roket denklemi kütle azalmasını zaten hesaba katar; ancak "ağırlık" $W=m(t)g(r(t))$ hem kütle azalması hem
$g(r)=\mu/r^2$ nedeniyle değişir. Dikey atışta hareket denklemi

$$
\dot v=\frac{F}{m(t)}-g(r(t)),\qquad r(t)=R+\int_0^t v\,dt'
$$

olup $g$ sabit alınamazsa kapalı form yoktur; entegrasyon gerekir. Sabit $g$ yaklaşımı yalnızca kısa süreli
yanmalarda (irtifa değişimi $\ll R$) iyidir; $g(r)$'nin etkisi $g_0$'dan 400 km'de %11.6'lık düşüşle (8.68 m/s²)
mertebe olarak önemlidir. $g$ sabitken $\Delta v=v_e\ln(m_0/m_1)-gt_b$ [1][2]; $g(r)$ değişkense
$\Delta v=v_e\ln(m_0/m_1)-\int_0^{t_b}g(r(t))dt$ yazılır. Benzer şekilde $v_e$ ortam basıncıyla değişiyorsa
$\int v_e(t)(-dm/m)$ alınır [3]; pratikte motor için deniz seviyesi/vakum $I_{sp}$ arasında geçiş yapılır.

**Yörünge fırlatması** için yerçekimi yalnızca büyüklük olarak değil yön olarak da değişir; bu nedenle vektörel
denklem kullanılır:

$$
\dot{\mathbf v}=-\frac{\mu\mathbf r}{r^3}+\frac{F}{m}\mathbf u+\mathbf a_D,\qquad \dot m=-\frac{F}{v_e}.
$$

Bu, §4'ün başlangıcıdır.

### 3.5 Denklemin sınırları

- Roket denklemi **dış kuvvetsiz** (yerçekimi, sürükleme yok) ve itkinin hız boyunca olduğu 1-B durum için
  kesindir [1][21]; yerçekimi/sürükleme varsa ayrı terimler eklenir ve bunlar yanma geçmişine bağlıdır [4][7].
- $\Delta v$ bir **hız ölçeği**dir; yörünge elemanlarını belirlemek için $\mathbf r$, yön ve dış kuvvet geçmişi de gerekir.
  Farklı yönlerde uygulanan aynı $\Delta v$ farklı yörünge üretir (§2.2).
- Kütle oranı üstel olduğundan çok kademeli roketler kullanılır; her kademe kendi roket denklemini verir ve
  toplam $\Delta v$ yaklaşık toplanır (boş kütle atıldığı için kazanç). Bu notta tek araç; ayrıntı 15.
- $I_{sp}$'nin saniye olması kafa karıştırmamalı: $v_e=I_{sp}g_0$ ile km/s'ye çevrilir; $g_0$ yerel $g$ değildir [19][24].

---

## 4. Sürekli itki hareket denklemi

### 4.1 Vektörel denklem ve durum değişkenleri

İmpuls modelinin yerine, itki sonlu bir süre boyunca etki eder. Inertial çerçevede:

$$
\boxed{\;
\dot{\mathbf r}=\mathbf v,\qquad
\dot{\mathbf v}=-\frac{\mu\,\mathbf r}{r^3}+\frac{F}{m}\,\mathbf u+\mathbf a_D,\qquad
\dot m=-\frac{F}{v_e}\;}
$$

burada $\mathbf u$ birim itki yönü, $\mathbf a_D$ sürükleme ivmesidir (atmosfer kapalıysa $0$; 08). Yakıt bitince
$m=m_{\rm dry}$, $F=0$ olur ve denklem saf Kepler'e döner [9][12]. Durum vektörü olarak
$\mathbf y=(\mathbf r,\mathbf v,m)$ (gerekirse kayıp biriktiricileri $\Delta v_{\rm grav},\Delta v_{\rm steer}$)
kullanılır; $m$ yalnızca itki açıkken değişir.

**Kütle ve itki ilişkisi.** $\dot m=-F/v_e$ olduğundan sabit $F$ için $m(t)=m_0-(F/v_e)t$; $F(t)$ değişkense
$m(t)=m_0-\int_0^t F(t')dt'/v_e$. $v_e$ sabit ve $F$ sabitse yanma süresi
$t_b=(m_0-m_1)v_e/F$ ve itkinin sağladığı hız değişimi
$\int_0^{t_b}(F/m)dt=v_e\ln(m_0/m_1)$ olur — roket denklemiyle aynı [1][2].

**Önemli ayrım.** $\Delta v_{\rm thrust}\equiv\int F/m\,dt=v_e\ln(m_0/m_1)$ ile gerçek hız değişimi
$\Delta\mathbf v=\int\dot{\mathbf v}\,dt$ aynı şey değildir. İkincisi yerçekimi ve sürüklemeyi de içerir; enerji
ve yörünge elemanları gerçek $\mathbf v$'den hesaplanır.

### 4.2 İtki yönü $\mathbf u$ seçenekleri

Proje arayüzünde kullanıcıya sunulacak makul seçenekler:

| Yön kuralı | $\mathbf u$ | Not |
|---|---|---|
| Sabit inertial yön | $\mathbf u_0$ (sabit) | En basit; yön zamanla hızla hizalanmaz; "steering loss" büyür [14] |
| Hız yönüne teğet (prograde) | $\mathbf v/\lvert\mathbf v\rvert$ | Yönlendirme kaybı sıfır; dikey/yörünge tırmanışında en verimli yön [4] |
| Hız yönünün tersi (retrograde) | $-\mathbf v/\lvert\mathbf v\rvert$ | Yavaşlatma; enerjiyi en hızlı düşürür |
| Yerel yatay (transverse) | $\mathbf u_\theta=\dfrac{\mathbf h\times\mathbf r}{\lvert\mathbf h\times\mathbf r\rvert}$ | Dairesel yörüngeye teğet; spiral tırmanışta kullanılır [6] |
| Radyal | $\mathbf r/r$ (veya $-\mathbf r/r$) | Açısal momentumu değiştirmez; enerji kazancı ikinci mertebe [12] |
| Program (pitch) | $\mathbf u=\cos\alpha\,\hat{\mathbf t}+\sin\alpha\,\hat{\mathbf n}$ | $\alpha(t)$ yerel yataydan/itki yönünden açı programı; fırlatma için tipik |

Burada $\hat{\mathbf t}$ yerel yatay (yörünge düzleminde, $\mathbf r$'ye dik) ve $\hat{\mathbf n}=\hat{\mathbf r}$
ise radyal yöndür; $\alpha$ uçuş yolu açısından bağımsız bir **program açısıdır**. Sabit inertial yön ile hız yönü
farkı, $\alpha$ açısı olarak $\cos\alpha=\mathbf u\cdot\mathbf v/v$ ile ölçülür (§5).

### 4.3 İtki/ağırlık oranı $T/W$

$$
\boxed{\;\frac{T}{W}=\frac{F}{m\,g(r)},\qquad g(r)=\frac{\mu}{r^2}\;}
$$

[9][5]. Yerden dikey kalkış için $T/W>1$ gerekir; ilk net ivme $(T/W-1)g$'dir (hava sürüklemesi yokken) [9].
$g(r)$ yerel değerdir; fırlatmada genellikle $g_0=9.80665$ m/s² alınır [19]. Sabit itkide $m$ azaldıkça $T/W$
artar: $T/W(t)=F/[m(t)g(r)]$. Sabit ivmede ($F=ma$, $a$ itki ivmesi) $T/W=a/g$ sabittir. İyon itici örneğinde 400 km'de
$T/W_0=0.1/(1000\cdot8.678)=1.15\times10^{-5}$; yerçekimi ivmesi itki ivmesinden 5 mertebe büyüktür, yörünge
bu yüzden spiral şeklinde yavaşça yükselir [6].

### 4.4 Sabit itki modu ("yakıtlı roket")

$F$ sabit, $v_e$ sabit. $t_b=(m_0-m_{\rm dry})v_e/F$. Yakıt $m_p(t)=(F/v_e)t$ doğrusal tükenir:

$$
m(t)=m_0-\frac{F}{v_e}t,\qquad
a_T(t)=\frac{F}{m(t)}=a_0\,\frac{m_0}{m(t)},\qquad
\Delta v_{\rm thrust}(t)=v_e\ln\frac{m_0}{m(t)}.
$$

İvme zamanla artar; yanma sonunda $a_T(t_b)=F/m_1=a_0(m_0/m_1)$'dir. Arayüzde bu mod
"**yakıtlı roket (sabit itki)**" olarak etiketlenir; $F$ (N), $I_{sp}$ (s) veya $v_e$, $m_0$, $m_{\rm dry}$
girdileriyle $t_b$, kütle geçmişi ve $\Delta v_{\rm thrust}$ önceden hesaplanabilir. $F$ sabitken
$T/W$ da yükselir; kalkış koşulu $T/W_0>1$'dir.

### 4.5 Sabit ivme modu

İtki, kütle azaldıkça **kısılır** ki ivme sabit kalsın: $F(t)=m(t)a$. O zaman

$$
\dot m=-\frac{F}{v_e}=-\frac{a}{v_e}m
\quad\Longrightarrow\quad
\boxed{\;m(t)=m_0e^{-at/v_e},\qquad F(t)=m_0a\,e^{-at/v_e}\;}
$$

[9]. Yakıt bitişi $m=m_{\rm dry}$:

$$
t_b=\frac{v_e}{a}\ln\frac{m_0}{m_{\rm dry}},\qquad
\Delta v_{\rm thrust}=a\,t_b=v_e\ln\frac{m_0}{m_{\rm dry}}.
$$

Yakıt kütlesi yine aynıdır; değişen yalnızca itki profili ve süredir. $T/W=a/g$ sabittir (yerçekimi sabitken);
dikey kalkışta $a>g$ gerekir. MIT 16.512 ders notu sabit ivme varsayımının (kütle tükenmeden önce) analitik
gravity-turn çözümü verdiğini, fakat gerçekçi olmadığını belirtir [4]. Proje arayüzünde "**sabit ivme**"
seçeneği $a$ (m/s²), $I_{sp}$, $m_0$, $m_{\rm dry}$ ile çalışır; ayrıca "yörüngede sabit ivme" demek
genellikle düşük itkili spiral demektir.

### 4.6 Enerji, açısal momentum ve olaylar

Dış kuvvet yalnızca yerçekimi + itki + sürüklemeyken:

$$
\dot\varepsilon=\mathbf v\cdot(\mathbf a_T+\mathbf a_D)
=\frac{F}{m}v\cos\alpha+\mathbf v\cdot\mathbf a_D,
\qquad
\dot{\mathbf h}=\mathbf r\times(\mathbf a_T+\mathbf a_D).
$$

Yerçekimi terimi enerjide **tamamen iptal olur** (yerçekimi korunumlu); enerji yalnızca itki ve sürükleme işiyle
değişir [22]. İtki hız boyunca ($\alpha=0$) ve sürükleme yoksa $\dot\varepsilon=(F/m)v>0$; birim yakıt kütlesi
başına kazanç $\frac{d\varepsilon}{dm}=-\frac{v\,v_e}{m}$ olduğundan **hızın yüksek olduğu yerde yakmak** daha çok
enerji verir — sürekli itkide Oberth etkisinin ifadesi budur.

**Entegrasyon olayları:**

1. **Yakıt bitişi:** $m=m_{\rm dry}$ (veya $t=t_b$); itki kapanır, $F:=0$, entegrasyon serbest uçuşla devam eder.
2. **Kaçış eşiği:** $\varepsilon=0$ (parabolik sınır); geçildiğinde $\varepsilon>0$ hiperbolik [10][5].
3. **Çarpışma:** $r=R$ (10); **SOI çıkışı:** $r=r_{\rm SOI}$ (05); **maksimum irtifa:** $v_r=0$.
4. **Zaman aşımı** ve **yakıt tükenmesi öncesi hedefe ulaşma** (ör. çarpışma yörüngesi).

Öneri: durumu $[x,y,v_x,v_y,m,\Delta v_{\rm grav},\Delta v_{\rm steer}]$ olarak taşımak; $\Delta v_{\rm grav}$ ve
$\Delta v_{\rm steer}$ biriktiricileri $\dot{(\cdot)}$ ile eklenir, böylece "itki $\Delta v$" ile "kayıplar"
raporlanabilir. Olay fonksiyonları terminal (`terminal=True`) olmalı; yakıt bitişi olayından sonra yeni bir
entegrasyon başlatılabilir ya da $F$ bir `if` ile sıfırlanır. Sıçrama noktalarında adım kesmek (olay kökü) sayısal
hata birikimini azaltır; `DOP853` + `events` bu iş için uygundur (11).

---

## 5. Yerçekimi kaybı ve yönlendirme kaybı

### 5.1 Yörünge-dışı (along-track) denklem ve ayrıştırma

Hız birim vektörü $\hat{\mathbf t}=\mathbf v/v$, uçuş yolu açısı $\gamma$ ($\sin\gamma=\hat{\mathbf r}\cdot\hat{\mathbf t}=v_r/v$), itki–hız açısı $\alpha$ ($\cos\alpha=\mathbf u\cdot\hat{\mathbf t}$) olsun. Vektörel denklemin $\hat{\mathbf t}$ bileşeni:

$$
\dot v=\frac{F}{m}\cos\alpha-g(r)\sin\gamma-\frac{D}{m},
\qquad
g(r)=\frac{\mu}{r^2},\quad D=\lvert\mathbf D\rvert\ \text{(sürükleme, 08).}
$$

$t_b$'ye kadar integre edilirse:

$$
\boxed{\;
v_f-v_i
=\underbrace{\int_0^{t_b}\frac{F}{m}\,dt}_{v_e\ln(m_0/m_1)}
-\underbrace{\int_0^{t_b}\frac{F}{m}(1-\cos\alpha)\,dt}_{\Delta v_{\rm steer}}
-\underbrace{\int_0^{t_b}g(r)\sin\gamma\,dt}_{\Delta v_{\rm grav}}
-\underbrace{\int_0^{t_b}\frac{D}{m}\,dt}_{\Delta v_{\rm drag}}\;}
$$

[4][23][9]. Tanımlar ve işaretler:

- **Yerçekimi kaybı** $\Delta v_{\rm grav}=\int g\sin\gamma\,dt$: tırmanırken ($\gamma>0$) pozitif, yatay uçuşta
  ($\gamma=0$) sıfır, dalışta ($\gamma<0$) negatiftir (yerçekimi yardımı). Dikey atışta $\gamma=90^\circ$ ve
  $\Delta v_{\rm grav}=\int g\,dt$ [4][7][23].
- **Yönlendirme kaybı** $\Delta v_{\rm steer}=\int(F/m)(1-\cos\alpha)dt\ge0$: itkinin hıza dik bileşeni hız
  büyüklüğüne katkı vermez, yalnız yönü çevirir; hız yönünden sapma kaybıdır. $\alpha=0$ ise sıfırdır [4].
- **Sürükleme kaybı** $\Delta v_{\rm drag}=\int(D/m)dt$ [8][23].
- $v_f-v_i$ **skaler hız** değişimidir; vektörel $\Delta\mathbf v$ değildir. Yatay uçuşta yön değişimi vardır
  ama $v$ sabit kalabilir; bu yüzden terimler ayrı raporlanmalıdır.
- Bu ayrıştırma "itki $\Delta v$'si = gerçek hız kazancı + kayıplar" biçimindedir; enerji denklemindeki
  $\Delta\varepsilon$ ile karıştırılmamalıdır. Potansiyel enerji artışı **kayıp değildir**, geri kazanılabilir;
  yerçekimi kaybı ise hızın yanlış yönde/uzun süre harcanmasından doğan **geri dönüşsüz** kayıptır [8].

### 5.2 Dikey atış: $T/W$ ve yerçekimi kaybı

Dikey atışta ($\alpha=0$, $\gamma=90^\circ$, sürükleme yok, $g$ sabit) denklem ve çözümü:

$$
\dot v=\frac{F}{m}-g
\quad\Longrightarrow\quad
v(t)=v_e\ln\frac{m_0}{m(t)}-gt,\qquad
v_f=v_e\ln\frac{m_0}{m_1}-g t_b
$$

[1][4]. Sabit itkide $t_b=(m_0-m_1)v_e/F$, $m_1=m_0e^{-\Delta v_{\rm id}/v_e}$; ilk $T/W$ oranı
$n=F/(m_0g)$ ise

$$
t_b=\frac{(1-e^{-\Delta v_{\rm id}/v_e})v_e}{n\,g},\qquad
\Delta v_{\rm grav}=g t_b=\frac{(1-e^{-\Delta v_{\rm id}/v_e})v_e}{n}.
$$

$n\to1^+$'da $t_b$ ve kayıp patlar (roket sadece ağırlığını dengeler, hız kazanamaz); $n\to\infty$'da kayıp
sıfıra gider ve $v_f\to v_e\ln(m_0/m_1)$ [4][23]. Sabit ivme modunda itki, $T/W=\tau$ sabit kalacak şekilde
kısılır: itki ivmesi $a_T=\tau g$, net ivme $(\tau-1)g$'dir. Kütle $m=m_0e^{-\tau gt/v_e}$ ile azalır ve

$$
\boxed{\;t_b=\frac{\Delta v_{\rm id}}{\tau g},\qquad
\Delta v_{\rm grav}=\frac{\Delta v_{\rm id}}{\tau},\qquad
v_f=\Delta v_{\rm id}\left(1-\frac1\tau\right).\;}
$$

$\tau=1.2$'de net hız kazancı $\Delta v_{\rm id}$'in yalnızca %16.7'si (0.5 km/s), $\tau=2$'de yarısı
(1.5 km/s); $\tau\to1^+$'da net kazanç sıfıra gider. Aynı ilk $T/W$ için sabit itki, sabit ivmeden daha kısa
yanar ve daha az kaybeder; çünkü kütle azaldıkça ivme artar [9]. Sayısal tablo §9.1'dedir.

**Gerçek fırlatma örnekleri.** MIT 16.512: $n=3$, 20°'ye dönüş, $t=60$ s → $\Delta V_G=357$ m/s [4].
PSLV birinci kademesi: 105 s yanma, ideal 2429 m/s; dikey yanarsa yerçekimi kaybı 1030 m/s, referans eğik
uçuşta 934 m/s [9]. 400 km kutupsal LEO için bütçe: yörünge hızı 7.67 + potansiyel 0.47 + **yerçekimi kaybı 2.2**
+ sürükleme 0.1 = **10.44 km/s** [8]; Wikipedia genel LEO için 9–10 km/s ve 1.5–2 km/s ek kayıp verir [23].
Potansiyel 0.47 km/s geri kazanılabilir; 2.2 km/s geri dönüşsüzdür [8].

### 5.3 Yönlendirme kaybı, gravity turn ve kısıtlar

- **Gravity turn:** itkiyi hız boyunca tutup ($\alpha\approx0$) yerçekiminin yörüngeyi yavaşça yataylaştırmasına izin
  vermek, dönüş için en ekonomik stratejidir; herhangi bir yanal itki bileşeni yakıtı hız/enerji kazancı olmadan
  harcar [4]. Bu yüzden fırlatmada kısa bir dikey kalkış + erken yatış ("pitch-over") tercih edilir; ancak
  yoğun atmosferde çok erken yatmak sürüklemeyi artırır — yerçekimi kaybı ile sürükleme kaybı arasında bir
  denge vardır [8][14].
- **Yüksek $T/W$ her zaman iyi değildir:** motor/taşıt kütlesi, yapısal yükler ve mürettebat ivme sınırı $T/W$'yi
  sınırlar. MIT 16.50, motor kütle oranını $m_{\rm eng}/m_0=\epsilon n$ (motor kütlesi/itki oranı $\epsilon$) ile
  hesaba katıp dikey atışta optimum ilk itki ivmesini $a_0/g\approx3$–4 bulur ("astronotların tanıdığı aralık");
  bu, $T/W$'nin 1.2–1.5 olduğu gerçek fırlatmalardan yüksektir, çünkü gerçek kısıtlar yapısal yükler, mürettebat
  ivmesi ve atmosferdir [5].
- **Düşük $T/W$ üst kademe:** PSLV dördüncü kademesi $T/W=0.34$'tür; dikey yanarsa 515 s'de 5050 m/s yerçekimi
  kaybı yaşar. Bu yüzden neredeyse yatay ($\sin\gamma\approx0$) ve yörünge hızına yakın hızda ateşlenir [9].

### 5.4 Goddard problemi ve optimal tırmanma

**Goddard problemi** (Robert H. Goddard, 1919): verilen yakıtla, dikey kalkan bir roketin ulaşabileceği en büyük
irtifayı (veya final enerji/hızını) maksimize etmek; kontrol itkidir, $0\le F\le F_{\max}$, sürükleme hıza bağlıdır
[25][18]. Optimal kontrol teorisi (Pontryagin) ile:

- **Sürükleme yoksa (vakum):** tam itki her zaman en iyisidir (bang-bang); itki arttıkça yerçekimi kaybı düşer ve
  impuls limitine yaklaşılır. MDO Lab dikey vakum hesabında "daha fazla itki her zaman daha yüksek" ve sabit
  itkinin sabit ivmeden iyi olduğunu gösterir; $T/W$ arttıkça tepe irtifası $L^2/2$ limitine ($L=\ln(m_0/m_1)$)
  gider [9].
- **Sürükleme varsa:** optimal itki tipik olarak **bang–singular–bang** yapısındadır: kalkışta tam itki (yerçekimi
  kaybını azaltmak için), orta irtifada tekil yay (singular arc; itki kısılarak dinamik basınç/sürükleme
  sınırlanır), sonra tekrar tam itki (yakıtı son hızda harcamak için). Tekil yay, itkinin ne sıfır ne maksimum
  olduğu bir arktır [17][18].
- Goddard problemi **dikey** bir hedeftir; yörünge fırlatmasında hedef yatay hız + irtifadır. Yine de aynı ödünleşim
  (yüksek itki = düşük yerçekimi kaybı, ama yapısal/mühendislik maliyeti) geçerlidir [5][8].

### 5.5 İmpuls = sonsuz itki limiti

$m_0,m_1,v_e$ sabitken $F\to\infty$ (veya $a_0\to\infty$) alınırsa:

- $t_b=(m_0-m_1)v_e/F\to0$;
- dikey atışta $\Delta v_{\rm grav}=g t_b\to0$;
- sabit sonlu ivme yönünde $\int g\sin\gamma\,dt\to0$;
- $v_f\to v_e\ln(m_0/m_1)$.

Bu yüzden impuls modeli, **sürekli itki modelinin $F\to\infty$ limitidir** [9][4]. MDO Lab'ın dikey vakum
formülünde her iki mod da $\tau\to\infty$'da $gh/V_E^2\to L^2/2$'ye gider — yani "tüm yakıtı anında yakıp
sonra serbest uçuş" limitidir [9]. Sayısal doğrulama §7.2'dedir: $a_0=100$ m/s²'de gerekli $\Delta v$, impuls
değerinden %0.003 sapar; $a_0=0.1$ m/s²'de sapma %57'dir. Kimyasal yanma süreleri (0.5–10 dk) [4] LEO periyodunun
(92.5 dk) %1–10'u olduğundan impuls yaklaşımı çoğu yörünge manevrasında iyidir; iyon iticilerde değildir [6][15].


---

## 6. Oberth etkisi

### 6.1 İmpulsun enerji kazancı ve iş yorumu

Bir önceki bölümde (2.2) türetilen

$$
\Delta\varepsilon=\mathbf v\cdot\Delta\mathbf v+\tfrac12\lvert\Delta\mathbf v\rvert^2
$$

ifadesi Oberth etkisinin özüdür [22][13]. Prograde impuls ($\Delta\mathbf v\parallel\mathbf v$) için
$\Delta\varepsilon=v\Delta v+\tfrac12\Delta v^2$: aynı $\Delta v$ için kazanç hızla **doğrusal** büyür. Hıza dik
impulsta doğrusal terim yoktur, yalnız $\tfrac12\Delta v^2$ kalır [13][12]. Enerjinin $\Delta v$'ye göre türevi
$v+\Delta v$ olduğundan, ek $\Delta v$'yi en yüksek hızda uygulamak en verimlisidir.

**İş (work) yorumu.** İtki, roketi hareket ettirdiği sürece iş yapar: $dW=F\,ds$, dolayısıyla güç
$P=Fv\cos\alpha$ ve özgül enerji artış hızı $\dot\varepsilon=(F/m)v\cos\alpha$ [22][13]. Aynı motor, hızlı giden
araçta birim zamanda daha çok yer değiştirme üzerinde kuvvet uygular; kimyasal enerjinin daha büyük kısmı roket+payload'ın
kinetik enerjisine gider, egzoza daha az kalır [22]. "Bedava enerji" değildir: egzozun kinetik enerjisi azalır;
toplam momentum ve enerji korunur [22].

**Parabolik örnek (Wikipedia ve Bailer-Jones).** Hızı kaçış hızı $v_i=\sqrt{2\mu/r_i}$ olan bir parabolik
yörüngede periapsiste $\Delta v$ uygulanırsa, periapsisteki toplam enerji
$\varepsilon^+=v_i\Delta v+\tfrac12\Delta v^2$ olur; sonsuzda
$v_f=\Delta v\sqrt{1+2v_i/\Delta v}$ elde edilir [22][13]. $r_i$'de $v_i=195.4$ km/s (Güneş'e 10 $R_\odot$) ve
$\Delta v=5$ km/s için $v_f=44.5$ km/s; aynı impuls sonsuzda uygulansaydı $v_f=5$ km/s olurdu [13]. Bu, Oberth
manevrasının yıldızlararası hız için neden güçlü olduğunu gösterir.

### 6.2 Periapsis en iyi noktadır; dairesel yörüngeden kaçış

Bir elipste hız periapsiste en büyüktür: vis-viva $v^2=\mu(2/r-1/a)$ ve $r_p=a(1-e)$ ile
$v_p/v_{\rm esc}=\sqrt{(1+e)/2}$ [10]. $e=0.9$ için $v_p$ kaçış hızının %97.5'ine ulaşır. Kaçış için gereken
teğetsel impuls

$$
\Delta v_{\rm esc}(r)=\sqrt{\frac{2\mu}{r}}-\sqrt{\mu\left(\frac{2}{r}-\frac{1}{a}\right)}
$$

olup $r$'nin azalan fonksiyonudur; minimum özgün $r=r_p$'de (periapsis) alınır [10]. Ghate'nin $r_p=6678$ km'lik
aile tablosu: $e=0.9$'da periapsiste 0.2766 km/s, apoapsiste 1.9461 km/s (7 kat) [10]. Dairesel yörüngede
$e=0$ olduğundan her nokta "periapsis"tir; maliyet $r$'den bağımsız biçimde aynıdır [10].

**Dairesel yörüngeden teğetsel tek impulsla kaçış:**

$$
v_{\rm esc}=\sqrt2\,v_c,\qquad
\boxed{\;\Delta v_{\rm esc}=(\sqrt2-1)v_c=0.41421356\,v_c\;}
$$

[13][10]. Sayısal (bu notta hesaplandı; ayrıca §9.2):

| Yörünge | $r$ (km) | $v_c$ (km/s) | $v_{\rm esc}$ (km/s) | $\Delta v_{\rm esc}$ (km/s) |
|---|---|---|---|---|
| Dünya yüzeyi | 6378.1 | 7.9054 | 11.1799 | 3.2745 |
| Dünya 200 km | 6578.1 | 7.7843 | 11.0086 | 3.2244 |
| Dünya 300 km | 6678.1 | 7.7258 | 10.9259 | 3.2001 |
| Dünya 400 km | 6778.1 | 7.6686 | 10.8450 | 3.1764 |
| Ay yüzeyi | 1737.4 | 1.6799 | 2.3757 (NASA 2.38) | 0.6958 |
| Ay 100 km | 1837.4 | 1.6335 | 2.3101 | 0.6766 |

$v_c=7.9$ km/s alınırsa $\Delta v=3.272$ km/s; 400 km'de 3.176 km/s; 200 km'de 3.224 km/s. Ay yüzeyinden
**durgunluktan** kaçış ise $v_{\rm esc}=2.38$ km/s'dir [20]; 100 km dairesel yörüngeden teğetsel impuls 0.677 km/s'dir.
Dünya yüzeyi değeri 11.186 km/s (NASA) ile uyumlu [19] (hesabımız 11.180; $GM/R$ yuvarlaması).

### 6.3 İki impulslu Oberth manevrası (yüksek hızlı kaçış)

Dairesel yörüngeden ($r_0$, $v_c=\sqrt{\mu/r_0}$) **çok yüksek** $v_\infty$ ile kaçmak istendiğinde, tüm yakıtı
bir seferde yakmak en iyi değildir. 1929'da Oberth'un önerdiği **iki impuls**: (i) geriye (retrograde) impulsla
periapsisi $r_i=r_0 k$ ($0<k<1$) olan bir elipse düş; (ii) periapsiste prograde impulsla kaç [15][11][16].

**Doğrudan tek impuls** (dairesel yörüngede teğetsel, $w\equiv v_\infty/v_c$):

$$
\boxed{\;\frac{\Delta v_D}{v_c}=\sqrt{2+w^2}-1\;}
$$

[15][11] (Eq. 7). **İki impulslu dalma:**

$$
\boxed{\;
\frac{\Delta v_2}{v_c}
=\Bigl(1-\sqrt{\frac{2k}{1+k}}\Bigr)
+\Bigl(\sqrt{w^2+\frac{2}{k}}-\sqrt{\frac{2}{k(1+k)}}\Bigr)\;}
$$

[11] (Eq. 11; [15] Eq. 8–10). İlk terim periapsisi düşürme (retrograde) maliyeti, ikinci terim periapsisten
kaçış maliyetidir. İki eğri $w=\sqrt2$ ($v_\infty=v_{\rm esc}=\sqrt2v_c$) noktasında $\Delta v/v_c=1$'de kesişir:

- $w<\sqrt2$ (yavaş kaçış, $v_\infty=0$ dâhil): **tek impuls daha ucuz** [11];
- $w>\sqrt2$: **dalma manevrası daha ucuz**; kazanç $w$ ve dalma derinliği ile büyür [11][15][16].

$k=0.05$ için sayısal (bu notta hesaplandı):

| $w=v_\infty/v_c$ | Tek impuls $\Delta v_D/v_c$ | İki impuls (dalma, $k=0.05$) | Karşılaştırma |
|---|---|---|---|
| 0 (sadece kaçış) | 0.4142 | 0.8438 | dalma %104 daha pahalı |
| 1.0 | 0.7321 | 0.9224 | dalma %26 daha pahalı |
| $\sqrt2=1.414$ | 1.0000 | 1.0000 | eşit (kesişim) |
| 1.5 | 1.0616 | 1.0193 | dalma %4.0 daha ucuz |
| 2.0 | 1.4495 | 1.1525 | dalma %20.5 daha ucuz |
| 3.0 | 2.3166 | 1.5193 | dalma %34.4 daha ucuz |

Ghate'nin 3 mod karşılaştırması ($\xi=1.5$): tek impuls 1.0616 $v_c$; iki impuls ($k=0.45$) 1.0488 $v_c$;
üç impuls (Edelbaum: yükselt–düşür–kaç, $r_i/r_1=3$, $r_{ii}/r_1=0.25$) **0.8906 $v_c$** [11]. Edelbaum
manevrası üç impuls kullanır ve çok yüksek $v_\infty$'de en iyisidir [15]. Teorik olarak $r_{\rm out}\to\infty$,
$r_{\rm in}\to0$ "bi-parabolik" limit, herhangi bir $v_\infty$ için toplam $\Delta v\approx0.41v_c$'ye iner; ancak
uçuş süresi sonsuza gider [15]. NASA'nın iki-yanma (two-burn) raporu bu manevranın dış güneş sistemi ve
yıldızlararası görevlerde yakıt/performans kazancını inceler [16].

**Önemli:** Bu manevra "sadece kaçmak" için değil, **hızlı** kaçmak (yüksek $v_\infty$) içindir. $v_\infty=0$
hedefinde tek periapsis impulsu en ucuzdur [11]. Ayrıca "powered flyby" (Oberth manevrası) bir gezegenin
periapsisinden geçerken yakmak olarak da tanımlanır: hız orada en yüksektir [22][13].

### 6.4 Hohmann transferi + kaçış: iki impuls toplamı

Sık sorulan soru: "LEO'dan önce Hohmann ile yüksek dairesel yörüngeye çıkıp oradan kaçmak daha mı ucuz?"
Cevap: **hayır**. $r_1\to r_2=xr_1$ Hohmann'ı (iki impuls) ve $r_2$'de kaçışı toplarsak (teğetsel, düzlemsel):

$$
\frac{\Delta v_{\rm H+esc}}{v_{c1}}
=\underbrace{\left(\sqrt{\frac{2x}{1+x}}-1\right)}_{\Delta v_1/v_{c1}}
+\underbrace{\frac{\sqrt2-1}{\sqrt x}}_{\Delta v_2/v_{c1}}
$$

(bu notta türetildi; Hohmann $\Delta v$'ları için [6][13]). Sayısal:

| $x=r_2/r_1$ | $\Delta v_1/v_{c1}$ | $\Delta v_2/v_{c1}$ | Toplam | Doğrudan kaçışa göre |
|---|---|---|---|---|
| 1 (transfer yok) | 0 | 0.4142 | 0.4142 | 0% |
| 2 | 0.1547 | 0.2929 | 0.4476 | +%8.1 |
| 5 | 0.2910 | 0.1852 | 0.4762 | +%15.0 |
| 10 | 0.3484 | 0.1310 | 0.4794 | +%15.7 |
| 100 | 0.4072 | 0.0414 | 0.4486 | +%8.3 |
| $\infty$ | 0.4142 | 0 | 0.4142 | 0% (limit) |

Sebep: Oberth kazancı hızın büyük olduğu **küçük $r$**'de maksimumdur; önce yükselmek yakma noktasındaki
$v$'yi düşürür [10][11]. Hohmann transferinin hedefi "kaçış" alınırsa $r_2=\infty$ olur, ikinci impuls sıfıra
gider ve toplam tam olarak tek periapsis impulsu $\Delta v=(\sqrt2-1)v_{c1}$ olur. Literatürdeki "Hohmann ile
kaçış" bu tek-impulslu paraboloit limittir; iki ayrı impuls gerektiren şey Hohmann'ın sonlu bir $r_2$'ye
uygulanmasıdır. (Yüksek $v_\infty$ için alternatif "Hohmann" değil, §6.3'teki dalma manevrasıdır [11].)

### 6.5 Düşük itkili spiral kaçış: $\Delta v\to v_c$

İyon/Hall iticiler gibi $T/W\ll1$ sistemlerde yörünge dairesel kalacak şekilde sürekli teğetsel itki uygulanır.
Quasi-circular yaklaşım: $v\approx v_c=\sqrt{\mu/r}$, $\varepsilon=-\mu/(2r)$, itki yerel yatayda
($\alpha\approx\gamma\ll1$). Enerji denklemi:

$$
\frac{d\varepsilon}{dt}=v_c a_T
\quad\Longrightarrow\quad
\frac{\mu}{2r^2}\frac{dr}{dt}=\sqrt{\frac{\mu}{r}}\,a_T
\quad\Longrightarrow\quad
a_T\,dt=\frac{\sqrt\mu}{2r^{3/2}}\,dr .
$$

İntegre edilirse:

$$
\boxed{\;
\Delta v_{\rm spiral}=\int a_T\,dt
=\sqrt\mu\left(\frac{1}{\sqrt{r_0}}-\frac{1}{\sqrt{r_f}}\right)
=v_{c0}-v_{cf}\;}
$$

$r_f\to\infty$ için $\Delta v_{\rm spiral}\to v_{c0}=\sqrt{\mu/r_0}$ [6]. Bu, MIT 16.522'nin (6) denkleminin
$r\to\infty$ limitidir. Sabit ivme $a_T=a$ için süre:

$$
t_{\rm esc}=\frac{v_{c0}}{a}
$$

[6] (Eq. 4–6; $r(t)$ bu sürede sonsuza ıraksar). Sabit itki $F$'de kütle azaldıkça ivme arttığından süre
kütle bütçesinden bulunur: $t_b=(m_0-m_f)v_e/F$, $m_f=m_0e^{-v_c/v_e}$.

**Oran:** düşük itkili spiral, impulsa göre

$$
\frac{\Delta v_{\rm spiral}}{\Delta v_{\rm imp}}
=\frac{v_c}{(\sqrt2-1)v_c}=\sqrt2+1=2.414
$$

kat $\Delta v$ ister [6]. (Fiziksel sebep: itki sürekli teğetsel olsa da yörünge büyürken hız düşer; yakıt
düşük hızlarda harcanır, Oberth kazancı düşer.)

**Sonlu itkide düzeltme.** MIT 16.522'nin tam sayısal tablosu (sabit açısal ivme $a$, $\epsilon\equiv a/(\mu/r_0^2)$):

| $\epsilon$ | $\Delta v_{\rm esc}/v_0$ |
|---|---|
| $10^{-2}$ | 0.7615 |
| $10^{-3}$ | 0.8657 |
| $10^{-4}$ | 0.9245 |
| $10^{-5}$ | 0.9575 |

$\epsilon\to0$'da 1'e (yani $v_c$'ye) yaklaşır; sonlu itkide değer $v_c$'nin **altındadır**: itki yörünge boyunca
dağılsa da dışmerkezlik artışı ve kaçışa yakın son yanmaların periapsis civarında yoğunlaşması bir miktar
Oberth kazancı sağlar [6]. Ayrıca $\epsilon$ büyüdükçe
quasi-circular varsayım bozulur, yörünge dışmerkezliği artar; $r_{\rm esc}\approx0.85r_0/\sqrt\epsilon$ ve
$(dr/ds)_{\rm esc}\approx0.53$ (dairesellikten uzak) [6]. Pratikte düşük itkili araçlar uzun kaçış yanmasını
**birçok periapsis geçişine bölerek** Oberth kazancını artırır [22].

**LEO 400 km'den iyon itici örneği (bu notta tam sayısal, DOP853, §9.6).** $m_0=1000$ kg, $F=0.1$ N,
$I_{sp}=3000$ s ($v_e=29.42$ km/s), $T/W_0=1.15\times10^{-5}$, yerel yatay itki:
$\Delta v_{\rm req}\approx7.31$ km/s ($0.953\,v_c$), süre 2.05 yıl, yakıt 220 kg. Quasi-circular formül
$\Delta v=v_c=7.67$ km/s, sabit itki kütle bütçesiyle 2.14 yıl, sabit ivme $a_0$ ile 2.43 yıl verir; tam sayısal
sonuç MIT tablosunun $\epsilon\sim10^{-5}$ satırıyla (0.9575) uyumludur. Aynı yörüngeden impulsla kaçış 3.18 km/s
ve 102 kg yakıt ister (aynı $I_{sp}$ ile): $\Delta v$ oranı 2.30, quasi-circular limit 2.414.

**Enerji kriteri.** Spiral boyunca $\varepsilon$ $-\mu/(2r_0)$'dan başlar, $\varepsilon=0$ olduğunda kaçış
eşiği geçilir; entegratörde olay olarak $\varepsilon=0$ kullanılır. Toplam özgül enerji artışı $\mu/(2r_0)$'dır
(400 km'de 29.4 km²/s²); itki işi $\int v\,a_T\,dt$ bunu sağlar.


---

## 7. Sonlu yanma: impuls yaklaşımı ne zaman geçerli?

### 7.1 Ölçekler ve hata kaynakları

Bir yanmanın impuls sayılabilmesi için yanma süresi $t_b$, yörünge karakteristik zamanı $T_{\rm orb}$'dan çok
küçük olmalıdır [15]. 400 km dairesel yörüngede $T_{\rm orb}=2\pi\sqrt{r_0^3/\mu}=5553.6$ s $=92.56$ dk.
Kimyasal üst kademe yanmaları tipik 0.5–10 dk [4]; bu, $t_b/T_{\rm orb}\approx0.005$–0.11 demektir. İmpuls
yaklaşımı bu aralıkta kabul edilebilir; ancak:

1. **Yörünge yanma sırasında değişir:** impuls bir noktada uygulanırken gerçek yanma bir yay boyunca sürer;
   yerçekimi ivmesi ve hız yönü bu sürede değişir. Düzeltme terimleri yerçekimi/yönlendirme için $O(t_b)$,
   geometri için $O(t_b^2)$ ölçeğindedir; yanmayı hedef apsis etrafında **simetrik** (yarısı önce, yarısı sonra)
   başlatmak tek dereceli terimleri büyük ölçüde iptal eder (bu notun önerisi; sayısalda yanma merkezlenmelidir).
2. **Yerçekimi kaybı:** $\Delta v_{\rm grav}=\int g\sin\gamma\,dt$; dikey bileşen varsa $g t_b$ mertebesinde.
   İmpuls modelinde bu terim yoktur [4][23].
3. **Yönlendirme kaybı:** sabit inertial itki yönü ile hız yönü arasında $\alpha$ açılır; $\int(F/m)(1-\cos\alpha)dt$
   kaybı doğar. Hız yönüne teğet itki ($\alpha=0$) bu kaybı sıfırlar [4]; Confraria üç yönlendirme kanunu
   (sabit yön, sabit dönüş, hız boyunca) karşılaştırır ve en kötünün sabit yön olduğunu bulur [14].
4. **Sürükleme:** alçak irtifada $\int(D/m)dt$ [8]; bu notta atmosfer kapalı varsayıldı.
5. **Kütle değişimi:** itki $\Delta v_{\rm thrust}=v_e\ln(m_0/m_1)$; gerçek hız değişimi yukarıdaki kayıplarla azalır.

Confraria, yüksek itkili manevraların "birkaç dakika" sürdüğünü, impuls yaklaşımının hatasının küçük ama
değerlendirilmesi gerektiğini; kayıpların $I_{sp}$, $T/W$ ve yönlendirme kanununa bağlı olduğunu vurgular [14].
Çok uzun (düşük itkili) yanmalarda impuls yaklaşımı tamamen terk edilmelidir [6]. Çoklu apogee yükseltme
manevraları yerçekimi kaybını azaltmak için kullanılabilir [14].

### 7.2 Sayısal deney: 400 km'den sabit itkiyle kaçış

Kurulum (bu notta Python/SciPy `DOP853`, `rtol=1e-10`, `atol=1e-12` ile hesaplandı): 400 km dairesel yörünge
($r_0=6778.1$ km, $v_c=7.6686$ km/s), $m_0=1000$ kg, $I_{sp}=320$ s ($v_e=3.1381$ km/s), sabit itki
$F=m_0a_0$, itki hız yönünde ($\alpha=0$), sürükleme yok. Her $a_0$ için yakıt bitişine kadar entegre edilip
$\varepsilon$ hesaplanır; $\varepsilon=0$ verecek $\Delta v_{\rm req}=v_e\ln(m_0/m_f)$ bisectionla bulunur.
Karşılaştırma: impuls $\Delta v_{\rm id}=(\sqrt2-1)v_c=3.17643$ km/s.

| $a_0$ (m/s²) | $t_b$ (s) | $t_b/T_{\rm orb}$ | gerekli $\Delta v$ (km/s) | impulsa göre fazla | $\int g\sin\gamma\,dt$ (m/s) |
|---|---|---|---|---|---|
| 0.1 | 24 977 | 4.50 | 4.9874 | **+%57.0** | 7275 |
| 0.3 | 7 939 | 1.43 | 4.4654 | +%40.6 | 5623 |
| 1.0 | 2 100 | 0.378 | 3.4723 | +%9.31 | 2267 |
| 3.0 | 671 | 0.121 | 3.2160 | +%1.24 | 395 |
| 10 | 200 | 0.036 | 3.1801 | +%0.12 | 38.2 |
| 30 | 66.6 | 0.012 | 3.17684 | +%0.013 | 4.28 |
| 100 | 20.0 | 0.0036 | 3.17647 | +%0.001 | 0.39 |

Okunacaklar:

- **İmpuls limiti doğrulandı:** $a_0=100$ m/s²'de ($t_b=20$ s, 0.36 yörünge periyodu) gerekli $\Delta v$, impuls
  değerinden %0.001 sapar; $a_0=10$'da %0.12; $a_0=3$'te %1.24. $a_0\to\infty$ limiti tam impuls modelidir [9][4].
- **Kritik eşik:** $a_0\lesssim1$ m/s² ($t_b\gtrsim35$ dk, $\gtrsim0.4$ periyot) olduğunda impuls yaklaşımı
  %10 mertebesinde veya daha fazla hata verir; $a_0=0.1$'de yanma 4.5 yörünge sürer ve "spiral" rejimine geçilir (§6.5) [6].
- **Yerçekimi kaybı sütunu:** $\int g\sin\gamma\,dt$ yalnızca hız denklemindeki terimdir; enerji kaybı
  $\int g v\sin\gamma\,dt=\Delta(\mu/r)$'dır. $a_0=3$'te sütun 395 m/s iken gerekli ek $\Delta v$ yalnızca 40 m/s'dir:
  sabit itkide kütle azalıp ivme arttığı için yakıtın son kısmı daha yüksek hızda harcanır ve bir miktar Oberth
  kazancı (§6.1) yerçekimi kaybını kısmen dengeler. Bu iki nicelik karıştırılmamalıdır; arayüzde ayrı gösterilmelidir.
- **Düşük itkide durum daha da karışık:** $a_0=0.1$'de $\Delta v_{\rm req}<v_c$, çünkü yanma sırasında yörünge
  dışmerkezleşir ve kaçış düşük periapsis etrafında kazanılır; "sabit $v_c$" yalnızca quasi-circular spiraldir [6].

---

## 8. Proje uygulaması: iki mod, arayüz ve veri modeli

### 8.1 Ortak çerçeve

Her iki mod aynı gezegen modelini ve aynı çıktı şemasını kullanmalı: gezegen $\mu$, $R$ (varsa $\omega$, $J_2$),
başlangıç durumu $(\mathbf r_0,\mathbf v_0)$ (inertial), $t_0$, atmosfer (08) ve çarpışma (10) seçenekleri.
İmpuls modu analitik Kepler'ye (03) indirgenebilir; sürekli itki modu ODE entegrasyonu ister (11). İkisinde de
çıktı: $\varepsilon$, $h$, $a,e,r_p,r_a,T$, $v_\infty$ (hiperbolde), yörünge tipi, ground track, enerji eşiği/kaçış
bayrağı, çarpışma/SOI olayları.

### 8.2 Mod A — "Tek impuls + serbest uçuş"

**Girdiler.**

- İmpuls zamanı $t_i$ (varsayılan $t_0$; "periapsiste" seçeneği otomatik $t_p$).
- $\Delta\mathbf v$: (a) büyüklük + yön (prograde, retrograde, radyal dışa/içe, normal, keyfî açı); veya
  (b) inertial bileşenler. Uygulama: $\mathbf v^+=\mathbf v^-+\Delta\mathbf v$, $\mathbf r^+=\mathbf r^-$.
- "Yakıt hesabı" isteğe bağlı: $I_{sp}$ (veya $v_e$) ve $m_0$ verilirse
  $m_1=m_0e^{-\Delta v/v_e}$, yakıt $m_0-m_1$; $m_1<m_{\rm dry}$ ise uyarı. Ters mod: verilen $m_0,m_1$'den
  maksimum $\Delta v=v_e\ln(m_0/m_1)$.
- Fırlatma özel hâli: yüzey/irtifa, enlem, azimut, hız (veya $\Delta v$); dönen gezegende $\mathbf v^-=\omega\times\mathbf r$
  (06); sonra aynı impuls+Kepler akışı.

**Çıktılar.** Önce/sonra $\varepsilon$, $h$, $a,e$, $r_p,r_a$, $T$; $\Delta\varepsilon$; kaçış/hiperbol bayrağı;
$v_\infty=\sqrt{2\varepsilon}$ ($\varepsilon>0$); "oksülasyon elemanları" olarak anlık. Çarpışma kontrolü:
$r_p<R$ ise yüzeyle kesişim (10). Atmosfer açıksa impuls sonrası sayısal entegrasyon (08) ve drag loss.

**Geçerlilik uyarısı.** $t_b$ bilinmiyorsa "impuls anlık kabul edildi" etiketi gösterilir; kullanıcı $F,\dot m$'den
$t_b=(m_0-m_1)v_e/F$ girerse $t_b/T_{\rm orb}$ oranı hesaplanıp $>0.05$ ise "sürekli itki modunu kullan"
uyarısı verilir [15][4].

### 8.3 Mod B — "Sürekli itki"

**Alt modlar.**

| Alt mod | Girdi | Kütle | İtki | Bitiş |
|---|---|---|---|---|
| **Yakıtlı roket (sabit itki)** | $F$ (N), $I_{sp}$ veya $v_e$, $m_0$, $m_{\rm dry}$ | $m(t)=m_0-\dfrac{F}{v_e}t$ | $F$ sabit; $a_T=F/m$ artar | $m=m_{\rm dry}$ veya $t_{\max}$ |
| **Sabit ivme** | $a$ (m/s²), $I_{sp}$ veya $v_e$, $m_0$, $m_{\rm dry}$ | $m(t)=m_0e^{-at/v_e}$ | $F(t)=m(t)a$; $T/W=a/g$ sabit | $m=m_{\rm dry}$ veya $t_{\max}$ |

**İtki yönü seçimi:** sabit inertial vektör; hız yönü (prograde/retrograde); yerel yatay (prograde/retrograde);
radyal dışa/içe; program $\alpha(t)$ (ör. sabit pitch, parçalı doğrusal pitch, gravity-turn $\alpha=0$).
Retrograde, hız yönünün negatifi olarak tanımlanır.

**Girdi kontrolleri.**

- $m_0>m_{\rm dry}>0$, $I_{sp}>0$ (veya $v_e>0$), $F>0$ (veya $a>0$).
- Maksimum $\Delta v_{\rm thrust}=v_e\ln(m_0/m_{\rm dry})$; hedef $\Delta v$ bundan büyükse yakıt yetmez.
- Yüzeyden dikey kalkışta $T/W_0=F/(m_0g_0)>1$; değilse "kalkamaz" uyarısı [9]. Yörüngede bu koşul aranmaz
  (yerçekimi merkezcil ivmeyle dengelenir); yine de $T/W$ bilgi olarak gösterilir.
- Sabit ivmede $a$ çok büyükse yapısal ivme uyarısı; $a\le g$ ise yüzeyden dikey kalkış yapılamaz.

**Çıktılar.** $t_b$, yakıt kütlesi, $m(t)$, $T/W(t)$, itki $\Delta v_{\rm thrust}(t)=v_e\ln(m_0/m(t))$;
$\int(F/m)(1-\cos\alpha)dt$, $\int g\sin\gamma\,dt$, $\int(D/m)dt$; gerçek $v(t)$ ve $\Delta\mathbf v$;
$\varepsilon(t),h(t)$; yakıt bitişinde yörünge elemanları; kaçış zamanı ($\varepsilon=0$ ilk an), maksimum irtifa,
çarpışma/SOI. Yakıt bitince $F=0$ ile serbest uçuş devam eder; istenirse bu andan sonra analitik Kepler ile
hızlı ileri sarma (koast).

### 8.4 Arayüz taslağı (etiketler)

```
İtki modu:        (•) Tek impuls (ani)        ( ) Sürekli itki
  İmpuls:         Δv = [____] km/s   yön: [prograde ▾]   zaman: [0 ▾]
                  [ ] Δv'den yakıt hesapla:  Isp=[____] s, m0=[____] kg
  Sürekli itki:   tür: (•) Yakıtlı roket (sabit F)   ( ) Sabit ivme
                  F = [____] N    veya  a = [____] m/s²
                  Isp = [____] s (veya v_e = [____] km/s)
                  m0 = [____] kg     m_dry = [____] kg
                  yön: [hız yönü ▾]   başlangıç: [t=0 ▾]
                  [ ] yakıt bitince serbest uçuş (varsayılan açık)
Olaylar:          [x] ε=0 (kaçış)  [x] m=m_dry  [x] yüzeye çarpma  [x] SOI çıkışı
Çıktılar:         t_b, yakıt, itki Δv, gerçek Δv, yerçekimi/yönlendirme/sürükleme kayıpları, T/W, ε, h, elemanlar
```

### 8.5 Birleşik kod önerisi

Tek bir `propagate(state, t, mode)` fonksiyonu: `mode="impulse"` ise durumu atlat ve Kepler'e geç;
`mode="thrust"` ise ODE'yi olaylarla entegre et. Doğrulama testleri: (i) $\mu=0$ ve hız yönünde itki ile
$v_f-v_i=v_e\ln(m_0/m_1)$ (sayısal hata $<10^{-10}$); (ii) $F\to\infty$ limitinde impuls çözümüne yakınsama
(§7.2 tablosu); (iii) serbest uçuşta $\varepsilon,h$ sabitliği; (iv) dairesel yörüngede
$\Delta v=(\sqrt2-1)v_c$ impulsunun $\varepsilon=0$ vermesi; (v) yakıt olayında $m=m_{\rm dry}$ ve sonrasında
$F=0$; (vi) sabit ivmede $m(t)=m_0e^{-at/v_e}$'nin sayısal çözümle uyumu.


---

## 9. Sayısal örnekler (derli toplu)

Aşağıdaki sayıların tamamı bu oturumda Python ile üretildi (float64; $GM_\oplus=398600.4418$ km³/s²,
$R_\oplus=6378.1$ km, $GM_{\rm Ay}=4902.8$ km³/s², $R_{\rm Ay}=1737.4$ km; $g_0=9.80665$ m/s²). Kaynaklı
sabitler [19][20]. "Bu notta hesaplandı" etiketi, formülün kaynaklı ve sayının doğrulanabilir olduğunu gösterir.

### 9.1 Dikey atışta yerçekimi kaybı (kaba model)

$v_e=3.0$ km/s, $\Delta v_{\rm id}=v_e\ln(m_0/m_1)=3.0$ km/s → $m_0/m_1=e=2.718$, yakıt yüzdesi %63.2.
$g=9.80665$ m/s² sabit, sürükleme yok.

**Sabit itki (T/W ilk $n$):**

| $n=T/W_0$ | $t_b$ (s) | $\Delta v_{\rm grav}=gt_b$ (m/s) | $v_f=\Delta v_{\rm id}-\Delta v_{\rm grav}$ (km/s) |
|---|---|---|---|
| 1.1 | 175.8 | 1724 | 1.276 |
| 1.2 | 161.1 | 1580 | 1.420 |
| 1.5 | 128.9 | 1264 | 1.736 |
| 2.0 | 96.7 | 948 | 2.052 |
| 3.0 | 64.5 | 632 | 2.368 |
| 5.0 | 38.7 | 379 | 2.621 |
| 10 | 19.3 | 190 | 2.810 |
| 100 | 1.9 | 19 | 2.981 |
| $\infty$ (impuls) | 0 | 0 | 3.000 |

**Sabit ivme (T/W = $\tau$ sabit):** $t_b=\Delta v_{\rm id}/(\tau g)$, $\Delta v_{\rm grav}=\Delta v_{\rm id}/\tau$.

| $\tau=T/W$ | $t_b$ (s) | $\Delta v_{\rm grav}$ (km/s) | $v_f=\Delta v_{\rm id}(1-1/\tau)$ (km/s) |
|---|---|---|---|
| 1.2 | 255.0 | 2.500 | 0.500 |
| 1.5 | 204.0 | 2.000 | 1.000 |
| 2.0 | 153.0 | 1.500 | 1.500 |
| 3.0 | 102.0 | 1.000 | 2.000 |
| 4.0 | 76.5 | 0.750 | 2.250 |
| 5.0 | 61.2 | 0.600 | 2.400 |
| 10 | 30.6 | 0.300 | 2.700 |
| 100 | 3.1 | 0.030 | 2.970 |

**Yorum.** Dikey atışta $T/W=1.2$ ile ideal 3 km/s'nin yalnızca 1.42 km/s'lik kısmı kalır (kayıp %53). $T/W=2$'de kayıp %32,
$T/W=10$'da %6.3 kayıp. Aynı ilk $T/W$'da sabit ivme daha kötüdür (ör. $\tau=2$: 1.5 vs 2.052 km/s) çünkü itki
kısıldığı için yanma daha uzun sürer [9]. Gerçek fırlatmada $T/W$ tipik 1.2–1.5'tir; yerçekimi kaybı ~1.5–2.2 km/s
mertebesindedir [8][23]. Bu tablo "kaba"dır: $g$ sabit, sürükleme yok, dikey; gerçek asansörde hız erkenden
yataylaştırılarak kayıp azaltılır (§5.3).

### 9.2 Dairesel yörüngeden kaçış: öne çıkanlar

| Başlangıç | $r$ (km) | $v_c$ (km/s) | $\Delta v_{\rm esc}=(\sqrt2-1)v_c$ (km/s) |
|---|---|---|---|
| Dünya yüzeyi | 6378.1 | 7.9054 | 3.2745 |
| Dünya 200 km | 6578.1 | 7.7843 | 3.2244 |
| Dünya 300 km | 6678.1 | 7.7258 | 3.2001 |
| Dünya 400 km | 6778.1 | 7.6686 | 3.1764 |
| Ay yüzeyi | 1737.4 | 1.6799 | 0.6958 |
| Ay 100 km | 1837.4 | 1.6335 | 0.6766 |

Tam tablo ve türetme §6.2'dedir. $v_c=7.9$ km/s için 3.2723 km/s; 7.9 yaygın kullanılan yuvarlak değerdir.
Ay yüzeyinden **durgunluktan** kaçış $v_{\rm esc}=2.38$ km/s'dir (NASA; bizim $GM/R$ hesabı 2.3757) [20];
Ay'da 100 km yörüngesinden kaçış ise 0.677 km/s'dir (Dünya'dakinin ~1/4.7'i; $v_c$ oranı $\sqrt{(GM_M/R_M)/(GM_E/R_E)}\approx0.213$).

### 9.3 Kütle oranları: kimyasal vs iyon

$m_0/m_1=e^{\Delta v/v_e}$, yakıt yüzdesi $1-e^{-\Delta v/v_e}$ [21].

| $I_{sp}$ (s) | $v_e$ (km/s) | $\Delta v=3.2$ km/s: $m_0/m_1$ | yakıt % | $\Delta v=7.31$ km/s: $m_0/m_1$ | yakıt % |
|---|---|---|---|---|---|
| 300 | 2.942 | 2.967 | 66.3 | 12.00 | 91.7 |
| 320 | 3.138 | 2.772 | 63.9 | 10.27 | 90.3 |
| 450 | 4.413 | 2.065 | 51.6 | 5.241 | 80.9 |
| 3000 | 29.42 | 1.115 | 10.3 | 1.282 | 22.0 |

Yorum: tek kademeli kimyasal roketle 3.2 km/s (LEO'dan kaçış) için %64 yakıt gerekir; $I_{sp}=450$ s'de %52.
İyon iticiyle aynı $\Delta v$ %10 yakıt ister, ama 7.31 km/s'lik **düşük itkili** kaçış için bile %22 yakıt
yeterlidir (süre 2 yıl). Kimyasal ile 7.31 km/s'lik düşük itkili kaçışı yapmak $I_{sp}=320$ s'de $m_0/m_1\approx10.3$,
$I_{sp}=450$ s'de 5.24 ister — bu yüzden düşük itkili kaçış pratikte elektrik iticilerle yapılır [6][28].

### 9.4 Adım adım örnek: 400 km'den tek impulsla kaçış

1. $r_0=R+400=6778.1$ km.
2. $v_c=\sqrt{\mu/r_0}=\sqrt{398600.4418/6778.1}=7.6686$ km/s.
3. $v_{\rm esc}=\sqrt2\,v_c=10.8450$ km/s.
4. $\Delta v=(10.8450-7.6686)=3.1764$ km/s (aynı zamanda $(\sqrt2-1)v_c$).
5. Enerji kontrolü: $\Delta\varepsilon=v_c\Delta v+\tfrac12\Delta v^2=7.6686\cdot3.1764+5.044=24.36+5.04=29.40$ km²/s²;
   başlangıç $\varepsilon_0=-\mu/(2r_0)=-29.40$ → $\varepsilon^+=0$ ✓.
6. $I_{sp}=320$ s → $v_e=3.1381$ km/s; $m_0/m_1=e^{3.1764/3.1381}=e^{1.0122}=2.7517$.
7. $m_0=1000$ kg → $m_1=363.4$ kg, yakıt $m_p=636.6$ kg (%63.7).
8. $I_{sp}=450$ s → $m_0/m_1=2.054$; $m_p=513$ kg (%51.3). $I_{sp}=3000$ s → $m_0/m_1=1.114$; $m_p=102$ kg
   (ama itki küçükse yanma yıllar sürer, §9.6).

### 9.5 Oberth / Hohmann / spiral karşılaştırması (özet)

Dairesel yörüngeden ($v_c$) kaçış için toplam $\Delta v/v_c$:

| Strateji | Koşul | $\Delta v/v_c$ |
|---|---|---|
| Tek prograde impuls (dairesel yörünge) | herhangi | **0.4142** |
| Hohmann $r_1\to2r_1$, sonra kaçış | $x=r_2/r_1=2$ | 0.4476 (+%8.1) |
| Hohmann $r_1\to10r_1$, sonra kaçış | $x=10$ | 0.4794 (+%15.7) |
| İki impuls "dalma" (Oberth manevrası) | $v_\infty=2v_c$, $r_i/r_0=0.05$ | 1.1525 (doğrudan 1.4495; %20.5 kazanç) |
| İki impuls dalma | $v_\infty=3v_c$, $r_i/r_0=0.05$ | 1.5193 (doğrudan 2.3166; %34.4 kazanç) |
| Üç impuls Edelbaum | $v_\infty=1.5v_c$, $r_i/r_1=3$, $r_{ii}/r_1=0.25$ | 0.8906 (tek impuls 1.0616) [11] |
| Düşük itkili spiral (quasi-circular) | $v_\infty=0$ | **1.0000** (impulsun 2.414 katı) |

Not: İki impuls dalma, $v_\infty=0$ için 0.8438 $v_c$ ile tek impulstan kötüdür; sadece $v_\infty>\sqrt2v_c$'de
avantajlıdır [11].

### 9.6 Düşük itkili iyon iticiyle kaçış: 400 km, $m_0=1000$ kg, $F=0.1$ N, $I_{sp}=3000$ s

$v_e=29.42$ km/s, $a_0=F/m_0=10^{-4}$ m/s², $T/W_0=1.15\times10^{-5}$ (400 km'de $g=8.678$ m/s²).
Başlangıç $v_c=7.6686$ km/s.

| Model | $\Delta v$ (km/s) | Süre | Yakıt (kg) | $m_0/m_1$ |
|---|---|---|---|---|
| İmpuls (tek prograde) | 3.1764 | ~0 (anlık) | 102.3 | 1.1140 |
| Quasi-circular, sabit ivme $a_0=10^{-4}$ m/s² | $v_c=7.6686$ | $v_c/a_0=2.430$ yıl | 229.5 | 1.2978 |
| Quasi-circular, sabit itki $F=0.1$ N, $\Delta v=v_c$ | 7.6686 | $(m_0-m_1)v_e/F=2.139$ yıl | 229.5 | 1.2978 |
| **Tam sayısal, sabit itki, yerel yatay itki** | **7.31** | **2.051 yıl** | **220.0** | **1.2821** |

Son satır: DOP853 ile yakıt bitişine kadar entegre edilip $\varepsilon=0$ olacak $\Delta v$ bisectionla
bulundu (bu notta). MIT 16.522 tablosunda $\epsilon\sim10^{-5}$ için $\Delta v_{\rm esc}/v_c=0.9575$ [6];
bizim $7.31/7.6686=0.953$ (ivme sabit itkide %30 arttığı için biraz daha düşük). Quasi-circular "$\Delta v=v_c$"
kuralı limit değerdir; sonlu itkide gerçek değer biraz altındadır [6]. Süre ~2 yıl, yakıt 220 kg; kimyasal
impuls aynı yörüngeden 102 kg isterdi (ama önce kimyasal bir üst kademeyle 3.18 km/s yanabilme imkânı gerekir).
$T/W\sim10^{-5}$ olduğundan yerçekimi kaybı terimi $\int g\sin\gamma\,dt$ spiral boyunca büyüktür; enerji
hesabında bu terim yerçekimi potansiyeline gider, "kayıp" değildir (§5.1).

### 9.7 Sonlu yanma tablosu

§7.2'deki tablo: 400 km dairesel yörüngeden sabit itkiyle, $I_{sp}=320$ s, $m_0=1000$ kg; $a_0$ arttıkça gerekli
$\Delta v$ 4.987 → 3.1764 km/s'e yakınsar. Özet: $a_0=0.1$ m/s² (4.5 yörünge) +%57; $a_0=1$ (0.38 yörünge)
+%9.3; $a_0=10$ (0.036 yörünge) +%0.12; $a_0=100$ +%0.001. İmpuls yaklaşımı kimyasal yanmalarda (dakikalar)
iyi, düşük itkilide kötüdür [4][14][15].


---

## 10. Python notları

### 10.1 Tasarım kararları

1. **Birimler:** iç hesap km, km/s, s, kg; $\mu$ km³/s²; $v_e$ km/s; **$F$ Newton** (kg·m/s²) →
   $a_T=F/m$ m/s², km/s²'ye çevirirken $/1000$. $I_{sp}$ s → $v_e=I_{sp}g_0$ m/s → $/1000$ km/s.
   Bu tek dönüşüm noktası hataların en sık kaynağıdır.
2. **Durum:** sürekli itkide $\mathbf y=(x,y,v_x,v_y,m)$; istenirse $(\Delta v_{\rm grav},\Delta v_{\rm steer})$
   biriktiricileri eklenir. $m$'yi ilk denklemde taşımak yakıt olayını doğal kılar; sabit itkide $m(t)$ analitik
   de olduğundan isteğe bağlı olarak $m$ taşınmadan 4-B entegre edilip $t_b$ sonrası $F=0$ yapılabilir.
3. **Olaylar:** `fuel_out(t,y)=y[4]-mf` (`terminal=True, direction=-1`); hedef enerji için
   `eps(t,y)=0.5*(vx²+vy²)-MU/r` (termal olmayan, ilk kökü loglamak için `direction=+1`); çarpışma
   `r-R` (`direction=-1`). Yakıt bitişinden sonra $F=0$ ile yeni entegrasyon veya tek entegrasyonda `if` —
   olayda durdurup yeni entegrasyon daha temizdir (süreksizlik adımını kontrol eder).
4. **İtki yönü fonksiyonu:** `thrust_dir(y, mode)`; sabit inertial için sabit birim vektör (dünya çerçevesinde
   yönlendirme kullanıcı girdisi), hız yönü `v/|v|`, yerel yatay `(-y,x)/r` (2-B düzlemde prograde), radyal
   `(x,y)/r`, program açısı ayrı bir fonksiyon. Yön fonksiyonu durum vektöründen bağımsız test edilebilir olmalı.
5. **Entegratör:** `DOP853`, `rtol=1e-10`–`1e-12`, `atol=1e-12`; yanma ve serbest uçuşta en az 20–50 adım/yörünge
   (11). RK4 sabit adım eğitim ve doğrulama içindir; $F\to\infty$ limit testinde adım $t_b/100$'den küçük seçilmeli.
6. **İmpuls modu:** atlama $\mathbf v^+=\mathbf v^-+\Delta\mathbf v$; ardından analitik Kepler (03) veya
   sürükleme açıksa sayısal. "Yakıt hesabı" $m_1=m_0e^{-\Delta v/v_e}$.
7. **Sabit ivme modu:** $m(t)=m_0e^{-at/v_e}$, $F(t)=m(t)a$ ile ya $F$'yi zamanın fonksiyonu yap ya da
   $m$'yi analitik kullan; bitiş $t_b=(v_e/a)\ln(m_0/m_{\rm dry})$; $\Delta v_{\rm thrust}=a t_b$.

### 10.2 Çalışır iskelet (bu oturumda test edildi)

```python
# roket_itti.py  --  numpy + scipy; 2026-12-27'de bu makinede çalıştırıldı
import numpy as np
from scipy.integrate import solve_ivp

G0, MU, RE = 9.80665, 398600.4418, 6378.1   # m/s^2, km^3/s^2, km
R0 = RE + 400.0                              # 400 km dairesel yörünge

def rocket_dv(m0, m1, ve):                    # ve [km/s] -> [km/s]
    return ve * np.log(m0 / m1)
def mass_ratio(dv, ve):  return np.exp(dv / ve)
def prop_fraction(dv, ve): return 1.0 - np.exp(-dv / ve)
def burn_time(m0, mf, ve, F):                 # F [N], ve [km/s] -> [s]
    return (m0 - mf) * ve * 1000.0 / F

def thrust_dir(y, mode):
    """2-B düzlemde itki birim vektörü. y = [x,y,vx,vy,...]"""
    x, yy, vx, vy = y[:4]
    r, v = np.hypot(x, yy), np.hypot(vx, vy)
    if mode == "vel":    return vx/v, vy/v          # hız yönü (prograde)
    if mode == "retro":  return -vx/v, -vy/v        # retrograde
    if mode == "horiz":  return -yy/r, x/r          # yerel yatay, prograde
    if mode == "radial": return x/r, yy/r           # radyal dışa
    if mode == "fixed":  return 1.0, 0.0            # sabit inertial
    raise ValueError(mode)

def propagate(a0, dv_id, mode="vel", Isp=320.0, m0=1000.0):
    """a0: ilk itki ivmesi [m/s^2]; dv_id: roket denklemi hedefi [km/s].
    Sabit itki F = m0*a0; yakit bitince (m=mf) entegrasyon durur."""
    ve = Isp * G0 / 1000.0               # km/s
    mf = m0 * np.exp(-dv_id / ve)        # yakıt bitiş kütlesi
    F  = m0 * a0                         # N
    def f(t, y):
        x, yy, vx, vy, m, gl, sl = y
        r, v = np.hypot(x, yy), np.hypot(vx, vy)
        ux, uy = thrust_dir(y, mode)
        aT = F / m / 1000.0              # km/s^2
        gl_dot = (MU / r**2) * (x*vx + yy*vy) / (r*v)   # g sin(gamma)
        sl_dot = aT * (1.0 - (ux*vx + uy*vy) / v)       # steering
        return [vx, vy,
                -MU*x/r**3 + aT*ux, -MU*yy/r**3 + aT*uy,
                -F / (ve*1000.0), gl_dot, sl_dot]
    def fuel_out(t, y):                  # olay: yakit bitti
        return y[4] - mf
    fuel_out.terminal, fuel_out.direction = True, -1
    tb = burn_time(m0, mf, ve, F)
    s = solve_ivp(f, (0.0, 1.5*tb), [R0, 0, 0, np.sqrt(MU/R0), m0, 0, 0],
                  method="DOP853", rtol=1e-10, atol=1e-12, events=fuel_out)
    x, yy, vx, vy, m, gl, sl = s.y[:, -1]
    r, v = np.hypot(x, yy), np.hypot(vx, vy)
    return dict(t=s.t[-1], r=r, v=v, eps=0.5*v*v - MU/r,
                gl=gl*1000.0, sl=sl*1000.0, m=m)

def dv_needed(a0, mode="vel", Isp=320.0, m0=1000.0):
    """epsilon=0 (kacis) icin gereken roket-denkligi dv'si; bisection."""
    lo, hi = 1.0, 12.0
    for _ in range(30):
        mid = 0.5*(lo + hi)
        if propagate(a0, mid, mode, Isp, m0)["eps"] < 0: lo = mid
        else: hi = mid
    return mid

if __name__ == "__main__":
    vc = np.sqrt(MU/R0); dv_imp = (np.sqrt(2)-1)*vc
    print("vc=%.4f  impuls dv=%.4f km/s" % (vc, dv_imp))
    for a0 in (0.1, 1.0, 10.0, 100.0):
        d = propagate(a0, dv_imp)
        print("a0=%6.1f  t_b=%8.1f s  eps(dv_imp)=%+8.4f  dv_req=%.4f km/s"
              % (a0, d["t"], d["eps"], dv_needed(a0)))
```

Çıktı (bu oturum):

```
vc=7.6686  impuls dv=3.1764 km/s
a0=   0.1  t_b= 19976.8 s  eps(dv_imp)= -9.4538  dv_req=4.9874 km/s
a0=   1.0  t_b=  1997.7 s  eps(dv_imp)= -2.6099  dv_req=3.4723 km/s
a0=  10.0  t_b=   199.8 s  eps(dv_imp)= -0.0395  dv_req=3.1801 km/s
a0= 100.0  t_b=    20.0 s  eps(dv_imp)= -0.0004  dv_req=3.1765 km/s
```

Not: `eps(dv_imp)` sütunu, yanma süresince yörünge değiştiği için aynı $\Delta v$'nin sonuç enerjisinin
ne kadar eksik kaldığını gösterir; $\Delta v_{\rm req}$ bunu kapatacak değerdir. `fuel_out` olayı sayesinde
entegrasyon yakıt bitiminde durur; `m` son değeri $m_f$'dir (test: `abs(sol.y[4,-1]-mf)`~$10^{-12}$).
> **Not:** Kod dairesel yörüngeden ($v>0$) başlar. Yüzeyden **sıfır hızla** kalkış için `thrust_dir` ve
> `gl_dot`'ta $v$ sıfıra bölünmesin: `v = max(np.hypot(vx,vy), 1e-12)` kullanın.

### 10.3 Doğrulama checklist'i

- **$\mu=0$ testi:** yerçekimi kapatılıp `mode="vel"` ile sabit itki verilirse
  $v_f-v_i=v_e\ln(m_0/m_1)=\Delta v_{\rm id}$ olmalı (hata $<10^{-10}$). Bu, roket denkleminin sayısal kanıtıdır [1][2].
- **İmpuls limiti:** $a_0=10,30,100$ m/s² için $\Delta v_{\rm req}\to3.17643$ km/s (§7.2). $a_0$'ı 10 kat
  artırmak sapmayı ~100 kat azaltır (hata $\propto a_0^{-2}$ beklenir; $a_0\ge1$'de tablo bunu doğrular).
- **Enerji kontrolü:** serbest uçuşta (itki kapalı, sürükleme yok) $|\varepsilon(t)-\varepsilon_0|$ ve
  $|\mathbf h(t)-\mathbf h_0|$ integratör toleransı mertebesinde sabit; itki açıkken
  $\varepsilon(t)=\varepsilon_0+\int(F/m)v\cos\alpha\,dt$ (sayısal integralle karşılaştır).
- **Kapalı form limitleri:** dairesel yörüngede teğetsel impuls $\Delta v=(\sqrt2-1)v_c$ → $\varepsilon=0$ (0.41421356);
  radyal impuls $u=v_c$ → $\varepsilon=0$; teğetsel impuls $e=(v'/v_c)^2-1$ (2.4).
- **Yakıt olayı:** $m=m_{\rm dry}$ anı $t_b=(m_0-m_f)v_e/F$'ye eşit (sabit itki); sonrasında $F=0$ ve $m$ sabit.
- **Sabit ivme:** $m(t)=m_0e^{-at/v_e}$, $t_b=(v_e/a)\ln(m_0/m_f)$; $\Delta v_{\rm thrust}=a t_b$.
- **Birim testleri:** $I_{sp}=3000$ s → $v_e=29.41995$ km/s; $1$ gün $=86400$ s; $1$ yıl $=365.25$ gün;
  $v_c(400\text{ km})=7.66858$ km/s; $T_{\rm orb}=5553.58$ s.

### 10.4 Proje entegrasyon notları

- `orbit_tool` durum vektörünü $(\mathbf r,\mathbf v)$ tutuyorsa sürekli itkide kütleyi ayrı bir `fuel` durumu
  olarak ekleyin; `m`'yi yörünge elemanlarından türetmeyin.
- İmpuls modu ile sürekli itki modu **aynı çıktı şemasını** döndürmeli: `eps`, `h`, `a`, `e`, `rp`, `ra`, `T`,
  `dv_thrust`, `dv_grav`, `dv_steer`, `dv_drag`, `t_burn`, `fuel_used`, `t_escape`, `v_inf`.
- Sürekli itkide yakıt bitince yörünge elemanları son kez hesaplanır; sonraki serbest uçuşta enerji korunumu
  testi otomatik çalıştırılabilir.
- "Impuls ≈ sürekli limit" butonu: aynı `dv_id` için $a_0$'ı $10\times$ artırıp sonucu impulsla karşılaştır;
  fark %1'in altındaysa "impuls uygun" etiketi göster.
- Fırlatma modu (04) tek impulsluk özel hâl olarak aynı `impulse()` fonksiyonunu kullanmalı; dönen gezegen
  hızı $\Omega\times r$ (06) opsiyonel eklenir; atmosfer açıksa (08) impuls sonrası sürekli entegrasyon gerekir.


---

## 11. Formül tablosu (hızlı başvuru)

| Bağıntı | Anlam | Kaynak |
|---|---|---|
| $\mathbf r^+=\mathbf r^-,\ \mathbf v^+=\mathbf v^-+\Delta\mathbf v$ | İmpuls tanımı; konum değişmez | [12][13] |
| $\Delta\varepsilon=\mathbf v^-\cdot\Delta\mathbf v+\tfrac12\lvert\Delta\mathbf v\rvert^2$ | İmpulsun özgül enerji kazancı | [22][13] |
| $\Delta\varepsilon=v_r\Delta v_r+v_\theta\Delta v_\theta+\tfrac12(\Delta v_r^2+\Delta v_\theta^2)$ | Kutupsal bileşenlerle | [13] |
| $1/a^+=2/r-v^{+2}/\mu$ | Vis-viva; impuls sonrası $a$ | [12] |
| $e^+=\sqrt{1+2\varepsilon^+h^{+2}/\mu^2}$ | Dışmerkezlik | [12][10] |
| $e=\lvert rv_t^2/\mu-1\rvert$ (apsiste teğetsel impuls) | Apsis formülü | bu not |
| $e=(v'/v_c)^2-1$ (daireselden prograde) | Dairesel + teğetsel impuls | bu not |
| $e=u/v_c,\ \Delta\varepsilon=\tfrac12u^2$ (daireselden radyal) | Radyal impuls | [12] |
| $\Delta v=v_e\ln(m_0/m_1)=I_{sp}g_0\ln(m_0/m_1)$ | Tsiolkovsky (dış kuvvetsiz, hız boyunca) | [1][2][21] |
| $m_0/m_1=e^{\Delta v/v_e}$ | Kütle oranı | [21][26] |
| $m_p=m_0(1-e^{-\Delta v/v_e})$ | Yakıt kütlesi | [21] |
| $F=\dot m v_e,\ v_e=u+A_e(p_e-p_0)/\dot m$ | İtki ve efektif egzoz hızı | [3][2] |
| $I_{sp}=F/(\dot m g_0)=v_e/g_0$ | Özgül impuls | [3][24] |
| $\dot m=F/v_e$ | Kütle akışı | [3] |
| $\Delta v=v_e\ln(m_0/m_1)-g t_b$ (sabit $g$, dikey) | Yerçekimi düzeltmeli roket denklemi | [1][2] |
| $\ddot{\mathbf r}=-\mu\mathbf r/r^3+(F/m)\mathbf u+\mathbf a_D$ | Sürekli itki hareket denklemi | [9] |
| $\dot m=-F/v_e$ | Sürekli itkide kütle | [9] |
| $m(t)=m_0-(F/v_e)t$, $t_b=(m_0-m_1)v_e/F$ | Sabit itki | bu not; [9] |
| $m(t)=m_0e^{-at/v_e},\ t_b=(v_e/a)\ln(m_0/m_1)$ | Sabit ivme | [9] |
| $T/W=F/(m g(r)),\ g(r)=\mu/r^2$ | İtki/ağırlık | [9][5] |
| $v_f-v_i=v_e\ln(m_0/m_1)-\Delta v_{\rm steer}-\Delta v_{\rm grav}-\Delta v_{\rm drag}$ | Hız bütçesi | [4][23][9] |
| $\Delta v_{\rm grav}=\int g\sin\gamma\,dt$ | Yerçekimi kaybı | [4][7][23] |
| $\Delta v_{\rm steer}=\int(F/m)(1-\cos\alpha)dt$ | Yönlendirme kaybı | [4] |
| $\Delta v_{\rm drag}=\int(D/m)dt$ | Sürükleme kaybı | [8][23] |
| $\dot\varepsilon=\mathbf v\cdot(\mathbf a_T+\mathbf a_D)$ | Enerji denklemi (yerçekimi iptal) | [22] |
| $\dot{\mathbf h}=\mathbf r\times(\mathbf a_T+\mathbf a_D)$ | Açısal momentum | [12] |
| $\Delta v_{\rm esc}=(\sqrt2-1)v_c$ (dairesel yörünge) | Tek impulsla kaçış | [13][10] |
| $\Delta v_D/v_c=\sqrt{2+w^2}-1$ | Doğrudan kaçış ($w=v_\infty/v_c$) | [15][11] |
| $\Delta v_2/v_c=(1-\sqrt{2k/(1+k)})+(\sqrt{w^2+2/k}-\sqrt{2/[k(1+k)]})$ | İki impuls dalma | [11][15] |
| $\Delta v_{\rm H+esc}/v_{c1}=\sqrt{2x/(1+x)}-1+(\sqrt2-1)/\sqrt x$ | Hohmann + kaçış | bu not; [6] |
| $\Delta v_{\rm spiral}=v_{c0}-v_{cf}\to v_c$ | Düşük itkili spiral | [6] |
| $t_{\rm esc}=v_c/a$ (sabit ivme) | Spiral kaçış süresi | [6] |
| $\varepsilon=0$ | Kaçış enerji kriteri | [10][5] |

---

## 12. Tuzaklar ve yaygın yanlışlar

1. **"Roket denklemi gerçek hız değişimini verir."** Hayır: $v_e\ln(m_0/m_1)$ itkinin sağladığı $\Delta v$'dir;
   yerçekimi, sürükleme ve yönlendirme kayıpları çıkarılır (§5) [4][23]. Yörünge elemanları gerçek $\mathbf v$'den
   hesaplanır.
2. **"$\Delta v$ vektörel bir hız değişimidir."** Roket denklemi skaler bir bütçedir; aynı $\Delta v$ farklı
   yönlerde farklı yörünge verir (§2.2). İtki yönü bilinmeden yörünge değişimi hesaplanamaz [12].
3. **"$I_{sp}$ saniye ise hız değil; $g$ ile çarpmaya gerek yok."** $v_e=I_{sp}g_0$; $g_0=9.80665$ tanımlıdır,
   yerel $g(r)$ değildir [19][24]. $I_{sp}$'yi deniz seviyesi/vakum karıştırmak (ör. SSME 366 s vs 452 s) büyük hata
   yapar [3][29].
4. **"Yerçekimi kaybı = potansiyel enerji."** Değil: potansiyel enerji $\Delta(\mu/r)$ geri kazanılabilir;
   yerçekimi kaybı $\int g\sin\gamma\,dt$ geri dönüşsüzdür [8]. Stanford bütçesinde 0.47 km/s potansiyel,
   2.2 km/s yerçekimi kaybı ayrı kalemlerdir [8].
5. **"Yerçekimi kaybı her zaman $gt_b$."** Yalnızca dikey atışta ($\gamma=90^\circ$) ve sabit $g$'de. Eğik/yatay
   uçuşta $\int g\sin\gamma\,dt$; yatayda sıfır, dalışta negatif [4][23].
6. **"İmpuls her zaman geçerli."** $t_b/T_{\rm orb}\lesssim0.05$ için iyi; $a_0\lesssim1$ m/s²'de hata %10+,
   iyon iticide tamamen geçersiz [15][4][6][14].
7. **"Düşük itkili spiral de 0.414 $v_c$ ister."** Hayır: quasi-circular spiral $\Delta v\to v_c$, impulsun
   $\sqrt2+1=2.414$ katı [6]. Sonlu itkide değer $v_c$'nin biraz **altında** olabilir (Oberth), asla "hızlı
   kaçış" kadar düşük değil (§6.5).
8. **"Oberth manevrası (dalma) her zaman daha iyidir."** Sadece $v_\infty>v_{\rm esc}=\sqrt2v_c$ için; sadece
   kaçışta tek prograde impuls en ucuz [11]. Geçiş $v_\infty=\sqrt2v_c$, $\Delta v=v_c$'dir [11].
9. **"Hohmann ile kaçış daha ucuz."** Sonlu $r_2$'ye Hohmann + oradan kaçış, doğrudan kaçıştan pahalıdır
   (§6.4); Hohmann hedefi $\infty$ alınırsa ikinci impuls sıfırlanır, tek periapsis impulsu kalır [10][11].
10. **"Sabit ivme ile sabit itki aynı şey."** Aynı propellant/Δv için farklı süre ve farklı yerçekimi kaybı:
    sabit ivmede itki kısılır, yanma uzar, kayıp artar (§9.1) [9].
11. **"$T/W$ yüksekse her şey iyi."** Motor/taşıt kütlesi, yapısal yük, mürettebat ivmesi ve sürükleme
    nedeniyle optimum vardır; motor kütlesi dahil edilince optimum $a_0/g\approx3$–4 bulunur [5]; atmosferde
    erken yatma sürüklemeyi artırır [8][14].
12. **"Azalan kütle sadece $m(t)$'yi değiştirir, $g$ sabittir."** $g(r)=\mu/r^2$; 400 km'de %11.6 düşer;
    ayrıca $v_e$ basınçla değişir [3]. Uzun/düşük itkili uçuşlarda ikisi de önemlidir (§3.4).
13. **"Kütle akışı $\dot m$ pozitif, $\dot m=F/v_e$."** Kütle azalır: $\dot m=-F/v_e$ (negatif); roket
    denkleminde $dm<0$ kullanılır [1]. İşaret hatası $\ln(m_1/m_0)$'ı negatif yapar.
14. **"Oberth enerjiyi bedava üretir."** Egzozun kinetik enerjisi azalır; toplam enerji korunur [22].
15. **"Dönen Dünya'nın hızı yok sayılır."** Ekvatorda 465 m/s'lik doğu hızı kaçış $\Delta v$'sini ~0.4 km/s
    azaltır; yanlış yöne fırlatmak artırır (06) [13].
16. **"İtki yönü = hız yönü varsayımı her zaman doğru."** Sabit inertial itki yönünde $\alpha$ büyür,
    $\Delta v_{\rm steer}$ ve hatta hedefe ulaşamama olur; yön kanunu açıkça seçilmelidir [14].
17. **"Yakıt bitince entegrasyon biter."** Bitmez: $F=0$ ile serbest uçuş devam eder; kaçış/çarpışma/apoapsis
    olayları aranır. Arayüzde "yakıt bitince serbest uçuş" varsayılan açık olmalı.
18. **"Enerji korunumu her modda test edilir."** İtki açıkken $\varepsilon$ artar; korunum testi yalnızca itki
    kapalı ve sürükleme yokken yapılır [22]. İtki açıkken $\varepsilon(t)-\varepsilon_0-\int(F/m)v\cos\alpha\,dt=0$
    test edilmelidir.
19. **"Yuvarlak $v_c=7.9$ km/s ile hassas hesap."** 400 km'de gerçek $v_c=7.6686$ km/s; 7.9 yüzey değerine
    yakındır. $\Delta v$ farkı 0.096 km/s (3.2%); örneklerde yörünge yüksekliği belirtilmelidir.
20. **"Ay'dan kaçış 2.38 km/s her yerden."** 2.38 km/s yüzeyden durgunluktan kaçıştır [20]; 100 km dairesel
    yörüngeden teğetsel impuls 0.677 km/s'dir (bizim hesap).

---

## 13. Kaynaklar

> Erişim tarihi: **2026-12-27**. Numaralar metindeki `[n]` ile birebir eşleşir. Bu oturumda SearXNG motorları
> (duckduckgo/google cse) zaman aşımına düştü; aramalar yedek `websearch` ile, sayfa/PDF okumaları doğrudan
> `webfetch`/`curl` + `pdftotext` ile yapıldı. Aşağıdaki 1–29 numaralı kaynakların her biri bu oturumda en az
> kısmen okundu (HTML/PDF); sayısal iddialar ayrıca bu notun Python hesabıyla doğrulandı. Korsan arşiv kullanılmadı.

**Açık ders notları, ders kitapları, üniversite kaynakları**

1. OpenStax, *University Physics Volume 1*, §9.7 Rocket Propulsion — türetim, $\Delta v=u\ln(m_0/m)$, yerçekimli $u\ln(m_0/m)-g\Delta t$. https://openstax.org/books/university-physics-volume-1/pages/9-7-rocket-propulsion
2. NASA, *Ideal Rocket Equation* (Beginner's Guide to Aeronautics) — $V_{eq}$, $MR$, $\Delta u=V_{eq}\ln MR-g_0t_b$. https://www.nasa.gov/aeronautics/aeronautics-stem/bga/ideal-rocket-equation/
3. NASA, *Specific Impulse* — $F=\dot m V_{eq}$, $V_{eq}=V_e+A_e(p_e-p_0)/\dot m$, $I_{sp}=F/(\dot m g_0)$. https://www.nasa.gov/aeronautics/aeronautics-stem/bga/specific-impulse
4. MIT OpenCourseWare 16.512 *Rocket Propulsion*, Lecture 32 (M. Martinez-Sanchez) — impulsif itki, yerçekimi kaybı, Eq. (9)–(10), gravity turn, $n=3$ örneği. https://ocw.mit.edu/courses/16-512-rocket-propulsion-fall-2005/e49a0b602e0e2a7828ba86be8a8fba07_lecture_32.pdf
5. MIT OpenCourseWare 16.50 *Introduction to Propulsion Systems*, Lecture 1 — roket denklemi, yerçekimi kaybı, motor kütlesiyle optimum $a_0/g\approx3$–4. https://ocw.mit.edu/courses/16-50-introduction-to-propulsion-systems-spring-2012/aae531b188bc97d45407b2c4303940e5_MIT16_50S12_lec1.pdf
6. MIT OpenCourseWare 16.522 *Space Propulsion*, Lecture 6 — *Analytical Approximations for Low Thrust Maneuvers*; spiral $\Delta v\to v_0$, $t_{\rm esc}=v_0/a_\theta$, sayısal tablo. https://ocw.mit.edu/courses/16-522-space-propulsion-spring-2015/7f725e54b9be201164d56ebbd5e08023_MIT16_522S15_Lecture6.pdf
7. Stanford AA284a *Advanced Rocket Propulsion*, Lecture 7b *Gravitational Loss* (A. Karabeyoglu) — yerçekimi kaybı türetimi, sabit ivme formülü, sonuçlar. https://web.stanford.edu/~cantwell/AA284A_Course_Material/Karabeyoglu%20AA%20284A%20Lectures/AA284a_Lecture7_Gravity_Loss.pdf
8. Stanford AA284a, Lecture 7 *Launch Trajectories* (A. Karabeyoglu) — 400 km kutupsal LEO bütçesi: 7.67 + 0.47 + 2.2 + 0.1 = 10.44 km/s; potansiyel vs yerçekimi kaybı. https://web.stanford.edu/~cantwell/AA284A_Course_Material/Karabeyoglu%20AA%20284A%20Lectures/AA284a_Lecture7.pdf
9. D. Ghate, *Rockets: Staging and Gravity Loss* (MDO Lab ders notu) — roket denklemi, kütle oranı, dikey atış, sabit itki vs sabit ivme, PSLV örneği. https://devendra-ghate.github.io/courses/afm/notes/28-rocket.html
10. D. Ghate, *Escape* (MDO Lab) — $\Delta v_{\rm esc}(f)$ minimumu periapsis, $e=0.9$ tablosu, $\Delta v=3.2001$ km/s ($r_p=6678$ km), kütle oranı. https://devendra-ghate.github.io/courses/sfm/sfm-slides/escape.html
11. D. Ghate, *Advanced Manoeuvres* (MDO Lab, PDF) — tek/iki/üç impulslu kaçış, Eq. (10)–(13), $v_\infty=v_{\rm esc}$ geçişi, Tablo 6. https://devendra-ghate.github.io/courses/sfm/sfm-slides/advanced-maneuvers.pdf
12. B. Vatankhahghadim, AER506 *Orbital Manoeuvres*, Lecture 8 (University of Toronto) — impuls tanımı, radyal/teğetsel impuls enerji formülleri (8.3)–(8.4). https://vatankhahghadim.github.io/AER506/Notes/8%20-%20Orbital%20Manoeuvres.pdf
13. C. A. L. Bailer-Jones, *The Physics of Interstellar Travel*, Ch. 4 "Orbital mechanics", Cambridge University Press, 2026 (open access) — Eq. (4.16c) $\Delta K=\tfrac12|\Delta v|^2+v\cdot\Delta v$, Oberth, $(\sqrt2-1)v_{\rm circ}$. https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A763D26321C569CEFC7DC808161C8CB2/9781009689328c4_48-66.pdf/orbital_mechanics.pdf (DOI: 10.1017/9781009700429.005)
14. J. C. F. Confraria, *Finite burn losses in spacecraft maneuvers revisited* (IST Lisboa, 2020) — impuls yaklaşımının hatası, yerçekimi/yönlendirme kayıpları, yönlendirme kanunları. https://fenix.tecnico.ulisboa.pt/downloadFile/1689244997261336/79157_resumo.pdf

**Araştırma makaleleri / NASA raporları**

15. P. R. Blanco, C. E. Mungan, "High-speed escape from a circular orbit", *Am. J. Phys.* 89, 72 (2021); arXiv:2010.14997 — impuls süresi $\ll$ periyot, Eq. (7) doğrudan kaçış, Eq. (8)–(10) Oberth manevrası, Edelbaum. https://arxiv.org/abs/2010.14997
16. R. B. Adams, G. A. Richardson, "Using the Two-Burn Escape Maneuver for Fast Transfers in the Solar System and Beyond", NASA NTRS 20100033146 — iki yanmalı Oberth manevrası. https://ntrs.nasa.gov/api/citations/20100033146/downloads/20100033146.pdf
17. arXiv:math/0703911, *Singular arcs in the generalized Goddard's Problem* — Pontryagin, tekil yaylar. https://arxiv.org/abs/math/0703911
18. arXiv:1703.06321, *Solving the Goddard problem by an influence diagram* — Goddard problemi tanımı. https://arxiv.org/abs/1703.06321

**NASA veri sayfaları**

19. NASA NSSDCA, *Earth Fact Sheet* — $R=6378.137$ km, $GM=398600$ km³/s², $v_{\rm esc}=11.186$ km/s, $g_0=9.80665$ m/s². https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
20. NASA NSSDCA, *Moon Fact Sheet* — $R=1737.4$ km, $GM=4902.8$ km³/s², $v_{\rm esc}=2.38$ km/s. https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html

**Ansiklopedi (ikincil; formül çapraz doğrulaması)**

21. Wikipedia, *Tsiolkovsky rocket equation* — $\Delta v=v_e\ln(m_0/m_f)=I_{sp}g_0\ln(m_0/m_f)$, ters formül, geçmiş. https://en.wikipedia.org/wiki/Tsiolkovsky_rocket_equation
22. Wikipedia, *Oberth effect* — $\Delta\varepsilon=v\Delta v+\tfrac12(\Delta v)^2$, parabolik örnek, iş yorumu, düşük itkili çoklu yanma. https://en.wikipedia.org/wiki/Oberth_effect
23. Wikipedia, *Gravity loss* — dikey örnek $gt$, $g/a$ oranı, LEO'da 9–10 km/s ve 1.5–2 km/s ek kayıp. https://en.wikipedia.org/wiki/Gravity_loss
24. Wikipedia, *Specific impulse* — $T=v_e\,dm/dt$, $I_{sp}=v_e/g_0$, birimler. https://en.wikipedia.org/wiki/Specific_impulse
25. Wikipedia, *Goddard problem* — problemin tanımı ve referansları. https://en.wikipedia.org/wiki/Goddard_problem
26. Wikipedia, *Rocket mass ratio* — $m_0/m_1=e^{\Delta v/v_e}$, tipik 8–20. https://en.wikipedia.org/wiki/Rocket_mass_ratio

**İtki teknolojisi verileri**

27. F. S. Gulczinski III, R. A. Spores, "Analysis of Hall-Effect Thrusters and Ion Engines for Orbit Transfer Missions", AIAA 96-2973 — elektrik 1500–4000 s, kimyasal 300–400 s. https://pepl.engin.umich.edu/wp-content/uploads/pdf/AIAA-96-2973.pdf
28. D. M. Goebel, I. Katz, I. G. Mikellides, *Fundamentals of Electric Propulsion*, 2nd ed., JPL Space Science and Technology Series, 2023 — Tablo 1-1: iyon 2500–4000 s, Hall 1500–3000 s; yörünge dinamiği. https://descanso.jpl.nasa.gov/SciTechBook/series4/Electric_Propulsion_2nd_edition.pdf
29. L3Harris, *RS-25 Propulsion System* spec sheet — vakumda $I_{sp}=452.3$ s. https://www.l3harris.com/sites/default/files/2024-07/l3harris-ar-rs-25-spec-sheet.pdf

**Kitaplar (basılı; bu oturumda çevrimiçi okunmadı, ileri okuma)**

- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, Butterworth-Heinemann, 2019 — impulsif yörünge manevraları (Ch. 6), roket dinamiği.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, Microcosm Press, 2013 — impulsif manevralar, $\Delta v$ bütçesi.
- R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, Dover, 1971 — yörünge mekaniği, manevralar.
- G. P. Sutton, O. Biblarz, *Rocket Propulsion Elements*, 9. baskı, Wiley, 2016 — roket performansı, yerçekimi kaybı, $I_{sp}$.
- J. E. Prussing, B. A. Conway, *Orbital Mechanics*, Oxford University Press, 1993 — impulsif manevralar, enerji.
- A. Miele, *Flight Mechanics, Vol. 1: Theory of Flight Paths*, Addison-Wesley, 1962 — dikey tırmanma, yerçekimi kaybı (Ghate [9] tarafından atıf).

> **Not:** Kitaplardaki denklem/bölüm numaraları baskıya göre değişir; bu notta sayısal iddialar URL'li kaynaklarla
> veya "bu notta hesaplandı" etiketiyle Python çıktısıyla desteklenmiştir. 1–29 numaralı tüm URL'ler bu oturumda
> açıldı; erişilemeyen kaynak yoktur. Wikipedia maddeleri ikincil kaynaktır; formüller [1]–[14] ile çapraz
> doğrulandı.
