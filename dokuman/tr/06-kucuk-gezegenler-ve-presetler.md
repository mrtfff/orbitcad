# 06 — Küçük Gezengenekler, Fiziksel Sınırlar ve Gerçekçi Presetler

> **Kapsam:** "Boyutunu ve yer çekimini ayarlayabildiğimiz gezegencikler/toplar/küreler" fikrinin fiziği: $R$, $M$, $g$, $\rho$ arasındaki bağlantı; küçük cisimlerde yer çekimi ve yörünge hızlarının ölçeği; hangi parametre kombinasyonlarının fiziksel olarak mümkün olduğu; gerçek gezegen/uydular ve küçük "gezengenek" presetleri; hidrostatik yuvarlaklaşma, dönme kırılması ve kütle–yarıçap ilişkileri.
>
> **İlgili dosyalar:** `arastirma/12-kucuk-gezegenler-presetler.md`, `arastirma/01-gravitasyon-temelleri.md`; formüller `S01–S06`, `G05–G11`, `O01–O02`; kod `planet.py`, `presets.py`; veri `python3 arac/hesapla.py presets --json`.

## 6.1 Bağlantılı parametreler: R, M, g, ρ

Dört nicelikten **herhangi ikisi bağımsızdır**; diğer ikisi türetilir. Kullanılan tanımlar:

