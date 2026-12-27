# 07 — Basıklık (oblateness), $J_2$ ve oblate gezegen dinamiği

> **Proje:** Gezegen etrafında yatay/eğik fırlatılan nesnenin yörüngesi — fizik/matematik araştırma + hesap aracı
> **Dosya:** `arastirma/07-basiklik-j2.md`
> **Erişim tarihi:** 2026-12-27 (aşağıdaki tüm URL'ler bu tarihte okundu)
> **Durum:** Derin araştırma notu. Türetmeler + sayısal doğrulama + Python uygulama notları. Prototip kodu değil.
> **Bağlantılı dosyalar:** 01 (gravitasyon temelleri), 04 (fırlatma), 05 (kaçış/SOI), 06 (dönen çerçeve), 11 (sayısal yöntemler)
> **Sayısal örnekler:** 2026-12-27'de bu not için Python ile üretildi; gezegen sabitleri NASA Fact Sheets [1]–[6], WGS84 [13], IERS [10] ve araç sabitleri (`arac/orbit_tool/constants.py`) ile uyumludur.

---

## 0. Yönetici özeti (TL;DR)

1. **Geometri:** Gezegen bir dönel elipsoit ile modellenir: $f=(R_e-R_p)/R_e$. WGS84'te $R_e=6378.137$ km, $1/f=298.257223563$, $R_p=R_e(1-f)=6356.752314$ km, elipsoit eksantrikliği $e_s=\sqrt{1-R_p^2/R_e^2}=0.08181919$ ($e_s^2=0.006694380$), hacim eşdeğeri yarıçap $R_v=(R_e^2R_p)^{1/3}=6371.0008$ km [13][1]. Yüzeyin kutupsal denklemi $r_s(\theta)=(\sin^2\theta/R_e^2+\cos^2\theta/R_p^2)^{-1/2}$ (jeosentrik $\theta$ = kutup açısı) [12].
2. **İki enlem:** jeodezik (geographic) enlem $\varphi_{\rm gd}$ ile jeosentrik enlem $\varphi$ arasında $\tan\varphi=(1-e_s^2)\tan\varphi_{\rm gd}$; fark en çok 45°'de $0.1924^\circ$ (11.5′)'dir [12].
3. **$J_2$ tanımı:** $J_2=(C-A)/(MR_e^2)$, iki ekvatoral eylemsizlik momenti $A$ ve kutupsal $C$ [21][30]. Düzgün yoğunluklu oblate elipsoit için $J_2=(R_e^2-R_p^2)/(5R_e^2)=(2f-f^2)/5\approx 2f/5$ [16][22]. Dünya'da düzgün model $1.338876\times10^{-3}$ verirken gerçek $J_2=1.082627\times10^{-3}$'tür: **çekirdeğe yoğunlaşma $J_2$'yi $(2f/5)$'in ~%81'ine düşürür** (oran tüm gezegenlerde <1'dir; bu bir *üst sınır*dır).
4. **Dünya $J_2$:** NASA Fact Sheet 1082.63×10⁻⁶ [1], EGM2008 $\bar C_{20}=-4.8416514\times10^{-4}\Rightarrow J_2=\sqrt5\,|\bar C_{20}|=1.0826262\times10^{-3}$ [15][32][39], IERS Conventions 2010 "zero-tide" $1.0826359\times10^{-3}$ [10]; araç sabiti $1.08262668\times10^{-3}$ (`constants.py`). Farklar $\lesssim10^{-8}$: proje doğruluğunu etkilemez. Mars/Jüpiter/Satürn/Uranüs/Neptün değerleri §3.5 tablosunda [1]–[6][23][24].
5. **Potansiyel:** $\Phi(r,\theta)=-\frac{\mu}{r}\left[1-\sum_{n\ge2}J_n\left(\frac{R_e}{r}\right)^nP_n(\cos\theta)\right]$; $J_2$ terimi $\Phi_2=+\frac{\mu J_2R_e^2}{r^3}P_2(\cos\theta)$. İşaret: oblate cisim için $J_2>0$ (**$J_2$ değerinin kendisi pozitifken potansiyele katkısı işaretçe $P_2$'ye bağlıdır**: kutuplarda $\Phi$ daha az negatif, ekvatorda daha çok negatiftir). Stokes değişkeni $\bar C_{20}<0$ ve $J_2=-\sqrt5\,\bar C_{20}$ [13][10][15][21].
6. **İvme (küresel):** $a_r=-\frac{\mu}{r^2}\left[1-3J_2\left(\frac{R_e}{r}\right)^2P_2(\cos\theta)\right]$, $a_\theta=+\frac{3\mu J_2R_e^2\sin\theta\cos\theta}{r^4}$; kartezyen kapalı biçim §4.4'te (sonlu fark gradyanıyla $10^{-9}$ bağıl uyum doğrulandı). $a_\phi=0$.
7. **Korunum:** Potansiyel statik ve eksenel simetrik olduğundan $E$ ve $h_z=(\mathbf r\times\mathbf v)_z$ korunur; **toplam $\mathbf h$ korunmaz** (J2 torku düzlemi döndürür — düğüm presesyonunun kaynağı budur) [27][31].
8. **Yüzey çekimi:** Kutuplarda $g_p^{\rm grav}=\frac{\mu}{R_p^2}\left[1-3J_2\frac{R_e^2}{R_p^2}\right]=9.83207$, ekvatorda $g_e^{\rm grav}=\frac{\mu}{R_e^2}\left[1+\tfrac32J_2\right]=9.81420$; ekvatorda merkezkaç $\omega^2R_e=0.033916$ çıkarılınca **$g_e^{\rm eff}=9.78028$** (WGS84 $\gamma_e=9.7803253$; kutup $\gamma_p=9.8321849$) [14][13]. Yani J2 + merkezkaç, WGS84 normal yerçekimini $10^{-5}$ bağıl mertebesinde yeniden üretir. Somigliana formülü $\gamma(\varphi)=\gamma_e(1+k\sin^2\varphi)/\sqrt{1-e^2\sin^2\varphi}$ [14].
9. **"g" hangisi?** Dört farklı $g$ vardır (§5.5): çekim (gravitational) $g^{\rm grav}$, etkin (effective) $\gamma$, standart $g_n=9.80665$ (tanım gereği; $\approx\gamma(45^\circ)$), ve araçtaki $g=GM/R_v^2$. Araçta oblate modda kullanıcının girdiği $g$ **referans yarıçapta çekim ivmesidir, merkezkaç hariç**; "9.78" girilecekse bu $\gamma_e$'dir ve $\mu$'ye çevrimi §5.6'daki formülle yapılmalıdır (naif $gR_e^2$ 0.16% hata verir).
10. **Seküler bozulmalar (ortalama elemanlar):** $\dot\Omega=-\tfrac32 nJ_2\left(\frac{R_e}{p}\right)^2\cos i$, $\dot\omega=\tfrac34 nJ_2\left(\frac{R_e}{p}\right)^2(5\cos^2i-1)$, $\dot M=n+\tfrac34 nJ_2\left(\frac{R_e}{p}\right)^2\sqrt{1-e^2}(3\cos^2i-1)$, $\dot i=0$, $\dot a=\dot e=0$ (1. mertebe) [7][21][25]. $p=a(1-e^2)$.
11. **Kritik eğim:** $\dot\omega=0\iff\cos^2 i=1/5\Rightarrow i=63.4349^\circ$ (ve $116.5651^\circ$) [7][27]. **Güneş-senkron:** $\dot\Omega=+360^\circ/365.2422\ \text{gün}=+0.9856^\circ/\text{gün}$ (doğuya!) gerekir → $\cos i<0$ → **retrograd** $i\approx97.0^\circ$–$99.5^\circ$ (400–1000 km) [7][19]; 700 km için 98.19° (hesaplandı; [19] 98.2°). **Donmuş yörünge:** $J_2$ tek başına $e=0$ (dairesel) ya da $e\to0$'da tanımsız; $J_3$ ile $\omega=90^\circ$ ve $e\approx|J_3|/(2J_2)(R_e/p)\sin i$ (700 km'de ~0.001) [20].
12. **$J_2$'nin kaçış hızına etkisi küçük:** Dünya yüzeyinde $v_{\rm esc}=11.18290$ km/s (ekvator), $11.19256$ km/s (kutup); nokta-kütle değerinden sapma $+3.0$ m/s (%0.027) ve $-6.1$ m/s (%0.055); kutup–ekvator farkı 9.66 m/s (%0.086). **Enerji $\varepsilon=v^2/2+\Phi_{J_2}$ ile tanımlanmalıdır**; nokta-kütle $\Phi=-\mu/r$ ile enerji "korunumu" J2 açıkken $O(J_2)\sim0.1\%$ yapay sürüklenme gösterir (§7.1).
13. **Hidrostatik denge:** Düzgün yoğunluklu Maclaurin elipsoidi $\frac{\Omega^2}{\pi G\rho}=\frac{2\sqrt{1-e_s^2}}{e_s^3}\left[(3-2e_s^2)\sin^{-1}e_s-3e_s\sqrt{1-e_s^2}\right]$ (maksimum 0.449331 @ $e_s=0.92996$; Dünya yoğunluğu için $P_{\min}=2.42$ h) [17]. Küçük dönmede $f\approx\tfrac54m$, $m=\omega^2R^3/(GM)$. Clairaut: $g(\varphi)=G_e[1+(\tfrac52m-f)\sin^2\varphi]$ [18]; hidrostatik $J_2\approx\tfrac23f-\tfrac13m$ [12], $f\approx\tfrac32J_2+\tfrac12m$ [21]; Dünya'da bu $J_2$'yi %0.11 içinde verir, dünya hidrostatik $f_H=1/299.5$ iken gözlenen $1/298.257$'dir [12].

---

## 1. Semboller, birimler ve konvansiyonlar

| Sembol | Anlam | Birim / değer notu |
|---|---|---|
| $R_e$ | ekvatoral (yarı-büyük) yarıçap | m (WGS84: $a=6378137$ m) |
| $R_p$ | kutupsal (yarı-küçük) yarıçap | m; $R_p=R_e(1-f)$ |
| $f$ | basıklık (flattening): $(R_e-R_p)/R_e$ | boyutsuz; WGS84 $1/f=298.257223563$ |
| $e_s$ | elipsoidin (meridyen) eksantrikliği: $\sqrt{1-R_p^2/R_e^2}$ | boyutsuz; alternatif ad $e$ (jeodezide) |
| $R_v$ | hacim eşdeğeri yarıçap: $(R_e^2R_p)^{1/3}$ | m; araçtaki `radius`/`R` |
| $\theta$ | kutup açısı (colatitude), kuzey kutbundan | rad; $\cos\theta=z/r=\sin\varphi$ |
| $\varphi$ | jeosentrik enlem | rad; $\tan\varphi=z/\rho$ |
| $\varphi_{\rm gd}$ | jeodezik (coğrafi) enlem — elipsoit normalinin ekvatorla açısı | rad |
| $J_n$ | $n$. zonal harmonik (basıklık katsayıları) | boyutsuz; $J_2>0$ oblate |
| $\bar C_{nm},\bar S_{nm}$ | tam-normalize edilmiş Stokes katsayıları | boyutsuz; $J_2=-\sqrt5\,\bar C_{20}$ |
| $\Phi$ | çekim (gravitational) potansiyeli, $\Phi(\infty)=0$ | J/kg = m²/s² |
| $\gamma$ | etkin (effective) yerçekimi = çekim + merkezkaç | m/s² |
| $\mu$ | $GM$ standart çekim parametresi | m³/s²; Dünya $3.986004418\times10^{14}$ [13] |
| $\omega$ | gezegen dönme açısal hızı | rad/s; Dünya $7.2921150\times10^{-5}$ [13] |
| $\Omega$ | **çıkış düğümü boylamı (RAAN)** — dönme hızıyla karıştırma! | rad; $\dot\Omega$ s/. Bu notta dönme hızı hep $\omega$ |
| $\omega$ (perige arg.) | ayrı bir üstsimge kullanılmıyor: aynı $\omega$ sembolü bağlama göre dönme hızı *veya* perige argümanıdır; $\dot\omega$ = perige dönme oranı | rad, rad/s |
| $i$ | yörünge eğimi | rad |
| $p$ | yarı-latus rektum: $a(1-e^2)$ | m |
| $m$ | **dönme parametresi** $m=\omega^2R_e^3/(GM)$ (jeodezide; başka yerde $q$ [23][24]) | boyutsuz; Dünya $3.4614\times10^{-3}$ |
| $n$ | ortalama hareket $\sqrt{\mu/a^3}$ | rad/s |

**Konvansiyonlar (dikkat):**
- Bu notta **kutup açısı $\theta$** (colatitude) kullanılır: $\theta=0$ kuzey kutbu, $\theta=\pi/2$ ekvator. Böylece $\cos\theta=z/r=\sin\varphi$. Bazı kaynaklar doğrudan $\sin\varphi$ ile $P_n(\sin\varphi)$ yazar [11][22]; ikisi aynıdır.
- Potansiyel **negatiftir** ve sonsuzda sıfıra gider: $\Phi(\infty)=0$. Bazı jeofizik kitapları pozitif potansiyel $V=+Gm/d$ kullanır [21]; işaret çevrimi yapılmadan formüller karıştırılmamalıdır.
- Lagrange gezegen denklemlerinde **disturbing function** $R$'nin işareti kaynağa göre değişir; bu notta $\Phi=-\mu/r+R$ tanımlanır ve sonuçlar buna göre yazılır (§4, §6).
- $\Omega$ = RAAN, $\omega$ = dönme hızı (spin) *veya* perige argümanı. Metin bağlamdan okunmalı; dönme hızı gerektiğinde $\omega_{\rm sp}$ yazılacaktır.

---

## 2. Basık elipsoid geometrisi

### 2.1 Tanım ve temel bağıntılar

