# 14 — Zaman ölçekleri, referans çerçeveleri, koordinat dönüşümleri, yer izi, güneş-senkron ve tekrar geçişli yörüngeler

> **Proje:** Gezegen etrafında yatay/eğik fırlatılan nesnenin yörüngesi — fizik/matematik araştırma + hesap aracı
> **Dosya:** `arastirma/14-zaman-cerceveleri-koordinatlar.md`
> **Erişim tarihi:** 2026-12-27 (aşağıdaki tüm URL'ler bu tarihte okundu; EOP ve artık saniye durumu bu tarihe göredir)
> **Durum:** Derin araştırma notu. Türetmeler + sayısal doğrulama + Python uygulama notları. Prototip kodu değil.
> **Bağlantılı dosyalar:** 03 (Kepler elemanları, perifokal çerçeve), 06 (dönen çerçeve), 07 (J2, $\dot\Omega,\dot\omega,\dot M$, SSO), 11 (sayısal yöntemler)
> **Sayısal örnekler:** 2026-12-27'de bu not için Python ile üretildi (bkz. §8); Dünya sabitleri `arac/orbit_tool/constants.py` (WGS84, $\mu=398600.4418$ km³/s², $J_2=1.08262668\times10^{-3}$, $\omega_E=7.2921150\times10^{-5}$ rad/s) ile uyumludur.

---

## 0. Yönetici özeti (TL;DR)

1. **Zaman zinciri:** $\text{UTC}\xrightarrow{+\Delta AT}\text{TAI}\xrightarrow{+32.184\,\text{s}}\text{TT}\xrightarrow{+\text{TDB}-\text{TT}}\text{TDB}$; $\text{UTC}\xrightarrow{+(\text{UT1}-\text{UTC})}\text{UT1}\xrightarrow{\text{ERA}}\theta$; $\text{GPS}=\text{TAI}-19\,\text{s}$ [6][7][18]. 2026-12-27'de $\Delta AT=37$ s, $\text{TT}-\text{UTC}=69.184$ s, $\text{UT1}-\text{UTC}\approx-0.1176$ s (IERS tahmini), $\Delta T=\text{TT}-\text{UT1}=69.3016$ s [1][4][10].
2. **Artık saniye:** IERS Bulletin C 72 (6 Temmuz 2026): **2026 sonunda artık saniye yok**; 2017-01-01'den beri $\text{UTC}-\text{TAI}=-37$ s; bir sonraki olası tarih Haziran 2027 sonu [1][2]. 1972'den beri 27 pozitif artık saniye eklendi; TAI−UTC 10 s'den 27 adımda 37 s'ye çıktı (son: 2016-12-31 23:59:60 UTC) [2][3][5].
3. **Epoch'lar:** J2000.0 $\equiv$ JD 2451545.0 TT = 2000-01-01 12:00:00 TT = 11:58:55.816 UTC; MJD = JD $-$ 2400000.5; Unix zamanı 1970-01-01 00:00:00 UTC'den saniye, artık saniyeleri saymaz [7][15][21].
4. **Entegrasyonda zaman ölçeği:** iki-cisim (yer merkezli) için **TT**, barisantrik efemeris için **TDB**. UTC ile entegre etmek 2026'da 69 s kayma = LEO'da **530 km** yol hatası; TDB−TT'yi atlamak $\le13$ m. Yer izi için **UT1/ERA** şart; UTC'yi UT1 sanmak $\le0.9$ s = ekvatorda 0.42 km; UTC'yi TT sanmak ise 0.289° = **32 km** boylam hatası.
5. **Çerçeveler:** GCRF/J2000 (atalet), MOD/TOD (tarihli), TEME (SGP4), PEF, ITRF/ECEF, CIRS/TIRS, perifokal, ENU/NED. Tam zincir: $\mathbf r_{\rm ITRF}=W^T\mathcal R_3(\text{ERA})\,Q^T\mathbf r_{\rm GCRF}$; basit model: $\mathbf r_{\rm ECEF}=\mathcal R_3(\theta)\,\mathbf r_{\rm ECI}$, $\mathbf v_{\rm ECEF}=\mathcal R_3(\theta)\mathbf v_{\rm ECI}-\boldsymbol\omega_E\times\mathbf r_{\rm ECEF}$ [11][30].
6. **Presesyon/nütasyon/kutup hareketi:** presesyon $\approx50.29''/$yıl → J2000'den 2026'ya 0.377° = LEO'da 45 km, GEO'da 277 km; nütasyon 17.2″ (LEO 0.57 km); kutup hareketi 0.3″ (10 m) [31][32]. Bizim araç için: ECI'yi "epoch'un ortalama ekinoksu" tanımla, GMST kullan, presesyonu atla (veya tek terim ekle); nütasyon/kutup hareketini atla. TLE ithal edilecekse TEME→PEF (GMST82) yolu gerekir [29].
7. **WGS84:** $a=6378137$ m, $1/f=298.257223563$, $e^2=0.00669437999014$, $N=a/\sqrt{1-e^2\sin^2\varphi}$, $M=a(1-e^2)/(1-e^2\sin^2\varphi)^{3/2}$. Jeodezik–jeosentrik enlem farkı 45°'de $11.5'$; $h=H+N_{\rm geoid}$, $N_{\rm geoid}\in[-106.9,+85.8]$ m [26][33][34].
8. **Fırlatma:** $\cos i=\sin A\cos\varphi$ (atalet azimutu); dönen Dünya'da $\tan A_g=(v\cos i/\cos\varphi-\omega_E r_\perp)/v_N$, $r_\perp=(N+h)\cos\varphi$. Cape Canaveral (28.5°N)→ISS (51.6°): $A=44.98°$ atalet, $A_g=42.75°$ yer; kazanç 283 m/s. SSO 97.6° için dönme cezası 61.5 m/s [37][38].
9. **Görünürlük:** $\Delta\mathbf r_{\rm ENU}=R_{\rm ENU}(\varphi,\lambda)(\mathbf r_{\rm sat}-\mathbf r_{\rm yer})$, $\rho=|\Delta\mathbf r|$, $El=\arcsin(\Delta U/\rho)$, $Az=\operatorname{atan2}(\Delta E,\Delta N)$; ufuk açısı $\epsilon$ için $\psi_{\max}=\arccos\!\big(\frac{R}{R+h}\cos\epsilon\big)-\epsilon$ (400 km, 10°: 12.08°). Yer istasyonu 40°N'de ISS geçişi: 10° maskeyle 393 s, tepe 87.7° [27][42]. Işık zamanı LEO'da ≤8 ms (≤60 m), GEO'da 0.24 s; ihmal edilebilir ama iterasyonu bir satır [39][40].
10. **Yer izi:** $\varphi=\arcsin(\sin i\sin u)$, $\lambda=\Omega+\operatorname{atan2}(\cos i\sin u,\cos u)-\theta(t)$, $u=\omega+\nu$; $\Delta\lambda\approx-360°\,T/T_{\rm sid}$. ISS (400 km, 51.6°): $T=92.56$ min, $\Delta\lambda=-23.20°$/tur (J2 düğüm presesyonuyla $-23.5°$), 15.56 tur/gün; yaklaşık tekrar 3 günde 46 tur (394.5 km'de) [42][43][45]. **233 tur/16 gün ISS'in değil Landsat'ındır** (14.56 tur/gün, 705 km, 98.2°) [46][49][51].
11. **Nodal:** $T_N=2\pi/(\dot M+\dot\omega)$; nodal gün $T_E=2\pi/(\omega_E-\dot\Omega)$; tekrar koşulu $R(\omega_E-\dot\Omega)=D(\dot M+\dot\omega)$. SSO'da $\omega_E-\dot\Omega=\omega_E-\omega_\odot=360°/86400$ s, yani $T_E$ **tam güneş günü**; bu yüzden SSO tekrar çevrimleri güneş günü cinsindendir [45][57].
12. **Güneş-senkron:** $\dot\Omega=+360°/365.2422\ \text{gün}=+0.985647°/ \text{gün}$; $i\approx97.03°$ (400 km), 97.40° (500), 98.19° (700), 98.60° (800), 99.48° (1000); eğim 180°'ye yaklaşırken üst sınır $\approx5\,974$ km [54][57]. $\text{LTAN}=12^{\rm h}+(\Omega-\alpha_\odot)/15°$ [52].
13. **Tekrar örnekleri:** Landsat 233/16 (J2'li çözüm 699.6 km, Kepler 705.3 km; gerçek nominal 705 km), Sentinel-2 143/10 (J2'li 786.1 km, tam), Sentinel-1 175/12 (692.8 km), GPS 2:1 (12 yıldızıl saat), Molniya 2:1 (12 s, $e\approx0.74$, $i=63.4°$), Tundra 1:1 (24 s, $e\approx0.27$), GEO nokta [45][46][47][18][55][56][59].
14. **Örnek epoch (2026-12-27 00:00 UTC):** JD 2461401.5, MJD 61401.0, Unix 1798329600 s; TAI = UTC+37 s, TT = UTC+69.184 s, UT1 = UTC−0.1176 s; ERA = 95.1476°, GMST06 = 95.4934° (6h21m58.4s), GMST82 = 95.49342°, TDB−TT $\approx-0.23$ ms, TCG−TT = 1.0993 s.

---

## 1. Semboller, birimler ve konvansiyonlar

| Sembol | Anlam | Birim / değer |
|---|---|---|
| $t,\ \Delta t$ | fiziksel/koordinat zamanı; iki an arası | s |
| $T$ | J2000.0'dan Julian yüzyıl: $(JD-2451545.0)/36525$ (TT/TDB) | yüzyıl |
| $\theta_{\rm ERA}$ | Dünya dönme açısı (Earth Rotation Angle), UT1'in fonksiyonu | rad |
| $\theta_{\rm GMST},\theta_{\rm GAST}$ | Greenwich ortalama/gerçek yıldız zamanı | rad |
| $\omega_E$ | Dünya'nın nominal dönme hızı | $7.2921150\times10^{-5}$ rad/s; $360.985647°$/güneş günü |
| $\Omega,\omega$ | çıkış düğümü sağ açıklığı (RAAN); perige argümanı | rad |
| $u$ | argüman enlemi: $u=\omega+\nu$ | rad |
| $\varphi,\lambda,h$ | jeodezik enlem, boylam, **elipsoidal** yükseklik | rad, rad, m |
| $\varphi'$ | jeosentrik enlem: $\tan\varphi'=(1-e^2)\tan\varphi$ | rad |
| $N,M$ | baş dikey ve meridyen eğrilik yarıçapları | m |
| $R,\ R_E$ | ortalama / ekvatoral Dünya yarıçapı | 6371.0 / 6378.137 km |
| $\psi$ | yer merkezli merkezi açı | rad |
| $\rho$ | eğik menzil (slant range) | m |
| $Az,\ El$ | azimut (kuzeyden doğuya), yükseklik/elevasyon | rad |
| $\epsilon$ | görünürlük maske açısı | rad |
| $\tau$ | ışık zamanı gecikmesi | s |
| $R_{\rm rev},D$ | tekrar çevrimindeki tur sayısı ve gün sayısı | — |

**Konvansiyonlar (kritik):**
- **Dönme matrisi iki türlü yazılır.** Bu notta çerçeve dönüşümleri için **IERS/SOFA pasif** matrisi kullanılır:
$$\mathcal R_3(\theta)=\begin{pmatrix}\cos\theta&\sin\theta&0\\-\sin\theta&\cos\theta&0\\0&0&1\end{pmatrix},\quad
\mathcal R_1(\theta)=\begin{pmatrix}1&0&0\\0&\cos\theta&\sin\theta\\0&-\sin\theta&\cos\theta\end{pmatrix},\quad
\mathcal R_2(\theta)=\begin{pmatrix}\cos\theta&0&-\sin\theta\\0&1&0\\\sin\theta&0&\cos\theta\end{pmatrix}.$$
Bu, bir vektörü $\theta$ kadar saat yönünde (koordinat eksenlerini $+\theta$ döndürerek) döndürür; $\theta$ artınca **boylam azalır**. 03 numaralı nottaki perifokal $Q$ ise **aktif** $R_3(\theta)=[[\cos\theta,-\sin\theta,0],[\sin\theta,\cos\theta,0],[0,0,1]]$ ile yazılmıştır. İkisi transpozla bağlıdır ($\mathcal R_3=R_3^T$); kod yazarken tek konvansiyonda kal ve test et (§10).
- $\omega$ hem dönme hızı hem perige argümanı için görülebilir; bu notta Dünya dönmesi daima $\omega_E$ ile yazılır.
- "ECI" jenerik bir addır; burada **J2000 ortalama ekvator/ekinoks** veya **GCRF/ICRF** kastedilir. "ECEF" = **ITRF** (WGS84 elipsoidiyle birlikte).
- Açı birimleri içeride radyan; derece yalnızca giriş/çıkışta.
- Sayılar Türkçe metinde ondalık noktayla verilir; LaTeX'te $1\,234.5$ biçimi binlik ayırıcıdır.

---

## 2. Zaman ölçekleri

### 2.1 Ölçek ailesi ve tanımlar

İki aile vardır [6]: (i) **SI saniyesine dayanan** atomik/koordinat ölçekleri (TAI, TT, TCG, TCB, TDB), (ii) **Dünya'nın dönüşüne dayanan** ölçekler (UT1, GMST/GAST, ERA) ve bunların hibridi UTC.

| Ölçek | Tanım / referans | Oran | Önemli not |
|---|---|---|---|
| **TAI** | Uluslararası Atomik Zaman; jeoidde SI saniyesi; 1958-01-01 epoch | sürekli | $\text{TAI}=\text{UTC}+\Delta AT$ |
| **TT** | Yer Zamanı; jeosentrik görünen efemerislerin argümanı | $\text{TT}=\text{TAI}+32.184$ s (tam) | $\text{dTT}/\text{dTCG}=1-L_G$ |
| **TCG** | Jeosentrik Koordinat Zamanı; yer merkezli GR ölçeği | $\text{TCG}-\text{TT}=L_G(JD_{\rm TCG}-2443144.5)\,86400$ | 2026'da 1.10 s |
| **TCB** | Barisantrik Koordinat Zamanı (Güneş sistemi barymerkezi) | $\text{dTDB}/\text{dTCB}=1-L_B$ | yılda ~0.5 s sürüklenir |
| **TDB** | Barisantrik Dinamik Zaman; gezegen efemerislerinin argümanı | $\text{TDB}-\text{TT}$ sadece periyodik, $\le1.7$ ms | JPL DE/Teph $\approx$ TDB |
| **UTC** | Sivil/broadcast zaman; SI saniyesi + artık saniye | $\lvert\text{UT1}-\text{UTC}\rvert<0.9$ s | artık saniyeler Haziran/Aralık sonu |
| **UT1** | Dünya'nın gerçek dönüş açısını taşıyan ölçek | $\text{UT1}=\text{UTC}+(\text{UT1}-\text{UTC})$ | DUT1 $\pm0.1$ s yayınlanır |
| **GMST** | Greenwich ortalama yıldız zamanı: ortalama ekinokstan Greenwich meridyenine | $\text{GMST}=\text{ERA}+\text{poli}(T_{\rm TT})$ | ekinoks tabanlı |
| **GAST** | Gerçek yıldız zamanı: gerçek ekinoksa | $\text{GAST}=\text{GMST}+E_q$ | $E_q\approx\Delta\psi\cos\varepsilon$ |
| **ERA** | Dünya Dönme Açısı: CIO'dan TIO'ya, CIP ekvatorunda | $\text{ERA}=f(\text{UT1})$ | IAU 2000; "rigorous" dönme |
| **GPS** | GPS sistemi zamanı | $\text{GPS}=\text{TAI}-19$ s | 2017'den beri UTC+18 s |

Tanımların ayrıntısı: TAI/TT/UTC/USNO [6][7][8][9]; ESA GNSS ders notu [17]; IERS CIO/ERA/GMST [11][12]; GPS [18].

### 2.2 Dönüşüm zinciri (formüller)

**Atomik zincir:**
$$\boxed{\ \text{TAI}=\text{UTC}+\Delta AT,\qquad \text{TT}=\text{TAI}+32.184\ \text{s}\ }\tag{2.1}$$
$$\text{TCG}-\text{TT}=L_G\,(JD_{\rm TCG}-2443144.5)\cdot 86400\ \text{s},\qquad L_G=6.969290134\times10^{-10}\ \text{(tam)}.\tag{2.2}$$
$$\text{TDB}=\text{TCB}-L_B\,(JD_{\rm TCB}-2443144.5003725)\cdot86400+\text{TDB}_0,\quad L_B=1.550519768\times10^{-8},\ \text{TDB}_0=-6.55\times10^{-5}\ \text{s}.\tag{2.3}$$
$t_0$: 1977-01-01 00:00:00 TAI (JD 2443144.5); bu anda TT, TCG, TCB hep 00:00:32.184 okur [6].

**TDB−TT (kısa, yeterli):** $g=357.53°+0.9856003°(JD_{\rm TT}-2451545.0)$
$$\text{TDB}-\text{TT}\approx 0.001657\sin g+0.000022\sin 2g\quad(\text{s}),\qquad \lvert\text{TDB}-\text{TT}\rvert\le1.7\ \text{ms}.\tag{2.4}$$
Daha iyisi (USNO C179, 1600–2200'de ~10 µs) [6][16]:
$$\begin{aligned}
\text{TDB}-\text{TT}={}&0.001657\sin(628.3076T+6.2401)+0.000022\sin(575.3385T+4.2970)\\
&+0.000014\sin(1256.6152T+6.1969)+0.000005\sin(606.9777T+4.0212)\\
&+0.000005\sin(52.9691T+0.4444)+0.000002\sin(21.3299T+5.5431)\\
&+0.000010\,T\sin(628.3076T+4.2490)+\cdots
\end{aligned}\tag{2.5}$$
(Sayılar saniye, argümanlar radyan, $T$ TT yüzyılı.) Tam seri 127+ terimli Fairhead–Bretagnon'dur [16]; TT→TDB→TT ileri-geri için SOFA `iauDtdb` birkaç ns doğruluk verir [15].

**Dönmeye dayanan zincir:**
$$\text{UT1}=\text{UTC}+(\text{UT1}-\text{UTC}),\qquad \Delta T\equiv\text{TT}-\text{UT1}=32.184\ \text{s}+\Delta AT-(\text{UT1}-\text{UTC}).\tag{2.6}$$
**ERA** (IAU 2000; birim tur/radyan):
$$\theta_{\rm ERA}=2\pi\,(0.7790572732640+1.00273781191135448\,D_U)\pmod{2\pi},\qquad D_U=JD(\text{UT1})-2451545.0.\tag{2.7}$$
$D_U$ büyükken birim kaybını önlemek için ERFA/SOFA: $\theta=2\pi\,[f+0.7790572732640+0.00273781191135448\,D_U]$, $f=\operatorname{frac}(JD_{\rm UT1})$ [13]. Katsayının tersi dönme periyodu **86164.098903691 s** (UT1 saniyesi) [6].

**GMST (IAU 2006, IERS Conventions 2010 eq. 5.32)** [11]:
$$\theta_{\rm GMST}=\theta_{\rm ERA}+\big(0.014506+4612.156534\,T+1.3915817\,T^2-0.00000044\,T^3-0.000029956\,T^4-0.0000000368\,T^5\big)''\tag{2.8}$$
$T$ = **TT** yüzyılı. Dikkat: hızlı terim UT1'den, presesyon terimi TT'den gelir; ikisini de UT1'den almak ~100 µas hata verir [11][15]. Bu ifade, ERA ile ekinoks tabanlı GMST arasındaki dönüşümü 100 µas düzeyinde verir [11]. WGS84'ün $\omega_E=7.2921150\times10^{-5}$ rad/s değeri 86164.0905 s'lik nominal yıldızıl güne karşılık gelir; ERA'nın 86164.0989 s'lik periyodundan 8.4 ms kısa olması presesyonun sağ açıklık bileşeninden gelir (~0.126″/gün).

**GAST:** $\theta_{\rm GAST}=\theta_{\rm GMST}+\Delta\psi\cos\varepsilon+\ldots$ (ekinokslar denklemi; IAU 2000'de kinematik terimler dâhil) [11].

**Eski GMST82 (TLE/SGP4 ve TEME için):**
$$\theta_{\rm GMST82}=280.46061837°+360.98564736629°\,(JD_{\rm UT1}-2451545.0)+0.000387933\,T^2-\frac{T^3}{38710000},\qquad T=\frac{JD_{\rm UT1}-2451545.0}{36525}.\tag{2.9}$$
[29][30] Bu, IAU 2006'dan J2000'de 0.0145″ farklıdır; 2026'da fark −0.06″ (§2.7).

**GPS:** $\text{GPS}=\text{TAI}-19$ s; 1980-01-06 00:00 UTC'de TAI−UTC=19 s olduğu için. 2017-01-01'den beri $\Delta AT=37$ s → $\text{GPS}-\text{UTC}=18$ s [9][10][18].

### 2.3 Artık saniyeler: 2026 sonu durumu

- **Şu an:** 2017-01-01 00:00 UTC'den beri $\text{UTC}-\text{TAI}=-37$ s; $\Delta AT=37$ s [1][2].
- **Son artık saniye:** 2016-12-31 23:59:60 UTC (2017-01-01'e geçiş) [2][5].
- **Gelecek:** IERS Bulletin C 72, 6 Temmuz 2026: "**NO leap second will be introduced at the end of December 2026**"; dosya 28 Haziran 2027'de sona eriyor [1][2]. Yani 2026-12-27 itibarıyla bilinen en son karar: Aralık 2026'da artık saniye yok. Bir sonraki olası karar Haziran 2027 sonu içindir; 2027 Ocak başında Bulletin C 73'ün yayımlanması beklenir.
- Kural: artık saniye yalnız Haziran veya Aralık sonunda, $\text{UT1}-\text{UTC}$'yi $\pm0.9$ s içinde tutmak için eklenir; 1972'den beri hepsi pozitiftir [1][5][6].
- 1972 öncesi UTC "lastik saniye" (frekans kaydırmalı) kullanıyordu; bu not 1972-01-01'den itibaren geçerli tabloyu verir [2].

**Tüm artık saniye tablosu** (yürürlük tarihi, TAI−UTC, MJD) [2]:

| Tarih | TAI−UTC (s) | MJD | Tarih | TAI−UTC (s) | MJD |
|---|---:|---:|---|---:|---:|
| 1972-01-01 | 10 | 41317 | 1991-01-01 | 26 | 48257 |
| 1972-07-01 | 11 | 41499 | 1992-07-01 | 27 | 48804 |
| 1973-01-01 | 12 | 41683 | 1993-07-01 | 28 | 49169 |
| 1974-01-01 | 13 | 42048 | 1994-07-01 | 29 | 49534 |
| 1975-01-01 | 14 | 42413 | 1996-01-01 | 30 | 50083 |
| 1976-01-01 | 15 | 42778 | 1997-07-01 | 31 | 50630 |
| 1977-01-01 | 16 | 43144 | 1999-01-01 | 32 | 51179 |
| 1978-01-01 | 17 | 43509 | 2006-01-01 | 33 | 53736 |
| 1979-01-01 | 18 | 43874 | 2009-01-01 | 34 | 54832 |
| 1980-01-01 | 19 | 44239 | 2012-07-01 | 35 | 56109 |
| 1981-07-01 | 20 | 44786 | 2015-07-01 | 36 | 57204 |
| 1982-07-01 | 21 | 45151 | 2017-01-01 | 37 | 57754 |
| 1983-07-01 | 22 | 45516 | | | |
| 1985-07-01 | 23 | 46247 | | | |
| 1988-01-01 | 24 | 47161 | | | |
| 1990-01-01 | 25 | 47892 | | | |

Tablo 28 satırdır, ama 1972-01-01'deki 10 s bir artık saniye değil başlangıç ofsetidir; **eklenen artık saniye sayısı 27'dir** (TAI−UTC 10 → 37 s) [2][3][5].

### 2.4 Julian tarihi, MJD, J2000, Unix

- **Julian Date (JD):** MÖ 4713-01-01 12:00'den gün sayısı; astronomide kesirli gün olarak kullanılır, herhangi bir zaman ölçeğiyle eşlenebilir (UTC için artık saniye belirsizliği vardır) [15].
- **J2000.0:** JD **2451545.0 TT**, yani 2000-01-01 12:00:00 TT = 11:59:27.816 TAI = 11:58:55.816 UTC (o gün $\Delta AT=32$ s) [7].
- **MJD** = JD − 2400000.5 (1858-11-17 00:00'den itibaren); J2000 için MJD 51544.5 [15].
- **Julian yüzyıl:** $T=(JD-2451545.0)/36525$; **Julian yıl** 365.25 gün (tropikal yıl 365.2422 gün; yıldızıl yıl 365.2564 gün) [25].
- **Unix zamanı:** 1970-01-01 00:00:00 UTC'den saniye; artık saniyeleri **saymaz** (POSIX), bu yüzden UTC ile arasında 1972'den beri 27 s fark birikir ve `mktime`/Java `currentTimeMillis` gibi fonksiyonlar artık saniyeyi bilmez [21]. $JD_{\rm Unix}=2440587.5+t_{\rm Unix}/86400$ [21].
- 2026-12-27 00:00 UTC: **JD 2461401.5, MJD 61401.0, Unix 1798329600 s** (hesaplandı; §2.7).

### 2.5 Hangi zaman ölçeği nerede kullanılır?

| İş | Kullanılacak ölçek | Gerekçe |
|---|---|---|
| İki-cisim entegrasyon (Dünya uydusu) | **TT** (veya TDB; fark <2 ms) | Newton dinamiği tekdüze zaman ister; TT jeosentrik koordinat zamanıdır [6][15] |
| Güneş sistemi / gezegen efemerisi | **TDB** (Teph) | JPL DE argümanı; TT kullanmak <2 ms hata verir [6][15] |
| UTC damgasını entegrasyona sokma | önce TT'ye çevir | UTC sıçramalı; 2026'da 69 s kayma |
| Yer izi, ERA, GMST | **UT1** (ERA için), TT (GMST presesyonu için) | $\theta$ Dünya'nın gerçek dönüşünü taşır; UTC ≠ UT1 [11] |
| TLE/SGP4 | UT1 + TT (GMST82) | TEME tanımı GMST82 ve PEF üzerinden [29] |
| GPS alıcı zamanı | GPS zamanı → TAI (+19 s) → TT (+32.184 s) | GPS = TAI−19 s [18] |
| Mars/gezegen yerel saati | TT (JD_TT) tabanlı MSD/MTC | Mars24 [20][21] |

**Hata büyüklükleri (LEO 400 km, $v=7.67$ km/s):**
- UTC'yi TT gibi kullanmak: 69.184 s × 7.67 km/s = **530 km** yörünge boyu; Dünya dönüşünde 69.184 s × 15.041″/s = 0.289° = **32 km** ekvator boylamı.
- TDB−TT'yi atlamak: 1.7 ms × 7.67 km/s = **13 m** (önemsiz).
- UT1−UTC'yi atlamak (0.9 s): 0.0038° = ekvatorda **0.42 km**; 0.1176 s (bu tarih) = 1.77″ = **55 m**.
- Özetle $\text{TT}-\text{UTC}=32.184\ \text{s}+\Delta AT=69.184$ s (2026); 32.184 s taban fark, 37 s birikmiş artık saniyedir.

### 2.6 Diğer gezegenlerde gün ve zaman

Bir gezegende **yıldızıl gün** $d_{\rm sid}$ (360° dönme) ile **güneş günü** $d_{\rm sol}$ (ardışık öğle geçişleri) farklıdır:
$$\frac{1}{d_{\rm sol}}=\frac{1}{d_{\rm sid}}-\frac{1}{P_{\rm orb}},\tag{2.10}$$
geri dönüşlü (retrograd) dönmede $d_{\rm sid}<0$ alınır. Dünya için $1/86400=1/86164.0905-1/31\,558\,150$ s → 86400 s; fark 235.9 s [20][25].

| Gezegen | Yıldızıl dönme | Güneş günü (ort.) | Not |
|---|---|---|---|
| Merkür | 1407.6 h = 58.65 g | 4222.6 h = 175.94 g | 3:2 spin–orbit rezonansı; güneş günü 2 Merkür yılı [23] |
| Venüs | −5832.6 h = −243.69 g | 2802.0 h = 116.75 g | retrograd; Güneş batıdan doğar [24] |
| Dünya | 23.9345 h = 86164.0905 s | 24.0000 h = 86400 s | $\omega_E=7.2921150\times10^{-5}$ rad/s [25] |
| Mars | 24 h 37 m 22.663 s = 88642.663 s | 24 h 39 m 35.244 s = 88775.244 s ("sol") | 1 sol = 1.02749125 g; yıl 668.5921 sol [20] |
| Jüpiter | 9.9 h | 9.9 h | gaz devi, katı yüzey yok [22] |
| Satürn | 10.7 h | 10.7 h | [22] |
| Uranüs | −17.2 h | 17.2 h | retrograd [22] |
| Neptün | 16.1 h | 16.1 h | [22] |
| Plüton | −153.3 h | 153.3 h | [22] |

**Mars zamanı (kısa):** Mars Sol Date,
$$\text{MSD}=\frac{JD_{\rm TT}-2451549.5}{1.0274912517}+44796.0-0.0009626,\qquad \text{MTC}=24\times\operatorname{frac}(\text{MSD})\ \text{(saat)}.\tag{2.11}$$
MSD 44796.0 ≈ 2000-01-06 (Dünya ve Mars baş meridyen gece yarıları neredeyse çakışır); epoch 1873-12-29 (JD 2405522.0) [20][21]. "Jülyen günü" evrensel bir gün sayımıdır; gezegene özgü gün için MSD/sol kullanılır. Mars'ta yerel güneş zamanı için Allison & McEwen (2000) algoritması (Mars24) $\nu-M$, $L_s$, EOT düzeltmelerini verir [21].

**Ders:** bizim araçta birden çok gezegen olacaksa, her gezegen için "yerel güneş günü" ayrı hesaplanmalıdır; dönme periyodu $T_{\rm rot}$ verilmişse $\omega=2\pi/T_{\rm rot}$ ve güneş günü (2.10) ile düzeltilir. Yer izi formülleri (5.1) $\omega_E$ yerine o gezegenin $\omega$'sı konularak aynen kullanılır.

### 2.7 Sayısal örnek: 2026-12-27 00:00:00 UTC

| Nicelik | Değer |
|---|---|
| JD / MJD (UTC) | 2461401.5 / 61401.0 |
| Unix zamanı | 1798329600 s |
| $\Delta AT$ (TAI−UTC) | 37 s |
| TAI (JD) | 2461401.5 + 37/86400 |
| TT−UTC | 69.184 s |
| TT yüzyılı $T$ | 0.26985628 |
| TCG−TT | 1.0993 s |
| TDB−TT | −0.22 ms (kısa formül: −0.234 ms) |
| UT1−UTC (IERS tahmini, 2026-12-27) | −0.11760 s |
| $\Delta T$ = TT−UT1 | 69.3016 s |
| ERA | 1.660640 rad = **95.1476°** |
| GMST06 | 1.666674 rad = **95.4934°** = 6h21m58.4s |
| GMST82 | 95.49342° (GMST06−GMST82 = −0.060″) |
| Kutup hareketi (tahmin) | $x_p=0.0754''$, $y_p=0.3569''$ |
| GMST at J2000.0 (kontrol) | 280.4606224° (ERA 280.4606184° + 0.0000040°, yani 0.014506″) |

EOP satırı IERS finals2000A'dan (2026-12-27 satırı, "P" = tahmin; son gözlem 2026-12-24: UT1−UTC=−0.11484 s, $x_p=0.0791''$, $y_p=0.3535''$) [4]. 2026-12-27 tahmini EOP bu yüzden birkaç ms/0.001″ belirsizdir; "kesin" diye kullanılmamalıdır.

---

## 3. Referans çerçeveleri

### 3.1 Çerçeve tablosu

| Çerçeve | Orijin / eksenler | Ne zaman kullanılır | Kaynak |
|---|---|---|---|
| **GCRF / ICRF** | Yer merkezi (GCRF) / barymerkez (ICRF); eksenler uzak kuazarlara sabit; IAU 2000 | Modern "atalet" çerçeve; efemeris, GR | [31] |
| **J2000 (EME2000)** | Yer merkezi; J2000 ortalama ekvatoru ve ekinoksu | Klasik yörünge elemanları; GCRF'ten farkı çerçeve kayması ~0.02″ | [29][31] |
| **MOD** | J2000'den tarihe presesyonla taşınmış ortalama ekvator/ekinoks | Presesyon matrisi $P$ | [11][29] |
| **TOD** | MOD + nütasyon: gerçek ekvator/ekinoks | GAST ile PEF'e dönüş | [29] |
| **TEME** | Gerçek ekvator, **ortalama** ekinoks (SGP4'ün çıktısı) | TLE/SGP4; GMST82 ile PEF'e | [29] |
| **PEF** | Aşağı yukarı yer sabit; kutup hareketi yok | TEME/TOD ↔ ITRF arası ara | [29] |
| **ITRF / ECEF** | Yer sabit; Z = CIP, X = Greenwich (TIO); kutup hareketi dâhil | Harita, yer istasyonu, yer izi | [11][32] |
| **CIRS / TIRS** | CIP ekvatoru; X = CIO / TIO | ERA tabanlı modern zincir | [11] |
| **Perifokal (PQW)** | Yörünge düzlemi; X periapsis, Z = $\mathbf h$ | Kepler çözümü, elemanlar | 03 §3.2 |
| **ENU** | Yer istasyonu; Doğu, Kuzey, Yukarı (jeodezik normal) | Bakış açıları, fırlatma | [27] |
| **NED** | Kuzey, Doğu, Aşağı (=−U) | Havacılık/GNSS | [27] |
| **Topocentrik SEZ** | Güney, Doğu, Zenit | Klasik gözlem çerçevesi (ENU'nun işaret farkı) | — |

"ECI" bu notta J2000/GCRF'in genel adı; "ECEF" ITRF'in genel adı olarak kullanılır.

### 3.2 ECI ↔ ECEF dönüşümü

**Tam zincir (CIO tabanlı, IERS 2010):** [11][32]
$$[\text{GCRS}]=Q(t)\,\mathcal R_3(-\text{ERA})\,W(t)\,[\text{ITRS}]\quad\Longrightarrow\quad \mathbf r_{\rm ITRF}=W^T\,\mathcal R_3(\text{ERA})\,Q^T\,\mathbf r_{\rm GCRF}.\tag{3.1}$$
Burada
$$W(t)=\mathcal R_3(-s')\,\mathcal R_2(x_p)\,\mathcal R_1(y_p),\qquad Q(t)=\mathcal R_3(-E)\,\mathcal R_2(-d)\,\mathcal R_3(E)\,\mathcal R_3(s),\tag{3.2}$$
$Q$ CIP'in GCRS'teki hareketi (presesyon-nütasyon, $X=\sin d\cos E$, $Y=\sin d\sin E$; $s$ CIO konumlayıcı), $W$ kutup hareketi ($x_p,y_p$; $s'$ TIO konumlayıcı). Küçük açı ve modeller için $s,s',E,d$ terimleri atlanabilir.

**Klasik (ekinoks tabanlı):**
$$\mathbf r_{\rm GCRF}=P\,N\,\mathcal R_3(-\text{GAST})\,W\,\mathbf r_{\rm ITRF}\quad\Longrightarrow\quad \mathbf r_{\rm ITRF}=W^T\,\mathcal R_3(\text{GAST})\,N^T P^T\,\mathbf r_{\rm GCRF}.\tag{3.3}$$
$P$: presesyon (J2000→MOD), $N$: nütasyon (MOD→TOD). MOD'dan TOD'a $\mathcal R_3(\text{GAST})$ ile PEF'e geçilir [29].

**Basitleştirilmiş (bizim araç için önerilen):** ECI = epoch'un ortalama ekvator/ekinoksu (yani MOD of date), nütasyon ve kutup hareketi yok:
$$\boxed{\ \mathbf r_{\rm ECEF}=\mathcal R_3(\theta)\,\mathbf r_{\rm ECI},\qquad \theta=\text{GMST06}(\text{UT1},\text{TT})\ }\tag{3.4}$$
$$\boxed{\ \mathbf v_{\rm ECEF}=\mathcal R_3(\theta)\,\mathbf v_{\rm ECI}-\boldsymbol\omega_E\times\mathbf r_{\rm ECEF},\qquad \mathbf v_{\rm ECI}=\mathcal R_3(-\theta)\big(\mathbf v_{\rm ECEF}+\boldsymbol\omega_E\times\mathbf r_{\rm ECEF}\big)\ }\tag{3.5}$$
$\boldsymbol\omega_E=(0,0,\omega_E)^T$. Türetim: $\mathcal R_3(\theta)$'nın türevi $\dot{\mathcal R}_3=-\omega_E\,[\hat z\times]\mathcal R_3$ olduğundan $\dot{\mathbf r}_{\rm ECEF}=\mathcal R_3\mathbf v_{\rm ECI}-\boldsymbol\omega_E\times\mathbf r_{\rm ECEF}$. Bu $-\Omega\times r$ terimi "taşıma terimi"dir; hızı ECI'den ECEF'e çevirirken **unutulursa** 400 km'de 3.1 km/s büyüklüğünde yapay hız kalır ($\omega_E r=3.1$ km/s) — yörünge mekaniği hesaplarında yaygın hata. Vallado'nun `ecef2eci.m`'si tam bunu yapar: `veci = prec*nut*st*(vpef + cross(omegaearth, rpef))` [30].

**Örnek:** $\theta=95.4934°$ iken ekvatorda $\lambda_{\rm ECI}=120°$ olan nokta ECEF'te $120-95.4934=24.5066°$E boylamına düşer. Bir **güneş** günü sonra $\theta$ 360.9856° artar; aynı gök cisminin ECEF boylamı 0.9856° batıya kayar (yıldızlar her gün ~4 dk erken doğar). Bir **yıldızıl** günde ise $\theta$ tam 360° artar ve boylam değişmez.

### 3.3 Presesyon, nütasyon, kutup hareketi: büyüklükler ve karar

| Etki | Tipik büyüklük | 400 km'de konum | 26 yılda (J2000→2026) | Bizim araç |
|---|---|---|---|---|
| Presesyon (genel, ekinoks) | 50.29″/yıl (5028.8″/yüzyıl) [31] | 1.65 km/yıl | **0.377° = 44.6 km** | ECI'yi epoch'ta tanımla → sıfırla; J2000 elemanı ithal edilecekse tek terim şart |
| Nütasyon (18.6 yıl) | $\Delta\psi\approx-17.2''$, $\Delta\varepsilon\approx9.2''$ [31] | 0.57 km | — | Atla (boylamda ≤0.5 km) |
| Kutup hareketi | ~0.3″ (~10 m), 12/14 ay [31][32] | 10 m | — | Atla |
| Çerçeve kayması (GCRF–J2000) | ~0.02″ | 0.6 m | — | Atla |
| UT1−UTC | ≤0.9 s | 0.42 km (ekvator) | — | Doğru UT1 kullan (EOP veya sabit DUT1) |

**Karar:** Görselleştirme/oyun motoru için (≤1 km hedef) presesyon ve nütasyon atlanabilir **ancak** ECI'nin J2000 mi yoksa "tarihli" mi olduğu açıkça yazılmalı. Bizim hesap aracında elemanlar kullanıcı tarafından verildiğinden en temiz yol: **ECI = ortalama ekvator/ekinoks of date (MOD at epoch)**, $\theta$ = GMST06; böylece presesyon ve nütasyon (ekinokslar denklemi) devre dışı kalır ve hata ≤0.5 km olur. Gerçek TLE ile çalışılacaksa TEME→PEF→ITRF zinciri girilmelidir; TEME bir IAU çerçevesi değildir, tanımı GMST82 ve PEF üzerinden yapılır [29].

### 3.4 ECI → perifokal ve yörünge elemanları

03 §3.2–3.3'te tanımlanan perifokal çerçeve ($\hat{\mathbf p}=\mathbf e/e$, $\hat{\mathbf w}=\mathbf h/h$, $\hat{\mathbf q}=\hat{\mathbf w}\times\hat{\mathbf p}$) ile:
$$\mathbf r_{pf}=\frac{p}{1+e\cos\nu}\begin{pmatrix}\cos\nu\\\sin\nu\\0\end{pmatrix},\qquad \mathbf v_{pf}=\sqrt{\frac{\mu}{p}}\begin{pmatrix}-\sin\nu\\e+\cos\nu\\0\end{pmatrix}.\tag{3.6}$$
Aktif konvansiyonda (03 ile aynı) $\mathbf r_I=Q\,\mathbf r_{pf}$, $Q=R_3(\Omega)R_1(i)R_3(\omega)$; pasif konvansiyonda
$$\mathbf r_I=\mathcal R_3(-\Omega)\,\mathcal R_1(-i)\,\mathcal R_3(-\omega)\,\mathbf r_{pf}\quad\Longleftrightarrow\quad \mathbf r_{pf}=Q_{\rm act}^T\,\mathbf r_I.\tag{3.7}$$
Elemanların ECI konumundan çıkarılışı 03 §3.5'te (h, n, e-vektörü, $\Omega=\operatorname{atan2}(n_y,n_x)$, $i=\arccos(h_z/h)$, $\omega=\arccos(\hat n\cdot\hat e)$ vb.). Yer izinde kullanılan $u=\omega+\nu$ bu çerçevede $\tan u = r_{pf,y}/r_{pf,x}$'tir (düzlemsel; eğim yalnızca ufka dik bileşeni verir).

### 3.5 WGS84 jeodezik koordinatlar

**Sabitler** [26][25]: $a=6\,378\,137$ m; $1/f=298.257223563$; $b=a(1-f)=6\,356\,752.314245$ m; $e^2=2f-f^2=0.00669437999014$; $e'^2=(a^2-b^2)/b^2=0.00673949674228$.

**Enlem türleri:** jeodezik $\varphi$ (elipsoit normalinin ekvatorla açısı, haritaların enlemi), jeosentrik $\varphi'$ (konum vektörünün ekvatorla açısı):
$$\tan\varphi'=(1-e^2)\tan\varphi,\qquad \varphi-\varphi'\approx e^2\sin\varphi\cos\varphi\approx\frac{e^2}{2}\sin2\varphi.\tag{3.8}$$
45°'de fark $11.5'=0.1924°$ (≈21 km); 41°'de 11.43' (hesaplandı).

**Jeodezik → ECEF:**
$$N(\varphi)=\frac{a}{\sqrt{1-e^2\sin^2\varphi}},\qquad M(\varphi)=\frac{a(1-e^2)}{(1-e^2\sin^2\varphi)^{3/2}},\tag{3.9}$$
$$\boxed{\ x=(N+h)\cos\varphi\cos\lambda,\quad y=(N+h)\cos\varphi\sin\lambda,\quad z=\big(N(1-e^2)+h\big)\sin\varphi\ }\tag{3.10}$$

**ECEF → jeodezik:** $\lambda=\operatorname{atan2}(y,x)$, $p=\sqrt{x^2+y^2}$. Kapalı Bowring (1976) [28]:
$$\vartheta=\operatorname{atan2}(z\,a,\ p\,b),\qquad \varphi=\operatorname{atan2}\!\big(z+e'^2 b\sin^3\vartheta,\ p-e^2 a\cos^3\vartheta\big),\qquad h=\frac{p}{\cos\varphi}-N(\varphi).\tag{3.11}$$
Iterasyon (2–3 adımda yakınsar): $\varphi_0=\operatorname{atan2}(z,p(1-e^2))$; $N_i=N(\varphi_i)$; $\varphi_{i+1}=\operatorname{atan2}(z+e^2 N_i\sin\varphi_i,\ p)$; $h=p/\cos\varphi-N$. Kutba yakınken $h=z/\sin\varphi-N(1-e^2)$ formu kullanılmalıdır [26].

**Örnek (İstanbul, 41.0082°N, 28.9784°E, $h=0$):** $x=4\,216\,541.98$ m, $y=2\,335\,189.80$ m, $z=4\,163\,110.43$ m; geri dönüş aynı [hesaplandı, (3.10)–(3.11)].

**Yükseklik türleri:** $h$ elipsoidal (GNSS'in verdiği), $H$ ortometrik (jeoidden, yani deniz seviyesinden), $N_{\rm geoid}$ jeoid ondülasyonu:
$$\boxed{\ h=H+N_{\rm geoid}\ }\qquad\text{(EGM2008'de }N_{\rm geoid}\in[-106.9,\ +85.8]\ \text{m)}.\tag{3.12}$$
Karasal bölgelerde $N_{\rm geoid}$ tipik olarak $\pm50$ m içindedir; yerel değer bölgesel jeoid modelinden alınmalıdır. 100 m'lik fark yatay konumu etkilemez ama dikey konumda ciddidir [33][34]. Bizim araçta gezegen yüzeyi için ya $h=0$ (deniz seviyesi) ya da jeoidi yok sayıp $H\approx h$ kullanılır; hata ≤100 m, animasyon için önemsiz.

### 3.6 ECEF → ENU ve AER (bakış açıları)

Yer istasyonu $(\varphi,\lambda,h)$ jeodezik koordinatlarında, ECEF'ten yerel ENU'ya [26][27]:
$$\begin{pmatrix}E\\N\\U\end{pmatrix}=
\begin{pmatrix}
-\sin\lambda & \cos\lambda & 0\\
-\sin\varphi\cos\lambda & -\sin\varphi\sin\lambda & \cos\varphi\\
\cos\varphi\cos\lambda & \cos\varphi\sin\lambda & \sin\varphi
\end{pmatrix}
\begin{pmatrix}\Delta x\\\Delta y\\\Delta z\end{pmatrix},\qquad \Delta\mathbf r=\mathbf r_{\rm sat}^{\rm ECEF}-\mathbf r_{\rm yer}^{\rm ECEF}.\tag{3.13}$$
Matris ortogonaldir (satırlar birim ve dik; $\det=+1$). $\varphi$ **jeodezik** olmalı: "yukarı" elipsoit normalidir; jeosentrik enlem kullanılırsa çerçeve 0.19°'ye kadar eğilir [27]. NED bu üçlünün $(N,E,-U)$ sıralamasıdır.

$$\rho=\lVert\Delta\mathbf r\rVert,\qquad El=\arcsin\!\frac{\Delta U}{\rho},\qquad Az=\operatorname{atan2}(\Delta E,\Delta N)\pmod{360°},\qquad \text{menzil}=\rho.\tag{3.14}$$
Görünürlük: $El>0$ (veya maske $\epsilon$); azimut kuzeyden saat yönü; $\operatorname{atan2}(E,N)$ sırası karıştırılmamalı [27].

**Örnek (İstanbul → 42°E GEO, $h_s=35\,786$ km):** $Az=160.57°$, $El=40.77°$, $\rho=37\,714$ km (hesaplandı). Dünya yarıçapı küre alınsaydı enlem farkı ihmal edilir, sonuç 0.1° içinde kalırdı.

---

## 4. Fırlatma, gözlemci ve görünürlük

### 4.1 Yerel ENU'da fırlatma; azimut–eğim ilişkisi

Fırlatma noktasında yerel çerçeve ENU'dur. Hedef yörünge düzlemi yer merkezinden geçtiği için, enlem $\varphi$'de (jeosentrik) doğrudan fırlatılabilecek en küçük eğim $\lvert\varphi\rvert$'dir. Küresel trigonometride (dik üçgen: düğüm, site meridyeni ayağı, site) Napier kuralı:
$$\boxed{\ \cos i=\cos\varphi\,\sin A\ \Longleftrightarrow\ A=\arcsin\!\frac{\cos i}{\cos\varphi}\ }\tag{4.1}$$
$A$ kuzeyden doğuya **atalet** azimutudur; iki çözüm $A$ ve $180°-A$ (kuzeydoğu/kuzeybatı ya da güneydoğu/güneybatı). $i<\lvert\varphi\rvert$ doğrudan erişilemez (dog-leg gerekir) [37][38].

**Dönen Dünya düzeltmesi.** Sitede doğu yönünde $\omega_E r_\perp$ hız vardır; burada $r_\perp=(N(\varphi)+h)\cos\varphi$ eksene dik uzaklıktır (deniz seviyesinde 465.1 m/s × cosφ; Cape Canaveral'da 408.7 m/s). Atalet hızının doğu bileşeni $v_E=v\sin A=v\cos i/\cos\varphi$ olmak zorundadır (çünkü $h_z=\rho v_E$ ve $h_z=h\cos i$, $\rho=r\cos\varphi$); dolayısıyla yer-bağıl (compass) azimut:
$$\tan A_g=\frac{v\cos i/\cos\varphi-\omega_E r_\perp}{v_N},\qquad v_N=v\cos A=\frac{v}{\cos\varphi}\sqrt{\cos^2\varphi-\cos^2 i}.\tag{4.2}$$
Dünya'nın dönmesinden kaynaklanan hızın fırlatma yönüne izdüşümü $\omega_E r_\perp\sin A=\omega_E(N+h)\cos i$; yani **enlemden bağımsız** olarak $\approx465.1\cos i$ m/s [37].

**Sayısal örnek (Cape Canaveral 28.5°N → 51.6°, 400 km, $v=7.67$ km/s):** $A=44.98°$ (atalet), $A_g=42.75°$ (yer), $v_{\rm rot}=7.447$ km/s; hız büyüklüğündeki net kazanç **283 m/s** (yön izdüşümü 289 m/s). Aynı site için 97.6° SSO: atalet azimutu $A=-8.66°$ (351.34°); yer-bağıl azimut, 408.7 m/s'lik doğu hızı çıkarıldıktan sonra $\approx191.6°$ (güneyden 11.6° batı); dönme hızının yön izdüşümü **−61.5 m/s** (yani ceza) [37][38]. Bu yüzden SSO'lar, güneye deniz üzerinden fırlatmaya izin veren Vandenberg gibi sitelerden atılır.

Notlar: (i) (4.1)'de $\varphi$ jeosentrik olmalıdır; jeodezik kullanılırsa hata $\le0.19°$. (ii) (4.2) anlık hız üçgenidir; gerçek uçuşta yerçekimi, sürtünme ve yönlendirme kayıpları nedeniyle azimut 1–2° değişir. (iii) Hedef $\Omega$ (RAAN) seçimi, fırlatma saatinin düğümün altından geçtiği ana bağlıdır; bir yörünge düzlemi siteden günde iki kez geçer (eğer $i\ge\lvert\varphi\rvert$) [37].

### 4.2 Uydu görünürlüğü: menzil, yükseklik, azimut, geçiş süresi

(3.13)–(3.14) ile $\rho,El,Az$ hesaplanır. **Ufuk geometrisi (küre, $R=R_E$, $r=R+h$):** yer merkezi $C$, site $S$, uydu $U$ üçgeninde $S$'deki açı $90°+\epsilon$'dur (el yüksekliği $\epsilon$); sinüs teoreminden $\sin\eta=\frac{R}{r}\cos\epsilon$ ($\eta$ = $U$'daki açı). Yer merkezli merkezi açı $\psi=180°-(90°+\epsilon)-\eta$; buradan
$$\boxed{\ \cos(\psi+\epsilon)=\frac{R}{R+h}\cos\epsilon\ \Longrightarrow\ \psi_{\max}=\arccos\!\left(\frac{R}{R+h}\cos\epsilon\right)-\epsilon\ }\tag{4.3}$$
[hesaplandı; klasik ufuk formülü]. Örnekler ($h=400$ km): $\epsilon=0$ → $\psi_{\max}=19.78°$; 5° → 15.38°; 10° → **12.08°**. Bu, uydunun yer altı noktası bu açı içindeyken görüldüğü anlamına gelir.

**Geçiş süresi (dönmeyen Dünya yaklaşımı):** dairesel yörünge, yörünge izi büyük daire; en yakın yaklaşma açısal uzaklığı $\psi_{\min}$ olsun. Küresel kosinüs yasası:
$$\cos\psi(t)=\cos\psi_{\min}\cos(nt),\qquad t_{\rm yarım}=\frac{1}{n}\arccos\!\frac{\cos\psi_{\max}}{\cos\psi_{\min}},\qquad t_{\rm geçiş}=2t_{\rm yarım}.\tag{4.4}$$
Tepe yüksekliği: $\tan El_{\max}=\dfrac{\cos\psi_{\min}-R/(R+h)}{\sin\psi_{\min}}$ (türetme: $U$'nun $S$'ye göre yüksekliği; $\psi_{\min}=0$'da $El=90°$). $\psi_{\min}=0$ ve $\epsilon=10°$, 400 km: (4.4) $t_{\rm geçiş}=372.6$ s verir; Dünya dönüşü dâhil tam simülasyon (prograde) **393–397 s** verir (~%6 daha uzun, çünkü uydu yerin dönüşü yönünde gider) [hesaplandı, §10]. Yani (4.4) iyi bir ilk tahmindir; kesin süre için $\psi(t)$'yi ECEF'te örnekleyip $El>\epsilon$ aralığını bul.

**Sayısal örnek (40°N, 30°E, ISS 400 km, 51.6°; iz tam siteden geçecek şekilde $\Omega$ seçildi):** $El_{\max}=87.7°$ (t=−1.5 s), 10° üstü süre **393.5 s**, giriş azimutu 232.6°, çıkış 52.4°, en yakın menzil 409 km; 0° maskeyle 642 s [hesaplandı]. ISS geçişleri tipik 0–7 dakika sürer (yüksekliğe ve konuma göre).

**Işık zamanı (kısa):** gözlemci $t_r$'de alırken uydu $t_e=t_r-\tau$'da yaymıştır; $\tau=\rho/c$, $c=299\,792\,458$ m/s. Yer değiştiren uydu için iterasyon:
$$\tau_{k+1}=\frac{\lVert\mathbf r_{\rm sat}(t_r-\tau_k)-\mathbf r_{\rm yer}(t_r)\rVert}{c}\quad(\text{atalet çerçevede}).\tag{4.5}$$
[39][40][41] LEO 400 km'de $\tau\le8$ ms → uydu 7.7 km/s × 8 ms $\le60$ m; GEO'da 0.24 s → ~0.75 km (uydu 3.1 km/s + Dünya dönüşü). Kadastro düzeyi değildir; animasyon için atlanabilir, ama "görünen konum" hesaplanacaksa 1 iterasyon yeterlidir.

---

## 5. Yer izi (ground track)

### 5.1 Formülün türetilmesi

Yörünge düzlemi birim vektörleri $\hat{\mathbf P}=(\cos\Omega,\sin\Omega,0)^T$ (düğüm yönü) ve $\hat{\mathbf Q}=(-\sin\Omega\cos i,\ \cos\Omega\cos i,\ \sin i)^T$ ile
$$\mathbf r/r=\cos u\,\hat{\mathbf P}+\sin u\,\hat{\mathbf Q},\qquad u=\omega+\nu.\tag{5.1}$$
Bileşenler: $z/r=\sin i\sin u=\sin\varphi$; $x,y$ üzerinden $\vec r_{xy}$'nin RAAN'dan açısı $\alpha'=\operatorname{atan2}(\cos i\sin u,\ \cos u)$. Yer sabit boylam ECEF'te $\theta(t)$ kadar geri döner:
$$\boxed{\ \varphi_{\rm gc}=\arcsin(\sin i\sin u),\qquad \lambda=\Omega+\operatorname{atan2}(\cos i\sin u,\ \cos u)-\theta(t)\ }\tag{5.2}$$
[42]. $\theta=\text{GMST06}$ (ekinoks tabanlı elemanlarla) veya $\theta=\text{ERA}$ (CIO tabanlı elemanlarla) kullanılmalı; GAST'ın GMST'den farkı (ekinokslar denklemi) $\le16''$'dir, ama GMST ile ERA'yı karıştırmak 2026'da 0.346° hata verir (birikmiş ekinoks kayması; §2.7). $\varphi_{\rm gc}$ jeosentrik enlemdir; haritada jeodezik $\varphi$'ye çevirmek için (3.8). Uydu yüksekliği yer izine girmez; iz bir yüzey noktasıdır.

**Eğim etkisi:** $\sin\varphi=\sin i\sin u$ → en büyük enlem $i$ (prograd) veya $180°-i$ (retrograd). $i=51.6°$: 51.6°N/S; $i=98.54°$: 81.46°N/S (kutupları **kapsamaz**). Düşük $i$'de iz ekvator çevresinde dar bir bantta salınır; $i=90°$'de tüm meridyenler. Periyot etkisi: bir turda Dünya $\omega_E T$ döner; yörüngeler arası boylam aralığı $\omega_E T$; dolayısıyla irtifa, izin "dokuma sıklığını" belirler [42][55].

### 5.2 Batıya kayma, yıldızıl gün ve güneş günü

$\lambda(t)$'de $\Omega$ sabit (iki-cisim), $\theta$ her turda $\omega_E T$ artar; $u$ 2π artınca $\alpha'$ aynı kalır:
$$\boxed{\ \Delta\lambda=-\omega_E T=-360°\,\frac{T}{T_{\rm sid}},\qquad T_{\rm sid}=86164.0905\ \text{s}\ }\tag{5.3}$$
**Güneş günü ≠ yıldızıl gün:** Dünya bir yıldızıl günde 360° döner; aynı yüzün Güneş'e dönmesi için Güneş'in yıllık 0.9856° hareketini telafi etmek üzere ek 0.9856° döner. Bir güneş günü = 360.9856° dönme:
$$\frac{T_{\rm güneş}}{T_{\rm sid}}=\frac{360.9856}{360}=1.0027379,\qquad 86400/86164.0905=1.0027379.\tag{5.4}$$
Fark 235.9 s = 3 dk 56 s; yıldızıl gün 23h56m04.09s [20][25]. (5.3)'te 86400 kullanmak tur başına 0.064° (400 km'de 7 km) hata verir; bir günde ~0.5° birikir. Bizim araçta $T_{\rm sid}$'i constants'tan al ($86164.0905$).

| Yörünge | $T$ (min) | $\Delta\lambda$/tur | tur/gün (güneş) | Not |
|---|---:|---:|---:|---|
| 400 km LEO | 92.56 | −23.20° | 15.56 | ISS sınıfı; J2 ile −23.5° |
| 500 km SSO | 94.62 | −23.72° (yıldızıl gün); SSO net −23.65° | 15.22 | düğüm doğuya +0.986°/gün |
| 800 km SSO | 100.87 | −25.29° (yıldızıl gün); SSO net −25.22° | 14.28 | |
| GPS (26 560 km, 12 s) | 718.0 | −180.0° | 2.005 | 2:1; yıldızıl günde tam 2 |
| GEO (42 164 km) | 1436.1 | −0.0° | 1.0027 | nokta |
| Molniya (12 s) | 718 | −180° (apogee'de yavaş) | 2.0 | 8-kadran döngüsü |

### 5.3 J2 ile ortalama elemanlar ve nodal periyot

07 §6.3'teki birinci mertebe seküler oranlar ($p=a(1-e^2)$, $n=\sqrt{\mu/a^3}$):
$$\dot\Omega=-\frac32 nJ_2\left(\frac{R}{p}\right)^2\cos i,\qquad \dot\omega=\frac34 nJ_2\left(\frac{R}{p}\right)^2(5\cos^2 i-1),\tag{5.5}$$
$$\dot M=n+\frac34 nJ_2\left(\frac{R}{p}\right)^2\sqrt{1-e^2}\,(3\cos^2 i-1),\qquad \dot i=\dot a=\dot e=0\ \text{(1. mertebe)}.\tag{5.6}$$
[7][35][36] Prograd yörüngede $\dot\Omega<0$ (batıya), retrogradda $\dot\Omega>0$ (doğuya). **Kritik eğim** $\dot\omega=0$: $\cos^2 i=1/5\Rightarrow i=63.4349°$ (ve 116.565°); Molniya/Tundra bunu kullanır [56].

**Nodal (draconitic) periyot** = ardışık çıkış düğümü geçişleri arası süre; $u=\omega+\nu$'nin 2π artması için gereken süre [45][53]:
$$\boxed{\ T_N=\frac{2\pi}{\dot M+\dot\omega}\ }\approx\frac{2\pi}{n}\left[1-\frac32J_2\left(\frac Ra\right)^2(4\cos^2i-1)\right]\ \ (e=0),\tag{5.7}$$
**nodal gün** = Dünya'nın düğüme göre bir tur atması:
$$T_E=\frac{2\pi}{\omega_E-\dot\Omega}.\tag{5.8}$$
(5.8) SSO'da $\omega_E-\dot\Omega=\omega_E-\omega_\odot=2\pi/86400$ → $T_E=86400$ s (tam güneş günü). ISS'te $\dot\Omega=-5.002°/gün$ → $T_E=84\,978$ s (0.9835 gün), yani düğüm Dünya'ya göre 1.2% daha hızlı döner.

**ISS sayısal (400 km, 51.6°, dairesel):** $n=1.13137\times10^{-3}$ rad/s, $T=5553.62$ s (92.56 min), $v=7.669$ km/s; $\dot\Omega=-5.002°/gün$, $\dot\omega=+3.741°/gün$, $\dot M=5601.30°/gün$ (n'e göre +0.023°); $T_N=5549.29$ s (92.49 min); 86400/$T_N=15.57$ tur/gün; $\Delta\lambda=-(\omega_E-\dot\Omega)T_N=-23.51°$/tur. Basit (5.3): −23.20°. NASA'nın "~22.9°" değeri yuvarlanmış ortalama; mertebe aynı [43].

**Neden nodal gün?** Bir tur sonra düğüm de batıya $\dot\Omega T$ kaydığı için iz bir o kadar **daha** batıya düşer: $\Delta\lambda=-(\omega_E-\dot\Omega)T_N$. 400 km'de bu ek −0.32°/tur; yılda 5°/gün × 365 ≈ 5 kez düğüm turu demektir. ISS'nin neden "güneş-senkron değil" (sun-asynchronous) olduğunu da bu açıklar: LTAN günde ~20 dk kayar; aydınlanma 63 günlük bir döngü gösterir [44].

### 5.4 Tekrar geçişli yörüngeler (RGT)

**Koşul:** $R$ tur, $D$ günde iz kapansın:
$$R\,T_N=D\,T_E\quad\Longleftrightarrow\quad \boxed{\ R\,(\omega_E-\dot\Omega)=D\,(\dot M+\dot\omega)\ }\tag{5.9}$$
[45][57]. $R/D$ rasyonel bir orandır; $R/D=k+q$ (tam + kesir) yazılırsa iz her gün $q$ kadar kayar ve $D$ günde kapanır. SSO'da $T_E=86400$ s olduğundan koşul $\dot M+\dot\omega=2\pi R/(D\cdot86400)$'a sadeleşir; **SSO tekrar çevrimleri daima güneş günü cinsindendir**.

İki-cisim ($J_2=0$) hali: $T=D/R\cdot T_{\rm sid}$ → $a=(\mu(T/2\pi)^2)^{1/3}$. Örnek: 233/16 → $a=7083.45$ km ($h=705.3$ km); 143/10 → $h=791.7$ km. J2'li çözüm (§6.2) bu değerleri 5–6 km aşağı çeker.

**Gerçek görevler (doğrulandı):**

| Görev | $R/D$ | tur/gün | $h$ (km) | $i$ (°) | Not |
|---|---|---|---:|---:|---|
| Landsat 8/9 (WRS-2) | 233/16 | 14.5625 | 705 (nominal) | 98.2 | 16 gün; 233 path [46][49][50][51] |
| Sentinel-2A/B/C | 143/10 | 14.300 | 786 | 98.62 | 10 gün; LTDN 10:30 [46][47] |
| Sentinel-1A/B | 175/12 | 14.583 | ~693 | 98.2 | 12 gün [46] |
| GPS (24 yuva) | 2/1 | 2.005 (yıldızıl: 2) | 20 200 | 55 | Yarım yıldızıl gün; yıldızıl günde tekrar [18][19] |
| Molniya | 2/1 | 2.0 | 525×39 826 | 63.4 | 12 s; $e\approx0.74$, $\omega=270°$ [55][56] |
| Tundra | 1/1 | 1.0 | 24 402×47 170 | 63.4 | 24 s; $e\approx0.27$; "8" izi [56][59] |
| GEO | 1/1 | 1.0027 | 35 786 | 0 | iz nokta; $e=0$ |
| ISS | ~46/3 | 15.57 | 394.5 (3 gün tekrar) | 51.6 | yaklaşık; sürükleme nedeniyle kalıcı değil [43][45][58] |

**Düzeltme (kullanıcı sorusu):** "ISS 15.5 tur/gün, 16 günde 233 tur" **yanlış**; 233 tur/16 gün = 14.5625 tur/gün, ~705 km ve 98.2°'lik **Landsat** yörüngesidir. ISS 15.5–15.6 tur/gün yapar; 16 günde ~249 tur (yörünge yüksekliği sabit kalsaydı) ve yaklaşık tekrar 3 günde 46 turdur (394.5 km'de) [43][45]. 46/3 = 15.333 tur/gün; 400 km'deki 15.57'den sürükleme ile düşen yükseklik 394.5 km'de bu orana oturur [45].

**Neden önemli:** tekrar izi, her geçişte aynı bakış geometrisi/aydınlanma demektir (değişim analizi, interferometri); ama yörüngeyi bu rezonansta tutmak için sürükleme nedeniyle düzenli istasyon koruma ($\Delta a$ birkaç yüz metre) gerekir [46][47].

### 5.5 Güneş-senkron yörünge (SSO)

Yörünge düzleminin Güneş'e göre sabit kalması için düğüm, Güneş'in ortalama doğu hareketiyle aynı hızda doğuya dönmelidir:
$$\boxed{\ \dot\Omega_{\rm SSO}=+\frac{360°}{365.2422\ \text{gün}}=+0.985647°/\text{gün}=+1.991\times10^{-7}\ \text{rad/s}\ }\tag{5.10}$$
[54][57]. (5.5)'i $\dot\Omega=+\omega_\odot$'a eşitleyip $e=0$ için:
$$\boxed{\ \cos i_{\rm SSO}=-\frac{\omega_\odot}{\frac32 n J_2 (R/a)^2}\ }\qquad(n=\sqrt{\mu/a^3}).\tag{5.11}$$
$\cos i<0$ → **her SSO retrograddır** ($i>90°$); $R/a$ düştükçe presesyon zayıflar; $i\to180°$ üst sınırı $a^{7/2}=\frac32 J_2 R^2\sqrt{\mu}/\omega_\odot$ → $h_{\max}\approx5\,974$ km [54][hesaplandı]. 100 km'de NASA 96°'yi verir; formül 96.0° verir (bu irtifada sürükleme baskın olduğundan pratikte anlamsız) [55].

**Eğim–irtifa tablosu (dairesel, J2 yalnız; hesaplandı, çeşitli kaynaklarla uyumlu [54][57]):**

| $h$ (km) | $i_{\rm SSO}$ (°) | $T$ (min) | tur/gün |
|---:|---:|---:|---:|
| 300 | 96.67 | 90.52 | 15.91 |
| 400 | 97.03 | 92.56 | 15.56 |
| 500 | 97.40 | 94.62 | 15.22 |
| 550 | 97.59 | 95.65 | 15.05 |
| 600 | 97.79 | 96.69 | 14.89 |
| 700 | 98.19 | 98.77 | 14.58 |
| 786 | 98.54 | 100.58 | 14.32 |
| 800 | 98.60 | 100.87 | 14.28 |
| 1000 | 99.48 | 105.12 | 13.70 |
| 1500 | 101.96 | 115.98 | 12.42 |
| 2000 | 104.89 | 127.20 | 11.32 |

Görev değerleri: Landsat 705 km/98.2° (formül 98.21°), Sentinel-2 786 km/98.62° (formül 98.54°; gerçek görev yüksek mertebe yerçekimi ve donmuş yörünge ayarıyla 0.08° kayar) [47][48][50][54]. **Eksenel simetri yok:** eğim ve irtifa bağımsız seçilemez; biri diğerini belirler.

**Yerel güneş zamanı (LTAN/LTDN).** Düğümde yerel güneş zamanı, düğümün saat açısı ile Güneş'in sağ açıklığı arasındaki farktır:
$$\boxed{\ \text{LTAN}=12^{\rm h}+\frac{\Omega-\alpha_\odot}{15°}\ }\quad(\alpha_\odot:\ \text{ortalama Güneş'in sağ açıklığı})\tag{5.12}$$
[52]. 15° = 1 saat. $\Omega$ ve $\alpha_\odot$ aynı çerçevede (TOD veya J2000) olmalı; ortalama Güneş için $\alpha_{\odot,\rm mean}=\alpha_{\rm app}+\mathrm{EOT}$ (EOT = görünür − ortalama güneş zamanı) [52]. SSO'da LTAN sabittir; Landsat 10:12 LTDN, Sentinel-2 10:30 LTDN (iniş düğümü) [47][49]. "Şafak–alacakaranlık" yörüngesi LTAN≈06:00/18:00 (düzlem Güneş'e dik) → tutulma yok [54]. Bizim araçta LTAN göstergesi, kullanıcı $\Omega$ girince Güneş'in ortalama boylamından hesaplanabilir; Güneş konumu tam hesabı gerekmez (bu not kapsamı dışı; NREL SPA gerekmiyor).

### 5.6 Molniya, Tundra, GEO: özel izler

- **GEO** ($a=42\,164$ km, $e=0$, $i=0$, $T=T_{\rm sid}$): yer izi tek nokta ($\lambda=\Omega-\theta$ sabit); dünyadan sabit görünür [55].
- **Eğik jeosenkron** ($e=0$, $i\ne0$, $T=T_{\rm sid}$): "8" (analemma); enlem $\pm i$; boylam salınımı $\Delta\lambda=\arctan(\cos i\tan u)-u$, küçük $i$'de genişlik $\approx i^2/4$ [56].
- **Molniya** ($T=T_{\rm sid}/2$, $e\approx0.74$, $i=63.4°$, $\omega=270°$): apogee kuzeyde, 12 saatlik; iz 24 saatte kapanır, iki apogee 180° boylam farkıyla; kuzey yarımkürede ~8 saat yüksekte kalır [55][56].
- **Tundra** ($T=T_{\rm sid}$, $e\approx0.27$, $i=63.4°$, $\omega=270°$): 24 saatte kapanan asimetrik "8"; bir bölgeye uzun süre yüksek açıdan bakar [56][59].
- **Kritik eğim 63.43°** bu üçünde de $\dot\omega=0$ için; aksi halde apogee aylar içinde kayar [07][56].

---

## 6. Zaman damgalı yörünge, J2'li tekrar ve sayısal örnekler

### 6.1 Epoch'tan yer izine algoritma

Girdi: epoch $t_0$ (UTC tarih-saat), ortalama elemanlar $(a,e,i,\Omega_0,\omega_0,M_0$ veya $\nu_0)$, J2 açık/kapalı. Adımlar:

1. $t_0^{\rm UTC}\to JD_{\rm UTC}$; EOP/artık saniye tablosuyla $JD_{\rm TT}$ ve $JD_{\rm UT1}$ (§2.2).
2. $\Delta t=t_{\rm TT}-t_{0,\rm TT}$ (s). İsteğe bağlı: $t_0$'daki $\Omega_0,\omega_0,M_0$'ı ortalama eleman kabul et; $\Omega(t)=\Omega_0+\dot\Omega\Delta t$, $\omega(t)=\omega_0+\dot\omega\Delta t$, $M(t)=M_0+\dot M\Delta t$ (J2 açıksa), yoksa $\dot M=n$.
3. $M\to E\to\nu$ (03 §4–5); $r=a(1-e\cos E)$; $u=\omega+\nu$.
4. ECI konumu: (3.6)–(3.7); veya doğrudan (5.1).
5. $\theta=\text{GMST06}(JD_{\rm UT1},JD_{\rm TT})$; ECEF $\mathcal R_3(\theta)$; jeodezik veya jeosentrik enlem/boylam (5.2)/(3.11). Bu adımda elemanlar epoch'un ortalama ekvator/ekinoks (MOD) çerçevesinde kabul edilir; kullanıcı J2000 elemanı verdiyse önce presesyon (P) uygulanmalıdır.
6. $\lambda$'yı $[-180°,180°)$'e sar; dateline geçişinde çizgiyi böl.

J2'li ortalama eleman modeli kısa periyotlu J2 salınımlarını (~10 km konum, `u`'da ~0.1°) içermez; görselleştirme için yeterli, 1 km altı doğruluk iddiası için osculating/sayısal entegrasyon gerekir.

### 6.2 J2'li tekrar koşulu ve SSO+RGT çözümü

(5.9)'u $e=0$ için açalım:
$$n\left[1+\frac32J_2\left(\frac Ra\right)^2(4\cos^2i-1)\right]=\frac RD\left[\omega_E+\frac32nJ_2\left(\frac Ra\right)^2\cos i\right]\quad(\text{SSO: }\omega_E-\omega_\odot).\tag{6.1}$$
SSO'da $i=i_{\rm SSO}(a)$ (5.11) olduğundan bilinmeyen tek $a$'dır; iki eşitlik (5.11) ve (6.1) birlikte sayısal kök bulunur (ikiye bölme yeterli). Sonuçlar (hesaplandı):

| $R/D$ | $h$ J2+SSO (km) | $i$ (°) | $h$ Kepler (km) | Gerçek $h$ (km) | Yorum |
|---|---:|---:|---:|---:|---|
| 233/16 (Landsat) | 699.6 | 98.19 | 705.3 | 705 nominal | J2 −5.7 km; gerçek arada |
| 143/10 (Sentinel-2) | 786.1 | 98.54 | 791.7 | 786 | J2 tam |
| 175/12 (Sentinel-1) | 692.8 | 98.16 | 698.6 | ~693 | J2 tam |
| 15/1 | 561.0 | 97.64 | 566.9 | — | günlük tekrar |
| 14/1 | 888.3 | 98.98 | 894.2 | — | günlük tekrar |

Landsat farkı, gerçek görevin yüksek mertebe yerçekimi + donmuş yörünge + sürekli istasyon korumasından kaynaklanır; tek-parametreli J2 modeli 700–706 km aralığını verir, doğru mertebe. Sentinel-2'de J2 çözümü 786 km'yi birebir tutturur (Sentinel-2 tasarımı da 143/10'a göre yapılmıştır) [47].

**GPS'te 2:1:** $a=26\,559.8$ km, $i=55°$. Kepler $T=43\,077.3$ s = 11h57m58s; yarım yıldızıl gün 43\,082.0 s; tur/yıldızıl gün = 2.00028; J2 $\dot\Omega=-0.0388°/gün$ (SPS PS nominal −0.0402°/gün [18]), nodal periyot 43\,076.0 s → 2.0003 tur/yıldızıl gün. Yani **2:1 tekrar** aynen geçerli; düğüm yıldızıl günde bir kez başa döner. Ground track'in GLAN'ı sabittir; SPS PS bunu "ground track repeating orbit with a period of half a sidereal day" diye tanımlar [18].

**500 km SSO:** $i=97.40°$, $T=94.62$ min, 15.22 tur/gün. 400 km SSO: 97.03°; 700 km: 98.19°.

### 6.3 Yer izi tabloları (sayısal)

**ISS 400 km, 51.6°, iki-cisim, düğüm 2026-12-27 00:00 UTC'de 0°E'de ($\Omega=\text{GMST}$):** (5.2) ile:

| $u$ (°) | $t$ (s) | $\varphi$ (°) | $\lambda$ (°) |
|---:|---:|---:|---:|
| 0 | 0 | 0.00 | 0.00 |
| 30 | 463 | 23.07 | 17.80 |
| 60 | 926 | 42.74 | 43.23 |
| 90 | 1388 | 51.60 | 84.20 |
| 120 | 1851 | 42.74 | 125.17 |
| 180 | 2777 | 0.00 | 168.40 |
| 270 | 4165 | −51.60 | −107.40 |
| 360 | 5554 | 0.00 | −23.20 |

Son satır: bir turda düğüm 23.20° batıya. J2 ile (5.5) kullanılırsa $\Omega$ 0.32° daha batıya, tur süresi 4.3 s kısalır → −23.5°.

**SSO 786 km, 98.54°, aynı epoch:** $u=0$: (0°, 0°); $u=90$: (81.46°N, −96.30°); $u=180$: (0°, 167.39°); $u=270$: (81.46°S, 71.09°); $u=360$: (0°, −25.21°). Retrograde olduğu için en yüksek enlem 81.46°; tur başına batıya 25.2°; 143 turda 360° tamamlanır → 10 gün. Ekvator iz aralığı $360/143=2.517°=280$ km; Sentinel-2 swath 290 km ile örtüşür [47][hesaplandı].

**GPS 12 s:** $u=0,90,180,270,360$ → (0,0), (55°, 45.005°), (0, 90.010°), (−55°, 135.015°), (0, −179.98°). İki turda (bir yıldızıl gün) 0'a döner; 2:1.

### 6.4 Doğruluk bütçesi (bizim araç için)

| Kaynak | 400 km'de etki | 800 km | GEO | Karar |
|---|---:|---:|---:|---|
| UTC'yi TT sanmak | 530 km | 530 km | 530 km | **Asla**; epoch'u TT'ye çevir |
| TDB−TT atlama | 13 m | 13 m | 13 m | Atla |
| UT1−UTC atlama (0.9 s) | 0.42 km | 0.42 km | 0.42 km | Veri varsa kullan; yoksa UTC≈UT1 |
| Presesyon (J2000→2026) | 44.6 km | 45 km | 277 km | ECI'yi of-date tanımla; J2000 elemanı için düzelt |
| Nütasyon | 0.57 km | 0.6 km | 3.5 km | Atla (görsel) |
| Kutup hareketi | 10 m | 10 m | 10 m | Atla |
| Jeodezik–jeosentrik enlem | ≈21 km (0.19°) | aynı | aynı | WGS84 (3.8) kullan |
| Yüksek harmonikler (J3, J4, …) | ~0.1–1 km/gün | ~0.1–1 km/gün | — | J2+ (opsiyonel) veya "görsel" etiketi |
| Sürükleme (<600 km) | ~0.05–0.5 km/gün | ~mm–m/gün | — | Atmosfer modülü (08) |
| Işık zamanı | ≤60 m | ≤50 m | ≤0.75 km | İsteğe bağlı iterasyon |

Rakamlar: presesyon 50.29″/yr × 26.99 yr = 1357″ = 0.377°; $\times r$ (6778 → 44.6 km; 42164 → 277 km). Nütasyon 17.2″ = 8.34e-5 rad → 0.565 km @ 6778. Kutup 0.3″ → 9.9 m @ 6378.

---

## 7. CAD / web için öneriler (E30 aracı)

### 7.1 Modül mimarisi

| Modül | Sorumluluk | Ana fonksiyonlar |
|---|---|---|
| `time_scales` | UTC↔TAI↔TT↔TDB, UT1, JD/MJD, ERA, GMST, GAST | `jd_utc()`, `tai_from_utc()`, `tt_from_utc()`, `tdb_minus_tt()`, `era_rad()`, `gmst06_rad()`, `epoch_state(utc_dt)` |
| `frames` | ECI↔ECEF, ECEF↔ENU, jeodezik↔ECEF, perifokal | `eci_to_ecef(r,v,theta)`, `ecef_to_enu(r,site)`, `geodetic_to_ecef(phi,lam,h)`, `ecef_to_geodetic(x,y,z)`, `elements_to_eci()` |
| `groundtrack` | Yer izi örnekleme, dateline bölme, J2'li ortalama elemanlar | `ground_track(sat, epoch, duration, step)`, `subsatellite_point()` |
| `visibility` | AER, maske, geçiş aralıkları, ışık zamanı | `look_angles()`, `passes(site, sat, t0, t1, mask)` |
| `presets` | Landsat/Sentinel/GPS/ISS/Molniya sayısal örnekleri | sabit setler (§5.4) |

**Zaman çizelgesi:** içeride tek doğrusal zaman `t_TT` (epoch'tan saniye) tut; görüntüleme için UTC etiketi ayrı taşı. Her karede $\theta$'yı **sıfırdan** `ERA(JD_UT1)` ile hesapla; $\theta$'ya kare başına $\omega_E\Delta t$ ekleyerek biriktirme (birikimli hata). Kısa simülasyonda $\theta(t)=\theta_0+\omega_E(t-t_0)$ kabul edilebilir çünkü UT1 ile TT'nin hız farkı günlük uzunluk değişiminden (LOD) gelir: tipik 1 ms/gün → 0.015″/gün; uzun simülasyonda EOP'lu ERA kullan.

**Kullanıcı girdileri:** (i) UTC tarih-saat (ISO 8601; artık saniye farkındalığı; tarayıcı `Date` nesnesi artık saniye bilmez → kendi dönüşümünü kullan); (ii) fırlatma/istasyon noktası $\varphi,\lambda,h$ (jeodezik, WGS84); (iii) yörünge elemanları ve epoch (veya TLE); (iv) J2 ve atmosfer anahtarları; (v) görünürlük maskesi $\epsilon$ ve gözlem süresi.

**Doğruluk sınırları (ürün iddiası):** "iki-cisim+J2, görsel; konum hatası LEO'da saat başına km mertebesi, uzun vadede sürükleme baskın" yazılmalı. EOP/artık saniye tablosu sabit bir sürümle gömülmeli (çevrimdışı çalışma); "2026-12-27 EOP tablosu" etiketi.

### 7.2 Sahne / CAD geometrisi

- Dünya: WGS84 elipsoidi ($a$, $b$); yüzey $(\varphi,\lambda,0)\to$ ECEF; doku $360×180$ lat/lon. Üç boyutlu sahnede birim 1000 km (Three.js), ölçek $10^{-6}$.
- Yörünge: ECI'de $Q$ ile elips; Dünya'yı $\theta(t)$ ile döndürmek yerine sahneyi ECEF'te tutup yörüngeyi $-\theta$ ile döndürmek eşdeğerdir; yer izi için mutlaka ECEF kullan.
- Yer izi: $\Delta u\le0.5°$ örnekle (LEO'da $\sim$60 km, yüzeyde $\sim$1 dk); dateline'ı $|\Delta\lambda|>180°$ kırılmasıyla böl; izi yüzeye + $\delta$ (100 m görsel) ya da uydu yüksekliğinde çiz; her tur ayrı renk/şeffaflık. Alt uydu noktası işaretçisi + yükseklik çizgisi.
- Görünürlük konisi: istasyon çevresinde $\psi_{\max}$ yarıçaplı daire (yerel düzlemde elips); geçişte $\rho(t)$, $El(t)$ grafiği.
- Fırlatma: ENU üçlüsü, azimut yayı, $v_{\rm yer}$ oku; (4.1)–(4.2) ile anlık hedef.
- Kamera: ECI takip (yörünge sabit) veya yer sabit (iz sabit) modları; sürükleyerek zaman kaydırma (scrub) $t_{\rm TT}$'ye bağlanır.

### 7.3 Testler (minimum)

1. ERFA: `ERA(2007-10-15 00:00 UT1)` = 0.4022837240028158 rad; `GMST06(2006-01-01 00:00 UT1/TT)` = 1.754174971870091 rad [14].
2. J2000: GMST06 = 280.4606224°, ERA = 280.4606184°.
3. 2026-12-27: ERA 95.1476°, GMST06 95.4934°, JD 2461401.5.
4. WGS84 roundtrip: (41.0082°, 28.9784°, 0) → (4216541.98, 2335189.80, 4163110.43) m → aynı.
5. ENU/AER: İstanbul → 42°E GEO → (160.57°, 40.77°, 37 714 km).
6. Fırlatma: Cape Canaveral → 51.6°: 44.98° atalet / 42.75° yer.
7. Yer izi: ISS bir turda −23.20° (Kepler) / −23.5° (J2); SSO 786: 143 turda 360°; GPS 2 turda dönüş.
8. Görünürlük: 400 km, 10° maske, tepeden geçiş → (4.4) 372.6 s vs simülasyon 393–397 s.

---

## 8. Python notları

### 8.1 Zaman dönüşümleri

```python
import math, bisect

# IERS Leap_Second.dat (yürürlük MJD, TAI-UTC) -- 2026-07 Bulletin C72
LEAPS = [(41317,10),(41499,11),(41683,12),(42048,13),(42413,14),(42778,15),
         (43144,16),(43509,17),(43874,18),(44239,19),(44786,20),(45151,21),
         (45516,22),(46247,23),(47161,24),(47892,25),(48257,26),(48804,27),
         (49169,28),(49534,29),(50083,30),(50630,31),(51179,32),(53736,33),
         (54832,34),(56109,35),(57204,36),(57754,37)]

def tai_minus_utc(mjd):
    """UTC'nin o MJD'sindeki Delta AT (s). Artik saniye aninda ayrim gerekir."""
    i = bisect.bisect_right(LEAPS, (mjd, 10**9)) - 1
    return LEAPS[max(i, 0)][1] if i >= 0 else 10.0

def jd_from_ymdhms(y, m, d, hh=0, mm=0, ss=0.0):
    day = d + (hh + (mm + ss/60.0)/60.0)/24.0
    if m <= 2:
        y -= 1; m += 12
    A = y // 100
    B = 2 - A + A // 4
    return int(365.25*(y+4716)) + int(30.6001*(m+1)) + day + B - 1524.5

def era_rad(jd_ut1):
    du = jd_ut1 - 2451545.0
    f = (jd_ut1 - math.floor(jd_ut1))
    return (2*math.pi*(f + 0.7790572732640 + 0.00273781191135448*du)) % (2*math.pi)

def gmst06_rad(jd_ut1, jd_tt):
    t = (jd_tt - 2451545.0)/36525.0
    poly = (0.014506 + (4612.156534 + (1.3915817 + (-0.00000044
            + (-0.000029956 + (-0.0000000368)*t)*t)*t)*t)*t)
    return (era_rad(jd_ut1) + poly/3600.0*math.pi/180.0) % (2*math.pi)

def tdb_minus_tt_s(jd_tt):
    t = (jd_tt - 2451545.0)/36525.0
    g = 628.3076*t + 6.2401
    return 0.001657*math.sin(g) + 0.000022*math.sin(575.3385*t + 4.2970)
```

Notlar: `era_rad` sabit yüzyılda `du` büyükse birim kaybeder; SOFA/ERFA gibi iki parçalı JD kullan veya `f + ... + 0.0027378...*du` formunu koru (yukarıdaki gibi). `tai_minus_utc` sadece gün ortası içindir; artık saniyenin eklendiği gece yarısı civarı için özel işlem gerekir.

### 8.2 WGS84, ENU, AER

```python
A = 6378137.0; F = 1/298.257223563; B = A*(1-F)
E2 = 2*F - F*F; EP2 = (A*A - B*B)/(B*B)

def geodetic_to_ecef(phi, lam, h=0.0):
    N = A/math.sqrt(1 - E2*math.sin(phi)**2)
    return ((N+h)*math.cos(phi)*math.cos(lam),
            (N+h)*math.cos(phi)*math.sin(lam),
            (N*(1-E2)+h)*math.sin(phi))

def ecef_to_geodetic(x, y, z):
    lam = math.atan2(y, x); p = math.hypot(x, y)
    th = math.atan2(z*A, p*B)
    phi = math.atan2(z + EP2*B*math.sin(th)**3, p - E2*A*math.cos(th)**3)
    N = A/math.sqrt(1 - E2*math.sin(phi)**2)
    h = p/math.cos(phi) - N
    return phi, lam, h

def ecef_to_enu(dx, dy, dz, phi, lam):
    sl, cl = math.sin(lam), math.cos(lam)
    sp, cp = math.sin(phi), math.cos(phi)
    return (-sl*dx + cl*dy,
            -sp*cl*dx - sp*sl*dy + cp*dz,
            cp*cl*dx + cp*sl*dy + sp*dz)

def aer(dr_ecef, phi, lam):
    E, N, U = ecef_to_enu(*dr_ecef, phi, lam)
    rho = math.sqrt(E*E + N*N + U*U)
    return math.degrees(math.atan2(E, N)) % 360.0, math.degrees(math.asin(U/rho)), rho
```

### 8.3 Yer izi ve J2'li tekrar

```python
MU = 398600.4418; RE = 6378.137; J2 = 1.08262668e-3; WE = 7.2921150e-5
TROP_DAY = 365.2422

def j2_rates(a, e, i):
    p = a*(1-e*e); n = math.sqrt(MU/a**3); k = n*J2*(RE/p)**2
    return n, -1.5*k*math.cos(i), 0.75*k*(5*math.cos(i)**2-1), \
           n + 0.75*k*math.sqrt(1-e*e)*(3*math.cos(i)**2-1)

def subsatellite_point(a, i, Omega, u, theta):
    lat_gc = math.asin(math.sin(i)*math.sin(u))
    lon = Omega + math.atan2(math.cos(i)*math.sin(u), math.cos(u)) - theta
    return lat_gc, (lon + math.pi) % (2*math.pi) - math.pi

def sso_inclination(h):
    a = RE + h; n = math.sqrt(MU/a**3)
    w_sun = 2*math.pi/(TROP_DAY*86400.0)
    return math.degrees(math.acos(-w_sun/(1.5*n*J2*(RE/a)**2)))

def rev_per_day_s(h):
    i = math.radians(sso_inclination(h)); a = RE + h
    n, raan, argp, Mdot = j2_rates(a, 0.0, i)
    return 86400.0/(2*math.pi/(Mdot + argp))   # SSO'da TE = 86400 s
```

`rev_per_day_s`'de `j2_rates`'in üçüncü dönüşü $\dot\omega$ (`argp`) olduğundan nodal hız `Mdot+argp`'dir; SSO'da nodal gün tam 86400 s olduğu için oran doğrudan `86400/Tn`'dir. 233/16 için kök $h=699.6$ km, 143/10 için 786.1 km bulunur.

### 8.4 Doğrulama değerleri (tablo)

| Test | Girdi | Beklenen | Kaynak |
|---|---|---|---|
| ERA | 2007-10-15 00:00 UT1 (MJD 54388) | 0.4022837240028158 rad | [14] |
| GMST06 | 2006-01-01 00:00 UT1=TT (MJD 53736) | 1.754174971870091 rad | [14] |
| ERA at J2000 | JD 2451545.0 UT1 | 280.4606184° | (2.7) |
| GMST06 at J2000 | JD 2451545.0 UT1/TT | 280.4606224° | (2.8) |
| ERA 2026-12-27 | JD 2461401.5 − 0.1176 s (UTC→UT1) | 95.1476° | hesap |
| GMST06 2026-12-27 | aynı + TT 69.184 s | 95.4934° | hesap |
| WGS84 | 41.0082°N 28.9784°E h=0 | 4216541.98, 2335189.80, 4163110.43 m | hesap |
| ENU/AER | İstanbul → GEO 42°E | 160.57°, 40.77°, 37 714 km | hesap |
| TDB−TT | 2026-12-27 | −0.23 ms | (2.4) |

---

## 9. Toplu formül tablosu

| Amaç | Formül | Denk. |
|---|---|---|
| UTC→TAI | $\text{TAI}=\text{UTC}+\Delta AT$ | (2.1) |
| TAI→TT | $\text{TT}=\text{TAI}+32.184$ s | (2.1) |
| TT→TDB | $+0.001657\sin g+0.000022\sin 2g$ s | (2.4) |
| UTC→UT1 | $+(\text{UT1}-\text{UTC})$, $\lvert\cdot\rvert<0.9$ s | (2.6) |
| $\Delta T$ | $32.184+\Delta AT-(\text{UT1}-\text{UTC})$ | (2.6) |
| ERA | $2\pi(0.7790572732640+1.00273781191135448D_U)$ | (2.7) |
| GMST06 | ERA + (0.014506+4612.156534T+…)$''$ | (2.8) |
| GPS | $\text{TAI}-19$ s | — |
| JD | gün sayımı; J2000 = 2451545.0 TT | §2.4 |
| ECI→ECEF | $\mathcal R_3(\theta)$; tam: $W^TR_3(\text{ERA})Q^T$ | (3.1),(3.4) |
| Hız | $\mathbf v_{\rm ECEF}=\mathcal R_3\mathbf v_{\rm ECI}-\omega_E\times\mathbf r$ | (3.5) |
| Jeodezik→ECEF | $(N+h)\cos\varphi\cos\lambda,\ldots$ | (3.10) |
| ECEF→jeodezik | Bowring $\vartheta=\operatorname{atan2}(za,pb)$ | (3.11) |
| ECEF→ENU | $R_{\rm ENU}(\varphi,\lambda)$ | (3.13) |
| AER | $\arcsin(U/\rho)$, $\operatorname{atan2}(E,N)$ | (3.14) |
| Fırlatma eğimi | $\cos i=\cos\varphi\sin A$ | (4.1) |
| Dönen Dünya azimutu | $\tan A_g=(v\cos i/\cos\varphi-\omega_E r_\perp)/v_N$, $r_\perp=(N+h)\cos\varphi$ | (4.2) |
| Ufuk açısı | $\psi_{\max}=\arccos(\frac{R}{R+h}\cos\epsilon)-\epsilon$ | (4.3) |
| Geçiş süresi | $2/n\arccos(\cos\psi_{\max}/\cos\psi_{\min})$ | (4.4) |
| Işık zamanı | $\tau_{k+1}=\lVert r_{\rm sat}(t_r-\tau_k)-r_{\rm yer}\rVert/c$ | (4.5) |
| Yer izi | $\varphi=\arcsin(\sin i\sin u)$, $\lambda=\Omega+\operatorname{atan2}(\cos i\sin u,\cos u)-\theta$ | (5.2) |
| Batıya kayma | $-360°T/T_{\rm sid}$ | (5.3) |
| J2 | $\dot\Omega,\dot\omega,\dot M$ | (5.5),(5.6) |
| Nodal periyot | $2\pi/(\dot M+\dot\omega)$ | (5.7) |
| Nodal gün | $2\pi/(\omega_E-\dot\Omega)$ | (5.8) |
| Tekrar | $R(\omega_E-\dot\Omega)=D(\dot M+\dot\omega)$ | (5.9) |
| SSO | $\dot\Omega=+360°/365.2422$ g; $\cos i=-\omega_\odot/[\frac32 nJ_2(R/a)^2]$ | (5.10),(5.11) |
| LTAN | $12^{\rm h}+(\Omega-\alpha_\odot)/15°$ | (5.12) |

---

## 10. Kaynaklar

> Erişim: 2026-12-27. Kitap bağlantıları yayıncı sayfalarıdır; denklemlerin çoğu yukarıdaki açık kaynaklardan okunmuştur. Korsan arşiv kullanılmadı.

**Zaman ölçekleri, artık saniye, EOP**
[1] IERS, *Bulletin C 72*, 6 Temmuz 2026 (Aralık 2026 sonunda artık saniye yok) — https://hpiers.obspm.fr/iers/bul/bulc/bulletinc.dat
[2] IERS, *Leap_Second.dat* (Bulletin C 72 ile güncel, 2027-06-28'e kadar) — https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat
[3] IERS Earth Orientation Center, *Leap second* — https://hpiers.obspm.fr/eop-pc/index.php?id=leapsecond
[4] IERS, *finals2000A.all / finals.all.iau2000.txt* (EOP: $x_p,y_p$, UT1−UTC) — https://datacenter.iers.org/data/latestVersion/finals.all.iau2000.txt
[5] NIST, *Leap second and UT1-UTC information* — https://www.nist.gov/pml/time-and-frequency-division/time-realization/leap-seconds
[6] G. H. Kaplan, *The IAU Resolutions on Astronomical Reference Systems, Time Scales, and Earth Rotation Models*, USNO Circular 179 (2005) — https://aa.usno.navy.mil/downloads/Circular_179.pdf
[7] USNO, *Terrestrial Time (TT)* — https://aa.usno.navy.mil/faq/TT
[8] USNO, *Astronomical Almanac Glossary* — https://aa.usno.navy.mil/faq/asa_glossary
[9] USNO, *Definitions of Systems of Time* — https://www.cnmoc.usff.navy.mil/Our-Commands/United-States-Naval-Observatory/Precise-Time-Department/The-USNO-Master-Clock/Definitions-of-Systems-of-Time/
[10] USNO/MAIA, *EO values / Conversions* — https://maia.usno.navy.mil/information/eo-values
[11] G. Petit & B. Luzum (eds.), *IERS Conventions (2010)*, Bölüm 5 — https://iers-conventions.obspm.fr/content/chapter5/icc5.pdf
[12] *IERS Technical Note 36* (tam metin) — https://www.iers.org/fileadmin/SharedDocs/Publikationen/EN/IERS/Publications/tn/TechnNote36/tn36.pdf
[13] ERFA, `src/era00.c` — https://github.com/liberfa/erfa/blob/master/src/era00.c
[14] ERFA, `src/t_erfa_c.c` (Era00, Gmst06 doğrulama değerleri) — https://raw.githubusercontent.com/liberfa/erfa/master/src/t_erfa_c.c
[15] IAU SOFA, *SOFA Time Scale and Calendar Tools* — https://starlink.eao.hawaii.edu/star/share/sofa/sofa_ts_c.pdf
[16] L. Fairhead & P. Bretagnon, *An analytical formula for the time transformation TB–TT*, A&A 229, 240 (1990) — https://articles.adsabs.harvard.edu/pdf/1990A%26A...229..240F
[17] ESA Navipedia, *Transformations between Time Systems* — https://gssc.esa.int/navipedia/index.php/Transformations_between_Time_Systems
[18] US, *GPS Standard Positioning Service Performance Standard*, 5. baskı (2020) — https://www.gps.gov/sites/default/files/2025-07/2020-SPS-performance-standard.pdf
[19] ESA Navipedia, *GPS Space Segment* — https://gssc.esa.int/navipedia/index.php/GPS_Space_Segment
[20] M. Allison & R. Schmunk, *Mars24 Sunclock — Technical Notes on Mars Solar Time* (NASA GISS) — https://www.giss.nasa.gov/tools/mars24/help/notes.html
[21] NASA GISS, *Mars24 Sunclock — Algorithm and Worked Examples* — https://www.giss.nasa.gov/tools/mars24/help/algorithm.html
[22] NASA NSSDC, *Planetary Fact Sheet (Metric)* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
[23] NASA NSSDC, *Mercury Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/mercuryfact.html
[24] NASA NSSDC, *Venus Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/venusfact.html
[25] NASA NSSDC, *Earth Fact Sheet* — https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html

**Çerçeveler, jeodezi, presesyon**
[26] ESA Navipedia, *Ellipsoidal and Cartesian Coordinates Conversion* — https://gssc.esa.int/navipedia/index.php/Ellipsoidal_and_Cartesian_Coordinates_Conversion
[27] ESA Navipedia, *Transformations between ECEF and ENU coordinates* — https://gssc.esa.int/navipedia/index.php/Transformations_between_ECEF_and_ENU_coordinates
[28] OSGeo PROJ, `src/conversions/cart.cpp` (Bowring yöntemi) — https://github.com/OSGeo/PROJ/blob/master/src/conversions/cart.cpp
[29] D. Vallado, P. Crawford, R. Hujsak, T. Kelso, *Revisiting Spacetrack Report #3: Rev 3*, AIAA 2006-6753 (TEME tanımı) — https://celestrak.org/publications/AIAA/2006-6753/AIAA-2006-6753-Rev3.pdf
[30] D. Vallado, `ecef2eci.m` (hız taşıma terimi) — https://github.com/poliastro/vallado-software/blob/master/matlab/ecef2eci.m
[31] G. H. Kaplan, *The IAU Resolutions on Astronomical Reference Systems, Time Scales, and Earth Rotation Models* (arXiv:astro-ph/0602086; presesyon/nütasyon tablosu) — https://arxiv.org/abs/astro-ph/0602086
[32] IERS, *Explanatory Supplement to IERS Bulletin A and Bulletin B/C* — https://hpiers.obspm.fr/iers/bul/bulb_new/Explanatory_Supplement.pdf
[33] NGA, *Earth Gravitational Model 2008 (EGM2008)* — https://earth-info.nga.mil/GandG/wgs84/gravitymod/egm2008/egm08_wgs84.html
[34] UN-GGCE, *Height datums and geoid models* (2026) — https://www.un.org/globalgeospatial/sites/default/files/2026-04/3_2_1_-_height_datums_and_geoid_models.pdf
[35] D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, Microcosm Press (2013) (yayıncı sayfası; yazılım/errata) — https://microcosmpress.com/publishing/fundamentals-of-astrodynamics-and-applications-fourth-edition/
[36] O. Montenbruck & E. Gill, *Satellite Orbits — Models, Methods and Applications*, Springer (2000) (DOI sayfası; doğrudan erişilemedi, arka plan kitabı) — https://doi.org/10.1007/978-3-642-58351-3

**Fırlatma, görünürlük, ışık zamanı**
[37] PolyU AAE Virtual Lab, *Launch Site, Azimuth & Inclination* — https://www.polyu.edu.hk/aae/AAEVirtualLab/modules/launch-ascent/azimuth.html
[38] OrbiterWiki, *Launch Azimuth* (dönen Dünya düzeltmesi) — https://www.orbiterwiki.org/wiki/Launch_Azimuth
[39] AGI/STK, *Light Time Delay and Apparent Position* — https://help.agi.com/stk/LinkedDocuments/LightTimeDelayandApparentPosition.pdf
[40] Stanford NavLab, *LuPNT — GNSS Measurement Model* (ışık zamanı iterasyonu) — https://stanford-navlab.github.io/LuPNT/math/gnss_measurements.html
[41] MIT OCW 12.540, *Lecture 14: Light-time iteration* — https://ocw.mit.edu/courses/12-540-principles-of-the-global-positioning-system-spring-2012/c35dc83104f2e0231e672d45c6c9a540_MIT12_540S12_lec14.pdf

**Yer izi, SSO, tekrar, özel yörüngeler**
[42] NEXUS EDU, *Ground Tracks and Orbit Regimes* — https://getnexusedu.com/course/orbital-mechanics/3/trace-on-the-ground
[43] NASA JSC, *Space Station Orbit Tutorial* — https://eol.jsc.nasa.gov/Tools/orbitTutorial.htm
[44] NASA, *A Researcher's Guide to Earth Observations* (ISS, 2020) — https://www.nasa.gov/wp-content/uploads/2016/05/earth-observations-2020-tagged.pdf
[45] AIAA Houston, *Earth Orbits With Repeating Ground Tracks* — http://www.aiaahouston.org/Horizons/RepeatGTr0.pdf
[46] TAT-C, *Global Revisit Validation: Landsat 8 and Sentinel-2* — https://tatc.readthedocs.io/en/stable/validation/coverage/ValidateRevisitLandsatSentinel2.html
[47] ESA SentiWiki, *S2 Mission* — https://sentiwiki.copernicus.eu/web/s2-mission
[48] ESA, *Sentinel-2 SP-1322/2* — https://sentinels.copernicus.eu/documents/247904/349490/S2_SP-1322_2.pdf
[49] NASA Science, *Landsat 8* — https://science.nasa.gov/mission/landsat-8/
[50] USGS, *Landsat 8* — https://www.usgs.gov/landsat-missions/landsat-8
[51] USGS, *Landsat Acquisitions* (WRS-2: 233 path, 16 gün) — https://www.usgs.gov/landsat-missions/landsat-acquisitions
[52] S. D. Miller, C. L. Combs, S. Q. Kidder, *Assessing Moonlight Availability…* (LTAN formülü, J. Atmos. Oceanic Technol.) — https://rammb2.cira.colostate.edu/wp-content/uploads/2024/08/Miller_312e83c6ca7cccbd5a8305c793fbd4ea1ab5.pdf
[53] AMS Glossary of Meteorology, *nodal period* — https://glossary.ametsoc.org/wiki/nodal-period/
[54] *Eclipse-minimising sun-synchronous orbits in a mean-Sun rotating frame*, arXiv:2611.19726 (2026) — https://arxiv.org/abs/2611.19726
[55] NASA Earth Observatory, *Catalog of Earth Satellite Orbits* — https://science.nasa.gov/earth/earth-observatory/catalog-of-earth-satellite-orbits/
[56] A. H. Ang, *Special Orbits* (Spacecraft Dynamics, Lecture 12: Molniya/Tundra) — https://www.angadhn.com/SpacecraftDynamics/orbital-mechanics/Lecture12/Lecture12.html
[57] J. Space, *SatelliteAnalysis.jl — Sun-Synchronous Orbits* — https://juliaspace.github.io/SatelliteAnalysis.jl/stable/man/orbits/sun_synchronous_orbits/
[58] NASA, *International Space Station Frequently Asked Questions* — https://www.nasa.gov/international-space-station-frequently-asked-questions/
[59] *Geosynchronous inclined orbits for high-latitude communications*, Acta Astronautica (2017) (Tundra $e\approx0.26$, Molniya $e\approx0.75$) — https://doi.org/10.1016/j.actaastro.2017.09.014

---

## 11. Notlar, sınırlar, doğrulanamayanlar

- **Kullanıcı sorusundaki "ISS 16 günde 233 tur":** doğrulanamadı; kaynaklar ISS için 15.5–15.6 tur/gün ve ~3 günlük yaklaşık tekrar (46 tur, 394.5 km) diyor [43][44][45]. 233 tur/16 gün = 14.5625 tur/gün → Landsat sınıfı 705 km, 98.2° yörünge [46][49][51]. Bu not 233/16'yı Landsat olarak düzeltir.
- **EOP 2026-12-27 değerleri tahmindir** ("P" satırı); son gözlem 2026-12-24'tür. UT1−UTC için ±1 ms, $x_p,y_p$ için ±1–2 mas belirsizlik beklenir [4].
- **J2'li RGT çözümü** birinci mertebedir; Landsat için 5–6 km sapma yüksek harmonikler + donmuş yörünge + istasyon korumasındandır. Sentinel-2 ve Sentinel-1'de tesadüfî tam uyum, modelin doğruluğunun kanıtı değil, görevlerin bu basit tasarım denklemiyle boyutlandırıldığının göstergesidir.
- **GMST06 ile GMST82 farkı** bu tarihte −0.06″; daha eski tarihlerde fark büyür (iki presesyon modeli arasındaki fark 0.3″/yüzyıl). TLE/TEME işlerinde GMST82, IAU 2006 işlerinde GMST06 kullanılmalı; karıştırma 2026'da önemsiz, 2050'de ~0.1″.
- **"TDB−TT ≤ 1.7 ms"** uzun vadede değil, birkaç bin yıl için doğrudur; çok uzun zaman aralıklarında TDB'yi TCB üzerinden tanımlamak gerekir [6][15].
- **Güneş konumu/LTAN:** LTAN formülü ortalama Güneş'e göredir; gerçek overpass yerel saatinde mevsimsel EOT kayması (±16 dk) görülür. 30° enlem dışındaki görevlerde LTDN/LTAN seçimi ayrıca güneş yüksekliği ve tutulma optimizasyonu gerektirir [52][54].
- **Presesyon:** "ECI = J2000" kullanılıp GMST06 of-date ile dönüşüm yapılırsa 2026'da 0.377° sistematik boylam hatası oluşur; bu notta önerilen "ECI = MOD of date" bunu önler ama kullanıcı elemanları J2000'de girerse uygulama uyarı vermelidir.
- **Genişletici:** Ay veya diğer gezegenler için aynı formüller $\omega_E\to\omega$, $R\to R_{\rm gezegen}$, $\mu\to\mu_{\rm gezegen}$, $J_2\to J_{2,\rm gezegen}$ ile kullanılabilir; ancak "yıldızıl gün / güneş günü" ayrımı ve Mars MSD'si gibi gezegene özgü tanımlar eklenmelidir (§2.6).

---

## 12. Formülden koda: özet akış

```
kullanıcı: UTC(t) ──► JD_UTC ──► TAI (+ΔAT) ──► TT (+32.184) ──► t_TT
                                    │                    │
                                    └─► UT1 (+DUT1) ─────┴─► θ_ERA / GMST06
yörünge elemanları (epoch) ──► J2 ort. elemanlar ──► Kepler(M,E,ν) ──► r_ECI
r_ECI ──► R3(θ) ──► r_ECEF ──► (φ,λ,h) ──► yer izi / sarım
r_ECEF − r_site ──► ENU ──► (Az, El, ρ) ──► geçiş penceresi
sahne: ECEF dünya + ECI yörünge (R3(−θ)) + iz katmanı + görünürlük konisi
```