- $R$: **hacim ortalaması yarıçap** (kürede yarıçap; oblate'te $R=(R_e^2R_p)^{1/3}$).
- $M$: kütle [kg].
- $g$: **gravitasyonel yüzey çekimi** $g=GM/R^2$ [m/s²] (merkezkaç ve J2 düzeltmesi yok; "bağlantılı parametre" budur).
- $\rho$: ortalama yoğunluk $\rho=M/(\frac43\pi R^3)$ [kg/m³].

$$\boxed{g=\frac{GM}{R^2}=\frac43\pi G\rho R},\qquad \boxed{\rho=\frac{M}{\frac43\pi R^3}},\qquad \boxed{M=\frac{gR^2}{G}=\frac43\pi\rho R^3}.$$

| Verilen ikili | Türetilenler |
|---|---|
| $R, M$ | $g=GM/R^2$, $\rho=3M/(4\pi R^3)$ |
| $R, g$ | $M=gR^2/G$, $\rho=3g/(4\pi GR)$ |
| $R, \rho$ | $M=\frac43\pi\rho R^3$, $g=\frac43\pi G\rho R$ |
| $M, \rho$ | $R=\left(\frac{3M}{4\pi\rho}\right)^{1/3}$, $g=GM/R^2$ |
| $M, g$ | $R=\sqrt{GM/g}$, $\rho=3g/(4\pi GR)$ |
| $g, \rho$ | $R=\frac{3g}{4\pi G\rho}$, $M=\frac{gR^2}{G}=\frac{9g^3}{16\pi^2G^3\rho^2}$ |

**Ölçek analizi:** $R$ sabitken $g,\rho\propto M$; $\rho$ sabitken $g\propto R$, $M\propto R^3$; $g$ sabitken $R\propto1/\rho$, $M\propto1/\rho^2$. Yani "Dünya çekimini koruyup küçültmek" yoğunluğu $1/R$ ile artırmayı gerektirir.

**Doğrulama:** `verify.py` kontrol 02'de dört dönüşüm zinciri (R+M → R+g → g+ρ → M+ρ) en büyük bağıl hata $1.8\times10^{-15}$ verir. Dünya için $R=6371.0$ km, $GM=3.986004418\times10^{14}$ m³/s², $M=GM/G=5.97221967\times10^{24}$ kg, $g=9.82025$ m/s², $\rho=5513.4$ kg/m³.

**"Hangi yarıçap?" uyarısı:** Dünya'da ortalama $R=6371.0$ km, ekvator $6378.137$ km, kutup $6356.752$ km'dir; Jüpiter'de ekvator/ortalama oranı %2'yi aşar. NASA'nın kaçış hızı tabloları Dünya/Ay/Mars için ortalama, Jüpiter için ekvator yarıçapıyla uyumludur. Aracımız her zaman "hangi R ile hesaplandığını" `R_mean_m` ve `escape_speed_surface` alanlarında açıkça raporlar.

## 6.2 Küçük "gezengenek" ölçeği

Küresel, düzgün yoğunluklu bir cisim için:

$$\boxed{g=\frac43\pi G\rho R},\qquad v_c(R)=\sqrt{\frac43\pi G\rho}\,R,\qquad v_{\rm esc}(R)=\sqrt{\frac83\pi G\rho}\,R=\sqrt2\,v_c.$$

$R$ ve $\rho$ sabitken hızlar $R$ ile doğru orantılıdır; yörünge periyodu $T=2\pi\sqrt{R^3/(GM)}=\sqrt{3\pi/(G\rho)}$ yalnızca yoğunluğa bağlıdır. Düzgün yoğunlukta $g\propto R$ olduğundan küçük cisimlerde çekim çok zayıftır.

### 6.2.1 Küçük gezengenek tablosu (araç presetleri)

| Cisim | $R$ | $\rho$ (kg/m³) | $M$ (kg) | $g$ (m/s²) | $v_c$ | $v_{\rm esc}$ | $T_{\min}$ (dönme kırılması) |
|---|---|---|---|---|---|---|---|
| Kaya topu | 1 m | 2700 | $1.13\times10^4$ | $7.55\times10^{-7}$ | $8.69\times10^{-4}$ m/s | $1.23\times10^{-3}$ m/s | 2.01 sa |
| Kaya topu | 10 m | 2700 | $1.13\times10^7$ | $7.55\times10^{-6}$ | $8.69\times10^{-3}$ m/s | $1.23\times10^{-2}$ m/s | 2.01 sa |
| Kaya gezengeneği | 1 km | 2700 | $1.13\times10^{13}$ | $7.55\times10^{-4}$ | 0.869 m/s | 1.229 m/s | 2.01 sa |
| Demir gezengeneği | 10 km | 7874 | $3.30\times10^{16}$ | $2.20\times10^{-2}$ | 14.84 m/s | 20.98 m/s | 1.18 sa |
| Buz gezengeneği | 100 km | 917 | $3.84\times10^{18}$ | $2.56\times10^{-2}$ | 50.63 m/s | 71.61 m/s | 3.45 sa |
| Kaya gezengeneği | 1000 km | 2700 | $1.13\times10^{22}$ | 0.755 | 868.8 m/s | 1228.7 m/s | 2.01 sa |

1 km kaya gezengeneğinde yörünge hızı 0.87 m/s'dir; bir insan yürüyüşü (~1.4 m/s) bu gezegende kaçış hızını aşar! 1000 km kaya gezengeneğinde $g=0.755$ m/s² (Ay'ın ~%46'sı), $v_{\rm esc}=1.23$ km/s'dir. Dünya benzeri $g=9.80665$ m/s² elde etmek için gereken yoğunluk:

$$\rho=\frac{3g}{4\pi GR}=3.508\times10^{10}\ \mathrm{kg/m^3}\cdot\frac{1\ \mathrm{m}}{R}.$$

| $R$ | Gereken $\rho$ ($g=9.80665$ m/s²) | Yorum |
|---|---|---|
| 1 m | $3.51\times10^{10}$ kg/m³ | osmiyumun (22.590 kg/m³) ~1.55×10⁶ katı; tipik beyaz cüce yoğunluğunun (~10⁹ kg/m³) ~35 katı — fiziksel olarak imkânsız |
| 1 km | $3.51\times10^7$ kg/m³ | osmiyumun ~1550 katı; imkânsız |
| 10 km | $3.51\times10^6$ kg/m³ | osmiyumun ~155 katı; beyaz cüce yoğunluğu (10⁹ kg/m³) bile değil; imkânsız |
| 1000 km | $3.51\times10^4$ kg/m³ | osmiyumun ~1.55 katı; imkânsız |
| 10.000 km | $3.51\times10^3$ kg/m³ | kayadan biraz yoğun; teorik olarak mümkün (Dünya'dan büyük) |

**Gerçek malzemeyle 1 g sınırı:** $\rho\le22.590$ kg/m³ (osmiyum) ile $R\ge1553$ km gerekir; kaya ($\rho\approx2700$ kg/m³) için $R\ge13.000$ km'dir. Yani "küçük ama 1 g çekimli" bir gezegen normal maddeyle mümkün değildir.

**Sonuç:** Araç "matematiksel olarak" her $R>0$ için Dünya çekimi üretebilir; ancak arayüz/docs bu kombinasyonu **fiziksel olarak olağandışı** diye işaretlemelidir. Küçük gezengeneklerde gerçekçi $g$ değerleri 10⁻⁷–1 m/s² mertebesindedir (yoğunluk 900–8000 kg/m³ ve $R\le$ birkaç yüz km için). Daha büyük $g$ için ya daha büyük $R$ ya da egzotik madde (nötron yıldızı vb., bu aracın "gezegen" kapsamı dışı) gerekir.

### 6.2.2 Yörünge ölçeği

Küçük cisimde yörünge hızı düşük olduğundan ($\sim$m/s) tipik fırlatma hızları da düşüktür; aynı zamanda $R$ küçük olduğundan yörünge periyodu dakikalar–saatler mertebesindedir. `gezengenek_1km_kaya` örneği (10 m irtifa, $v=1.05v_c$): $r_0=1010$ m, $v_c=0.8645$ m/s, $v_{\rm esc}=1.2226$ m/s, $e=0.1025$, $a=1.125$ km, $r_a=1.241$ km, $T=143.9$ dk. 1 m'lik kaya topu için aynı yörünge periyodu ~2 sa; hız ~0.87 mm/s.

## 6.3 Hidrostatik denge ve yuvarlaklaşma

Bir cismin kendi kütleçekimiyle küresel/elipsoidal şekle gelmesi için merkez basıncının malzemenin akma dayanımını ($\sigma_{\rm yield}$) aşması gerekir. Düzgün yoğunluk için mertebe:

$$P_c\sim\frac{3GM^2}{8\pi R^4}=\frac{2\pi}{3}G\rho^2R^2.$$

$P_c\gtrsim\sigma_{\rm yield}$ → hidrostatik dengeye yakın (yuvarlak); $P_c\ll\sigma_{\rm yield}$ → düzensiz, "patates" şekilli. Kaya dayanımı ~10–100 MPa, buz ~1–10 MPa mertebesindedir; bu yüzden buzlu cisimler kayalardan daha küçük yarıçapta yuvarlaklaşır. Literatürdeki "patates yarıçapı" ölçeği (not 12): $R_{\rm pot}\approx240\ \mathrm{km}\,(\sigma_y/10\,\mathrm{MPa})^{1/2}(\rho/2.5\,\mathrm{g\,cm^{-3}})^{-1}$; gözlemde buzlu uydular ~200 km, asteroitler ~300 km'den itibaren yuvarlaklaşma eğilimi gösterir.

- Ceres ($R\approx470$ km, kaya-buz karışımı) hidrostatik dengeye çok yakındır ($f\approx0.075$); Vesta ($R\approx261$ km, kaya) değildir.
- Enceladus ($R\approx252$ km, buz, iç ısınma) küresele yakındır ama hidrostatikten hafifçe sapar; Mimas ($R\approx198$ km) için kanıtlar çelişkilidir (şekil hidrostatik değil). Hygiea ($R\approx217$ km) neredeyse Ceres kadar küreseldir.
- Kaba kural: buzlu cisimlerde $R\gtrsim200$ km, kayalıklarda $R\gtrsim300$–$450$ km (termal geçmişe, gözenekliliğe ve dönmeye bağlı; kesin sınır değildir).

Aracımızda tüm presetler **küre** (veya seçilmiş oblate) varsayılır; düzensiz şekilli cisimler (Vesta, Psyche, asteroidler) için küre yalnızca yaklaşımdır. Küçük "gezengenek"lerde gerçek şekil malzeme dayanımıyla belirlenir; $g$ ve yörünge hesapları için küre varsayımı matematiksel modeldir.

## 6.4 Dönme kırılması (breakup) ve en hızlı dönme

Kendi kütleçekimiyle bağlı, düzgün yoğunluklu bir cismin ekvatorunda etkin çekimin sıfır olduğu açısal hız:

$$\boxed{\Omega_{\max}=\sqrt{\frac{\mu}{R^3}}=\sqrt{\frac{4\pi G\rho}{3}}},\qquad \boxed{T_{\min}=\frac{2\pi}{\Omega_{\max}}=\sqrt{\frac{3\pi}{G\rho}}}.$$

| $\rho$ (kg/m³) | Örnek | $T_{\min}$ |
|---|---|---|
| 917 | buz | 3.45 sa |
| 1500 | regolit/asteroit | 2.70 sa |
| 2700 | kaya | 2.01 sa |
| 5514 | Dünya ortalaması | 1.406 sa (84.35 dk) |
| 7874 | demir | 1.18 sa |
| 22.590 | osmiyum | 0.694 sa (41.7 dk) |

Dünya'nın gerçek dönme periyodu 23.93 sa, kırılma sınırının çok üstündedir (güvenli); Güneş'in kütlesiyle ilgili değil, bu formül yoğunluk ve kütleçekimi bağlı cismi içindir. Hızlı dönen asteroitler (ör. birkaç saat periyotlu) malzeme dayanımıyla ayakta kalabilir; akışkan/gevşek cisimler $T_{\min}$'in altına inemez. Maclaurin elipsoidi (düzgün dönüşlü homojen sıvı) için basıklık–dönme ilişkisi 01. bölümde (O11) verilmiştir.

## 6.5 Kütle–yarıçap ilişkileri ve "gezegen" sınırı

Sabit yoğunluk varsayımı $M\propto R^3$ verir; gerçek gezegenlerde yoğunluk kompozisyona ve kütleye göre değişir:

- Kayalık gezegenler (Merkür, Venüs, Dünya, Mars): $\rho\approx3.9$–$5.5$ g/cm³; demir çekirdek oranı arttıkça yoğunluk artar.
- Buz devleri (Uranüs, Neptün): $\rho\approx1.3$–$1.6$ g/cm³; su/amonyak/metano içerir.
- Gaz devleri (Jüpiter, Satürn): $\rho\approx0.7$–$1.6$ g/cm³; kütle arttıkça elektron dejenerasyonu ve kütleçekimsel sıkışma nedeniyle yarıçap neredeyse sabit kalır; hidrojen/helyum gezegenlerinde $R$ yaklaşık $2R_J$ civarında maksimuma ulaşır (Chen & Kipping 2017; Fortney et al. 2007).
- Kütle–yarıçap teorik ilişkileri: Valencia et al. (2006, 2007) kayalık/su gezegenleri; Seager et al. (2007) katı gezegenler; Fortney et al. (2007) gaz devleri; Chen & Kipping (2017) geniş kütle aralığı. Bu ilişkiler kompozisyon ve iç yapı modellerine dayanır; $R$ ve $\rho$ bağımsız seçilmez.
- **Kahverengi cüce / yıldız sınırı:** döteryum yanması ~13 $M_J$ (≈0.012 $M_\odot$), hidrojen yanması ~80 $M_J$ (≈0.075 $M_\odot$) civarında başlar (tanım ve kütle sınırı kaynağa göre değişir; IAU gezegen tanımı Güneş Sistemi için "Güneş etrafında dönen, yuvarlak, yörüngesini temizlememiş" der). Aracımız "gezengenek"leri matematiksel küre olarak ele alır; astrofiziksel sınıflandırma yapmaz.

**Araç için önerilen uyarı eşikleri:** $\rho<100$ kg/m³ veya $\rho>23000$ kg/m³ (osmiyum üstü) → "fiziksel olarak olağandışı yoğunluk"; $R<200$ km → "kendi kütleçekimiyle yuvarlaklaşmamış olabilir (şekil küre varsayımı)"; $g>50$ m/s² → "Dünya dışı egzotik yoğunluk"; $T_{\rm rot}<T_{\min}$ → "dönme kırılması sınırının altında". Bu uyarılar hesabı engellemez, `warnings` listesinde raporlanır (arayüzde bilgi kutusu).

## 6.6 Gerçekçi presetler (araç verisi)

Değerler NASA Planetary Fact Sheets, JPL Solar System Dynamics, IERS/WGS 84 ve IAU 2015 nominal sabitlerinden derlenmiştir; ayrıntılar araştırma notu 12'dedir. Atmo = preset atmosferi açık mı; SOI = Laplace etki küresi (gezegenler için Güneş'e göre, uydular için ebeveyn gezegene göre).

| Anahtar | Cisim | $R$ (km) | $M$ (kg) | $g=GM/R^2$ (m/s²) | $\rho$ (kg/m³) | $v_{\rm esc}$ (km/s) | $T_{\rm rot}$ (sa) | $f$ / $J_2$ | Atmo | SOI (km) |
|---|---|---|---|---|---|---|---|---|---|---|
| `earth` | Dünya | 6371.0 | $5.97222\times10^{24}$ | 9.8203 | 5513.4 | 11.186 | 23.9345 | 0.003353 / 1.0826e-3 | açık | 924,647 |
| `moon` | Ay | 1737.4 | $7.346\times10^{22}$ | 1.6243 | 3344.0 | 2.376 | 655.72 | küre | kapalı | 66,184 |
| `mars` | Mars | 3389.5 | $6.4171\times10^{23}$ | 3.7280 | 3934.1 | 5.027 | 24.623 | 0.005889 / 1.9605e-3 | açık | 577,234 |
| `mercury` | Merkür | 2439.7 | $3.3011\times10^{23}$ | 3.7016 | 5427.0 | 4.250 | 1407.5 | küre | kapalı | 112,411 |
| `venus` | Venüs | 6051.8 | $4.8675\times10^{24}$ | 8.8704 | 5242.8 | 10.362 | 5833.3 (retrograd) | küre | açık | 616,287 |
| `jupiter` | Jüpiter | 69911 | $1.898125\times10^{27}$ | 25.921 | 1326.2 | 60.203 | 9.925 | 0.06487 / 1.4697e-2 | açık | 48.22×10⁶ |
| `saturn` | Satürn | 58232 | $5.68317\times10^{26}$ | 11.186 | 687.1 | 36.095 | 10.656 | 0.09796 / 1.6298e-2 | açık | 54.81×10⁶ |
| `uranus` | Uranüs | 25362 | $8.68099\times10^{25}$ | 9.008 | 1270.4 | 21.375 | 17.238 (retrograd) | 0.0229 / 3.343e-3 | açık | 51.84×10⁶ |
| `neptune` | Neptün | 24622 | $1.024092\times10^{26}$ | 11.275 | 1637.9 | 23.563 | 16.116 | 0.0171 / 3.408e-3 | açık | 86.77×10⁶ |
| `pluto` | Plüton | 1188.3 | $1.303\times10^{22}$ | 0.6159 | 1853.9 | 1.210 | 153.37 | küre | kapalı | 3.147×10⁶ |
| `ceres` | Ceres | 469.7 | $9.38416\times10^{20}$ | 0.2839 | 2161.8 | 0.516 | 9.076 | küre | kapalı | 77,081 |
| `vesta` | Vesta | 261.4 | $2.5903\times10^{20}$ | 0.2530 | 3462.1 | 0.364 | 5.342 | küre | kapalı | 39,277 |
| `titan` | Titan | 2574.76 | $1.34525\times10^{23}$ | 1.3544 | 1881.5 | 2.641 | 382.7 | küre | açık | 26,743 |
| `ganymede` | Ganymede | 2631.2 | $1.4815\times10^{23}$ | 1.4282 | 1941.6 | 2.742 | 171.8 | küre | kapalı | 24,350 |
| `europa` | Europa | 1560.8 | $4.7998\times10^{22}$ | 1.3150 | 3013.6 | 2.026 | 85.23 | küre | kapalı | 9,726 |
| `enceladus` | Enceladus | 252.1 | $1.08027\times10^{20}$ | 0.1135 | 1610.0 | 0.239 | 32.89 | küre | kapalı | 488 |
| `mimas` | Mimas | 198.2 | $3.7509\times10^{19}$ | 0.0637 | 1150.1 | 0.159 | 22.62 | küre | kapalı | 249 |

Notlar: (1) Dünya kütlesi $M=GM_\oplus/G$ olarak IERS 2010/WGS 84 $GM_\oplus=3.986004418\times10^{14}$ m³/s² ve CODATA 2022 $G$'den hesaplanır (IAU 2015 nominal yuvarlanmış değeri 3.986004×10¹⁴'tür); NASA'nın yuvarlanmış 5.9722×10²⁴ kg değerinden 3 ppm farklıdır. (2) Ay, Merkür, Venüs, Plüton, Ceres, Vesta ve uydular için şekil küre kabul edilmiştir; Venüs ve Uranüs retrograd döner ($\omega<0$). (3) Jüpiter'in $v_{\rm esc}$ değeri ortalama $R$ ile 60.20 km/s; ekvator yarıçapı ile 59.53 km/s (NASA 59.5). (4) Atmosfer parametreleri gaz devlerinde 1 bar seviyesinin kaba yaklaşımıdır. (5) `R_mean_m` ile ekvator/kutup yarıçapları `Planet.equatorial_radius`, `polar_radius` özelliklerinden hesaplanır.