Dönel (oblate) elipsoit, $z$ ekseni etrafında dönel simetrik:
$$\frac{x^2+y^2}{R_e^2}+\frac{z^2}{R_p^2}=1.$$
Tanımlar [12][13][1]:
$$f\equiv\frac{R_e-R_p}{R_e},\qquad R_p=R_e(1-f),\qquad b/a=1-f,$$
$$e_s^2\equiv1-\frac{R_p^2}{R_e^2}=2f-f^2,\qquad e_s=\sqrt{2f-f^2}\ \ (\text{WGS84: }0.0818191908,\ e_s^2=0.00669437999014).$$
İkinci eksantriklik (yardımcı): $e'^2=e_s^2/(1-e_s^2)=(R_e^2-R_p^2)/R_p^2$ — jeodezide normal yerçekimi açılımlarında çıkar.

**Hacim ve hacim eşdeğeri yarıçap.** Elipsoidin hacmi $V=\tfrac43\pi R_e^2R_p$. Aynı hacimli kürenin yarıçapı:
$$R_v=\left(\frac{3V}{4\pi}\right)^{1/3}=(R_e^2R_p)^{1/3}=R_e(1-f)^{1/3}.$$
WGS84 için $R_v=6371.0008$ km; NASA $6371.000$ km verir [1]. **Araçtaki `radius` = $R_v$** ve oblate modda $R_e=R_v(1-f)^{-1/3}$, $R_p=R_e(1-f)$ türetilir (`planet.py`), yani $R_e,R_p,R_v$ üçlüsü tutarlıdır.

**Dünya sayıları (WGS84) [13]:**

| Nicelik | Değer |
|---|---|
| $R_e$ | 6 378 137.0 m |
| $1/f$ | 298.257 223 563 |
| $f$ | 3.352 810 664 75×10⁻³ |
| $R_p=R_e(1-f)$ | 6 356 752.314 245 m |
| $e_s^2$, $e_s$ | 6.694 379 990 14×10⁻³ ; 0.081 819 190 843 |
| $R_v$ | 6 371 000.79 m |
| $\omega$ | 7.292 115×10⁻⁵ rad/s |
| $\mu=GM$ | 3.986 004 418×10¹⁴ m³/s² |

### 2.2 Yüzeyin kutupsal denklemi

Bir $(r,\theta)$ doğrultusunun yüzeyi kestiği yarıçap (merkezden):
$$r_s(\theta)=\left(\frac{\sin^2\theta}{R_e^2}+\frac{\cos^2\theta}{R_p^2}\right)^{-1/2},\qquad
r_s(\varphi)=\frac{R_eR_p}{\sqrt{R_p^2\cos^2\varphi+R_e^2\sin^2\varphi}}.$$
Küçük $f$ için $r_s\simeq R_e(1-f\sin^2\varphi)=R_e(1-f\cos^2\theta)$ (Sandwell'in (1) denklemi: $\simeq a(1-f\sin^2\theta)$ [12]). Sayısal kontrol: $\varphi=45^\circ$ → kesin 6367.4177 km, yaklaşık 6367.4447 km (fark 27 m, yani $O(f^2R_e)$).

Yüzey normali (dışa) gradyandan: $\hat n\propto(x/R_e^2,\,y/R_e^2,\,z/R_p^2)$. Buradan jeodezik enlem
$$\tan\varphi_{\rm gd}=\frac{z/R_p^2}{\rho/R_e^2}=\frac{\tan\varphi}{(1-f)^2}=\frac{\tan\varphi}{1-e_s^2}
\quad\Longleftrightarrow\quad \tan\varphi=(1-e_s^2)\tan\varphi_{\rm gd}.$$
[12] (2) numaralı denklemle aynı: $\tan\theta=(c^2/a^2)\tan\theta_g=(1-f)^2\tan\theta_g$ ($\theta$=jeosentrik, $\theta_g$=jeodezik). Fark en büyük 45°'de: $\varphi_{\rm gd}-\varphi=0.19242^\circ$ (11.5 yay dakikası). Jeodezik enlem, tüm harita/GPS işlerinde kullanılan "enlem"dir; yörünge hesabında ise $\theta$ (veya $\varphi$) kullanılır. **Araç `latitude_deg` = jeosentrik enlem** alır (`launch.py`, `planet.surface_radius_latitude`); harita enlemi girilecekse önce yukarıdaki bağıntıyla çevrilmelidir.

**Yüzey normali boyunca yükseklik (jeodezik yükseklik).** Herhangi bir $(r,\theta)$ noktasının jeodezik yüksekliği, elipsoidin $N(\varphi)$ eğrilik yarıçapı ile
$$N(\varphi)=\frac{R_e}{\sqrt{1-e_s^2\sin^2\varphi}},\qquad
x=(N+h)\cos\varphi\,\cos\lambda,\ z=\bigl(N(1-e_s^2)+h\bigr)\sin\varphi.$$
Radyal yükseklik ile farkı $O(h\Delta^2)\lesssim 10^{-5}h$ (400 km'de ~2 m); asıl fark **enlemdedir** (0.19°, ki bu ekvatorda ~21 km'ye karşılık gelir). Araç `altitude(r)` = $|\mathbf r|-r_s(\hat r)$ = **radyal yükseklik**; jeodezik yükseklikle karıştırılmamalıdır (§7.4).

---

## 3. $J_2$: tanımı, kökeni, sayısal değerleri

### 3.1 Genel tanım ve MacCullagh bağlantısı

Bir cismin dış çekim potansiyeli, çok kutuplu (multipol) açılımla yazılır. Eksenel simetrik (A=B) bir cisim için MacCullagh formülünün kuadrupol terimi [21]:
$$\Phi(\mathbf r)=-\frac{GM}{r}-\frac{G}{2r^3}\int\rho\,(3(\hat r\!\cdot\!\mathbf r')^2-r'^2)\,dV
=-\frac{GM}{r}+\frac{G(C-A)}{r^3}P_2(\cos\theta),$$
(Türetim §9.1). Buradan **tanım**:
$$J_2\equiv\frac{C-A}{MR_e^2}\qquad\Longleftrightarrow\qquad
\Phi=-\frac{\mu}{r}\left[1-J_2\left(\frac{R_e}{r}\right)^2P_2(\cos\theta)\right].$$
[21] (6)-(7) ve [30] (1)-(2) aynı tanımı verir: $J_2=(C-A)/(Ma^2)$; $C$ = kutupsal, $A$ = ekvatoral eylemsizlik momenti. Dünya'da $C/(MR_e^2)=0.3307$, $A/(MR_e^2)=0.3296$, $(C-A)/C=0.0032738$ [21] → $J_2=0.0032738\times0.3307\approx1.0826\times10^{-3}$ ✓. Chao [30] bunu $J_2=\eta H$ diye yazar: $\eta=C/(MR_e^2)$ (yoğunluk yapısının ölçüsü), $H=(C-A)/C$ "dinamik basıklık" (astronomik presesyondan ölçülür).

**Neden $J_2$ "basıklık katsayısı"dır?** Ekvatordaki şişkinlik $A$'yı büyütür, yani $C-A$'yı artırır; kutuplarda kütle merkeze daha yakın olduğundan $\Phi$ kutuplarda daha az negatiftir. Sonuç: kutuplarda yüzeye dik çekim daha büyük, ekvatorda daha küçüktür (§5).

### 3.2 Düzgün yoğunluklu oblate elipsoit: $J_2=(2f-f^2)/5$

Düzgün yoğunluklu dönel elipsoidin eylemsizlik momentleri: $C=\tfrac25MR_e^2$ (kutupsal), $A=\tfrac15M(R_e^2+R_p^2)$ (ekvatoral). O hâlde
$$C-A=\tfrac15M(R_e^2-R_p^2)\ \Longrightarrow\
J_2=\frac{R_e^2-R_p^2}{5R_e^2}=\frac{1-(1-f)^2}{5}=\frac{2f-f^2}{5}=\frac{e_s^2}{5}\simeq\frac{2f}{5}.$$
Aynı sonuç [16] (14)-(15): $J_2=\varepsilon^2/5=\tfrac25f(1-f/2)\approx\tfrac25f$; [21] de "düzgün yoğunluklu elipsoit için $J_2=\tfrac25f$, gerçek Dünya'da küçük" der. Dünya $f$'si için: $(2f-f^2)/5=1.338876\times10^{-3}$ vs gerçek $1.082627\times10^{-3}$ → **oran 0.807**.

### 3.3 $(2f/5)$ bir üst sınırdır: yoğunluk konsantrasyonu

$J_2=\eta H$ yazımında, merkeze yoğunlaşan bir cisim için $\eta=C/(MR_e^2)<\tfrac25$ ve $H\lesssim f$ olur; dolayısıyla
$$J_2\le\frac{2f}{5}\quad\text{(düzgün yoğunlukta eşitlik)}.$$
Gerçek gezegenlerde oran hep birden küçüktür — bu, **çekirdeğe yoğunlaşmanın doğrudan bir ölçüsüdür**:

| Cisim | $f$ | $J_2$ | $\tfrac25f$ | $J_2/(\tfrac25f)$ | $m=\omega^2R_e^3/(GM)$ |
|---|---|---|---|---|---|
| Dünya [13][1] | 3.3528×10⁻³ | 1.082627×10⁻³ | 1.34112×10⁻³ | **0.807** | 3.461×10⁻³ |
| Mars [2] | 5.89×10⁻³ | 1.96045×10⁻³ | 2.356×10⁻³ | 0.832 | 4.60×10⁻³ |
| Jüpiter [3][23] | 0.06487 | 1.469657×10⁻² | 2.5948×10⁻² | 0.566 | 0.0892 |
| Satürn [4][24] | 0.09796 | 1.629057×10⁻² | 3.9184×10⁻² | 0.416 | 0.1548 |
| Uranüs [5] | 0.02293 | 3.34343×10⁻³ | 9.172×10⁻³ | 0.365 | 0.0295 |
| Neptün [6] | 0.01708 | 3.411×10⁻³ | 6.832×10⁻³ | 0.499 | 0.0261 |

Okuma: Dünya ve Mars (kaya + demir çekirdek) oranı ~0.8; gaz devleri 0.4–0.6 (H/He zarfı + ağır element çekirdek). En küçük oran Uranüs'te (0.365), Neptün'de ~0.50'dir (kalın buzlu manto + kaya çekirdek). $J_2$ ile $f$'nin *bağımsız* ölçülebilmesi (uydu izleme + şekil) bu yüzden iç yapı hakkında bilgi verir.

### 3.4 Daha yüksek zonal harmonikler (kısa)

$J_3$ kuzey–güney asimetrisi (armut şekli), $J_4$ deniz seviyesinde simetrik dördüncü mertebe, $J_6$… daha ince yapı. Dünya [22][32]:

| Katsayı | Değer | Not |
|---|---|---|
| $J_2$ | $+1.0826262\times10^{-3}$ | EGM2008, $\bar C_{20}=-4.8416514\times10^{-4}$'ten |
| $J_3$ | $-2.5324\times10^{-6}$ | simetri kırılması; "donmuş yörünge" kaynağı [20] |
| $J_4$ | $-1.6196\times10^{-6}$ | WGS84 normal alanında da bulunur |
| $J_6$ | $\sim+5\times10^{-7}$ mertebesi | bu notta sayısal kullanılmadı (doğrulanmadı) |

Jüpiter (Juno) [23]: $J_4=-586.609\times10^{-6}$, $J_6=+34.198\times10^{-6}$, $J_8=-2.426\times10^{-6}$. Satürn (Cassini) [24]: $J_4=-935.314\times10^{-6}$, $J_6=+86.340\times10^{-6}$, $J_8=-14.624\times10^{-6}$. Yörünge doğruluğu hedefleniyorsa $J_2$ tek başına yeterli değildir: $J_4$'ün $J_2$'ye oranı Dünya'da $1.5\times10^{-3}$, Jüpiter'de $4.0\times10^{-2}$; bu, $J_2$'nin kendisine göre bile küçük değildir (Jüpiter'de %4).

### 3.5 $J_2$ sayısal değerleri (kaynaklı)

| Cisim | $J_2$ | Kaynak / model |
|---|---|---|
| Dünya | $1.08263\times10^{-3}$ | NASA Fact Sheet (1082.63×10⁻⁶) [1] |
| Dünya | $1.0826262\times10^{-3}$ | EGM2008 ($\bar C_{20}=-4.84165143790815\times10^{-4}$, tide-free) [15][32][39] |
| Dünya | $1.0826359\times10^{-3}$ | IERS Conventions 2010, zero-tide SLR [10] |
| Dünya | $1.0826298\times10^{-3}$ | WGS84 normal alanı (GRS80'dan) — türetilmiş [13] |
| Dünya | $1.08262668\times10^{-3}$ | **araç sabiti** (`constants.py`, EGM2008 sınıfı) |
| Mars | $1.96045\times10^{-3}$ | NASA Fact Sheet (1960.45×10⁻⁶) [2]; [22] 1955.5 (Lemoine 2001) |
| Jüpiter | $1.4696572\times10^{-2}$ | Juno, Iess et al. 2018 [23]; NASA Fact Sheet 14736×10⁻⁶ (daha eski) [3] |
| Satürn | $1.6290573\times10^{-2}$ | Cassini, Iess et al. 2019 [24]; NASA Fact Sheet 16298×10⁻⁶ [4] |
| Uranüs | $3.34343\times10^{-3}$ | NASA Fact Sheet [5]; [22] |
| Neptün | $3.411\times10^{-3}$ | NASA Fact Sheet [6]; [22] 3408.43 |
| Ay | $2.0323\times10^{-4}$ | [22] (Konopliv 2001) — isteğe bağlı |
| Venüs | $4.4044\times10^{-6}$ | [22] — neredeyse küresel |
| Merkür | $2.25\times10^{-5}$ | [22] |

Not: NASA Fact Sheet ile Juno/Cassini değerleri arasındaki fark (14736 vs 14696.572; 16298 vs 16290.573) model yılı/veri farkıdır; ikisi de aynı mertebededir. Bu notta Jüpiter/Satürn için uzay aracı (Juno/Cassini) değerleri, Dünya için araç sabiti kullanılmıştır.

---

## 4. $J_2$ potansiyeli ve ivmesi

### 4.1 Genel küresel harmonik açılım

Dış bölgede ($r\ge R_e$; Laplace denkleminin çözümü) [11][10][21]:
$$\Phi(r,\theta,\lambda)=-\frac{\mu}{r}\left[1-\sum_{n=2}^{\infty}J_n\left(\frac{R_e}{r}\right)^nP_n(\cos\theta)
+\sum_{n=2}^{\infty}\sum_{m=1}^{n}\left(\frac{R_e}{r}\right)^nP_n^m(\cos\theta)\bigl(C_{nm}\cos m\lambda+S_{nm}\sin m\lambda\bigr)\right].$$
Bu notta eksenel simetrik (zonal) kısım yeterlidir: $\Phi=-\frac{\mu}{r}[1-\sum_nJ_n(R_e/r)^nP_n(\cos\theta)]$. $n=1$ terimi yoktur (kütle merkezi orijinde). **Referans yarıçap her zaman $R_e$'dir** (ekvatoral; jeodezide $a_e$). IERS biçiminde [15]:
$$V(r,\varphi,\lambda)=\frac{GM}{r}\sum_{n=0}^{N}\left(\frac{a_e}{r}\right)^n\sum_{m=0}^{n}\bigl[\bar C_{nm}\cos m\lambda+\bar S_{nm}\sin m\lambda\bigr]\bar P_{nm}(\sin\varphi),$$
ve $\bar C_{20}=-J_2/\sqrt5<0$ [13]; tam-normalize $\bar P_{n0}=\sqrt{2n+1}\,P_n$.

### 4.2 $J_2$ terimi ve işaret

$\theta$=kutup açısı ile $J_2$ terimi
$$\Phi_2(r,\theta)=+\frac{\mu J_2R_e^2}{r^3}P_2(\cos\theta),\qquad P_2(x)=\tfrac12(3x^2-1),\qquad \Phi=-\frac{\mu}{r}+\Phi_2+\dots$$
Kontrol noktaları:
- **Kutup** ($\theta=0$, $P_2=1$): $\Phi=-\frac{\mu}{r}[1-J_2(R_e/r)^2]$ → $|\Phi|$ *azalır* (kütle kutuplarda daha yakın değil; elipsoit kutuplarda "yassı" olduğundan uzak kütle azdır).
- **Ekvator** ($\theta=\pi/2$, $P_2=-\tfrac12$): $\Phi=-\frac{\mu}{r}[1+\tfrac12J_2(R_e/r)^2]$ → $|\Phi|$ *artar* (ekvator şişkinliği).
- $r=R_e$'de bağıl büyüklük ekvatorda $\tfrac12J_2=5.41\times10^{-4}$, kutupta $J_2(R_e/R_p)^2=1.090\times10^{-3}$: $J_2$ terimi, monopole göre $\lesssim0.11\%$'dir. Bu, "J2 küçük bir bozulmadır" cümlesinin niceliğidir.

**Literatür konvansiyonları:**
| Kaynak | Potansiyel | Not |
|---|---|---|
| SIO229 [21], Lara [27], Curtis/Vallado/Bate | $\Phi=-\mu/r[1-\sum J_n(R_e/r)^nP_n(\cos\theta)]$, $J_2>0$ | standart astronomi; $\cos\theta=z/r$ |
| IERS [10], EGM2008 | $V=GM/r\sum(\cdots)\bar C_{nm}\bar P_{nm}(\sin\varphi)$; $\bar C_{20}<0$ | jeodezi; $\varphi$=jeosentrik enlem |
| Kaula [26], Brouwer [25] | disturbing function $R$ (potansiyel farkı); işaret konvansiyonu farklı | Lagrange denklemlerinde kullanılır |
| Bazı jeofizik kitapları | $V=+Gm/d$ | pozitif potansiyel; [21] uyarır |

**Kontrol:** $\bar C_{20}=-0.48416948\times10^{-3}$ (IERS zero-tide, 2010 Tablo 6.2) [15] ⇒ $\sqrt5|\bar C_{20}|=1.082630\times10^{-3}$; EGM2008'in $\bar C_{20}=-4.8416514\times10^{-4}$'ü ⇒ $1.0826262\times10^{-3}$ ✓.

### 4.3 Küresel bileşenler (türetme)

$\Phi=-\frac{\mu}{r}+\frac{\mu J_2R_e^2}{r^3}P_2(\cos\theta)$ alınıp $\mathbf a=-\nabla\Phi$ yazılır: $a_r=-\partial\Phi/\partial r$, $a_\theta=-\frac1r\partial\Phi/\partial\theta$, $a_\lambda=-\frac{1}{r\sin\theta}\partial\Phi/\partial\lambda=0$.
$$\frac{\partial\Phi}{\partial r}=\frac{\mu}{r^2}-\frac{3\mu J_2R_e^2}{r^4}P_2(\cos\theta),\qquad
\frac{\partial\Phi}{\partial\theta}=\frac{\mu J_2R_e^2}{r^3}\bigl(-3\cos\theta\sin\theta\bigr)$$
(dP₂/dθ = −3cosθ sinθ). Sonuç [11] (§"Largest terms") ile aynı işarette:
$$\boxed{a_r=-\frac{\mu}{r^2}\left[1-3J_2\left(\frac{R_e}{r}\right)^{\!2}P_2(\cos\theta)\right]},\qquad
\boxed{a_\theta=+\frac{3\mu J_2R_e^2\sin\theta\cos\theta}{r^4}},\qquad a_\lambda=0.$$
İşaret kontrolü: kuzey yarıkürede ($\theta<90^\circ$) $\sin\theta\cos\theta>0$ → $a_\theta>0$ → **$\theta$'yı artırma yönü = güneye, ekvatora doğru**. Ekvator şişkinliğinin çekimi budur. Ekvatorda $\theta=90^\circ$: $a_\theta=0$ (simetri). Kutuplarda $\sin\theta=0$: $a_\theta=0$. En büyük yatay ivme $\theta=45^\circ$'de: $a_\theta^{\max}=\frac{3}{2}J_2\mu R_e^2/r^4$.

**Sayısal (Dünya, yüzey):** ekvatorda J2 katkısı $\tfrac32J_2=1.624\times10^{-3}$ bağıl → $0.01591$ m/s²; kutupta $3J_2(R_e/R_p)^2=3.270\times10^{-3}$ → $0.03225$ m/s². 400 km yükseklikte (ekvator) $\tfrac32J_2(R_e/r)^2=1.438\times10^{-3}$ → $0.01248$ m/s².

### 4.4 Kartezyen bileşenler

$\mathbf a=-\nabla\Phi$'yi kartezyende yazmak (ya da §4.3'ü dönüştürmek) şunu verir:
$$\boxed{\begin{aligned}
a_x&=-\frac{\mu x}{r^3}\left[1-\tfrac32J_2\left(\frac{R_e}{r}\right)^{\!2}\!\left(5\frac{z^2}{r^2}-1\right)\right],\\[2pt]
a_y&=-\frac{\mu y}{r^3}\left[1-\tfrac32J_2\left(\frac{R_e}{r}\right)^{\!2}\!\left(5\frac{z^2}{r^2}-1\right)\right],\\[2pt]
a_z&=-\frac{\mu z}{r^3}\left[1-\tfrac32J_2\left(\frac{R_e}{r}\right)^{\!2}\!\left(5\frac{z^2}{r^2}-3\right)\right].
\end{aligned}}$$
Bu, `planet.py`'deki `gravity_accel` ile birebir aynıdır (`fac = 1.5 J2 μ Re²/r⁵`, $a_x\mathrel{+}=fac\cdot x(5z^2/r^2-1)$, $a_z\mathrel{+}=fac\cdot z(5z^2/r^2-3)$). Doğrulama (2026-12-27, bu not için): rastgele 5 noktada (i) kartezyen kapalı biçim ile (ii) küresel $(a_r,a_\theta)$ dönüşümü $10^{-16}$ bağıl uyum; (iii) $\Phi$'nin merkezi sonlu fark gradyanı ile $10^{-9}$ bağıl uyum (adım 1 m). Limit kontrolleri: $z=0$ → $a_x=-\mu x/r^3[1+\tfrac32J_2(R_e/r)^2]$ ✓ (ekvator); $x=y=0$ → $a_z=-\mu z/r^3[1-3J_2(R_e/r)^2]$ ✓ (kutup).

**Neden kartezyen biçim tercih edilir?** Kutup ve ekvator tekil değildir, bölme yoktur, vektörel entegrasyonla doğrudan uyumludur. Küresel biçim ise teşhis/analiz ve düzlemsel (meridyen) çizim için uygundur.

### 4.5 Enerji, açısal momentum ve simetri

- Potansiyel **statiktir** ($\partial\Phi/\partial t=0$) → toplam özgül enerji $\varepsilon=\tfrac12v^2+\Phi(r,\theta)$ korunur.
- Potansiyel $\lambda$'dan bağımsız **eksenel simetriktir** → Noether: $h_z=(\mathbf r\times\mathbf v)_z=x v_y-y v_x$ korunur. Brouwer/Delaunay dilinde: $\Omega$ döngüseldir, dolayısıyla eşlenik momentum $H=G\cos i$ (Delaunay) hareketin integrali [31].
- **Toplam** $\mathbf h$ korunmaz: $\dot{\mathbf h}=\mathbf r\times\mathbf a$; $J_2$'de $\mathbf a$'nın $\theta$ bileşeni sıfırdan farklı olduğu için $\mathbf r\times\mathbf a\neq0$. Bu tork, düğüm çizgisini ve apse çizgisini döndürür (§6). Yalnızca iki bağımsız integral (E, $h_z$) vardır; $J_2$ ("ana problem") **integrallenemez** [27] — bu yüzden analitik çözüm yaklaşıktır (Brouwer serisi) ve sayısal entegrasyon gerekir.
- $J_2$ potansiyeli sistemin **dönme eksenini seçer**; eksen olmadan küresel simetri geri gelir ve klasik Kepler direkt integrals (LRL vektörü) yalnızca $J_2=0$'da korunur.

---

## 5. Yüzey çekimi: gravitational, effective, normal

### 5.1 Çekim ivmesi (merkezkaç hariç)

$a_r$'nin negatif işaretiyle büyüklüğü (dışa "up" birim vektöründe içe doğru):
$$g^{\rm grav}(r,\theta)=\frac{\mu}{r^2}\left[1-3J_2\left(\frac{R_e}{r}\right)^{\!2}P_2(\cos\theta)\right].$$
Yüzeyde ($r=r_s(\theta)$):
$$g_p^{\rm grav}=\frac{\mu}{R_p^2}\left[1-3J_2\frac{R_e^2}{R_p^2}\right],\qquad
g_e^{\rm grav}=\frac{\mu}{R_e^2}\left[1+\tfrac32J_2\right].$$
Dünya için: $\mu/R_e^2=9.798285$, $\mu/R_p^2=9.864321$, $\mu/R_v^2=9.820248$; J2'li: $g_e^{\rm grav}=9.814197$, $g_p^{\rm grav}=9.832067$ m/s².

### 5.2 Etkin (effective) yerçekimi — merkezkaç dâhil

Dönen çerçevede ekvatora dik $(x,y)$ bileşeni $\omega^2(x,y,0)$. Yüzeyin **normaline** izdüşürülmesi gerekir (yüzeye teğet bileşen, "savrulma"dır; yüzey eşpotansiyel olmadığı için sıfır değildir — jeoit ile elipsoit arasındaki farkı bu oluşturur). Küresel yaklaşımda ($\theta$): $(\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r))\cdot\hat r=-\omega^2r\sin^2\theta$, $\cdot\hat\theta=+\omega^2r\sin\theta\cos\theta$. Ekvator ve kutupta bu ayrım yoktur:
$$\gamma_e=g_e^{\rm grav}-\omega^2R_e=9.814197-0.033916=9.780282\ \mathrm{m/s^2},$$
$$\gamma_p=g_p^{\rm grav}=9.832067\ \mathrm{m/s^2}\ (\text{merkezkaç }\omega^2\rho=0).$$
WGS84 etalon değerleri: $\gamma_e=9.7803253$, $\gamma_p=9.8321849$ [14][13][39] (NASA Fact Sheet: 9.780 / 9.832 [1]). **J2 + merkezkaç modeli WGS84'ü $1.2\times10^{-4}$ m/s² ($10^{-5}$ bağıl) içinde verir** — elenmemiş $J_4,J_6$ ve hipsometri farkı bu kadardır.

### 5.3 Birinci mertebe açılımlar

$J_2$ ve $m=\omega^2R_e^3/(GM)$ küçük ($J_2\sim m\sim10^{-3}$) olduğundan
$$g_e^{\rm eff}\simeq\frac{\mu}{R_e^2}\left(1+\tfrac32J_2\right)-\omega^2R_e,\qquad
g_p^{\rm eff}\simeq\frac{\mu}{R_p^2}\left(1-3J_2\right),$$
$$\frac{g_p^{\rm eff}-g_e^{\rm eff}}{g_e^{\rm eff}}\simeq f+\tfrac52m-\tfrac32J_2\ \ \bigl(\text{merkezî terimlerle: }\ \tfrac52m-f\bigr).$$
Dünya sayıları: $\tfrac52m=0.008653$, $f=0.003353$ → $\tfrac52m-f=0.0053007$; WGS84'ten $(\gamma_p-\gamma_e)/\gamma_e=0.0053024$ ✓ (Clairaut, §8.4).

### 5.4 Somigliana formülü (kısa)