Küçük gezengenek presetleri: `gezengenek_1m_kaya`, `gezengenek_10m_kaya`, `gezengenek_1km_kaya`, `gezengenek_10km_demir`, `gezengenek_100km_buz`, `gezengenek_1000km_kaya` (sabit yoğunluk, dönmeyen küre).

## 6.7 İlgili doğrulamalar

- Kontrol 01: Dünya $g=9.82025$ m/s², $v_c=7.9098$ km/s, $v_{\rm esc}=11.1862$ km/s, $\rho=5513.4$ kg/m³.
- Kontrol 02: bağlantılı dönüşümler, maks bağıl hata $1.8\times10^{-15}$.
- Kontrol 11: Dünya etkin yüzey çekimi ekvator 9.780284, kutup 9.832069 m/s² (J2 + dönme).
- Kontrol 17: Dünya Hill 1.4966×10⁶ km, Laplace 9.2465×10⁵ km.
- Kontrol 18: 1 km kaya gezengeneği $g=7.5549\times10^{-4}$ m/s²; $R=1$ m'de $g_\oplus$ için $\rho=3.508\times10^{10}$ kg/m³; $R=1000$ km'de $\rho=3.508\times10^4$ kg/m³ (osmiyumun üstünde).

## 6.8 Python ve JSON ile özel gezegen

```python
from orbit_tool.planet import Planet, Atmosphere
p = Planet.from_parameters(name="Özel Kaya", R=1_000_000.0, rho=2700.0, shape="sphere")
# veya R ve g: M = gR²/G, rho = 3g/(4πGR)
p2 = Planet.from_parameters(name="Özel", R=2_000_000.0, g=3.7, shape="sphere")
print(p.summary())
```

JSON ile:

```json
{"planet": {"name": "Özel Kaya", "R_m": 1000000.0, "rho_kg_m3": 2700.0,
            "rotation_mode": "static"},
 "launch": {"altitude": 10.0, "speed": 1.1, "speed_frame": "inertial", ...}}
```

Gelecekteki web arayüzünde "Özel" sekmesi dört alandan ikisini aktif bırakır (R, M, g, ρ), diğer ikisini otomatik doldurur; uyarılar 6.5'teki eşiklere göre gösterilir.

## 6.9 Kaynaklar (seçme)

- NASA Planetary Fact Sheets — https://nssdc.gsfc.nasa.gov/planetary/factsheet/ (Earth, Moon, Mars, Mercury, Venus, Jupiter, Saturn, Uranus, Neptune, Pluto, Ceres, Vesta, Titan, Ganymede, Europa, Enceladus, Mimas sayfaları).
- JPL Solar System Dynamics — https://ssd.jpl.nasa.gov/
- IAU 2015 Resolution B3 (nominal solar/planetary constants), arXiv:1510.07674 — https://arxiv.org/abs/1510.07674
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, 1999 — Hill/Laplace, Roche.
- S. Seager et al., "Mass–radius relationships for solid exoplanets", ApJ 669, 1279 (2007) — https://arxiv.org/abs/0707.2895
- D. Valencia, R. J. O'Connell, D. D. Sasselov, "Internal structure of giant planets..." / "Radius and structure models of the first super-Earth planets", ApJ 665, 1413 (2007) — https://arxiv.org/abs/astro-ph/0610122
- J. J. Fortney, M. S. Marley, J. W. Barnes, "Planetary radii across five orders of magnitude in mass and stellar insolation", ApJ 659, 1661 (2007) — https://arxiv.org/abs/astro-ph/0701038
- J. Chen, D. Kipping, "Probabilistic forecasting of the masses and radii of other worlds", ApJ 834, 17 (2017) — https://arxiv.org/abs/1603.08031
- Ayrıntılı not: `arastirma/12-kucuk-gezegenler-presetler.md`.