WGS84'ün **normal (teorik) yerçekimi**, jeodezik enlem $\varphi_{\rm gd}$'nin kapalı fonksiyonudur [14][13][39]:
$$\gamma(\varphi_{\rm gd})=\gamma_e\,\frac{1+k\sin^2\varphi_{\rm gd}}{\sqrt{1-e^2\sin^2\varphi_{\rm gd}}},\qquad
\gamma_e=9.7803253359,\ k=1.93185265241\times10^{-3},\ e^2=6.69437999013\times10^{-3},$$
$\gamma_p=\gamma_e(1+k)=9.8321849379$ [14]. Eşdeğer biçim $\gamma=\frac{a\gamma_a\cos^2\varphi+b\gamma_b\sin^2\varphi}{\sqrt{a^2\cos^2\varphi+b^2\sin^2\varphi}}$ [14][39]. Bu formül, dönel elipsoidi eşpotansiyel yüzey kabul eden *tam* normal alanın yüzey değeridir ve $J_4,J_6,\dots$ dâhil tüm normal alanı içerir; bu yüzden bizim $J_2$ kesikli modelden $10^{-5}$ daha doğrudur. Sayısal: $\gamma(0)=9.7803253$, $\gamma(45^\circ)=9.8061978$, $\gamma(90^\circ)=9.8321849$ m/s² (hesaplandı). Standart yerçekimi $g_n=9.80665$ m/s² **tanım gereği** tamdır ve $\gamma(45.5^\circ)\approx g_n$ olacak şekilde seçilmiştir — yani $g_n$ ne ekvator ne ortalama değerdir [14].

### 5.5 Hangi "$g$"?

| Ad | Tanım | Dünya değeri | Kullanım |
|---|---|---|---|
| $g^{\rm grav}(r,\theta)$ | $-\partial\Phi/\partial r$, merkezkaç yok | $g_e=9.8142$, $g_p=9.8321$ (J2'li) | yörünge dinamiği, enerji, kaçış |
| $\gamma(\varphi)$ | $\mathbf g^{\rm grav}+\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r)$ (yüzey normaline izdüşüm) | 9.7803–9.8322 (Somigliana) | harita, GPS, "yer çekimi" ölçümü |
| $\gamma_e$ | etkin, ekvator | 9.7803253359 | WGS84 tanımı |
| $g_n$ | standart | 9.80665 (tam) | mühendislik/birim tanımı |
| $g=GM/R_v^2$ | küresel, hacim yarıçapında çekim | 9.820248 | **araçtaki `Planet.g`** |
| $GM/R_e^2$, $GM/R_p^2$ | nokta-kütle, ekvator/kutup | 9.798285 / 9.864321 | kıyas |

**Araçtaki durum (netleştirme):** `planet.py`'de `g = mu/radius**2` = $GM/R_v^2$'dir ve docstring "gravitasyonel yüzey çekimi, merkezkaç dâhil değil" der. $R$ verilip $g$ girilirse $M=gR^2/G$; $M$ ve $R$ verilirse $g$ raporlanır. Oblate modda $g$ aynı tanımla (R_v üzerinde) kalır — yani **kullanıcı "9.78" girerse bu $\gamma_e$ değil $GM/R_v^2$ olur (9.8202)**: yanlış yorum. Öneri:
1. Girdi alanı adı **"referans yüzey çekimi (merkezkaç hariç)"** olsun; varsayılan $GM/R_v^2$.
2. "WGS84 ekvator etkin yerçekimi $\gamma_e$" ya da "standart $g_n$" seçilirse §5.6 çevrimi uygulanıp $\mu$ türetilsin; raporlarda hangi tanımın kullanıldığı yazılsın.
3. Oblate + dönen modelde yüzeyin her noktasında $g^{\rm eff}$ zaten `effective_gravity()` ile hesaplanıyor; kullanıcının girdiği tek $g$'nin **referans** olduğu, başka enlemlerde modelin kendi $g$'sini ürettiği belirtilmelidir.

### 5.6 $\gamma_e \to \mu$ çevrimi (doğrulanmış)

Ekvatorda $r=R_e$: $\gamma_e=\frac{\mu}{R_e^2}(1+\tfrac32J_2)-\omega^2R_e$ ⇒
$$\mu=\frac{(\gamma_e+\omega^2R_e)\,R_e^2}{1+\tfrac32J_2}.$$
WGS84 sayılarıyla $\mu=3.986022\times10^{14}$ m³/s²; gerçek $3.986004418\times10^{14}$ → **4.4 ppm yüksek** (elenmiş $J_4$ ve normal alan farkı; proje için ihmal edilebilir). Buna karşılık $g_n=9.80665$ ile aynı formül $3.9967\times10^{14}$ verir → **%0.27 hata** (kabul edilemez). Sonuç: "$g$" alanına 9.81 girmek yerine ya $GM/R_v^2$ ya da $\gamma_e$ girilmelidir; $g_n$ yalnızca birim dönüşümü sabitidir.

---

## 6. Yörünge bozulmaları (seküler, ortalama elemanlar)

### 6.1 Disturbing function ve ortalama

$\Phi=-\mu/r+R$ ile
$$R=\frac{\mu}{r}\sum_{n\ge2}J_n\left(\frac{R_e}{r}\right)^nP_n(\cos\theta),\qquad \cos\theta=\sin i\,\sin u,\quad u=\omega+\nu\ (\text{veya } \omega+M).$$
$J_2$ terimi $R_2=\frac{\mu J_2R_e^2}{r^3}\cdot\tfrac12(3\sin^2i\sin^2u-1)$. Ortalama hareket $M$ üzerinden ortalama alınır (§9.5'te türetildi):
$$\bar R_2=\frac{\mu J_2R_e^2}{a^3(1-e^2)^{3/2}}\left[\frac34\sin^2i\left(1-\frac e2\cos2\omega\right)-\frac12\right],\qquad
\langle r^{-3}\rangle=\frac{1}{a^3(1-e^2)^{3/2}}.$$
$e\cos2\omega$ terimi **uzun periyotlu**dur (perige argümanı ile değişir) ve "donmuş yörünge" ölçeğinde önemlidir; **ortalama (seküler) elemanlar** için atılır: $\bar R_2\supset\frac{\mu J_2R_e^2}{a^3(1-e^2)^{3/2}}(\frac34\sin^2i-\frac12)$.

### 6.2 Lagrange denklemleri ve işaret

$\Phi=-\mu/r+R$ seçimiyle (Hamiltonian $H=-\mu^2/(2L^2)+\bar R$, Delaunay: $l=M,g=\omega,h=\Omega$):
$$\dot\Omega=-\frac{1}{na^2\sqrt{1-e^2}\sin i}\frac{\partial\bar R}{\partial i},\qquad
\dot\omega=\frac{\sqrt{1-e^2}}{na^2e}\frac{\partial\bar R}{\partial e}-\dots,\qquad
\text{diğerleri işaretçe kaynağa göre değişir.}$$
(Ayrıntı ve tüm türevler §9.5.) Bazı kitaplar $\bar R$'yi ters işaretle tanımlar; o durumda $\dot\Omega$'nın önündeki eksi kalkar. **Sonuçlar fizikseldir: prograd ($i<90^\circ$) düğüm batıya kayar** [7][21][25].

### 6.3 Seküler oranlar (1. mertebe, $J_2$)

[7] (NASA GSFC, s.7 ve s.8), [21] (Gauss/Lagrange), [25] (Brouwer), [22], [37]:

$$\boxed{\dot\Omega=-\frac32\,nJ_2\left(\frac{R_e}{p}\right)^{2}\cos i}$$
$$\boxed{\dot\omega=\frac34\,nJ_2\left(\frac{R_e}{p}\right)^{2}\left(5\cos^2i-1\right)}$$
$$\boxed{\dot M=n+\frac34\,nJ_2\left(\frac{R_e}{p}\right)^{2}\sqrt{1-e^2}\,\left(3\cos^2i-1\right)}$$
$$\boxed{\dot a=0,\qquad \dot e=0,\qquad \dot i=0\qquad(\text{1. mertebe }J_2)}$$
$p=a(1-e^2)$. Eşdeğer yazımlar: $(R_e/p)^2=(R_e/a)^2/(1-e^2)^2$; $(5\cos^2i-1)=(4-5\sin^2i)$; $\dot\omega$ için `2 − (5/2)sin²i` biçimi de görülür (aynı). Dikkat: ortalama elemanların tam (Brouwer) ifadeleri $e$'ye bağlı ek düzeltmeler içerir [25]; verdiğimiz $\dot\omega$, $\dot M$ ifadeleri $e\cos2\omega$ uzun-periyot terimi **atılmış** hâlidir. Brouwer, kritik eğime yakın eğimlerde serinin geçersiz olduğunu açıkça söyler (63.4° civarı) [25].

Büyüklük sırası: $\dot\Omega/n\sim J_2(R_e/p)^2\lesssim1.6\times10^{-3}$ ($\lesssim0.09^\circ$/yörünge, 400 km'de). $\dot M$ düzeltmesi $n$'e göre $1.1\times10^{-4}$ (400 km, 51.6°'de $+0.626^\circ$/gün) — yani yörünge periyodunu 100 ppm mertebesinde değiştirir; "gerçek" (anomalistik) periyot bu düzeltmeyi içerir.

### 6.4 Kritik eğim (apse sabitlenmesi)

$\dot\omega=0\iff5\cos^2i-1=0$:
$$i_c=\arccos\frac{1}{\sqrt5}=63.4349^\circ,\qquad 180^\circ-i_c=116.5651^\circ.$$
[7][27]. $i<i_c$ ($\cos^2i>1/5$): perige ileri ($\dot\omega>0$); $i>i_c$: geri. Molniya/Tundra yörüngeleri $i_c$'yi kullanır (perige kuzeyde kalsın diye). Kritik eğimin yakınında $J_2$ serisi ıraksar; $J_2$'nin eğimi "hafifçe" değiştirdiği gösterilmiştir ($O(J_2)$) [27] — proje için 63.43° yeterlidir.

### 6.5 Güneş-senkron yörünge (SSO)

Koşul: düğüm **doğuya** yılda 360° (tropikal yıl 365.2422 gün) dönsün:
$$\dot\Omega_{\rm SSO}=+\frac{360^\circ}{365.2422\ \text{gün}}=+0.9856^\circ/{\text{gün}}=1.991\times10^{-7}\ {\rm rad/s}.$$
[7] (s.4: "0.9856 deg/day … 360 deg in 365.2422 days") [19]. Formülden $\cos i<0$ ⇒ **retrograd** ($i>90^\circ$). $e=0$ için:
$$\cos i=-\frac{\dot\Omega_{\rm SSO}}{\tfrac32nJ_2(R_e/a)^2}\quad\Rightarrow\quad
\begin{array}{c|cccccc}
h\ (\text{km})&400&500&600&700&800&1000\\\hline
i_{\rm SSO}&97.03^\circ&97.40^\circ&97.79^\circ&98.19^\circ&98.60^\circ&99.48^\circ
\end{array}$$
(hesaplandı; [19] 700 km→98.2°, 800 km→98.6°, ayrıca $a\gtrsim12352$ km'de imkânsız [19]). Doğrulama: 700 km, $i=98.2^\circ$ → $\dot\Omega=+0.9871^\circ$/gün (formül) — istenen 0.9856'ya 0.15% yakın (eğim yuvarlama). ESA: tipik SSO 600–800 km [9].

### 6.6 Donmuş (frozen) yörüngeler

- $J_2$ tek başına: $\dot e=0$'dır, dairesel yörünge ($e=0$) korunur; ama $\dot\omega$ perigeyi döndürür (dairede anlamsız; $e$-vektörü döner).
- $J_2+J_3$: $\bar R$'de $e\cos2\omega$ terimi → perige ve dışmerkezlik uzun periyotlu salınır; merkez kayması $J_3$ kaynaklıdır. Klasik sonuç [20]: $\omega=90^\circ$ (veya 270°) ve $e\simeq\dfrac{|J_3|}{2J_2}\dfrac{R_e}{p}\sin i$; Wikipedia örneği $i=90^\circ$, $p=7200$ km için $e=0.001036$. Bu, buz/kutupları sürekli aynı enlemde gözlemek isteyen SSO uyduları için standarttır (ERS-1/2, Envisat, MetOp: ~790 km) [19][20]. Dünya'da $\omega\approx90^\circ$ seçimi perigeyi kuzeyde tutar.

### 6.7 Sayısal örnekler (Dünya; formül değerleri)

$\mu=3.986004418\times10^{14}$, $R_e=6378.137$ km, $J_2=1.08262668\times10^{-3}$:

| Yörünge | $n$ (rad/s) | $\dot\Omega$ (°/gün) | $\dot\omega$ (°/gün) | $\Delta\dot M$ (°/gün) |
|---|---|---|---|---|
| 400 km, $i=51.64^\circ$ (ISS sınıfı) | 1.13137×10⁻³ | **−4.998** | +3.728 | +0.626 |
| 500 km, $i=51.6^\circ$ | 1.10678×10⁻³ | −4.752 | +3.554 | +0.602 |
| 700 km, $i=98.2^\circ$ (SSO) | 1.06021×10⁻³ | **+0.987** | −3.108 | −3.249 |
| 800 km, $i=98.6^\circ$ (SSO) | 1.03813×10⁻³ | +0.985 | −2.926 | −3.074 |
| 35786 km (GEO), $i=0$ | 7.2921×10⁻⁵ | −0.0134 | +0.0268 | +0.0134 |
| 200 km, $i=0$ (en büyük regresyon) | 1.240×10⁻³ | **−8.94** | +6.68 | +1.09 |
| Molniya benzeri: $a=26554$ km, $e=0.74$, $i=63.435^\circ$ | 3.15×10⁻⁴ | −0.148 | **≈0** | −0.07 |

**ISS ~ −5°/gün** ifadesi literatürde yaygındır [40]; bizim 400 km/51.64° hesabı −4.998°/gün, 500 km'de −4.75°/gün verir. Yörünge düzlemi ~72 günde bir tur atar (360/5). Bu, NASA JSC orbit tutorial'ındaki [8] "günlük 22.9° batı kayması"ndan farklıdır: o, yer izinin (ground track) Dünya dönmesiyle batıya kaymasıdır (15.04°/saat × 1.52 saat), düğüm presesyonu değil.

### 6.8 Sayısal doğrulama (araç modeliyle)

`orbit_tool.presets.get_preset("earth")` + `gravity_accel` (J2 dâhil) ile RK4 (sabit adım, 2026-12-27):

| Yörünge | Formül $\dot\Omega$ | RK4, 2 gün | RK4, 10 gün |
|---|---|---|---|
| 400 km, $i=51.64^\circ$ | −4.998 | −5.010 | −5.022 |
| 500 km, $i=51.60^\circ$ | −4.752 | −4.772 | — |
| 700 km, $i=98.2^\circ$ | +0.9871 | +0.9893 | — |

Fark ~0.25–0.5% ($=O(J_2)$): **osculating (anlık) elemanlar ile ortalama elemanlar arasındaki dönüşüm** yüzünden. Formül *mean* elemanlar içindir; başlangıçta dairesel osculating elemanlar verilince ortalama $a$ bir $O(J_2R_e)$ kadar kayar ve $\dot\Omega\propto a^{-7/2}$ bunu büyütür. Doğru test: ya başlangıç elemanlarını Brouwer dönüşümüyle ortalama elemanlara çevir, ya da uzun zaman penceresinde doğrusal uyumun *eğimini* kıyasla (10 günde −5.022). Yine de yaklaşık doğrulama için 0.5% yeterlidir.

Enerji/açısal momentum kontrolü (400 km): $dt=20$ s → $\Delta\varepsilon=-0.958$ J/kg (bağıl $3.3\times10^{-8}$), $\Delta h_z=-523$ m²/s ($1.6\times10^{-8}$); $dt=5$ s → $\Delta\varepsilon=-9.4\times10^{-4}$ J/kg ($3.2\times10^{-11}$), $\Delta h_z=-0.51$ m²/s ($1.6\times10^{-11}$). Dördüncü mertebe ölçekleme ($dt^4$) ve sıfıra yakınsama açıkça görülür: **J2 potansiyeli kullanıldığında $E$ ve $h_z$ gerçekten korunur**; korunmayan tek şey toplam $\mathbf h$'dir.

---

## 7. Kaçış hızı, enerji, çarpışma ve fırlatma (oblate model)

### 7.1 Enerji ölçütü ve kaçış hızı

Statik potansiyelde $\varepsilon=\tfrac12v^2+\Phi_{J_2}(r,\theta)$ korunur. $\Phi\to0^-$ ($r\to\infty$) olduğundan
$$\varepsilon\ge0\iff v\ge v_{\rm esc}(r,\theta)\equiv\sqrt{-2\Phi_{J_2}(r,\theta)}.$$
$\Phi_{J_2}<0$ her yerde (dış bölgede) olduğu için $v_{\rm esc}$ gerçektir. Yüzeyde kapalı biçim:
$$v_{\rm esc}(\theta)=\sqrt{\frac{2\mu}{r_s}\left[1-J_2\left(\frac{R_e}{r_s}\right)^2P_2(\cos\theta)\right]}$$
→ ekvator: $\sqrt{\frac{2\mu}{R_e}(1+\tfrac12J_2)}$, kutup: $\sqrt{\frac{2\mu}{R_p}[1-J_2(R_e/R_p)^2]}$.

| Dünya, yüzey | $\Phi$ (MJ/kg) | $v_{\rm esc}$ (km/s) | nokta-kütle ($-\mu/r$) | fark |
|---|---|---|---|---|
| Ekvator ($R_e$) | −62.52864 | **11.18290** | 11.17988 | +3.03 m/s (+0.027%) |
| Kutup ($R_p$) | −62.63670 | **11.19256** | 11.19866 | −6.11 m/s (−0.055%) |
| $R_v$ küresi | — | 11.18613 | 11.18613 | — |

Kutup–ekvator farkı **9.66 m/s (%0.086)**. NASA'nın 11.186 km/s değeri [1] $R_v$'ye karşılık gelir (bizim $R_v$ hesabı 11.18613 ile aynı) — yani NASA sayısı "küresel ortalama"dır, ne ekvator ne kutuptur. Bağıl J2 katkısı $|J_2(R_e/r_s)^2P_2|\le1.09\times10^{-3}$; kaçış hızına etkisi $\le0.09\%$: "**J2 kaçış hızını binde 1'den az değiştirir**".

**Yön bağımlılığı — dikkat:** Enerji ölçütü statik alanda *yönden bağımsızdır*: aynı noktada, aynı hızla ama farklı yönde atılan cisim ya hep kaçar ya hep bağlıdır. Yön iki şekilde girer: (i) **çarpışma** — yatay atışta hız yüzeye yakın yörünge verir, yüzeyle kesişebilir (§7.3); (ii) **dönen gezegen** — yüzeye göre hız $\mathbf v_{\rm rel}=\mathbf v-\boldsymbol\omega\times\mathbf r$; ekvatordan doğuya fırlatmada $\omega R_e=465.10$ m/s bedava gelir: $v_{\rm esc,rel}^{\rm east}=11.18290-0.46510=10.7178$ km/s (klasik "10.7 km/s"). "yön ve konuma bağlı kaçış hızı" ifadesi bu anlamda doğrudur: **konuma (enlem/kutup açısı) bağlı; yöne ise yalnızca yüzeye göre hız tanımında ve çarpışma koşulunda bağlıdır**.

**Rotasyonlu + oblate çerçeve (dosya 06 ile köprü):** Dönen çerçevede etkin potansiyel $\Phi_{\rm eff}(r,\theta)=\Phi_{J_2}(r,\theta)-\tfrac12\omega^2r^2\sin^2\theta$; Jacobi integrali $C_J=-2\varepsilon+2\omega h_z$ (dönen çerçeve) korunur. Aynı sayısal değer $v_{\rm esc,rel}^{\rm east}$'i verir (çünkü $\tfrac12\omega^2R_e^2$ merkezkaç potansiyeli $-$, enerji $+$). Projede iki modeli (statik oblate / dönen oblate) ayırmak gerekir: dönme yalnızca hız dönüşümünde ve merkezkaç terimlerinde değil, fırlatma noktasının hızında da etkilidir.

### 7.2 Potansiyelin dönme eksenine göre değişimi (meridyen kesiti, kısa)

$\Phi$'nin $\theta$'ya göre değişimi $O(J_2)$: ekvatorda daha derin (~0.05%), kutupta daha sığ (~0.11%). Sonuç: aynı $r$'de kutupta daha sığ bir kuyu; ekvatorda daha derin kuyu + merkezkaç. Dairesel (ekvatoral) hız $v_c^{\rm eq}(r)=\sqrt{\frac{\mu}{r}\left[1+\tfrac32J_2(R_e/r)^2\right]}$: yüzeyde 7911.78 m/s (J2'siz 7905.37); 400 km'de 7674.07 (J2'siz 7668.56) — yani $+6$ m/s. Araç `circular_speed(radius)` **J2'siz** $\sqrt{\mu/r}$ verir; J2'li dairesel hızı ayrı hesaplamak gerekir (fark 400 km'de 5.5 m/s, yaklaşık olarak düzeltilmeli).

### 7.3 Oblate yüzeyle çarpışma koşulu

Çarpışma: $\mathbf r(t)$ elipsoidin içine girerse:
$$F(\mathbf r)=\frac{x^2+y^2}{R_e^2}+\frac{z^2}{R_p^2}-1\le0\quad\text{(içeride)}.$$
Ortogonal projeksiyon (elipsoide en yakın nokta) yerine bu **ölçekli** test kullanılır (yüzey noktası için tam eşitlik; normal boyunca yükseklik farkı $O(f^2)$). Radyal form: $r\le r_s(\theta)$ ile aynıdır (çünkü $r_s$ tam olarak elipsoit yüzeyidir).

Yörünge boyunca kök bulma: açısal momentum düzlemi sabitken doğrultu yalnız $u=\omega+\nu$'ya bağlıdır: $\sin\varphi=\sin i\sin u$ (jeosentrik enlem). Kepler yörüngesi için
$$\frac{r(u)^2}{R_e^2}\cos^2\varphi+\frac{r(u)^2}{R_p^2}\sin^2\varphi=1,\qquad r(u)=\frac{p}{1+e\cos\nu},$$
bu, $\nu$'nün (veya $t$) bilinmeyenli bir denklemidir. Önerilen sayısal yol:
1. Bağımlı değişkeni $F(t)$ yap; RK4/DOP853 içinde **olay (event) fonksiyonu** olarak $F=0$ izle; $F<0$'a geçişte entegrasyonu durdur.
2. Analitik Kepler çözümünde: $F(\nu)$'yü $[-\pi,\pi]$ (ya da bir periyot) üzerinde tara; işaret değişimlerini Brent/bisection ile daralt; en küçük $t$'yi al.
3. Uç durumlar: $i=0$ → ekvatoral yörünge, çarpışma $r=R_e$'de; $i=90^\circ$ → kutuplardan geçer, en düşük yüzey yarıçapı $R_p$'dir. Eğik yörüngede enlem $\sin\varphi=\sin i\,\sin u$ olduğundan yüzey yarıçapı yörünge boyunca değişir: $r_s(51.6^\circ)\approx6368.8$ km, ekvator geçişinde ise $R_e$. Bu yüzden **$r_p<R_e$ (düzlemsel "en küçük $r$") kriteri yanlış olur**: $r$ ekvatorda $R_e$'nin biraz altına inerse çarpışma orada başlar. Neticede $r(\nu)$ ile $r_s(\varphi(\nu))$ **birlikte** karşılaştırılmalıdır; $r_{\min}$ yalnızca $r_s$'nin en küçük olduğu $|\varphi|=\min(90^\circ,|i|)$ enlemine denk geliyorsa tek başına yeterlidir.
4. Fırlatma noktasında yüzey noktası: $\mathbf r_0$ yüzeyde $F(\mathbf r_0)=0$; başlangıç yüksekliği radyal $h_r$ ise $\mathbf r_0=(r_s+h_r)\hat n$; $\hat n$ yönü jeodezik enlemle ilgili (§2.2).

### 7.4 İrtifa tanımı: radyal / normal

| Tanım | Formül | Kullanım |
|---|---|---|
| **Radyal** (araç) | $h_r=|\mathbf r|-r_s(\hat r)$; `altitude(r)` | dinamik, yörünge |
| **Jeodezik (normal)** | elipsoit normali boyunca $h$; $N(\varphi)=R_e/\sqrt{1-e_s^2\sin^2\varphi}$ | harita, GPS, fırlatma sahası |
| Küresel | $h=|\mathbf r|-R_v$ | kaba kıyas (dosya 01) |

Fark: $h_n-h_r\approx-h_r\Delta^2/2$ ($\Delta\le0.19^\circ$) → 400 km'de ~2 m. Yani **irtifada fark önemsiz, enlemde fark önemlidir** ($\Delta\varphi=0.19^\circ$, ekvatorda 21 km). Fırlatma noktası haritadan alınıyorsa (jeodezik enlem), araçta $\varphi_{\rm gc}$'ye çevrilmelidir: $\tan\varphi=(1-e_s^2)\tan\varphi_{\rm gd}$.

### 7.5 Kutup ve ekvatordan fırlatma (karşılaştırma)

| Nicelik | Ekvator | Kutup |
|---|---|---|
| Yüzey yarıçapı | 6378.137 km | 6356.752 km |
| $g^{\rm grav}$ (J2'li) | 9.81420 | 9.83207 |
| Merkezkaç | $\omega^2R_e=0.033916$ | 0 |
| $\gamma$ (etkin) | 9.78028 | 9.83207 |
| Yüzey hızı (doğu) | $\omega R_e=465.10$ m/s | 0 |
| $v_{\rm esc}$ (inertial) | 11.18290 | 11.19256 km/s |
| $v_{\rm esc}$ yüzeye göre, doğuya | **10.7178** km/s | 11.19256 km/s |
| J2'li daire hızı (yüzey) | 7911.78 m/s | $\sqrt{\mu/R_p}\approx7918.7$ m/s (kutup yörüngesi) |
| Yatay fırlatmada eğim | $i\approx0$ (ekvatoral) | $i\approx90^\circ$ (kutup) |
| $J_2$ düğüm presesyonu | $|\dot\Omega|$ en büyük ($|\cos i|=1$); ama $i=0$ için düğüm tanımsız | $\cos i=0$ → $\dot\Omega=0$ (kutup yörüngesi düğüm kaydırmaz [7]) |

Sonuç: **kutupta çekim %0.53 daha büyük, $v_{\rm esc}$ 9.7 m/s daha büyük**; ama **ekvatorda doğuya fırlatma 465 m/s kazanır** (net ~475 m/s avantaj, yani %4.3): proje için ekvator avantajı dönmeden gelir, basıklıktan değil (dosya 06). Basıklık ise aynı yatay hız için farklı yüzey yarıçapı ve farklı "temas" geometrisi verir: ekvatorda aynı hızda daha büyük yörünge, kutupta daha küçük. Yatay atışta ekvatordan $R_e$ yarıçaplı daire, kutuptan $R_p$ yarıçaplı daire olur; aynı $v$ için $v_c=\sqrt{\mu/r}$ farkı ~0.34% → periyot farkı ~0.5%.

---

## 8. Basıklık ve dönme: hidrostatik denge

### 8.1 Fiziksel resim

Serbestçe dönen bir **sıvı** cisim kendi çekimi + merkezkaç altında dengede, yüzeyi bir **eşpotansiyel** yüzeydir: $\Phi+\Phi_{\rm cent}=\text{sabit}$. Bu, "hidrostatik denge"dir (hydrostatic equilibrium). Elipsoidal figürlerin (Maclaurin/Jacobi) kuramı bunun tam çözümüdür [17]. Toprak gezegenlerde litosfer gerilim taşıdığı için denge **kısmi**dir; gaz devlerinde neredeyse tamdır [23][24].

### 8.2 Maclaurin elipsoidi

Düzgün yoğunluk $\rho$, sabit $\Omega$ ile dönen sıvı cisim (dönel elipsoit, meridyen eksantrikliği $e_s$):
$$\frac{\Omega^2}{\pi G\rho}=\frac{2\sqrt{1-e_s^2}}{e_s^3}\left[(3-2e_s^2)\sin^{-1}e_s-3e_s\sqrt{1-e_s^2}\right].\qquad[17]$$
Türetimi [17]'nin kaynağı Chandrasekhar'a [38] aittir; bu notta doğrulandı (soldaki ile sağdaki 2026-12-27'de sayısal olarak karşılaştırıldı):
- Küçük $e_s$: $\Omega^2/(\pi G\rho)=\tfrac{8}{15}e_s^2+\dots$ (kontrol: $e=0.01$ → 5.3334×10⁻⁵ vs 5.3333×10⁻⁵). $\rho=3M/(4\pi R^3)$ ile $f\approx e_s^2/2=(5/4)m$ — Newton'un 1/230'u.
- Maksimum: $e_s=0.92996$, $\Omega^2/(\pi G\rho)=0.449331$ (sayısal arama aynı tepe noktasını verdi). Bu hızın üzerinde Maclaurin dengesi yoktur.
- $e_s>0.812670$: Jacobi üç eksenli elipsoidi aynı açısal momentumda daha düşük enerjiye sahiptir (seksiyel kararsızlık; çubuk şekline geçiş) [17].
- $e_s>0.952887$: dinamik kararsızlık [17].
- Dünya'nın yoğunluğuyla ($\rho=5514$ kg/m³): $\Omega_{\max}=7.208\times10^{-4}$ rad/s → $P_{\min}=2.42$ h (Maclaurin tepe noktası). Kıyas: küresel "kütle çekimi = merkezkaç" kırılma sınırı $\sqrt{3\pi/(G\rho)}=1.41$ h (dosya 01'deki "spin bariyeri" farklı bir kriterdir: küçük asteroitlerde gözlenen 2.2 h, $\rho=2500$ için küresel $\sqrt{3\pi/(G\rho)}=2.09$ h).

**Dünya için Maclaurin ne verir?** Dünya'nın $\omega$'su ile $\Omega^2/(\pi G\rho)=4.599\times10^{-3}$ (hesaplandı) → $e_s\approx0.0928$ → $f\approx0.004316$ (**1/231.7**). Gözlenen $f=1/298.26$: **dünya düzgün yoğunluklu Maclaurin'den çok daha az basıktır** çünkü kütle çekirdekte yoğunlaşmıştır (demir çekirdek) [17][13].

### 8.3 Clairaut teoremi (kısaca)

Dönel elipsoit üzerinde (hidrostatik denge, herhangi bir yoğunluk dağılımı — Stokes 1849'un genişletmesi) [18]:
$$g(\varphi)=G_e\left[1+\left(\frac52m-f\right)\sin^2\varphi\right],\qquad m=\frac{\omega^2R_e^3}{GM}\ \bigl(g_e=G_e,\ \text{etkin}\bigr).$$
Dünya: $\tfrac52m=0.008653$, $f=0.003353$, fark $0.0053007$ vs gözlenen $(\gamma_p-\gamma_e)/\gamma_e=0.0053024$ ✓. Clairaut, $f$ ile $J_2$'yi birbirine bağlamanın ilk yoluydu; bugün yerini Somigliana aldı [18].

**Hidrostatik $J_2$–$f$–$m$ bağıntısı** [12] (4):
$$J_2=\frac23f-\frac13\frac{\omega^2R_e^3}{GM}=\frac23f-\frac13m;\qquad\text{tersi: } f=\frac32J_2+\frac12m\quad[21]\ (13).$$
Dünya: $\tfrac23f-\tfrac13m=1.08141\times10^{-3}$ vs gerçek $1.082627\times10^{-3}$ → **%0.11 düşük**; tersinden $f=\tfrac32J_2+\tfrac12m=3.35464\times10^{-3}$ → $1/298.09$ vs $1/298.257$ (%0.06 fark). Yani **gerçek Dünya hidrostatikten çok az sapar**; sapan kısım $J_2$'nin modellenmesiyle iç yapıya duyarlıdır. Bu bağıntıdaki "hidrostatik olmayan" kısım ($J_2$'nin zaman içindeki değişimi, buzul sonrası rebound, 1998 anomalisi) SLR ile izlenir [30].

### 8.4 Neden gezegenler hidrostatik dengeye yakın?

- **Gaz devleri:** H/He sıvıdır, kaya çekirdeği yoktur; devasa $q$ (Jüpiter 0.089, Satürn 0.155) ile $J_{2k}\propto q^k$ (hidrostatik, katı cisim dönmesi) gözlenir [23][24]. Juno, Jüpiter'in çift zonallerinin büyük kısmının **hidrostatik katı-cisim dönmesiyle** açıklandığını gösterir; kalan farkı rüzgârlar (atmosfer akıntıları) yapar [23]. Satürn'de ise $J_6$–$J_{10}$ hidrostatik modelden **belirgin biçimde büyüktür** → derin diferansiyel dönme (≥9000 km) gerekir [24]. Yani "hidrostatik denge" iyi bir **birinci yaklaşım**dır, tam değil.
- **Toprak gezegenler:** litosfer elastik gerilme taşır; gözlenen $f$ hidrostatik değerden biraz **büyüktür** (Dünya: $f_H=1/299.5 < f=1/298.257$ [12]) → Dünya tam dengede değildir (manto konveksiyonu, buzul yükleri, levha hareketi). Mars'ta $f$ ile hidrostatik beklenti arasındaki fark Tharsis yüküyle ilişkilendirilir (bu notta ayrıntılandırılmadı — doğrulanamadı).
- **Ölçü:** $J_2/(2f/5)$ oranı (§3.3) tam olarak yoğunluk konsantrasyonudur; bir gezegenin ne kadar "farklılaşmış" (differentiated) olduğunun hızlı göstergesidir.

### 8.5 $J_2\leftrightarrow f$ özeti ve sınırları

| Rejim | Bağıntı | Dünya'da değer |
|---|---|---|
| Düzgün yoğunluk (Maclaurin, küçük dönme) | $J_2=(2f-f^2)/5$ | 1.3389×10⁻³ (gerçek değerden %19 büyük) |
| Merkeze yoğunlaşmış, hidrostatik | $J_2=\tfrac23f-\tfrac13m$; $f=\tfrac32J_2+\tfrac12m$ | 1.0814×10⁻³; $f\to1/298.09$ |
| Genel (herhangi bir cisim) | $J_2=\eta H$, $\eta=C/(MR_e^2)$, $H=(C-A)/C$ | $\eta=0.3307$, $H=0.003274$ [21][30] |
| Üst sınır | $J_2\le2f/5$ | 0.807×sınır |

**Araç için sonuç:** Araçta $J_2$ verilmezse `(2f−f²)/5` kullanılıyor (`planet.py`). Bu, **gerçek gezegenler için sistematik olarak fazla** $J_2$'dir (Dünya'da %24 yüksek: 1.3389 vs 1.0826). Varsayılan böyle kalabilir (şeffaf olmalı) ama preset gezegenlerde **ölçülen $J_2$** kullanılmalıdır (`presets.py` Dünya için 1.08262668e-3 kullanıyor ✓; toprak/uydu gökcismi olmayan "kurgu" gezegenlerde düzgün elipsoit varsayımı iyi bir başlangıçtır). Kullanıcı $J_2$ girerse büyükler: girdi $J_2$'nin hangi tanıma uyduğu netleştirilmeli (boyutsuz, $R_e$ referanslı, işaret pozitif; $\bar C_{20}$ değil!).

---

## 9. Adım adım türetmeler (ek)

### 9.1 MacCullagh → $J_2$ terimi

$\Phi(\mathbf r)=-G\int\rho(\mathbf r')\,|\mathbf r-\mathbf r'|^{-1}dV'$, $r\gg r'$ açılımı: $|\mathbf r-\mathbf r'|^{-1}=r^{-1}\left[1+(\hat r\cdot\hat r')r'/r+\tfrac12(3(\hat r\cdot\mathbf r')^2-r'^2)/r^2+\dots\right]$. Kütle merkezi orijinde olduğundan birinci terim (dipol) düşer:
$$\Phi=-\frac{GM}{r}-\frac{G}{2r^3}\underbrace{\int\rho\,(3(\hat r\cdot\mathbf r')^2-r'^2)\,dV}_{Q(3\cos^2\theta-1)\ \text{biçimi}}.$$
Eksenel simetrik cisim için $\int\rho x'^2=\int\rho y'^2=\tfrac12 C$, $\int\rho z'^2=A-\tfrac12C$ (çünkü $C=\int\rho(x'^2+y'^2)$, $A=\int\rho(y'^2+z'^2)$) yazılıp $\hat r=(\sin\theta,0,\cos\theta)$ konursa integral $(C-A)(1-3\cos^2\theta)=-2(C-A)P_2(\cos\theta)$ bulunur (sayısal kontrolle doğrulandı). Sonuç
$$\Phi=-\frac{GM}{r}+\frac{G(C-A)}{r^3}P_2(\cos\theta)=-{\frac{\mu}{r}}\left[1-J_2\left(\frac{R_e}{r}\right)^2P_2(\cos\theta)\right],\quad J_2=\frac{C-A}{MR_e^2}.$$

### 9.2 Düzgün elipsoidin $J_2$'si

$\rho$ sabit: $C=\tfrac25MR_e^2$; $A=\tfrac15M(R_e^2+R_p^2)$ (ilkel integraller: $\int(x^2+y^2)dV=\tfrac{8\pi}{15}R_e^4R_p$ vb.). Böylece $C-A=\tfrac15M(R_e^2-R_p^2)$ ve $J_2=(2f-f^2)/5$ (§3.2).

### 9.3 $a_r,a_\theta$ ve kartezyen biçim

(a) Açısal türev: $P_2(\cos\theta)=\tfrac12(3\cos^2\theta-1)$ → $\frac{dP_2}{d\theta}=-3\cos\theta\sin\theta$. (b) $a_\theta=-\frac1r\partial_\theta\Phi=+\frac{3\mu J_2R_e^2\sin\theta\cos\theta}{r^4}$. (c) $a_r=-\partial_r\Phi=-\frac{\mu}{r^2}+\frac{3\mu J_2R_e^2}{r^4}P_2$. (d) Kartezyen: $\partial_xP_2(\cos\theta)=3\cos\theta\,\partial_x(\cos\theta)$, $\partial_x(1/r)=-x/r^3$ vb. birleştirilir; sonuç §4.4. Kontrol: $J_2\to0$ → Newton; $P_2(1)=1$ → kutup; $\theta=\pi/2$ → ekvator; $a_x,a_y,a_z$ sonlu fark gradyanıyla $10^{-9}$ uyum.

### 9.4 Kutuplarda/ekvatorda yüzey çekimi ve kaçış hızı

$\theta=0$: $P_2=1$, $r=R_p$: $a_r=-\mu/R_p^2[1-3J_2(R_e/R_p)^2]$; $\theta=\pi/2$: $P_2=-1/2$, $r=R_e$: $a_r=-\mu/R_e^2[1+\tfrac32J_2]$. $\varepsilon=0$ → $v_{\rm esc}^2=-2\Phi$: ekvator $\frac{2\mu}{R_e}(1+\frac12J_2)$, kutup $\frac{2\mu}{R_p}(1-J_2(R_e/R_p)^2)$.

### 9.5 Seküler oranların türetimi (ortalama + Lagrange)

1. Ortalamalar. $dM=(r^2/(a^2\sqrt{1-e^2}))d\nu$ ve $1/r=(1+e\cos\nu)/p$ kullanılırsa
$\langle r^{-3}\rangle=1/(a^3(1-e^2)^{3/2})$,
$\langle r^{-3}\sin^2u\rangle=[1-(e/2)\cos2\omega]/(2a^3(1-e^2)^{3/2})$ ($\int_0^{2\pi}\cos\nu\sin^2(\omega+\nu)d\nu=-\tfrac{\pi}{2}\cos2\omega$).
2. $\bar R_2$: $\tfrac12(3\sin^2i\langle r^{-3}\sin^2u\rangle-\langle r^{-3}\rangle)$ → §6.1'deki ifade.
3. Hamiltonian $H=-\mu^2/(2L^2)+\bar R$; Delaunay $L=\sqrt{\mu a}$, $G=L\sqrt{1-e^2}$, $H_D=G\cos i$, açılar $l=M,g=\omega,h=\Omega$; $\dot h=\partial H/\partial H_D$ → $\dot\Omega=-(1/(G\sin i))\partial\bar R/\partial i$.
4. $\partial\bar R/\partial i$ (uzun-periyot terimi atılmış): $\partial_i\bar R=(3/2)\frac{\mu J_2R_e^2}{a^3(1-e^2)^{3/2}}\sin i\cos i$; $G=na^2\sqrt{1-e^2}$, $p=a(1-e^2)$ → $\dot\Omega=-\tfrac32nJ_2(R_e/p)^2\cos i$. (İşaret: progradda negatif.)
5. $\dot\omega=\partial H/\partial G$: $-\frac{\sqrt{1-e^2}}{eL}\partial_e\bar R+\frac{\cos i}{G\sin i}\partial_i\bar R$ → $e\to0$ limitinde $\tfrac34nJ_2(R_e/p)^2(5\cos^2i-1)$; $e\neq0$'da ek $e\cos2\omega$ terimleri (uzun periyot) gelir.
6. $\dot M=\partial H/\partial L$ → $n+\tfrac34nJ_2(R_e/p)^2\sqrt{1-e^2}(3\cos^2i-1)$.
(Bu türetmeler 2026-12-27'de SymPy ile sembolik olarak doğrulandı; katsayılar [7][21][25] ile aynı.)

### 9.6 Maclaurin formülünün doğrulanması

[17]'deki kapalı biçim, sayısal integrale dayanmayan cebirsel bir ifadedir; 2026-12-27'de Python ile $e\in(0,1)$ tarandı, maksimum $e=0.92996$'da $0.449331$ bulundu, küçük-$e$ açılımı $8e^2/15$ uyumludur. Başka bir eşdeğer yazım (Chandrasekhar): $\Omega^2/(\pi G\rho)=2\frac{\sqrt{1-e^2}}{e^3}[(3-2e^2)\sin^{-1}e-3e\sqrt{1-e^2}]$; parantezi tarayıp kontrol edin.

---

## 10. Formül tablosu (özet)

| # | Formül | Anlam / kaynak |
|---|---|---|
| F1 | $f=(R_e-R_p)/R_e$, $R_p=R_e(1-f)$ | basıklık [13] |
| F2 | $e_s^2=1-R_p^2/R_e^2=2f-f^2$ | elipsoit eksantrikliği |
| F3 | $R_v=(R_e^2R_p)^{1/3}$ | hacim eşdeğeri [1] |
| F4 | $r_s(\theta)=(\sin^2\theta/R_e^2+\cos^2\theta/R_p^2)^{-1/2}$ | yüzeyin kutupsal denklemi [12] |
| F5 | $\tan\varphi=(1-e_s^2)\tan\varphi_{\rm gd}$ | jeosentrik ↔ jeodezik [12] |
| F6 | $\hat n\propto(x/R_e^2,y/R_e^2,z/R_p^2)$; $\tan\varphi_{\rm gd}=\tan\varphi/(1-f)^2$ | yüzey normali [12] |
| F7 | $N=R_e/\sqrt{1-e_s^2\sin^2\varphi}$; $x=(N+h)\cos\varphi$, $z=(N(1-e_s^2)+h)\sin\varphi$ | jeodezik yükseklik |
| F8 | $J_2=(C-A)/(MR_e^2)$ | tanım [21][30] |
| F9 | $J_2=(2f-f^2)/5=e_s^2/5$ | düzgün elipsoit [16][22] |
| F10 | $J_2=\eta H$, $\eta=C/(MR_e^2)$, $H=(C-A)/C$ | genel [30] |
| F11 | $J_2=-\sqrt5\,\bar C_{20}$, $\bar C_{20}=-J_2/\sqrt5$ | Stokes ↔ J2 [13][10] |
| F12 | $\Phi=-\frac{\mu}{r}[1-\sum_{n\ge2}J_n(R_e/r)^nP_n(\cos\theta)]$ | zonal potansiyel [11][21] |
| F13 | $\Phi_2=+\frac{\mu J_2R_e^2}{r^3}P_2(\cos\theta)$, $P_2=\frac12(3\cos^2\theta-1)$ | J2 terimi |
| F14 | $a_r=-\frac{\mu}{r^2}[1-3J_2(R_e/r)^2P_2(\cos\theta)]$ | radyal ivme [11] |
| F15 | $a_\theta=+\frac{3\mu J_2R_e^2\sin\theta\cos\theta}{r^4}$ | enlemsel ivme [11] |
| F16 | $a_x,a_y,a_z$ kapalı biçim (§4.4) | kartezyen [11] |
| F17 | $\varepsilon=v^2/2+\Phi_{J_2}$, $h_z$ korunur; $\mathbf h$ korunmaz | simetri (§4.5) |
| F18 | $g^{\rm grav}=\frac{\mu}{r^2}[1-3J_2(R_e/r)^2P_2]$ | çekim ivmesi |
| F19 | $g_p^{\rm grav}=\frac{\mu}{R_p^2}[1-3J_2(R_e/R_p)^2]$; $g_e^{\rm grav}=\frac{\mu}{R_e^2}[1+\frac32J_2]$ | yüzey, kutup/ekvator |
| F20 | $\gamma_e=g_e^{\rm grav}-\omega^2R_e$; $\gamma_p=g_p^{\rm grav}$ | etkin [1][14] |
| F21 | $\gamma(\varphi)=\gamma_e\frac{1+k\sin^2\varphi}{\sqrt{1-e^2\sin^2\varphi}}$ | Somigliana/WGS84 [14] |
| F22 | $\mu=(\gamma_e+\omega^2R_e)R_e^2/(1+\tfrac32J_2)$ | $g\to M$ çevrimi (§5.6) |
| F23 | $\dot\Omega=-\frac32nJ_2(R_e/p)^2\cos i$ | düğüm [7] |
| F24 | $\dot\omega=\frac34nJ_2(R_e/p)^2(5\cos^2i-1)$ | perige [7] |
| F25 | $\dot M=n+\frac34nJ_2(R_e/p)^2\sqrt{1-e^2}(3\cos^2i-1)$ | ortalama hareket [21][25] |
| F26 | $\cos^2i_c=1/5\Rightarrow i_c=63.4349^\circ$ | kritik eğim [7][27] |
| F27 | $\dot\Omega_{\rm SSO}=0.9856^\circ$/gün (360°/365.2422 gün) | güneş-senkron [7][19] |
| F28 | $\omega_{\rm frozen}=90^\circ$, $e\simeq|J_3|/(2J_2)(R_e/p)\sin i$ | donmuş yörünge [20] |
| F29 | $v_{\rm esc}(\theta)=\sqrt{-2\Phi_{J_2}(r_s,\theta)}$ | kaçış hızı |
| F30 | $F(\mathbf r)=(x^2+y^2)/R_e^2+z^2/R_p^2-1\le0$ | elipsoit çarpışması |
| F31 | $\Phi_{\rm eff}=\Phi_{J_2}-\frac12\omega^2r^2\sin^2\theta$ | dönen çerçeve (dosya 06) |
| F32 | $\frac{\Omega^2}{\pi G\rho}=\frac{2\sqrt{1-e_s^2}}{e_s^3}[(3-2e_s^2)\sin^{-1}e_s-3e_s\sqrt{1-e_s^2}]$ | Maclaurin [17] |
| F33 | $g(\varphi)=G_e[1+(\frac52m-f)\sin^2\varphi]$ | Clairaut [18] |
| F34 | $J_2=\frac23f-\frac13m$; $f=\frac32J_2+\frac12m$ | hidrostatik [12][21] |
| F35 | $f\approx\frac54m$ (düzgün yoğunluk, küçük dönme) | Maclaurin küçük $e$ [17] |

---

## 11. Python notları

### 11.1 Sabitler ve parametreler

```python
import numpy as np
MU   = 3.986004418e14      # m^3/s^2, IAU 2015 nominal (GM_E)
RE   = 6378137.0           # m, WGS84 ekvatoral yarıçap
F    = 1.0/298.257223563   # WGS84 basıklık
J2   = 1.08262668e-3       # EGM2008 sınıfı; arac/orbit_tool/constants.py
RP   = RE*(1.0 - F)        # 6356752.314245 m
RV   = (RE*RE*RP)**(1.0/3.0)   # 6371000.79 m (araçtaki R)
OMEGA_SPIN = 7.2921150e-5  # rad/s
```

**Parametre seçimi / kısıtlar:** (i) oblate modelde **dört** bağımsız sabit vardır: $R_e$ (veya $R_v$), $f$, $J_2$, $\omega$; $R_p$ ve $e_s$ türetilir. (ii) $R_e$ ile $f$ verilirse $R_v$ türetilir ve araçtaki $R=R_v$ ile tutarlı olmalıdır. (iii) $J_2$ verilmezse $(2f-f^2)/5$ kullanılır — bilinçli bir varsayım olduğu raporlanmalı. (iv) $\omega=0$ ama $J_2$ verilmiş ("oblate_static") ile $\omega\neq0$ ve $J_2$ ("rotating_oblate") **iki ayrı modeldir**: birincisinde merkezkaç ve fırlatma noktası hızı yoktur. Potansiyel ve ivme her ikisinde de aynı olduğundan, $\omega$ yalnızca `centrifugal_accel()`, `surface_velocity()` ve yer bağlamalı niceliklere girer. ($J_2$'nin $\omega$'dan bağımsız kullanılması, yavaş dönen cisimler için makul; hızlı dönen cisimlerde $J_2$'nin $\omega$ ile bağı da gözden geçirilmeli — §8.)

### 11.2 Potansiyel, ivme, yüzey, çarpışma

```python
def P2(x): return 0.5*(3.0*x*x - 1.0)

def potential(r, mu=MU, re=RE, j2=J2):
    """Özgül çekim potansiyeli [J/kg], sonsuzda 0; J2 terimi DAHİL."""
    rn = np.linalg.norm(r)
    costh = r[2]/rn                 # cosθ = z/r = sin(jeosentrik enlem)
    return -mu/rn*(1.0 - j2*(re/rn)**2*P2(costh))

def accel_j2(r, mu=MU, re=RE, j2=J2):
    """J2'li çekim ivmesi [m/s²]; merkezkaç YOK."""
    rn  = np.linalg.norm(r)
    fac = 1.5*j2*mu*re**2/rn**5
    z2  = (r[2]/rn)**2
    return (-mu*r/rn**3
            + fac*np.array([r[0]*(5*z2-1.0),
                            r[1]*(5*z2-1.0),
                            r[2]*(5*z2-3.0)]))

def surface_radius_dir(nvec, re=RE, rp=RP):
    """Doğrultudaki yüzey yarıçapı (merkezden)."""
    n = np.asarray(nvec, float); n = n/np.linalg.norm(n)
    return 1.0/np.sqrt((n[0]**2+n[1]**2)/re**2 + n[2]**2/rp**2)

def ellipsoid_F(r, re=RE, rp=RP):
    """<0 → elipsoidin içinde. Çarpışma olay fonksiyonu olarak kullan."""
    return (r[0]**2 + r[1]**2)/re**2 + r[2]**2/rp**2 - 1.0

def altitude_radial(r):            # araçtaki tanım
    return np.linalg.norm(r) - surface_radius_dir(r)
```

**Ölçek uyarısı:** $r$ metre, $\mu$ m³/s² → m/s². Karışık km birimleriyle `J2*(Re/r)^2` boyutsuz kaldığı için hata sessizdir; ama `fac` m/s² olmayabilir. Tüm iç hesabı SI'da yapın, sonuçları km'e çevirirken dikkat edin (`constants.py` bu yüzden SI).

### 11.3 Seküler oranlar + doğrulama

```python
def j2_secular(a, e, inc_deg, mu=MU, re=RE, j2=J2):
    """1. mertebe J2 seküler oranları [rad/s]; p=a(1-e²)."""
    i = np.radians(inc_deg); p = a*(1-e*e); n = np.sqrt(mu/a**3)
    k = n*j2*(re/p)**2
    return dict(n=n,
                dOmega=-1.5*k*np.cos(i),
                domega= 0.75*k*(5*np.cos(i)**2-1),
                dM_corr=0.75*k*np.sqrt(1-e*e)*(3*np.cos(i)**2-1))

# Sayısal doğrulama (DOP853 ile):
from scipy.integrate import solve_ivp
def rhs(t, y): return np.concatenate([y[3:], accel_j2(y[:3])])
def raan_deg(y):
    h = np.cross(y[:3], y[3:])
    return np.degrees(np.arctan2(h[0], -h[1]))

# y0: dairesel, 400 km, i=51.64°; t=10 gün; rtol=1e-11, atol=1e-9, max_step=60 s
# Ω(t) dizisini np.unwrap ile açıp doğrusal uyum → eğim. Beklenen: ~ -5.0 °/gün.
```

**Altın değerler (bu nottan; 2026-12-27):** `potential([RE,0,0]) = −62.528636e6 J/kg`; `potential([0,0,RP]) = −62.636702e6`; `|accel_j2([RE,0,0])| = 9.814197 m/s²`; `|accel_j2([0,0,RP])| = 9.832067`; `sqrt(-2*potential([RE,0,0])) = 11182.90 m/s`; `sqrt(-2*potential([0,0,RP])) = 11192.56 m/s`; `j2_secular(6.878137e6, 0, 51.64)["dOmega"] = −4.998 °/gün`; `j2_secular(7.078137e6, 0, 98.188)["dOmega"] = +0.9856 °/gün`. Doğrulama entegrasyonu: 400 km, 51.64° → −5.010 (2 gün), −5.022 (10 gün). Tolerans önerisi: teşhis testlerinde 1% (osculating↔mean farkı 0.5%); ünitede 0.1% (formül testi).

### 11.4 Tuzaklar (kontrol listesi)

1. **$\Phi$'yi $-\mu/r$ ile bırakıp $E$'yi onunla ölçmek:** J2 açıkken $\varepsilon$'nin hesaplanan değeri $\tfrac12J_2$–$J_2$ bağıl (≤0.11%) "sürüklenir"; bu entegratör hatası değildir. `_energy` fonksiyonu `planet.potential()` (J2 dâhil) kullanıyorsa doğrudur (`simulate.py`).
2. **$J_2$ katsayısı ile $\bar C_{20}$ işareti:** $\bar C_{20}<0$; $J_2=-\sqrt5\bar C_{20}>0$. Potansiyelde $+J_2$ terimi $P_2$'li, işaretli hâliyle yazılmalı.
3. **$\cos\theta$ vs $\sin\varphi$:** $z/r$ hangisi olursa olsun $P_2$'nin argümanı $z/r$'dir; enlem $\varphi$ ile $\theta$'yı karıştırmak $P_2$'nin işaretini ekvatorda değiştirir.
4. **$p$ vs $a$:** $(R_e/p)^2=(R_e/a)^2/(1-e^2)^2$; $e$ büyüdükçe fark büyür (Molniya'da $(1-e^2)^{-2}=5.5$).
5. **cos i'nin işareti:** prograd düğüm regresyonu **negatif**; SSO retrograd (i>90°) ve **pozitif**.
6. **Osculating vs mean:** formül *mean* elemanlar içindir; başlangıç osculating ise 0.25–0.5% fark beklenir (bu notun ölçümü). Tutarlılık testinde ya mean eleman üretin ya da 1% tolerans koyun.
7. **Kritik eğim civarı:** $\dot\omega\to0$; $J_2$ serisi ıraksar, $O(J_2^2)$ terimleri baskın olur [25]. 63°–64° aralığında sayısal entegrasyonla çalışın.
8. **Celestial $R_e$ vs $R_v$:** J2'li dairesel hız, kaçış hızı ve yüzey $g$'si $R_e$/$R_p$ ile; hacimsel raporlar $R_v$ ile. Karıştırınca 400 km'de ~6 m/s (0.08%) hata gelir. `circular_speed()`'in J2'siz olduğunu unutmayın.
9. **Dönme hızı $\omega$ ile $\Omega$ (RAAN):** kodda `planet.omega` spin hızı, `elements.Omega` RAAN'dır; aynı sembolü iki anlamda kullanmayın.
10. **WGS84'te tanımlanan $J_2$ bir "normal alan" değeridir** (türevsen 1.08263e-3); gerçek gelgit etkileri (zero-tide/tide-free) ve üst harmonikler farklıdır [10]. Proje için 10⁻⁸ fark önemsizdir.

---

## 12. Notlar, sınırlar, doğrulanamayanlar

- **Okunamayan kaynak:** NGA.STND.0036 (WGS84 standart dosyası) PDF'i timeout/SSL hatasıyla çekilemedi; WGS84 sayıları Wikipedia [13], IERS [10], Sandwell [12] ve NASA [1] üzerinden çapraz doğrulandı. $J_2$'nin WGS84 normal alan değeri (1.08263e-3) [13]'te "normal alan GRS80'in dört parametresinden" ifadesiyle, sayısal türev ise [1][10] ile teyit edildi; NGA tablosundan doğrudan satır okunmadı.
- **Dünya $J_2$ varyantları:** 1.0826262 (EGM2008 tide-free), 1.08262668 (araç), 1.0826298 (WGS84 normal), 1.0826359×10⁻³ (IERS zero-tide). Hepsi dört anlamlı basamakta 1.0826×10⁻³; farklar 10⁻⁸. Bu notta sayısal örnekler araç sabitiyle üretildi.
- **Jüpiter/Satürn $J_2$:** NASA Fact Sheet (14736; 16298 ×10⁻⁶) [3][4] ile Juno/Cassini (14696.572; 16290.573) [23][24] farklıdır; gaz devlerinde $J_2$'nin tanımı (tidal terim dâhil, referans yarıçap 1 bar düzeyi) kaynağa göre değişir. Tabloda uzay aracı değerleri kullanıldı.
- **Mars $f$:** NASA 0.00589 [2]; $1/169.8=0.005893$; fark tabloyu etkilemez. Mars $J_2$'si için [22] 1955.5×10⁻⁶ (Lemoine 2001), NASA 1960.45×10⁻⁶; %0.2 fark. Daha yeni yörünge çözümleri (MRO) 1.960454×10⁻³ civarıdır (doğrulanmadı); tabloda NASA kullanıldı.
- **$J_6$ (Dünya):** sayısal değer bu notta bağımsız bir kaynaktan doğrulanmadı; yalnızca "~5×10⁻⁷ mertebesi" dendi, hesaplarda kullanılmadı.
- **Maclaurin formülü:** [17]'nin metin içi işareti ("−6e²(1−e²)") belirsiz görünüyordu; §9.6'da beklenen tepe noktası (0.449331 @ 0.92996) ile sınandı, doğru biçim bu notta verilendir. Daha yüksek doğruluk için Chandrasekhar [38] kullanılabilir.
- **Donmuş yörünge $e$ formülü:** [20]'nin "klasik kuram" bölümündeki türetimden çıkan $e\simeq|J_3|/(2J_2)(R_e/p)\sin i$; oradaki 0.001036 örneğiyle tutarlı. Bazı kaynaklarda faktör 2 farkı olabilir — sayısal kullanımda doğrudan $J_3$'lü ortalama ile kontrol edin.
- **Hidrostatik denge sapması:** "gerçek gezegenler neden hidrostatik?" sorusunun tam yanıtı (litosferin elastik kalınlığı, manto viskozitesi, buzul yükü, konveksiyon) bu notun kapsamı dışında; yalnızca gözlemsel farklar (f_H = 1/299.5 vs 1/298.257) verildi [12].
- **Görelilik etkileri** (Schwarzschild, Lense–Thirring) kapsam dışı; Dünya yörüngesinde $J_2$ görelilikten ~10⁶ kat büyüktür (dosya 01/05).
- **Dönme+J2 birlikte:** bu notta J2 potansiyeli statik alınır; $J_2$'nin zamanla değişimi (SLR, 10⁻¹¹/yıl ölçeğinde [30]) ihmal edilir. $J_2$ ve $\omega$'nın aynı $f$'den türetilmesi gibi bir bağ kurulmamalıdır — ikisi bağımsız girdidir (gerçekte ilişkili, §8).

---

## 13. Kaynaklar (erişim: 2026-12-27)

**NASA / ESA / kurumsal**
[1] NASA NSSDCA, *Earth Fact Sheet* (D. R. Williams) — https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
[2] NASA NSSDCA, *Mars Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html
[3] NASA NSSDCA, *Jupiter Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html
[4] NASA NSSDCA, *Saturn Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturnfact.html
[5] NASA NSSDCA, *Uranus Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/uranusfact.html
[6] NASA NSSDCA, *Neptune Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html
[7] NASA GSFC, *GDC Orbit Primer*, Navigation & Mission Design Branch (2018): düğüm/apse presesyon formülleri, güneş-senkron 0.9856°/gün — https://science.nasa.gov/wp-content/uploads/2023/05/GDC_OrbitPrimer.pdf
[8] NASA JSC Earth Sciences, *Space Station Orbit Tutorial* (ISS 51.6°, ~16 tur/gün, yer izi 22.9°/gün) — https://eol.jsc.nasa.gov/Tools/orbitTutorial.htm
[9] ESA, *Types of orbits* (LEO/GEO/SSO tanımları; SSO 600–800 km) — https://www.esa.int/Enabling_Support/Space_Transportation/Types_of_orbits
[10] IERS Conventions (2010), Chapter 1: *General definitions and numerical standards* (Petit & Luzum), Table 1.1 — https://iers-conventions.obspm.fr/content/chapter1/icc1.pdf
[15] IERS Conventions (2010), Chapter 6: *Geopotential* (EGM2008, $\bar C_{20}$) — https://www.iers.org/fileadmin/SharedDocs/Publikationen/EN/IERS/Publications/tn/TechnNote36/tn36_079.pdf

**Ders notları / referans sayfaları**
[11] Wikipedia, *Geopotential spherical harmonic model* (potansiyel açılımı, J2 kuvvet bileşenleri) — https://en.wikipedia.org/wiki/Geopotential_spherical_harmonic_model
[12] D. T. Sandwell (UCSD/Scripps), *Reference Earth Model – WGS84* (2002) — https://topex.ucsd.edu/geodynamics/14gravity1_2.pdf
[13] Wikipedia, *World Geodetic System* ($a$, $1/f$, $GM$, $\omega$, $b$, $e^2$, $\bar C_{20}=-J_2/\sqrt5$) — https://en.wikipedia.org/wiki/World_Geodetic_System
[14] Wikipedia, *Theoretical gravity* (Somigliana, WGS84 normal yerçekimi sabitleri, $g_n$) — https://en.wikipedia.org/wiki/Theoretical_gravity
[16] G. Giulini (Leibniz Univ. Hannover), *Introduction into General Relativity*, Problem set 2, Problem 4 ($J_2=\varepsilon^2/5$) — https://www.itp.uni-hannover.de/fileadmin/itp/ag/giulini/handouts/ART-SS20/Problems2.pdf
[17] Wikipedia, *Maclaurin spheroid* (formül, maksimum, Jacobi geçişi, kararlılık) — https://en.wikipedia.org/wiki/Maclaurin_spheroid
[18] Wikipedia, *Clairaut's theorem (gravity)* — https://en.wikipedia.org/wiki/Clairaut%27s_theorem_(gravity)
[19] Wikipedia, *Sun-synchronous orbit* — https://en.wikipedia.org/wiki/Sun-synchronous_orbit
[20] Wikipedia, *Frozen orbit* (Brouwer tabanlı klasik türetim, $e\approx0.001036$ örneği) — https://en.wikipedia.org/wiki/Frozen_orbit
[21] *SIO 229 — Part I: Gravity* (UCSD/Scripps ders notları: MacCullagh, $J_2=(C-A)/(Ma^2)$, $J_2$–$f$ bağıntısı, $C/(Ma^2)$) — https://igpppublic.ucsd.edu/~cathy/Classes/SIO229/grav.pdf
[22] D. Savransky (Cornell), *MAE 6720/ASTRO 6579 – Lecture 10: Non-Spherical Gravity Fields and Non-Gravitational Forces* (2022): J-değerleri tablosu, Gauss denklemleri — https://sioslab.com/wp-content/uploads/2022/05/10-Non-Spherical-Gravity-Fields-and-Non-Gravitational-Forces-handout.pdf
[32] MathWorks, *Zonal Harmonic Gravity Model* (EGM2008 $J_2,J_3,J_4$; Pavlis et al. 2012) — https://www.mathworks.com/help/aeroblks/zonalharmonicgravitymodel.html
[39] *WGS 84 Parameters* (NGA STND 0036 tablolarından $\gamma_e,\gamma_p,k,m,\bar C_{20}$; ikincil derleme) — https://www.coordinately.org/reference/wgs84-parameters
[40] *Proximity operations of nanosatellites in Low Earth Orbit* (doktora tezi, UT Austin, 2013; "400 km, 51.6°'de RAAN ~5°/gün") — https://hdl.handle.net/2152/23530

**Makaleler / arXiv**
[23] L. Iess et al., *Measurement of Jupiter's asymmetric gravity field*, Nature 555, 220 (2018); $J_2=14696.572\times10^{-6}$ — https://www.nature.com/articles/nature25776
[24] L. Iess et al., *Measurement and implications of Saturn's gravity field and ring mass*, Science (2019); $J_2=16290.573\times10^{-6}$ — https://www.science.org/doi/10.1126/science.aat2965
[25] D. Brouwer, *Solution of the problem of artificial satellite theory without drag*, Astron. J. 64, 378 (1959) — https://ui.adsabs.harvard.edu/abs/1959AJ.....64..378B/abstract
[27] M. Lara, *On Inclination Resonances in Artificial Satellite Theory*, Acta Astronautica 110, 239 (2015), arXiv:1406.2634 (ana problem Hamiltonian'ı, $\cos^2i_c=1/5$) — https://arxiv.org/abs/1406.2634
[30] B. F. Chao, *Earth's oblateness and its temporal variations*, C. R. Geoscience 338, 1123 (2006); $J_2=(C-A)/(Ma^2)=\eta H$ — https://comptes-rendus.academie-sciences.fr/geoscience/articles/en/10.1016/j.crte.2006.09.014/
[31] *Efficient formulation of the periodic corrections in Brouwer's gravity solution*, arXiv:1407.8076 (Delaunay $h$ döngüsel → $H$ integrali) — https://arxiv.org/abs/1407.8076
[37] S. Casotto & M. Bardella, *The equations of motion of a secularly precessing elliptical orbit*, MNRAS 428, 2605 (2013) (sektiler oranlar ve $\bar\gamma$ mean-motion düzeltmesi) — https://academic.oup.com/mnras/article-pdf/428/3/2605/3732114/sts239.pdf

**Kitaplar (arka plan; denklem numarası anılmadı)**
[26] W. M. Kaula, *Theory of Satellite Geodesy*, Blaisdell (1966) — https://archive.org/details/theoryofsatellit0000kaul
[28] O. Montenbruck & E. Gill, *Satellite Orbits — Models, Methods and Applications*, Springer (2000) — https://doi.org/10.1007/978-3-642-58351-3
[29] C. D. Murray & S. F. Dermott, *Solar System Dynamics*, Cambridge Univ. Press (1999) — https://doi.org/10.1017/cbo9781139174817
[33] D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, Microcosm Press (2013), ISBN 978-1-881883-18-0 — https://microcosmpress.com/publishing/fundamentals-of-astrodynamics-and-applications-fourth-edition/
[34] H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, Elsevier (2020), ISBN 978-0-12-824025-0 — https://www.educate.elsevier.com/book/details/9780128240250
[35] R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, Dover (1971), ISBN 978-0-486-60061-1
[36] B. Weber, *Orbital Mechanics & Astrodynamics* (açık ders kitabı; kaynak kitaplar listesi) — https://orbital-mechanics.space/
[38] S. Chandrasekhar, *Ellipsoidal Figures of Equilibrium*, Yale Univ. Press (1969) — [17]'nin kaynağı; doğrudan okunmadı.

---

## 14. Bu nottan çıkan "altın değerler" (hızlı referans)

| Nicelik | Değer |
|---|---|
| Dünya $R_e, R_p, R_v$ | 6378.137 / 6356.7523 / 6371.0008 km |
| Dünya $f, e_s$ | 3.3528107×10⁻³ ; 0.08181919 |
| $J_2$ (uniform, gerçek, araç) | 1.338876×10⁻³ ; 1.082627×10⁻³ ; 1.08262668×10⁻³ |
| $g_e^{\rm grav}, g_e^{\rm eff}, g_p$ | 9.814197 ; 9.780282 ; 9.832067 m/s² |
| $\gamma_e$ (WGS84) | 9.7803253359 m/s² |
| $v_{\rm esc}$ ekvator / kutup / $R_v$ | 11.18290 / 11.19256 / 11.18613 km/s |
| $\omega R_e$ | 465.101 m/s |
| $m=\omega^2R_e^3/(GM)$ | 3.461392×10⁻³ |
| $i_c$ | 63.4349° (116.5651°) |
| $\dot\Omega$ 400 km, 51.64° | −4.998 °/gün |
| SSO eğimi 700 km | 98.19° |
| $\dot\Omega_{\rm SSO}$ | 0.9856 °/gün (360°/365.2422 gün) |
| Maclaurin tepe | Ω²/(πGρ)=0.449331 @ $e_s$=0.92996; $P_{\min}$=2.42 h (ρ=5514) |

