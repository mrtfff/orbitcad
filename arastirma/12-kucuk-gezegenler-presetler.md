# 12 — Küçük gezengenekler, fiziksel sınırlar, gerçekçi preset verileri ve $R$–$M$–$g$–$\rho$ dönüşümleri

> **Proje:** Gezegen etrafında yatay/eğik fırlatılan nesnenin yörüngesi — fizik/matematik araştırma + hesap aracı
> **Dosya:** `arastirma/12-kucuk-gezegenler-presetler.md`
> **Erişim tarihi:** 2026-12-27 (aşağıdaki tüm URL'ler bu tarihte okundu)
> **Durum:** Derin araştırma notu. Veri tabloları + türetmeler + sayısal doğrulama + Python/arayüz önerileri. Prototip kodu değil.
> **Bağlantılı dosyalar:** 01 (gravitasyon temelleri), 05 (kaçış/SOI), 06 (dönen çerçeve), 07 (basıklık/$J_2$), 08 (atmosfer), 11 (sayısal yöntemler)
> **Sayısal not:** Bu nottaki türetilmiş nicelikler (ρ, g, $v_{\rm esc}$, $v_c$, $T_{\min}$, $m$, belirsizlikler) 2026-12-27'de Python 3 (`G = 6.67430e-11`) ile [1]–[24]'teki birincil değerlerden hesaplandı. NASA fact sheet'lerinin yuvarlatılmış "surface gravity" değerleriyle 2–4 anlamlı basamakla uyuşur (2 basamaklı yuvarlamalarda fark %1'e kadar; §2.3).

---

## 0. Yönetici özeti (TL;DR)

1. **Birincil veri hiyerarşisi:** Kütle ve yarıçap üçün net değeri **JPL SSD** tablolarında ([13], [14], [18]–[24]); NASA NSSDCA fact sheet'leri ([1]–[12]) çoğunlukla 2–4 anlamlı basamağa yuvarlanmıştır. Küçük cisimler için **JPL Small-Body Database** `phys-par=1` API'si (ör. Vesta: $GM=17.2882844\ \text{km}^3/\text{s}^2$, $R=261.385$ km, $\rho=3460$ kg/m³ [18]).
2. **Dört nicelikten ikisi bağımsızdır:** $R,M,g,\rho$ arasında $M=\tfrac43\pi\rho R^3$ ve $g=GM/R^2$ bağıntıları vardır; **herhangi ikisi** verilirse diğer ikisi ve $v_{\rm esc},v_c,T_s$ türetilir (§3). Bu yüzden arayüzde 4 alanın hepsi düzenlenebilir olmamalı; "iki bağımsız + iki türetik" ya da düzenlenen alanın diğerlerini güncellediği bir "bağlı zincir" kullanılmalı.
3. **Ölçek yasası:** $g=\tfrac43\pi G\rho R = 2.7957\times10^{-10}\,\rho R$ (SI). $g$ hem yoğunluğa hem yarıçapa doğrusal bağlıdır. **Yüzeyde dairesel yörünge periyodu $T_s=\sqrt{3\pi/(G\rho)}$ yalnızca yoğunluğa bağlıdır**, yarıçaptan bağımsızdır (ρ=3000 kg/m³ için 1.906 h; bu aynı zamanda kırılma (breakup) periyodudur, §5.4).
4. **"Gezengenek" ölçeği (R = 1 m … 1000 km):** ρ=3000 kg/m³ (kaya) ile $g$: 1 m → $8.4\times10^{-7}$ m/s²; 1 km → $8.4\times10^{-4}$; 100 km → 0.084; 1000 km → 0.84 m/s². **1000 km'lik bir kaya küresi bile Dünya'nın yalnızca %8.5'i kadar çekim üretir** (Ceres ile aynı mertebe). Çizelge: §4.1–4.3.
5. **1 g hedefi:** $\rho=\dfrac{3g}{4\pi G R}$. $R=1$ m için $3.51\times10^{10}$ kg/m³ (osmiyumun $1.55\times10^6$ katı, tipik beyaz cüce yoğunluğunun ~35 katı) — **fiziksel olarak imkânsız**. $R=10$ km için $3.51\times10^6$ kg/m³ = osmiyumun 155 katı. **DİKKAT/CORRECTION:** Bu değer "beyaz cüce yoğunluğu" *değildir*; tipik beyaz cüce $\sim10^6$ g/cm³ $=10^9$ kg/m³'tür [43], yani 10 km için gereken değerin ~285 katı. $R=1000$ km için 35 100 kg/m³ (osmiyumun 1.55 katı). **Gerçek malzemeyle (ρ ≤ 22 590) 1 g elde etmenin en küçük yolu R = 1553 km'lik bir osmiyum küresidir** (§4.4). Kaya (2700) ile R ≥ 13 000 km gerekir.
6. **Hidrostatik yuvarlaklaşma:** "Patates yarıçapı" $R_{\rm pot}\approx240\ \mathrm{km}\,(\sigma_y/10\,\mathrm{MPa})^{1/2}(\rho/2.5\,\mathrm{g\,cm^{-3}})^{-1}$ [31]. Gözlem: buzlu uydular ~200 km, asteroitler ~300 km [31][32]. **Ceres (470 km) hidrostatik dengede** (Dawn; $f=0.0753$ vs düzgün yoğunluk tahmini $5m/4=0.0765$) [21][25]; **Vesta (261 km) değil** [26]; **Hygiea (217 km) neredeyse Ceres kadar küresel** (aday cüce gezegen) [34]; **Mimas (198 km)** için kanıtlar çelişkili (şekli hidrostatik olmasa da librasyonu hidrostatikten uzak [28][29][30]); **Enceladus (252 km)** küresel şekle yakın ama hidrostatikten hafifçe sapıyor ($J_2/C_{22}=3.51$ vs hidrostatik $10/3$) [27].
7. **Dönme kırılma sınırı:** $\Omega_{\max}=\sqrt{GM/R^3}=\sqrt{4\pi G\rho/3}$, $T_{\min}=2\pi/\Omega_{\max}=\sqrt{3\pi/(G\rho)}$ (§5.4). ρ = 917/1500/2500/3000/5514/7874/22590 kg/m³ için $T_{\min}$ = 3.45/2.70/2.09/1.91/1.41/1.18/0.694 h. **Asteroit spin bariyeri ~2.2 h** (D ≳ 150–300 m, çakıl yığını) ρ ≈ 2.25 g/cm³'e karşılık gelir [48]. Gerçek cisimlerin $T/T_{\min}$: Satürn 2.68, Jüpiter 3.46, Ceres 4.04, Dünya 17, Ay 363 (Güneş 219).
8. **Roche limiti:** $d_{\rm rigid}=1.26R_p(\rho_p/\rho_s)^{1/3}$, $d_{\rm fluid}=2.44R_p(\rho_p/\rho_s)^{1/3}$ [50]. Satürn A halkası dış kenarı 2.270 $R_S$ [17]; akışkan formül $\rho_s=900$ kg/m³ ile 2.23 $R_S$ verir — tutarlı.
9. **Kütle–yarıçap:** sabit ρ ile $M\propto R^3$; gerçek katı gezegenlerde sıkışma nedeniyle $R\propto M^{0.27}$ (Valencia vd. 2006: 1–10 $M_\oplus$ için 0.267–0.272 [35]); Seager vd. 2007: $\log_{10}R_s=k_1+\tfrac13\log_{10}M_s-k_2M_s^{k_3}$ [37]; gaz devlerinde $R\propto M^{-0.044}$ (pratikte sabit; Chen & Kipping 2017 [39]) ve kütle artışıyla yarıçap **artmaz**: soğuk H/He modelleri ~2.5–5.2 $M_J$'de maksimuma ulaşır [39][38], birkaç Gyr sonra ~1.2 $R_J$'yi geçmez, sıcak Jüpiterler ~2 $R_J$'ye şişebilir [52].
10. **"Gezegen" sınırı:** IAU WGESP (2003): 13 $M_J$ (güneş metalitesi) döteryum yanma sınırı; üstü "kahverengi cüce" [41]. Ölçüm/model aralığı 11.0–16.3 $M_J$ (Spiegel vd. 2011: %50 döteryum yanması için $13.0\pm0.8$) [40]. Hidrojen yanması ~0.07–0.09 $M_\odot$ ≈ 73–94 $M_J$ [39]; Chen & Kipping geçişi $0.080\pm0.008 M_\odot\approx83.8 M_J$ [39]. 2006 IAU Resolution 5A/6A: "kendi kütleçekimiyle hidrostatik denge (küreye yakın) şekli alacak kütle" [42].
11. **Basıklık presetleri:** $\Omega,\ f,\ J_2,\ m=\Omega^2R^3/(GM)$ tablosu §7.1. Gözlenen $f$, düzgün yoğunluk hidrostatik tahmini $5m/4$'ten küçüktür (merkeze yoğunlaşma): oran $f/(5m/4)$ = Dünya 0.78, Mars 1.03, Jüpiter 0.62, Satürn 0.56, Uranüs 0.64, Neptün 0.53. $J_2/(2f/5)$ = 0.81 (Dünya), 0.83 (Mars), 0.57 (Jupiter), 0.42 (Satürn), 0.37 (Uranüs), 0.50 (Neptün).
12. **Küçük cisim dönmeleri:** Ceres 9.074 h, Vesta 5.342 h, Pallas 7.813 h, Psyche 4.196 h, Eros 5.270 h, Hygiea 13.8 h [18]–[24][34]. Hızlı rotasyon: Haumea 3.915 h ($\rho=2.6$ g/cm³ [13]), Chariklo 7.004 h (halkalı) [22], istisnalar 1.29 h ve 29.19 dakika (monolitik, km-altı) [48 ve içindeki atıflar]. "Gezengenek" için dönme **rastgele değil kullanıcı tanımlı** olmalı; preset'ler gerçek cisimlerden alınmalı.
13. **Atmosfer tutma (Jeans):** $\lambda=\dfrac{GMm}{RkT}=\dfrac{mv_{\rm esc}^2}{2kT}$; $\lambda\gg1$ tutulur, $\lambda\lesssim6$ (veya $v_{\rm esc}<6v_{\rm th}$) kaçar [51]. Tipler: N₂ için $\lambda$: Dünya 731, Mars 195, Titan 78, Plüton 62, Ay 32, Ceres 2.6, Mimas 0.53. Yani **R ≲ 500 km ve g ≲ 0.3 m/s² olan cisimler eser gazları dahi tutamaz**; Titan (1.467 bar N₂, 94 K) soğuk olduğu için tutar [49].
14. **Arayüz uyarı eşikleri:** (§4.7, §9.3) — R < patates yarıçapı (küre varsayımı çöker), ρ ∉ [0.1, 22590] kg/m³ (bilinen soğuk madde dışı), ρ > ρ_max(R) (1 g hedefi), $\Omega>\Omega_{\max}$ (dağılır), $M>13 M_J$ (gezegen değil), $M>80 M_J$ (yıldız), $R>2R_J$ (soğuk cisim için imkânsız), $v_{\rm esc}>0.01c$ (Newton dışı), $\lambda<6$ (atmosfer tutulamaz).
15. **Sayısal not:** Tüm dönüşümler yalnızca toplama/çarpma/kuvvet içerir ve `math.pow`/`math.cbrt` ile 1e±300 aralığında güvenlidir; ancak $(g,\rho)\to M$ formülündeki $g^3$ ve $(M,\rho)\to R$'deki $M$ kübik kökü log-uzayda yapılmalıdır (§9.4). Birimler **daima kanonik SI** ile saklanmalı (m, kg, s), arayüzde km, $g/cm^3$, saat gösterilmelidir.

---

## 1. Semboller, birimler ve kaynak hiyerarşisi

| Sembol | Anlam | SI birimi | Arayüz birimi | Not |
|---|---|---|---|---|
| $R$ | hacim eşdeğeri (ortalama) yarıçap | m | km | küre varsayımı; oblate cisimde $R_v=(R_e^2R_p)^{1/3}$ (bkz. not 07) |
| $M$ | kütle | kg | $M_\oplus$, $M_J$ | ölçülen asıl nicelik $GM$'dir |
| $\mu=GM$ | standart çekim parametresi | m³/s² | km³/s² | JPL tablolarında bu verilir [13][14] |
| $\rho$ | ortalama (bulk) yoğunluk $\rho=3M/(4\pi R^3)$ | kg/m³ | g/cm³ | 1 g/cm³ = 1000 kg/m³ |
| $g$ | yüzey çekim ivmesi $GM/R^2$ | m/s² | m/s², $g_\oplus$ | merkezkaç hariç; not 07'deki $g^{\rm grav}$ |
| $v_{\rm esc}$ | yüzey kaçış hızı $\sqrt{2GM/R}$ | m/s | km/s | dönmeyen, küresel cisim |
| $v_c$ | yüzeyde dairesel yörünge hızı $\sqrt{GM/R}$ | m/s | km/s | $v_c=v_{\rm esc}/\sqrt2$ |
| $T_s$ | yüzeyde dairesel yörünge periyodu | s | h | $=\sqrt{3\pi/(G\rho)}$; $R$'den bağımsız |
| $\Omega$ | dönme açısal hızı $2\pi/T_{\rm rot}$ | rad/s | — | işaret: negatif = retrograd (NASA tablosu) |
| $\omega$ | bu notta $\Omega$ ile eş anlamlı kullanılmaz; sadece $m$ tanımında | — | — | karışıklık önlemi: not 07'deki $\omega_{\rm sp}$ |
| $f$ | basıklık $(R_e-R_p)/R_e$ | — | — | NASA fact sheet "ellipticity/flattening" |
| $J_2$ | ikinci zonal harmonik | — | — | $J_2>0$ oblate; not 07 §3 |
| $m$ | dönme parametresi $\Omega^2R^3/(GM)$ | — | — | düzgün yoğunluk hidrostatikte $f\approx5m/4$ |
| $m_{\rm mol}$ | gaz molekül kütlesi | kg | u | Jeans parametresi |
| $\lambda$ | Jeans parametresi $GMm_{\rm mol}/(RkT)$ | — | — | §8 |
| $\sigma_y$ | akma (basınç) dayanımı | Pa | MPa | §5.1 |

**Kaynak hiyerarşisi (bu notta uygulanan):**
1. **GM ve yarıçap:** JPL SSD [13][14][18]–[24] — en fazla anlamlı basamak, belirsizlikli.
2. **Dönme, $J_2$, basıklık, atmosfer:** NASA NSSDCA fact sheet'leri [2]–[12] (IAU/IAG 2015 raporuna dayanır [13]).
3. **Küçük cisim şekli/yoğunluğu:** SBDB (Dawn, VLT/SPHERE, radar ölçümleri) [18]–[24][25][34].
4. **Yuvarlaklaşma / M-R / tanım:** hakemli makaleler [25]–[41], [47]–[48].
5. **Malzeme yoğunlukları:** Wikipedia (CRC Handbook değerlerini aktarır) [44]–[46]; bu değerler "kesin sabit" değil, **temsili** kabul edilmeli.

**Konvansiyon:** "ortala­ma yoğunluk" daima küre hacmiyle ($\tfrac43\pi R^3$) hesaplanır — JPL'nin "Bulk Density" sütunu da böyle [13][14]. Gerçek cisimlerin iç yoğunluk profili (çekirdek/manto) bu tek sayıya sığmaz; varsayılan araçta küre + düzgün yoğunluk yaklaşımıdır (not 01, not 07).

---

## 2. Birincil veri tabloları

### 2.1 Güneş ve gezegenler

Aşağıdaki tablo: $M$, $R$ JPL'den [13]; $T_{\rm rot}$, $f$, $J_2$ ve yüzey basıncı NASA fact sheet'lerinden [2]–[12]; $\rho$, $g$, $v_{\rm esc}$, $v_c$ bu notta $GM/R^2$ ve $R$'den hesaplandı (yuvarlatıldı). Negatif $T_{\rm rot}$ = retrograd dönme.

| Cisim | $M$ (kg) | $R$ (km) | $\rho$ (kg/m³) | $g$ (m/s²) | $v_{\rm esc}$ (km/s) | $v_c$ (km/s) | $T_{\rm rot}$ (h) | $f$ | $J_2$ | Yüzey basıncı / yoğunluk |
|---|---|---|---|---|---|---|---|---|---|---|
| Güneş (ref.) | $1.9884\times10^{30}$ | 695 700 | 1408 | 274.2 | 617.6 | 437 | 609.12 (25.4 g) | $5\times10^{-5}$ | $2.2\times10^{-7}$ | fotosfer (optik derinlik 1) 0.125 bar |
| Merkür | $3.30103\times10^{23}$ | 2439.4 | 5429 | 3.702 | 4.25 | 3.01 | 1407.6 | 0.0009 | $5.03\times10^{-5}$ | $<5\times10^{-15}$ bar |
| Venüs | $4.86731\times10^{24}$ | 6051.8 | 5243 | 8.871 | 10.36 | 7.33 | −5832.5 | 0.000 | $4.458\times10^{-6}$ | 92 bar; 65 kg/m³ |
| Dünya | $5.97217\times10^{24}$ | 6371.0 | 5513 | 9.820 | 11.19 | 7.91 | 23.9345 | $3.353\times10^{-3}$ | $1.08262668\times10^{-3}$ | 1.013 bar; 1.217 kg/m³ |
| Ay | $7.346\times10^{22}$ | 1737.4 | 3344 | 1.624 | 2.38 | 1.68 | 655.72 | 0.0012 | $2.027\times10^{-4}$ | $3\times10^{-15}$ bar (toplam ~25 t) |
| Mars | $6.41691\times10^{23}$ | 3389.5 | 3934 | 3.728 | 5.03 | 3.55 | 24.6229 | 0.00589 | $1.96045\times10^{-3}$ | 6.36 mbar; 0.016 kg/m³ |
| Jüpiter | $1.898125\times10^{27}$ | 69 911 | 1326 | 25.92 | 60.2 | 42.6 | 9.9250 | 0.06487 | $1.4736\times10^{-2}$ | $\gg$1000 bar; 1 bar'da 0.16 kg/m³ |
| Satürn | $5.68317\times10^{26}$ | 58 232 | 687 | 11.19 | 36.1 | 25.5 | 10.656 | 0.09796 | $1.6298\times10^{-2}$ | $\gg$1000 bar; 1 bar'da 0.19 kg/m³ |
| Uranüs | $8.68099\times10^{25}$ | 25 362 | 1270 | 9.008 | 21.4 | 15.1 | −17.24 | 0.02293 | $3.34343\times10^{-3}$ | $\gg$1000 bar |
| Neptün | $1.024092\times10^{26}$ | 24 622 | 1638 | 11.27 | 23.6 | 16.7 | 16.11 | 0.01708 | $3.411\times10^{-3}$ | $\gg$1000 bar |
| Plüton | $1.303\times10^{22}$ | 1188.3 | 1855 | 0.616 | 1.21 | 0.856 | −153.29 | 0.000 | — | ~13 µbar (24–38 K) |

Okuma notları:
- **Güneş** bir gezegen değildir; "gezegen üstü" sınırın (hidrojen yanması) referansı olarak elde tutulur. Dönme hızı 16° enlemde 609.12 h (25.38 g); diferansiyel dönme vardır [12]. $J_2=2.2\times10^{-7}$ (heliosismoloji; Will 2014 derlemesi) [47].
- **Jüpiter $J_2$ çelişkisi:** NASA fact sheet 14 736×10⁻⁶ verir [7]; literatürde yaygın değer 14 696.43×10⁻⁶'dir (not 07 bunu kullanır). Fark %0.27; hesap aracı için 1.4736×10⁻² veya 1.46964×10⁻² seçiminden hangisi kullanıldığı **preset metadata'sına yazılmalıdır**.
- **Satürn** dönmesi "System III" (10.656 h) [8]; bulut üstü (1 bar) dönme 10.57 h civarındadır — tek değer kullanılmalı ve kaynağı belirtilmelidir.
- **Ay** ve **Plüton** için $J_2$ sırasıyla 202.7×10⁻⁶ [5] ve anlamlı raporlanmamış (NASA "0.0000" basıklık verir [11]).
- **Uranüs** retrograd (eksen eğikliği 97.8°) ve bu yüzden $T_{\rm rot}<0$ [9].
- Gezegenlerin "yüzeyi" gaz devlerinde 1 bar seviyesidir ($R$ de 1 bar yarıçapıdır) [7][8]; katı cisimlerde katı yüzey.

### 2.2 Uydular ve küçük cisimler

| Cisim | $M$ (kg) | $R$ (km) | $\rho$ (kg/m³) | $g$ (m/s²) | $v_{\rm esc}$ (km/s) | $v_c$ (km/s) | $T_{\rm rot}$ (h) | $J_2$ / notlar | Atmosfer |
|---|---|---|---|---|---|---|---|---|---|
| Ceres | $9.38416\times10^{20}$ | 469.7 | 2162 | 0.284 | 0.516 | 0.365 | 9.07417 | ekv. g 0.270; şekil 964×964×892 km | yok (ekzosfer) |
| Vesta | $2.5903\times10^{20}$ | 261.4 | 3460 | 0.253 | 0.364 | 0.257 | 5.34213 | 569×555×453 km | yok |
| Pallas | $2.0422\times10^{20}$ | 256.5 | 2889 | 0.207 | 0.326 | 0.231 | 7.81322 | 568×532×448 km | yok |
| Psyche | $2.3988\times10^{19}$ | 111.0 | 4172 | 0.130 | 0.170 | 0.120 | 4.196 | 278×238×171 km | yok |
| Europa | $4.7998\times10^{22}$ | 1560.8 | 3013 | 1.315 | 2.03 | 1.43 | 85.23 (3.551 d) | senkron | eser ekzosfer |
| Ganymede | $1.4815\times10^{23}$ | 2631.2 | 1942 | 1.428 | 2.74 | 1.94 | 171.7 (7.155 d) | senkron | eser ekzosfer |
| Titan | $1.34525\times10^{23}$ | 2574.76 | 1881 | 1.354 | 2.64 | 1.87 | 382.7 (15.945 d) | senkron | **1.467 bar** N₂, 93.65 K [49] |
| Enceladus | $1.08027\times10^{20}$ | 252.10 | 1610 | 0.1135 | 0.239 | 0.169 | 32.885 (1.370 d) | senkron; $J_2=5.4352\times10^{-3}$ [27] | plümler (eser) |
| Mimas | $3.7509\times10^{19}$ | 198.20 | 1150 | 0.0637 | 0.159 | 0.112 | 22.618 (0.942 d) | senkron; 207.8×196.7×190.6 km [29] | yok |

Kaynaklar: kütle/yarıçap/yoğunluk JPL uydu tablosu [14] (Ay için [5], Ceres için SBDB [21]); dönme periyotları senkron uydularda yörünge periyoduna eşit [15][16]; Ceres/Vesta/Pallas/Psyche şekil ve dönmeleri SBDB `phys-par` [18]–[21]; Titan basıncı Huygens/HASI [49].

### 2.3 Belirsizlikler ve kaynak farkları

**Bağıl belirsizlikler** (JPL [13] ve SBDB [18]–[21], $1\sigma$): $\rho$ için $\sigma_\rho/\rho=\sqrt{(\sigma_M/M)^2+9(\sigma_R/R)^2}$, $g$ için $\sqrt{(\sigma_M/M)^2+4(\sigma_R/R)^2}$.

| Cisim | $\sigma_M/M$ | $\sigma_R/R$ | $\sigma_\rho/\rho$ | $\sigma_g/g$ |
|---|---|---|---|---|
| Merkür | $6.4\times10^{-3}\%$ | $4.1\times10^{-3}\%$ | 0.014% | 0.010% |
| Venüs | $4.7\times10^{-3}\%$ | $1.7\times10^{-2}\%$ | 0.050% | 0.033% |
| Dünya | $4.7\times10^{-3}\%$ | $1.6\times10^{-6}\%$ | 0.0047% | 0.0047% |
| Mars | $4.7\times10^{-3}\%$ | $5.9\times10^{-3}\%$ | 0.018% | 0.013% |
| Jüpiter | $4.6\times10^{-3}\%$ | $8.6\times10^{-3}\%$ | 0.026% | 0.018% |
| Satürn | $4.6\times10^{-3}\%$ | $1.0\times10^{-2}\%$ | 0.031% | 0.021% |
| Uranüs | $4.6\times10^{-3}\%$ | $2.8\times10^{-2}\%$ | 0.083% | 0.055% |
| Neptün | $4.7\times10^{-3}\%$ | $7.7\times10^{-2}\%$ | 0.23% | 0.15% |
| Plüton | $4.6\times10^{-2}\%$ | $1.35\times10^{-1}\%$ | 0.41% | 0.27% |
| Ceres | $1.4\times10^{-3}\%$ | $0.021\%$ | 0.064% | 0.043% |
| Pallas | **1.3%** | 1.2% | ~3.8% | ~2.7% |
| Psyche | **1.1%** | ~1.1% | ~3.5% | ~2.4% |
| Vesta | $1.7\times10^{-5}\%$ | $1.9\times10^{-2}\%$ | 0.057% | 0.038% |

Notlar:
- JPL kütleleri $GM$'den $G=6.67430(15)\times10^{-11}$ (CODATA 2018) ile çevirir [13]; dolayısıyla **tüm kütlelerde ortak $G$ belirsizliği $\pm2.2\times10^{-5}$ bağıl** vardır. Araçta hep $GM$ taşımak (ya da $GM$'yi türetmek) daha doğrudur; not 01/05'teki gibi $GM/R^2$ kullanımı bu belirsizliği giderir.
- NASA fact sheet yuvarlamaları: Merkür $R=2439.7$ km [2] (JPL 2439.4 [13]; fark 0.012%); Ceres $R=469.7$ km [13] ile aynı; Plüton $R=1188$ vs 1188.3 km.
- **g tanımları:** NASA "surface gravity (mean)" çekim ivmesidir (GM/$R^2$); "surface acceleration (eq/pole)" merkezkacı dâhil ekvator/kutup değeridir; JPL "equatorial gravity" ekvator yarıçapıyla hesaplanır. Örnek: Ceres için $g_{\rm mean}=0.284$ m/s², JPL ekvator $g=0.270$ m/s² [13]. Araçta **tek bir tanım** kullanılmalı ve etiketi yazılmalı ("$g=GM/R^2$, merkezkaç hariç").
- Pallas ve Psyche'nin %1–2'lik belirsizliği, "gezengenek" tasarımlarında anlamlıdır: bu cisimlerin yoğunlukları tahmindir.

---

## 3. $R$–$M$–$g$–$\rho$ dönüşümleri

### 3.1 Temel bağıntılar (küre, düzgün yoğunluk)

$$
M=\frac{4}{3}\pi\rho R^{3},\qquad \rho=\frac{3M}{4\pi R^{3}},\qquad
g=\frac{GM}{R^{2}}=\frac{4}{3}\pi G\rho R,
$$
$$
v_{\rm esc}=\sqrt{\frac{2GM}{R}}=\sqrt{2gR}=R\sqrt{\frac{8\pi G\rho}{3}},\qquad
v_c=\sqrt{\frac{GM}{R}}=\sqrt{gR}=\frac{v_{\rm esc}}{\sqrt2},
$$
$$
T_s=2\pi\sqrt{\frac{R^{3}}{GM}}=\sqrt{\frac{3\pi}{G\rho}},\qquad
\Omega_{\max}=\sqrt{\frac{GM}{R^{3}}}=\sqrt{\frac{4\pi G\rho}{3}},\qquad T_{\min}=\frac{2\pi}{\Omega_{\max}}=T_s.
$$

Sayısal katsayılar (SI, $G=6.67430\times10^{-11}$):
$$
g=2.7957\times10^{-10}\,\rho R\quad[\mathrm{m/s^2}],\qquad
v_{\rm esc}=2.3646\times10^{-5}\sqrt{\rho}\,R\quad[\mathrm{m/s}],\qquad
T_s=3.7579\times10^{5}\,\rho^{-1/2}\ \mathrm{s}.
$$
Kontrol: $\rho=3000$, $R=1$ km → $g=8.39\times10^{-4}$ m/s², $v_{\rm esc}=1.30$ m/s, $T_s=6861$ s = 1.906 h.

**Ölçek gözlemi:** aynı yoğunlukta $g\propto R$, $v_{\rm esc}\propto R$, ama $T_s\propto\rho^{-1/2}$ ($R$'den bağımsız). Yani "gezengenek" küçüldükçe çekim zayıflar, ama yüzeyde dolaşan bir uydunun periyodu (ve kırılma periyodu) **değişmez** — tamamen maddenin yoğunluğunun işi.

### 3.2 Her iki girdiden dördü birden

| Verilen | $R$ | $M$ | $\rho$ | $g$ |
|---|---|---|---|---|
| $R,M$ | — | — | $\dfrac{3M}{4\pi R^{3}}$ | $\dfrac{GM}{R^{2}}$ |
| $R,g$ | — | $\dfrac{gR^{2}}{G}$ | $\dfrac{3g}{4\pi GR}$ | — |
| $R,\rho$ | — | $\dfrac{4}{3}\pi\rho R^{3}$ | — | $\dfrac{4}{3}\pi G\rho R$ |
| $R,v_{\rm esc}$ | — | $\dfrac{R v_{\rm esc}^{2}}{2G}$ | $\dfrac{3v_{\rm esc}^{2}}{8\pi G R^{2}}$ | $\dfrac{v_{\rm esc}^{2}}{2R}$ |
| $M,\rho$ | $\left(\dfrac{3M}{4\pi\rho}\right)^{1/3}$ | — | — | $G\left(\dfrac{4\pi\rho}{3}\right)^{2/3}M^{1/3}$ |
| $g,\rho$ | $\dfrac{3g}{4\pi G\rho}$ | $\dfrac{9g^{3}}{16\pi^{2}G^{3}\rho^{2}}$ | — | — |
| $M,g$ | $\sqrt{\dfrac{GM}{g}}$ | — | $\dfrac{3g^{3/2}}{4\pi G^{3/2}M^{1/2}}$ | — |
| $g,v_{\rm esc}$ | $\dfrac{v_{\rm esc}^{2}}{2g}$ | $\dfrac{v_{\rm esc}^{4}}{4gG}$ | $\dfrac{2g^{2}}{\pi G v_{\rm esc}^{2}}$ | — |

Türetme örneği ($g,\rho\to M$):
$$
R=\frac{3g}{4\pi G\rho},\qquad
M=\frac{gR^{2}}{G}=\frac{9g^{3}}{16\pi^{2}G^{3}\rho^{2}}
\quad\Leftarrow\quad \frac{4}{3}\pi\rho\left(\frac{3g}{4\pi G\rho}\right)^{3}
=\frac{27g^{3}}{48\pi^{2}G^{3}\rho^{2}}. \ \checkmark
$$
Türetme örneği ($g,v_{\rm esc}$): $v_{\rm esc}^{2}=2gR\Rightarrow R=v_{\rm esc}^{2}/(2g)$, $M=gR^2/G=v_{\rm esc}^4/(4gG)$.

### 3.3 Bağımsızlık sayısı

- **Serbest parametre sayısı 2'dir.** $(R,M,g,\rho)$ dörtlüsünden ikisi seçilirse diğer ikisi + $v_{\rm esc},v_c,T_s,\Omega_{\max}$ belirlenir. Arayüzde bu nedenle:
  - **Öneri A (basit):** iki "birincil" alan (varsayılan $R$ ve $M$) düzenlenebilir; $g$, $\rho$ salt-okunur türetik gösterilir. Kullanıcı $g$'yi değiştirmek isterse "g'yi sabitle" moduna geçer ve $M$ güncellenir.
  - **Öneri B (esnek):** dört alan da düzenlenebilir; bir alan değişince **en son değişen iki alan** bağımsız kabul edilir ve diğerleri "kilitli" olarak yeniden hesaplanır. Her alanın yanında "kilit" ikonu olmalı; aksi hâlde kullanıcı hangi varsayımın korunduğunu bilemez.
  - **Öneri C (sunucu/API):** gövde `{R, M}` çiftini alır, `derived` bloğunu döner; arayüz hangi iki alanın gönderileceğini kullanıcı seçimine göre kendisi belirler. Bu, yuvarlama/geri besleme döngüsünü engeller.
- **Yuvarlama hatası:** kullanıcı $R$'yi km'ye yuvarlayıp geri yazarsa $g$ 3 basamak oynar; bu yüzden **hesap daima tam çift hassasiyetli kanonik değerlerle** yapılmalı, ekranda yuvarlanmış gösterilmeli, "düzenlenen alan" ham metinden bir kez ayrıştırılmalıdır.

---

## 4. "Gezengenek" ölçeği: R = 1 m … 1000 km

### 4.1 Yüzey çekimi $g=\tfrac43\pi G\rho R$ (m/s²)

| $R$ | buz 917 | regolit 1500 | kaya 2500 | bazalt 3000 | demir 7874 | osmiyum 22590 |
|---|---|---|---|---|---|---|
| 1 m | $2.56\times10^{-7}$ | $4.19\times10^{-7}$ | $6.99\times10^{-7}$ | $8.39\times10^{-7}$ | $2.20\times10^{-6}$ | $6.32\times10^{-6}$ |
| 10 m | $2.56\times10^{-6}$ | $4.19\times10^{-6}$ | $6.99\times10^{-6}$ | $8.39\times10^{-6}$ | $2.20\times10^{-5}$ | $6.32\times10^{-5}$ |
| 100 m | $2.56\times10^{-5}$ | $4.19\times10^{-5}$ | $6.99\times10^{-5}$ | $8.39\times10^{-5}$ | $2.20\times10^{-4}$ | $6.32\times10^{-4}$ |
| 1 km | $2.56\times10^{-4}$ | $4.19\times10^{-4}$ | $6.99\times10^{-4}$ | $8.39\times10^{-4}$ | $2.20\times10^{-3}$ | $6.32\times10^{-3}$ |
| 10 km | $2.56\times10^{-3}$ | $4.19\times10^{-3}$ | $6.99\times10^{-3}$ | $8.39\times10^{-3}$ | 0.0220 | 0.0632 |
| 100 km | 0.0256 | 0.0419 | 0.0699 | 0.0839 | 0.220 | 0.632 |
| 1000 km | 0.256 | 0.419 | 0.699 | 0.839 | 2.20 | 6.32 |
| 6371 km | 1.63 | 2.67 | 4.45 | 5.34 | 14.0 | 40.2 |

Okuma: **1000 km'lik bir kaya küresi (ρ=3000) 0.84 m/s² üretir** — Ay'ın (~1.62) yaklaşık yarısı, Ceres'in (~0.284) ~3 katı. **100 km'lik kaya küresi 0.084 m/s²** (bir insanın ağırlığının ~%1'i). 1 km'lik kaya $8\times10^{-4}$ m/s²: bir toz tanesi bu çekimle dakikalar içinde düşer.

### 4.2 Yüzey kaçış hızı $v_{\rm esc}=R\sqrt{8\pi G\rho/3}$ (m/s)

| $R$ | buz 917 | regolit 1500 | kaya 2500 | bazalt 3000 | demir 7874 | osmiyum 22590 |
|---|---|---|---|---|---|---|
| 1 m | $7.16\times10^{-4}$ | $9.16\times10^{-4}$ | $1.18\times10^{-3}$ | $1.30\times10^{-3}$ | $2.10\times10^{-3}$ | $3.55\times10^{-3}$ |
| 100 m | 0.0716 | 0.0916 | 0.118 | 0.130 | 0.210 | 0.355 |
| 1 km | 0.716 | 0.916 | 1.18 | 1.30 | 2.10 | 3.55 |
| 10 km | 7.16 | 9.16 | 11.8 | 13.0 | 21.0 | 35.5 |
| 100 km | 71.6 | 91.6 | 118 | 130 | 210 | 355 |
| 1000 km | 716 | 916 | 1180 | 1300 | 2100 | 3550 |

Bir "gezengenek"te bile 1000 km kaya için kaçış hızı **1.30 km/s** (Ay 2.38 km/s). 1 km için 1.3 m/s: bir insan bu hızla zıplayıp kaçabilir; bu yüzden km ölçeğinde **atmosfer tutmak imkânsızdır** (§8).

### 4.3 Yüzeyde dairesel yörünge periyodu $T_s=\sqrt{3\pi/(G\rho)}$ (yalnızca yoğunluğa bağlı)

| $\rho$ (kg/m³) | 500 | 917 (buz) | 1500 | 2162 (Ceres) | 2500 | 3000 | 5514 (Dünya) | 7874 (demir) | 22590 (osmiyum) |
|---|---|---|---|---|---|---|---|---|---|
| $T_s$ (h) | 4.75 | 3.45 | 2.70 | 2.24 | 2.09 | 1.91 | 1.41 | 1.18 | 0.694 |

Bu değer aynı zamanda **kırılma (breakup) periyodudur** (§5.4): 1 m'lik bir kaya küresi de, 1000 km'lik bir kaya küresi de 1.906 saatten hızlı dönemez (varsayılan: çakıl yığını, çekim dışında dayanım yok).

### 4.4 Dünya benzeri $g=9.81$ m/s² elde etmek için gereken yoğunluk ve kütle

$$
\rho=\frac{3g}{4\pi GR}=3.509\times10^{10}\,\frac{1}{R[\mathrm{m}]}\ \mathrm{kg/m^3},\qquad
M=\frac{gR^{2}}{G}=1.469\times10^{11}\,R[\mathrm{m}]^{2}\ \mathrm{kg}.
$$

| $R$ | gereken $\rho$ (kg/m³) | $\rho$ (g/cm³) | $\rho/\rho_{\rm Os}$ | gereken $M$ (kg) | yorum |
|---|---|---|---|---|---|
| 1 m | $3.51\times10^{10}$ | $3.51\times10^{7}$ | $1.55\times10^{6}$ | $1.47\times10^{11}$ | **imkânsız**; beyaz cüce ortalamasının ~35 katı [43] |
| 10 m | $3.51\times10^{9}$ | $3.51\times10^{6}$ | $1.55\times10^{5}$ | $1.47\times10^{13}$ | imkânsız (beyaz cüce yoğunluğu mertebesi) |
| 100 m | $3.51\times10^{8}$ | $3.51\times10^{5}$ | $1.55\times10^{4}$ | $1.47\times10^{15}$ | imkânsız |
| 1 km | $3.51\times10^{7}$ | $3.51\times10^{4}$ | $1.55\times10^{3}$ | $1.47\times10^{17}$ | imkânsız |
| 10 km | $3.51\times10^{6}$ | 3509 | 155 | $1.47\times10^{19}$ | imkânsız (soğuk madde); bkz. aşağıdaki düzeltme |
| 100 km | $3.51\times10^{5}$ | 351 | 15.5 | $1.47\times10^{21}$ | imkânsız |
| 1000 km | $3.51\times10^{4}$ | 35.1 | 1.55 | $1.47\times10^{23}$ | osmiyumdan yoğun; **imkânsız** |
| 6371 km | $5.51\times10^{3}$ | 5.51 | 0.244 | $5.97\times10^{24}$ | Dünya ✓ |

**Düzeltme (önemli):** "10 km için 3.5×10⁶ kg/m³ = beyaz cüce yoğunluğu" ifadesi **yanlıştır**. Tipik bir beyaz cücenin ortalama yoğunluğu $\sim10^{6}$ g/cm³ $=10^{9}$ kg/m³ (10⁴–10⁷ g/cm³ aralığı) [43]. 3.5×10⁶ kg/m³ = 3.5×10³ g/cm³, beyaz cücenin ~1/285'idir; ama osmiyumun 155 katıdır — bilinen hiçbir soğuk kütleçekimle bağlı cisme karşılık gelmez. Güneş'in merkez yoğunluğu bile yalnızca 1.62×10⁵ kg/m³'tür [12]; yani 100 km için gereken 3.5×10⁵ kg/m³ Güneş merkezinden **daha yoğundur**.

**Ters soru — gerçek malzemeyle 1 g:** $\rho_{\max}=22\,590$ kg/m³ (osmiyum) için $R=3g/(4\pi G\rho_{\max})=1553$ km, $M=3.55\times10^{23}$ kg ($0.059\,M_\oplus$). Demirle (7874): $R=4456$ km, $M=2.92\times10^{24}$ kg ($0.49\,M_\oplus$). Kaya (2700): $R=12\,990$ km, $M=2.48\times10^{25}$ kg ($4.2\,M_\oplus$). Yani **1 g isteyen bir "gezengenek"in yarıçapı, malzemesine bağlı olarak en az ~1550 km'dir**; kaya için 13 000 km. Bu, "gezengenek" fikrinin temel fiziksel sınırıdır.

### 4.5 Sabit $g=9.81$ m/s² için $v_{\rm esc}=\sqrt{2gR}$ ve $T_s=2\pi\sqrt{R/g}$

| $R$ | 1 m | 10 m | 100 m | 1 km | 10 km | 100 km | 1000 km | 6371 km |
|---|---|---|---|---|---|---|---|---|
| $v_{\rm esc}$ (m/s) | 4.43 | 14.0 | 44.3 | 140 | 443 | 1400 | 4430 | 11 180 |
| $T_s$ | 2.01 s | 6.34 s | 20.1 s | 63.4 s | 201 s | 634 s | 2006 s (33.4 dk) | 5063 s (84.4 dk) |

Tasarım açısından güzel bir sonuç: **1 m'lik bir "1 g" küresinde kaçış hızı yalnızca 4.4 m/s'dir** (bir insanın küçük bir sıçraması). 9.81 m/s² yüzey çekimi tek başına "Dünya gibi" olmak demek değildir; ölçek $v_{\rm esc}$ ve $T_s$'yi belirler. (84.4 dk, Dünya yüzeyinde dairesel yörünge periyodudur — bilinen kontrol değeri.)

### 4.6 "Fiziksel olarak anlamlı mı?" — sınırların özeti

| Ölçek | Baskın fizik | Küre varsayımı | Not |
|---|---|---|---|
| < 10 m | moleküller arası kuvvetler, kohezyon; kütleçekimi ölçülemez | geçersiz (şekil malzemenin) | $g\sim10^{-6}$ m/s²; "gezengenek" kavramı anlamsız |
| 10 m – 10 km | malzeme dayanımı; gözeneklilik; çarpışma şekli | geçersiz (patates/monolit) | asteroitlerin çoğu; kendi kütleçekimiyle şekillenmez |
| 10 – 200 km | dayanım ≈ kütleçekimi geçişi | geçersiz–tartışmalı | $g\lesssim0.2$ m/s²; regolit kütle hareketleri (ör. Bennu, Itokawa) |
| 200 – 500 km | buz için hidrostatik olabilir; kaya için sınırda | **koşullu** | Ceres ✓ (470 km), Hygiea ~ (217 km), Vesta ✗ (261 km) |
| > 500 km | kütleçekimi baskın; iç basınç > akma dayanımı | çoğunlukla geçerli | $g\gtrsim0.3$ m/s²; yine de "gezegen" için yeterli değil |

### 4.7 Arayüz için uyarı/eşik önerileri (özet)

| Kod | Koşul | Seviye | Mesaj (TR/EN) |
|---|---|---|---|
| R_POTATO | $R < R_{\rm pot}(\rho)$ (§5.1) | UYARI (info) | "Bu yarıçapta cisim kendi çekimiyle yuvarlaklaşamaz; küre modeli yalnızca yaklaşım." / "Too small to be rounded; sphere model is an approximation only." |
| RHO_RANGE | $\rho<0.1$ veya $\rho>22590$ kg/m³ | UYARI | "Yoğunluk bilinen soğuk madde aralığının dışında." / "Density outside known cold-matter range." |
| RHO_IMPOSS | 1 g hedefi: $\rho > \rho_{\rm req}(R)$ veya $\rho > \rho_{\max}(R)$ | HATA (fizik) | "Bu yoğunluk hiçbir bilinen malzemeyle mümkün değil." / "No known material can be this dense." |
| SPIN_BREAK | $\Omega \ge \Omega_{\max}=\sqrt{4\pi G\rho/3}$ | HATA | "Cisim kırılma hızının üstünde dönüyor; dağılır." / "Spinning at/above breakup; it would fly apart." |
| SPIN_FAST | $\Omega > 0.5\,\Omega_{\max}$ | UYARI | "Basıklık ihmal edilemez; küre modeli zayıflar (not 07'ye geç)." / "Oblateness non-negligible; use the J2 model." |
| MASS_BROWN | $M > 13\,M_J$ | UYARI (sınıf) | "Döteryum yanma sınırının üstünde: 'gezegen' değil, kahverengi cüce [41]." |
| MASS_STAR | $M > 80\,M_J$ | HATA (sınıf) | "Hidrojen yanması: bu bir yıldız [39]." |
| RADIUS_MAX | $R > 2R_J = 139\,822$ km (soğuk cisim) | UYARI | "Soğuk bir gezegen bu yarıçaptan büyük olamaz [52]." |
| RELATIV | $v_{\rm esc} > 0.01c$ (uyarı), $>0.1c$ (hata) | UYARI/HATA | "Newton kütleçekimi yetersiz." |
| JEANS | $\lambda<6$ (atmosfer açıkken) | UYARI | "Atmosfer tutulamaz (Jeans kaçışı)." |
| RANGE | $R<1$ m veya $R>1.4\times10^{9}$ m; $M<1$ kg veya $M>2.5\times10^{28}$ kg | HATA (girdi) | Girdi aralığı dışı |
| NONFINITE | NaN/Inf veya negatif | HATA | Girdi doğrulama |

---

## 5. Hidrostatik denge, şekil ve dönme sınırları

### 5.1 Yuvarlaklaşma eşiği: "patates yarıçapı"

Bir kürenin içindeki fazla yük basıncı (düzgün yoğunluk):
$$
P(r)=\frac{2\pi}{3}G\rho^{2}\left(R^{2}-r^{2}\right)\ \Rightarrow\
P_c=P(0)=\frac{2\pi}{3}G\rho^{2}R^{2}.
$$
Lineweaver & Norman (2010) [31], $r=R/2$'deki basıncı akma dayanımına eşitler; diferansiyel basınç (tümsek-altı fark) hesabıyla
$$
R_{\rm pot}\approx 240\ \mathrm{km}\left(\frac{\sigma_y}{10\ \mathrm{MPa}}\right)^{1/2}
\left(\frac{\rho}{2.5\ \mathrm{g\,cm^{-3}}}\right)^{-1}\qquad[31],
$$
ki asteroitler için $\sigma_y\sim10$ MPa, $\rho\sim2.5$ g/cm³ kullanımıyla $R_{\rm pot}\approx240$–300 km verir; buzlu uydular için gözlemsel eşik ~200 km'dir [31]. Caplan (2015) aynı sonuca Everest yüksekliği analojisiyle ulaşır [32]. Tancredi & Favre (2008) cüce gezegen adayları için benzer ölçütü ($D\gtrsim200$–900 km, tipik buz yoğunluğuyla ~450 km) kullanır [33].

$P_c$ tablosu (düzgün yoğunluk; gerçekte merkezî sıkışma nedeniyle daha büyük):

| Cisim | $\rho$ | $P_c$ (MPa) | $R_{\rm pot}$ (km, $\sigma_y$=10 MPa, [31] formülü) | Gözlenen şekil |
|---|---|---|---|---|
| Mimas | 1150 | 7.3 | 522 (buz: $\sigma_y\approx2$ MPa → ~230) | triaxial 207.8×196.7×190.6 [29] |
| Enceladus | 1610 | 23 | 373 (buz: $\sigma_y\approx1.5$ MPa → ~210) | triaxial; $J_2/C_{22}=3.51$ [27] |
| Hygiea | 1944 | 25 | 309 | neredeyse küresel, $R=217\pm7$ [34] |
| Vesta | 3460 | 114 | 173 | 569×555×453, **hidrostatik değil** [18][26] |
| Ceres | 2162 | 144 | 278 | 964×964×892, **hidrostatik** [21][25] |
| Ay | 3344 | 4720 | 179 | küresel |

Not: $R_{\rm pot}$ formülü $\rho$ arttıkça **küçülür** (kaya daha yoğun olduğu için basınç daha erken yükselir), ancak kaya $\sigma_y$'si buzdan büyük olduğu için gözlemsel eşik kayada daha büyüktür (300–400 km; [31] ve içindeki Basri & Brown 2006).

### 5.2 Tek tek cisimlerin hidrostatik durumu (kanıtlar)

- **Ceres (470 km):** Dawn gravite + şekil: "hidrostatik dengede" ve normalize atalet momenti 0.37 [25]. Sayısal kontrol: $m=\Omega^2R^3/(GM)=0.0612$, düzgün yoğunluk hidrostatik tahmini $f=5m/4=0.0765$; gözlenen basıklık $(964.4-891.8)/964.4=0.0753$ — %1.6 içinde ✓. Bu, **araçta Ceres için küre modelinin dönme etkisini ihmal eden kullanıcıya** ortalama yarıçaptan ±12–24 km'lik sapma demektir (ekvator 482.1, kutup 445.9 km [13]).
- **Vesta (261 km):** "Vesta'nın bugünkü şekli hidrostatik dengede değildir; Rheasilvia ve Veneneia çarpışma havzaları sapmanın ana kaynağıdır" (Ermakov vd. 2014) [26]. Yoğunluk 3460 kg/m³ [18].
- **Hygiea (217 km):** VLT/SPHERE: "havzasız neredeyse küresel şekil", $R_V=217\pm7$ km, $\rho=1944\pm250$ kg/m³, $P\approx13.8$ h; Ceres kadar küresel [34]. Yuvarlaklaşma eşiğinin hemen altında bir istisna.
- **Mimas (198 km):** küresel şekle *yakın* bir triaksyal elipsoit; ancak zorlanmış librasyon genliğinden $(B-A)/C=0.088\pm0.001$ — "hidrostatik denge durumundan çok uzak" [28]; Thomas (2010) $b$ ekseninin hidrostatik için fazla büyük olduğunu belirtir [29]; Noyelles vd. (2011) benzer şekilde "şekil hidrostatikten hafifçe sapıyor" [30]. **Yorum:** Mimas ya donmuş (fosil) hidrostatik-dışı bir şekil taşır ya da bir yüzey-altı okyanusa sahiptir; 200 km eşiğinin "keskin" olmadığının kanıtıdır.
- **Enceladus (252 km):** Cassini Doppler: $10^6J_2=5435.2\pm34.9$, $10^6C_{22}=1549.8\pm15.6$, $J_2/C_{22}=3.51\pm0.05$; hidrostatik oran $10/3=3.333$ → "cisim hidrostatik dengeden hafifçe sapıyor"; atalet momenti ~0.335 $MR^2$ [27].
- **Sonuç:** "R > 200 km ise küre" kuralı **buz için yaklaşık, kaya için daha büyük eşikle** geçerlidir; 200–500 km bandı geçiş bölgesidir ve tarihsel olarak (Dawn, Cassini) sürprizler bu banttan çıkmıştır.

### 5.3 Akma dayanımı, viskoz gevşeme ve iç basınç

- Akma dayanımı temsili değerleri: buz $\sim1$–10 MPa (sıcaklığa çok duyarlı), kaya/silikat ~10–100 MPa (sıkışma dayanımı); [31] asteroitler için $\sigma_y\sim10$ MPa alır.
- Merkezî basınç $P_c=\tfrac{2\pi}{3}G\rho^2R^2$ (§5.1). Ceres'te $P_c\sim144$ MPa → kaya akma dayanımının üzerinde: iç kısım akabilir/gevşeyebilir. Mimas'ta $P_c\sim7$ MPa → buz için sınırda, kaya için çok altında.
- Viskoz gevşeme zamanı (mertebe): $\tau\sim\eta/(\rho gR)$. Temsili $\eta$ değerleriyle (buz $10^{14}$ Pa·s; kaya $10^{21}$–$10^{24}$ Pa·s — **bu $\eta$ aralığı bir kaynaktan doğrulanmadı, büyüklük mertebesi içindir**): buz 200 km'de $\tau\sim10^{7}$ s (~0.3 yıl) → **buz neden ~200 km'de yuvarlaklaşır**; kaya 300 km'de $\tau\sim10^{12}$–$10^{15}$ s (~10⁵–10⁸ yıl) → kaya neden daha büyük eşiğe ihtiyaç duyar. Bu, §5.1'deki dayanım tablosunun zamana bağlı yüzüdür; "gezengenek" tasarımında kullanıcıya "buz mu kaya mı" sorusunun gerçek fiziksel karşılığı budur.

### 5.4 Dönme kırılma sınırı

Düzgün yoğunluklu, kendi çekimiyle bağlı (dayanımsız) küre ekvatorda $ \Omega^2R = GM/R^2$ olduğunda dağılır:
$$
\Omega_{\max}=\sqrt{\frac{GM}{R^{3}}}=\sqrt{\frac{4\pi G\rho}{3}}=1.672\times10^{-5}\sqrt{\rho}\ \mathrm{rad/s},\qquad
T_{\min}=\sqrt{\frac{3\pi}{G\rho}}=\frac{3.7579\times10^{5}}{\sqrt{\rho}}\ \mathrm{s}.
$$
(Tablo §4.3.) Gerçek cisimler için $\Omega/\Omega_{\max}$: Güneş 0.005; Merkür 0.001; Venüs $<10^{-3}$; **Dünya 0.059**; Ay 0.003; Mars 0.068; **Jüpiter 0.289**; **Satürn 0.374**; Uranüs 0.170; Neptün 0.160; **Ceres 0.247**; Enceladus 0.079. Yani Satürn bile kırılma hızının yalnızca %37'sinde dönüyor; kırılma sınırında dönen bir "gezengenek" doğada yoktur, ama **basıklık modeli (not 07) bu limitin yakınında zorunludur**.

**Asteroit spin bariyeri:** $D\gtrsim150$–300 m cisimler $P\lesssim2.2$ h'de dönmez (çakıl yığını modeli) [48]. Tersinden $\rho=3\pi/(GT^2)$ → $P=2.2$ h için $\rho\ge2251$ kg/m³; yani bariyer, **ρ ≈ 2.2 g/cm³'lik bir yığının** kırılma periyodudur [48]. İstisnalar: 2001 OE84 ($P=29.19$ dk, $D\approx0.9$ km, monolitik) ve (335433) 2005 UW163 (1.290 h) [48]. Büyük asteroitlerin dönme periyotları bu nedenle ~2.2 h ile birkaç gün arasında dağılır; km-altı monolitler daha hızlı, TNO'lar ve büyük buz cisimleri tipik olarak saat–gün mertebesindedir (ör. Chariklo 7.0 h, Haumea 3.9 h, Ceres 9.1 h, Hygiea 13.8 h; [21]–[23][34]).

**Küçük cisim örnekleri (preset adayı olarak dönme):**

| Cisim | $R$ (km) | $\rho$ (kg/m³) | $T_{\rm rot}$ (h) | $T/T_{\min}$ | Kaynak |
|---|---|---|---|---|---|
| Ceres | 469.7 | 2162 | 9.074 | 4.04 | [21] |
| Vesta | 261.4 | 3460 | 5.342 | 3.01 | [18] |
| Pallas | 256.5 | 2889 | 7.813 | 4.02 | [19] |
| Psyche | 111.0 | 4172 | 4.196 | 2.60 | [20] |
| Eros | 8.42 | 2670 | 5.270 | ~2.1 | [24] |
| Hygiea | 217 | 1944 | ~13.8 | ~5.6 | [34] |
| Chariklo | ~151 | — | 7.004 | — | [22] |
| Haumea | 715 (ort.) / 870 (ekv.) | 2600 | 3.915 | ~2.4 | [13][23] |

Haumea'nın 3.9 h'lik dönmesi, ~2.6 g/cm³ ile $T_{\min}\approx2.0$ h olduğundan ona **Jacobi elipsoidi** şekli verir (eksen oranları ~2:1.5:1; [13] $R_{\rm ekv}=870$ km, ortalama 715 km). Chariklo 7.0 h'de dönüyor ve 20 km yarıçaplı halkalara sahip [22]; bu, Roche limitinin (§5.5) küçük cisimlerde de anlamlı olduğunu gösterir.

### 5.5 Roche limiti (kısa)

Birincil çevresinde, yalnızca kendi çekimiyle bağlı bir uydu tidal kuvvetle dağılmasın diye bulunması gereken en küçük yörünge yarıçapı [50]:
$$
d_{\rm rigid}=R_p\left(\frac{2\rho_p}{\rho_s}\right)^{1/3}=1.26\,R_p\left(\frac{\rho_p}{\rho_s}\right)^{1/3},\qquad
d_{\rm fluid}\approx2.44\,R_p\left(\frac{\rho_p}{\rho_s}\right)^{1/3}.
$$
Kontrol (Satürn): $\rho_p=687$ kg/m³ [8], buz uydusu $\rho_s=900$ kg/m³ → $d_{\rm fluid}=2.44\times58\,232\times(687/900)^{1/3}=134\,200$ km $=2.23\,R_S$. Satürn A halkası dış kenarı 2.270 $R_S$ = 136 780 km [17]. **Ölçüm Roche formülünü %2 içinde doğrular** (halka içindeki parçacıklar akışkan gibi davranır). Aynı formül Dünya-Ay için (ρ_M=3344): sıvı 18 400 km, rijit 9500 km — Ay 384 400 km'de, Roche dışında. Quaoar'ın ~7.4 $R_p$'de halkaları gibi istisnalar Roche'un "sadece tidal" resmini zorlar [50].

### 5.6 Küre varsayımının geçerlilik sınırı (araç için)

- $R\gtrsim500$ km ve $\Omega<0.3\Omega_{\max}$: küre + nokta-kütle, varsayılan doğruluk için yeterli (H= bağıl hata $\lesssim$ basıklık $f$, ör. Ceres'te %5; Dünya'da %0.34).
- 200 km $\lesssim R\lesssim$ 500 km: "küreye yakın" ama şekil bölgesel farklı; kullanıcıya uyarı.
- $R\lesssim200$ km (buz) / $R\lesssim300$–400 km (kaya): küre yok; yine de nokta-kütle *dış* alanı (r > 2–3 R) için %10–20 mertebesinde kaba yaklaşım olarak kullanılabilir.
- $f$ veya $J_2$ preset olarak verilmişse (Dünya, Mars, Jüpiter, Satürn, Ay, Ceres), not 07'deki oblate/$J_2$ modeli açılmalı; küre modeli bunlarda $g$'nin ekvator/kutup farkını (%0.3–%10) veremez.

---

## 6. Kütle–yarıçap ilişkileri ve "gezegen" sınırı

### 6.1 Sabit yoğunluk: $M\propto R^{3}$

$\rho=5514$ kg/m³ (Dünya) sabit tutulursa: $M=1,10,100,1000\,M_\oplus$ için $R=6371,\ 13\,720,\ 29\,560,\ 63\,710$ km. Gerçek katı cisimler sıkıştığı için yarıçap daha yavaş büyür ($R\propto M^{0.27}$). Aynı kütle için demir gezegen (ρ~8000–12000) küçük, su gezegeni (ρ~1500–2000) büyüktür; Seager vd. "verilen kütle için en küçük olası boyut saf demir gezegendir" [37].

### 6.2 Gerçek M–R ilişkileri (özet)

| Çalışma | Kapsam | İlişki / bulgu |
|---|---|---|
| Valencia, O'Connell & Sasselov 2006 [35] | 1–10 $M_\oplus$, kaya | $R\propto M^{0.267\text{–}0.272}$ (süper-Merkürlerde $M^{\sim0.3}$); bileşim etkisi |
| Valencia, Sasselov & O'Connell 2007 [36] | süper-Dünya (~7.5 $M_\oplus$) | su içeriği için yarıçap eşiği (GJ 876d için ~12 000 km) |
| Seager vd. 2007 [37] | Fe, silikat, su, C; ≤20 $M_\oplus$ | $\log_{10}R_s=k_1+\tfrac13\log_{10}M_s-k_2M_s^{k_3}$; %5 belirsizlikle Fe/silikat/su ayrılır; 1 $M_\oplus$ fiducial (32.5% Fe) Dünya yarıçapını %3 içinde verir |
| Fortney, Marley & Barnes 2007 [38] | 0.01 $M_\oplus$ – 10 $M_J$, H/He, su, kaya, demir | H/He için ışınım etkisi; su gezegenleri kaya gezegenlerinden %40–50 büyük |
| Chen & Kipping 2017 [39] | 316 cisim, 9 büyüklük mertebesi | parçalı güç yasası: Terran $R\propto M^{0.279}$, Neptün $M^{0.589}$, Jovian $M^{-0.044}$, yıldız $M^{0.881}$; geçişler $2.04\,M_\oplus$, $0.414\,M_J$, $0.080\,M_\odot$ |
| Lopez & Fortney 2016 [52] | sıcak Jüpiterler | birkaç Gyr'lik soğuk dev ≤ ~1.2 $R_J$; sıcak Jüpiterler ~2 $R_J$'ye şişer |

Sayısal örnekler (Chen & Kipping güç yasalarıyla, $M$'den $R$): $1\,M_\oplus\to1\,R_\oplus$ (tanım); $10\,M_\oplus$ Terran sınırsa $10^{0.279}=1.90\,R_\oplus$; $1\,M_J\to1\,R_J$; $10\,M_J$ Jovian sınırsa $10^{-0.044}=0.90\,R_J$; $80\,M_J\approx0.076\,M_\odot\to$ Jovian/yıldız sınırı ~0.8–1.0 $R_J$.

### 6.3 Gaz devlerinde yarıçapın doyumu, kahverengi cüceler, yıldız sınırı

- **Doyum:** Düşük kütlede ($M\lesssim2$–$5\,M_J$) yarıçap kütleyle artar; sonra elektron değenerlik basıncı büzülmeyi durdurur, $R$ pratikte sabitlenir (Jovian $R\propto M^{-0.044}$ [39]). Fortney vd. (2007) H/He modelleri 2.5–5.2 $M_J$ arasında maksimuma ulaşır [39]; soğuk, evrimleşmiş (birkaç Gyr) dev ~1.2 $R_J$'yi geçmez; gözlenen "şişkin" sıcak Jüpiterler ~2 $R_J$'ye ulaşabilir (ışınım/tidal ısıtma ile) [52]. **Araç için pratik üst sınır: $R\le2R_J=139\,822$ km.**
- **Kahverengi cüce sınırı:** 13 $M_J$ (güneş metalitesi) IAU çalışma tanımıdır [41]. Ama bu "sabit" bir sayı değildir: %50 döteryum yanması için $(13.0\pm0.8)M_J$; metalite ve yakılan orana göre 11.0–16.3 $M_J$ aralığı [40].
- **Hidrojen yanması:** 0.07–0.09 $M_\odot$ (73–94 $M_J$) [39]; Chen & Kipping veri-temelli geçiş $0.080\pm0.008\,M_\odot\approx83.8\,M_J$ [39]. Arada kalan her şey "kahverengi cüce"dir (Spiegel vd. [40]).
- **Araç sınıflandırma önerisi:** $M<13\,M_J$ → "gezegen"; $13$–$80\,M_J$ → "kahverengi cüce (gezegen değil; uyarı)"; $>80\,M_J$ → "yıldız". Döteryum sınırı için $13\pm3\,M_J$ bandı uyarı olarak gösterilebilir.

### 6.4 "Gezegen" tanımı (IAU)

- **2003 WGESP (güneş dışı):** "Gerçek kütlesi döteryum termonükleer füzyon sınırının (güneş metalitesi için 13 $M_J$) altında olan ve yıldız ya da yıldız kalıntısı etrafında dolanan cisimler 'gezegen'dir (oluşum biçimine bakılmaksızın); bu sınır üstündekiler 'kahverengi cüce'dir." [41]
- **2006 IAU Resolution 5A/6A (Güneş Sistemi):** gezegen / cüce gezegen için ortak koşul: "kendi kütleçekiminin katı cisim kuvvetlerini yenerek hidrostatik denge (küreye yakın) şekli almasına yetecek kütle"; cüce gezegen ayrıca yörüngesini temizlememiş olmalı; geri kalanı "küçük Güneş Sistemi cisimleri" [42].
- **Aracın izin vermesi gereken aralıklar (öneri):**
  - Girdi (sert): $R\in[1\ \mathrm{m},\,1.4\times10^{9}\ \mathrm{m}]$; $M\in[1\ \mathrm{kg},\,2.5\times10^{28}\ \mathrm{kg}]$.
  - Fiziksel uyarı: $\rho\in[0.1,\,22\,590]$ kg/m³; $M\le13\,M_J$ (gezegen); $R\le2R_J$ (soğuk); $\Omega<\Omega_{\max}$; $v_{\rm esc}<0.01c$.
  - Preset listesi: Güneş (ref), 8 gezegen, Ay, Plüton, Ceres, Vesta, Pallas, Psyche, Europa, Ganymede, Titan, Enceladus, Mimas (+ istenirse Haumea, Chariklo, Eros, Hygiea) — toplam 20–24 kayıt.

---

## 7. Dönme ve basıklık presetleri

### 7.1 $\Omega$, $m$, $f$, $J_2$ (gözlem ve hidrostatik tahmin)

| Cisim | $\Omega$ (rad/s) | $m=\Omega^2R^3/GM$ | $5m/4$ | $f$ (gözlem) | $J_2$ | $J_2/(2f/5)$ | $f/(5m/4)$ | $\Omega/\Omega_{\max}$ |
|---|---|---|---|---|---|---|---|---|
| Güneş | $2.865\times10^{-6}$ | $2.08\times10^{-5}$ | $2.6\times10^{-5}$ | $5\times10^{-5}$ | $2.2\times10^{-7}$ | 0.011 | 1.92 | 0.005 |
| Merkür | $1.24\times10^{-6}$ | $1.01\times10^{-6}$ | $1.27\times10^{-6}$ | 0.0009? | $5.03\times10^{-5}$ | 0.140 | — | 0.001 |
| Venüs | $2.99\times10^{-7}$ | $6.1\times10^{-8}$ | $7.6\times10^{-8}$ | 0.000 | $4.458\times10^{-6}$ | — | — | $<0.001$ |
| Dünya | $7.292\times10^{-5}$ | 0.00345 | 0.00431 | 0.003353 | $1.08263\times10^{-3}$ | 0.807 | 0.778 | 0.059 |
| Ay | $2.662\times10^{-6}$ | $7.58\times10^{-6}$ | $9.47\times10^{-6}$ | 0.0012 | $2.027\times10^{-4}$ | 0.422 | 127 | 0.003 |
| Mars | $7.088\times10^{-5}$ | 0.00457 | 0.00571 | 0.00589 | $1.96045\times10^{-3}$ | 0.832 | 1.032 | 0.068 |
| Jüpiter | $1.759\times10^{-4}$ | 0.0834 | 0.104 | 0.06487 | $1.4736\times10^{-2}$ | 0.568 | 0.622 | 0.289 |
| Satürn | $1.638\times10^{-4}$ | 0.1397 | 0.175 | 0.09796 | $1.6298\times10^{-2}$ | 0.416 | 0.561 | 0.374 |
| Uranüs | $-1.012\times10^{-4}$ | 0.0289 | 0.0361 | 0.02293 | $3.34343\times10^{-3}$ | 0.365 | 0.635 | 0.170 |
| Neptün | $1.083\times10^{-4}$ | 0.0256 | 0.0320 | 0.01708 | $3.411\times10^{-3}$ | 0.499 | 0.534 | 0.160 |
| Ceres | $1.923\times10^{-4}$ | 0.0612 | 0.0765 | 0.0753 | — | — | **0.984** | 0.247 |
| Enceladus | $5.307\times10^{-5}$ | 0.00626 | 0.00782 | — | $5.4352\times10^{-3}$ | — | — | 0.079 |

Okuma:
- **Düzgün yoğunluklu hidrostatik** (Maclaurin) tahmini $f\approx5m/4$'tür; gerçek gezegenlerde merkeze yoğunlaşma (çekirdek) $f$'yi küçültür: oran Jüpiter'de 0.62, Satürn'de 0.56. **Ceres bu oranda 0.98** — neredeyse düzgün yoğunluklu, soğuk, farklılaşmamış bir cisim gibi davranır (Park vd. "kısmen farklılaşmış" der [25]).
- $J_2/(2f/5)$ oranı (düzgün oblate elipsoit için 1) merkezî yoğunlaşmanın ölçüsüdür: Dünya 0.81, Mars 0.83, Jüpiter 0.57, Satürn 0.42, Uranüs 0.37, Neptün 0.50.
- **Ay'ın $f$'si (0.0012) hidrostatik tahminin 127 katıdır** (şekli fosil; tidally locked, yörüngesi itildi). Bu, $f$ preset'ini "hidrostatik" varsaymadan kullanmak gerektiğini gösterir.
- **Merkür'ün $f$'si şüpheli:** NASA fact sheet 0.0009 verir [2], ama $m=1.0\times10^{-6}$ ve $J_2=50.3\times10^{-6}$ ile hidrostatik beklenti $f\approx\tfrac32J_2\approx7.5\times10^{-5}$'tir; 0.0009 bu beklentinin ~12 katıdır. Bu değer büyük olasılıkla bir üst sınır/eski modeldir ve preset'e **konulmamalıdır** (oblate mod için $J_2$ kullanılabilir; not 07 §3.5).
- Uygulamada **her cisim için iki ayrı preset** tutulmalıdır: `shape: "sphere"` (küre: aracın varsayılanı) ve `flattening: f, J2` (oblate model, not 07). Bu notun ana tablosu `sphere` içindir; $f$ ve $J_2$ sadece "oblate modu açıldığında kullanılacak" değerlerdir.

### 7.2 Dönme preset'lerinin seçimi

- **Kullanıcı tanımlı dönme** zorunlu; "rastgele" dönme, kullanıcının enerji/kaçış hızı hesaplarını sessizce bozar (fırlatma hızı ekvator hızından etkilenir: not 06). Arayüzde dönme için şu alanlar: `rotation_period_s` (işaretli: negatif retrograd), `axis_inclination_deg` (opsiyonel), `rotation_model` ∈ {"none","constant","flattened"}.
- Hazır dönme preset'leri: Dünya 23.9345 h, Mars 24.6229 h, Jüpiter 9.925 h, Satürn 10.656 h, Uranüs −17.24 h, Neptün 16.11 h, Ceres 9.074 h, Vesta 5.342 h, Ay 655.72 h (senkron; 27.3 g).
- "Gezengenek" için tipik kullanıcı senaryosu: $P$ için 2–24 h arası; 2 h'ın altına inildiğinde §4.7'deki `SPIN_FAST`/`SPIN_BREAK` uyarıları devreye girmelidir (ρ=3000 için $T_{\min}=1.91$ h; ρ=917 için 3.45 h). **Küçük buzlu "gezengenek"lerde 3.5 h'den kısa dönme fiziksel olarak dağılmaya yol açar.**

---

## 8. Atmosfer tutma: Jeans kaçışı

### 8.1 Bağıntılar

Termal hız $v_{\rm th}=\sqrt{3kT/m_{\rm mol}}$ (rms) veya $\sqrt{2kT/m_{\rm mol}}$ (en olası); Jeans parametresi
$$
\lambda=\frac{GMm_{\rm mol}}{RkT}=\frac{m_{\rm mol}v_{\rm esc}^{2}}{2kT}=\frac{v_{\rm esc}^{2}}{v_{\rm th,mp}^{2}}=\frac{v_{\rm esc}^{2}}{2kT/m_{\rm mol}}
\qquad (v_{\rm th,mp}=\sqrt{2kT/m_{\rm mol}}).
$$
Jeans kaçış akısı $\Phi_J=\dfrac{n\,v_{\rm th,mp}}{2\sqrt\pi}(1+\lambda)e^{-\lambda}$; $\lambda\gg1$ için $\Phi_J\propto e^{-\lambda}$ hızla sıfıra gider. Pratik ölçüt (ders notu): **$v_{\rm esc}>6\,v_{\rm th}$ ise gaz tutulur, $v_{\rm esc}<6\,v_{\rm th}$ ise kaçar** [51]. ($v_{\rm th,rms}=\sqrt{3/2}\,v_{\rm th,mp}$ olduğundan $v_{\rm esc}=6v_{\rm th,rms}$ → $\lambda=36\times1.5=54$; eşik pratikte $\lambda\gtrsim20$–30 mertebesindedir.)

### 8.2 Örnek $\lambda$ tablosu (exobase/son işın sıcaklığı $T$ varsayımıyla)

$\lambda$ değerleri $T$ ve $R$'ye göre hesaplandı (gaz molekül kütlesi: H, He, H₂O, N₂, CO₂):

| Cisim | $T$ (K) | $v_{\rm esc}$ (km/s) | $\lambda$(H) | $\lambda$(He) | $\lambda$(H₂O) | $\lambda$(N₂) | $\lambda$(CO₂) | $v_{\rm esc}/v_{\rm th}$(N₂) |
|---|---|---|---|---|---|---|---|---|
| Jüpiter | 165 | 60.2 | $1.3\times10^{3}$ | $5.3\times10^{3}$ | $2.4\times10^{4}$ | $3.7\times10^{4}$ | $5.8\times10^{4}$ | 157 |
| Dünya | 288 | 11.2 | 26 | 104 | 470 | 731 | 1100 | 22.1 |
| Mars | 214 | 5.03 | 7.1 | 28 | 131 | 195 | 307 | 11.5 |
| Titan | 150 | 2.64 | 2.8 | 11 | 50 | 78 | 122 | 7.2 |
| Plüton | 40 | 1.21 | 2.2 | 8.8 | 40 | 62 | 97 | 6.4 |
| Ay | 300 | 2.38 | 1.1 | 4.5 | 20 | 32 | 50 | 4.6 |
| Ceres | 170 | 0.516 | 0.094 | 0.38 | 1.7 | 2.6 | 4.2 | 1.33 |
| Mimas | 80 | 0.159 | 0.019 | 0.076 | 0.34 | 0.53 | 0.84 | 0.60 |

**Yorum:**
- $\lambda$ sütunları kabaca $T$'ye ve kütleye göre sıralanır; **$R\lesssim500$ km cisimlerde N₂/CO₂ için bile $\lambda<10$** → eser atmosfer dahi uzun süreli tutulamaz (Ceres, Mimas). Bu, §4.6'daki "küçük cisim atmosfer tutamaz" sonucunun nicel ifadesidir.
- Titan (1.467 bar N₂, 94 K [49]) yalnızca **soğuk olduğu için** N₂ tutar; $\lambda$(N₂)≈78 (150 K'de) ve $v_{\rm esc}/v_{\rm th}\approx7.2$. Aynı kütle sıcak olsaydı kaybedecekti.
- Plüton N₂ atmosferini (13 µbar [11]) 40 K'de $\lambda\sim62$ ile tutar; gaz devleri her şeyi tutar (λ ≳ 10³).
- Dünya'da H için $\lambda\sim26$ → hidrojen yavaşça kaçar; bu yüzden Dünya'nın atmosferi oksijenlenmiş ve H₂ yoktur.
- **Araç için:** atmosfer opsiyonu (not 08) açıldığında bu parametreler "sürükleme için üstel model" girdisi olur; $\lambda<6$ uyarısıyla birlikte kullanıcıya "bu gezengenekte atmosfer olamaz" denmelidir. Ölçek yüksekliği $H=kT/(m_{\rm mol}g)$ — ör. Dünya 8.5 km, Mars 11.0 km, Titan ~20 km (NASA: 8.5, 11.0 [4][6]; Titan için hesaplandı).

---

## 9. Python notları

### 9.1 Preset veri yapısı (JSON önerisi)

```json
{
  "schema": "gezengenek.preset/1",
  "id": "earth",
  "name_tr": "Dünya", "name_en": "Earth",
  "class": "planet",
  "source": {"data": "JPL SSD planetary physical parameters [13]", "shape": "NASA Earth Fact Sheet [4]", "accessed": "2026-12-27"},
  "M_kg": 5.97217e24,       "sigma_M_kg": 2.8e20,
  "R_m": 6371008.4,         "sigma_R_m": 0.1,
  "rotation": {"period_s": 86164.0905, "retrograde": false, "model": "flattened"},
  "shape": {"model": "oblate", "flattening": 0.0033528, "J2": 1.08262668e-3, "reference": "WGS84/EGM2008"},
  "atmosphere": {"enabled": true, "p0_Pa": 101325.0, "rho0_kg_m3": 1.217, "scale_height_m": 8500.0},
  "roundness": {"status": "hydrostatic", "evidence": "[13]"},
  "tags": ["terrestrial", "atmosphere", "J2"]
}
```
Kurallar:
- **Yalnızca $M$ ve $R$** (ve isteğe bağlı $f$, $J_2$, dönme, atmosfer) saklanır; $g$, $\rho$, $v_{\rm esc}$, $v_c$, $T_s$, $\Omega_{\max}$ **asla dosyaya yazılmaz** (tek doğruluk kaynağı — single source of truth). Türetikler her okumada hesaplanır; JSON'a yazılırsa iki kaynak çelişir.
- Belirsizlikler ($\sigma_M$, $\sigma_R$) taşınır; arayüz bunları "±" olarak gösterir ve türetik belirsizlikleri §2.3'teki formüllerle hesaplar.
- `unit` alanları her niceliğin adına gömülüdür (`_kg`, `_m`, `_Pa`); arayüz birimleri yalnızca gösterim delega­syonunda dönüştürür (§9.2).
- `class` ∈ {"star","planet","dwarf","moon","asteroid","comet","toy"}.
- Sürüm alanı (`schema`) ileride yeni alan eklemeyi güvenli kılar.

### 9.2 Birimler ve dönüşüm yardımcıları

| Nicelik | Kanonik (iç) | Gösterim | Çevrim |
|---|---|---|---|
| uzunluk | m | km | $R_{\rm km}=R_{\rm m}/1000$ |
| kütle | kg | $M_\oplus$, $M_J$, t | $M_\oplus=5.97217\times10^{24}$ kg [13]; $M_J=1.898125\times10^{27}$ kg [13] |
| yoğunluk | kg/m³ | g/cm³ | $1\ \mathrm{g/cm^3}=1000\ \mathrm{kg/m^3}$ |
| $g$ | m/s² | $g_\oplus$ | $g_\oplus=9.80665$ m/s² (tanımlı standart) |
| hız | m/s | km/s | /1000 |
| süre | s | h, d | /3600, /86400 |

### 9.3 Dönüşüm çekirdeği (örnek, doğrulanmış)

```python
import math
G = 6.67430e-11
M_E = 5.97217e24
M_J = 1.898125e27
C_G = 4.0/3.0*math.pi*G              # 2.79572e-10

def derived(R_m: float, M_kg: float) -> dict:
    if not (R_m > 0 and M_kg > 0 and math.isfinite(R_m) and math.isfinite(M_kg)):
        raise ValueError("R ve M pozitif ve sonlu olmali")
    rho = M_kg / (4.0/3.0*math.pi*R_m**3)
    g = G*M_kg/R_m**2
    v_esc = math.sqrt(2*G*M_kg/R_m)
    return dict(rho_kg_m3=rho, g_m_s2=g, v_esc_m_s=v_esc,
                v_c_m_s=v_esc/math.sqrt(2.0),
                T_orbit_s=2*math.pi*math.sqrt(R_m**3/(G*M_kg)),
                Omega_max_rad_s=math.sqrt(G*M_kg/R_m**3),
                T_min_s=2*math.pi/math.sqrt(G*M_kg/R_m**3))

def from_R_g(R_m: float, g: float):          # (R,g) -> (M, rho)
    M = g*R_m**2/G
    return M, 3*g/(4*math.pi*G*R_m)

def from_g_rho(g: float, rho: float):        # (g,rho) -> (R, M)  -- buyukluk-guvenli yol
    R = 3*g/(4*math.pi*G*rho)
    M = 9*g**3/(16*math.pi**2*G**3*rho**2)
    return R, M
```
- `(g, rho) -> M` formülünde `g**3` ve `rho**2` taşabilir (g=1e3, rho=1 → g³=1e9, sorun değil; ama aşırı değerlerde 1e±300 sınırına yaklaşılır). Daha güvenli: `M = (4/3)*pi*rho*R**3` ile önce `R` hesaplanıp `M = g*R**2/G` kullanmak; ya da log-uzay: `logM = math.log(9/(16*pi**2)) + 3*math.log(g) - 3*math.log(G) - 2*math.log(rho)`.
- `M, rho -> R` için `math.pow(3*M/(4*math.pi*rho), 1/3)` yerine Python 3.11+ `math.cbrt(x)` (negatif/taşma güvenli); yoksa `math.exp(math.log(x)/3)` yalnızca $x>0$ için.
- Geri besleme testi: `(R, rho) -> (M, g) -> (R2, rho2)` en fazla 1 ulp sapmalıdır (§9.5).
- **Yuvarlama zinciri:** arayüzden gelen değerler `float()` ile bir kez okunmalı; ekranda `f"{g:.4g}"` gibi biçimlendirilmeli; biçimlendirilmiş metin geri yazılmamalı.

### 9.4 Sayısal taşma/underflow ve doğrulama önlemleri

1. Girdileri kanonik SI'a çevir, `isfinite` ve `>0` kontrol et; §4.7'deki `RANGE` sınırlarının dışını (`R < 1 m` veya `M < 1 kg` gibi) sertçe reddet (fiziksel anlam yok).
2. `4/3*pi*R**3` ara çarpımı: $R=1.4\times10^9$ için $R^3\sim2.7\times10^{27}$ — çift hassasiyette sorun yok; $R>10^{100}$ m gibi saçma girdilerde önce üst sınır kontrolü yap.
3. `rho` için üst sınır 22 590 (osmiyum) **hard-error değil**, `RHO_RANGE` uyarısıdır; hesaplama yine yapılır ("matematiksel olarak hesaplanabilir, fiziksel olarak olağandışı" — bu ayrımı kullanıcıya göster).
4. Kırılma kontrolü ayrı: `Omega = 2*pi/abs(T)`; `Omega_max = sqrt(G*M/R**3)`; `Omega >= Omega_max` → HATA, `>0.5*Omega_max` → UYARI.
5. $v_{\rm esc}/c$ ($c=299\,792\,458$ m/s) > 0.01 → Newton uyarısı; > 0.1 → hata. (Dünya kütlesi $R<0.9$ m'de %10'a ulaşır.)
6. Jeans: $\lambda = G M m/(R k T)$; $T\le0$ ise atmosfer modeli devre dışı; $\lambda<6$ → UYARI.
7. Tüm türetikler `dict` döndür; arayüz tek yönlü hesaplar (kullanıcı girdisi → türetik), türetikten girdiye **geri yazma yapılmaz**.
8. Birim dönüşümü yalnızca "kenar"da (parser/formatter) yapılır; iç kodda SI.

### 9.5 Örnek pytest test değerleri

```python
import math, pytest
G = 6.67430e-11

PRESET_CHECK = {   # name: (R_m, M_kg, rho, g, v_esc_km_s)
 "earth":   (6371008.4, 5.97217e24, 5513.4, 9.8202, 11.186),
 "mars":    (3389500.0, 6.41691e23, 3934.0, 3.7278, 5.027),
 "moon":    (1737400.0, 7.346e22,   3344.0, 1.6235, 2.376),
 "ceres":   (469700.0,  9.38416e20, 2162.0, 0.2839, 0.516),
 "mimas":   (198200.0,  3.7509e19,  1150.1, 0.06373, 0.1591),
 "jupiter": (69911000.0, 1.898125e27, 1326.2, 25.921, 60.20),
}
@pytest.mark.parametrize("name,vals", PRESET_CHECK.items())
def test_derived(name, vals):
    R, M, rho, g, vesc = vals
    assert math.isclose(M/(4/3*math.pi*R**3), rho, rel_tol=2e-3)
    assert math.isclose(G*M/R**2, g, rel_tol=2e-3)
    assert math.isclose(math.sqrt(2*G*M/R)/1000, vesc, rel_tol=2e-3)

def test_roundtrip():
    R, rho = 1.0e6, 3000.0
    M = 4/3*math.pi*rho*R**3
    g = G*M/R**2
    R2 = 3*g/(4*math.pi*G*rho)
    assert math.isclose(R2, R, rel_tol=1e-12)

def test_g_rho_to_M():
    g, rho = 9.8202, 5513.4              # Dünya (GM/R^2 ve ortalama yoğunluk)
    R = 3*g/(4*math.pi*G*rho)            # 6371.0 km
    M = 9*g**3/(16*math.pi**2*G**3*rho**2)
    assert math.isclose(R/1000, 6371.0, rel_tol=1e-4)
    assert math.isclose(M, 5.972e24, rel_tol=2e-3)

def test_breakup():
    # rho=3000 -> T_min = 1.906 h ; rho=2251 -> 2.20 h (spin barrier)
    assert math.isclose(math.sqrt(3*math.pi/(G*3000))/3600, 1.9058, rel_tol=1e-4)
    assert math.isclose(math.sqrt(3*math.pi/(G*2251))/3600, 2.200, rel_tol=1e-3)

def test_unphysical():
    # R=10 km, rho=3.51e6 -> g=9.81 ama uyari beklenir
    R, rho = 1e4, 3.509e6
    g = 4/3*math.pi*G*rho*R
    assert math.isclose(g, 9.81, rel_tol=1e-3)
    assert RHO_IMPOSS_WARN(R, rho) is True   # 155x osmium

def test_breakup_reject():
    with pytest.raises(BreakupError):
        validate_spin(M=1e24, R=1e6, T_rot_h=1.0)   # T_min ~ 2.1 h
```
Test eşikleri: türetik değerlerde `rel_tol=2e-3` (kaynak yuvarlamaları NASA tablolarının 3–4 basamaklı olmasından), kapalı form özdeşliklerinde `rel_tol=1e-12`.

---

## 10. Kaynaklar

1. NASA NSSDCA — Planetary Fact Sheet (Metric) — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
2. NASA NSSDCA — Mercury Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/mercuryfact.html
3. NASA NSSDCA — Venus Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/venusfact.html
4. NASA NSSDCA — Earth Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
5. NASA NSSDCA — Moon Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html
6. NASA NSSDCA — Mars Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html
7. NASA NSSDCA — Jupiter Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html
8. NASA NSSDCA — Saturn Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturnfact.html
9. NASA NSSDCA — Uranus Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/uranusfact.html
10. NASA NSSDCA — Neptune Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html
11. NASA NSSDCA — Pluto Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/plutofact.html
12. NASA NSSDCA — Sun Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
13. JPL Solar System Dynamics — Planetary Physical Parameters — https://ssd.jpl.nasa.gov/planets/phys_par.html
14. JPL Solar System Dynamics — Planetary Satellite Physical Parameters — https://ssd.jpl.nasa.gov/sats/phys_par/
15. NASA NSSDCA — Jovian Satellite Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/joviansatfact.html
16. NASA NSSDCA — Saturnian Satellite Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturniansatfact.html
17. NASA NSSDCA — Saturnian Rings Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/satringfact.html
18. JPL SBDB API — 4 Vesta fiziksel parametreler (`phys-par=1`; Park et al. 2025, Nat. Astron.) — https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=4&phys-par=1
19. JPL SBDB API — 2 Pallas — https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2&phys-par=1
20. JPL SBDB API — 16 Psyche — https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=16&phys-par=1
21. JPL SBDB API — 1 Ceres — https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=1&phys-par=1
22. JPL SBDB API — 10199 Chariklo — https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=10199&phys-par=1
23. JPL SBDB API — 136108 Haumea — https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=136108&phys-par=1
24. JPL SBDB API — 433 Eros — https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=433&phys-par=1
25. Park, R. S. et al. (2016) "A partially differentiated interior for (1) Ceres deduced from its gravity field and shape", Nature 537, 515–517 — https://pubmed.ncbi.nlm.nih.gov/27487219/
26. Ermakov, A. I. et al. (2014) "Constraints on Vesta's interior structure using gravity and shape models from the Dawn mission", Icarus 240, 146–160 — https://doi.org/10.1016/j.icarus.2014.05.015
27. Iess, L. et al. (2014) "The gravity field and interior structure of Enceladus", Science 344, 78–80 — https://pubmed.ncbi.nlm.nih.gov/24700854/
28. "Mimas: Strong forced longitudinal librations and constraints to its internal structure using Cassini ISS observations" (HAL) — https://hal.science/hal-03804437
29. Thomas, P. C. (2010) "Sizes, shapes, and derived properties of the saturnian satellites after the Cassini nominal mission" (PDF) — https://ciclops.org/media/sp/2011/6794_16344_0.pdf
30. Noyelles, B. et al. (2011) "The rotation of Mimas", A&A 536, A60 — https://www.aanda.org/articles/aa/full_html/2011/12/aa17558-11/aa17558-11.html
31. Lineweaver, C. H. & Norman, M. (2010) "The Potato Radius: a Lower Minimum Size for Dwarf Planets", arXiv:1004.1091 — https://arxiv.org/abs/1004.1091
32. Caplan, M. E. (2015) "Calculating the Potato Radius of Asteroids using the Height of Mt. Everest", arXiv:1511.04297 — https://arxiv.org/abs/1511.04297
33. Tancredi, G. & Favre, S. (2008) "Which are the dwarfs in the Solar System?", Icarus 195, 851–862 (ADS) — https://ui.adsabs.harvard.edu/abs/2008Icar..195..851T
34. Vernazza, P. et al. (2020) "A basin-free spherical shape as an outcome of a giant impact on asteroid Hygiea", Nature Astronomy 4, 136–141 — https://www.nature.com/articles/s41550-019-0915-8
35. Valencia, D., O'Connell, R. J. & Sasselov, D. (2006) "Internal structure of massive terrestrial planets", Icarus 181, 545 — https://arxiv.org/abs/astro-ph/0511150
36. Valencia, D., Sasselov, D. D. & O'Connell, R. J. (2007) "Radius and Structure Models of the First Super-Earth Planets", ApJ 656, 545 — https://arxiv.org/abs/astro-ph/0610122
37. Seager, S., Kuchner, M., Hier-Majumder, C. A. & Militzer, B. (2007) "Mass–Radius Relationships for Solid Exoplanets", ApJ 669, 1279 — https://arxiv.org/abs/0707.2895
38. Fortney, J. J., Marley, M. S. & Barnes, J. W. (2007) "Planetary Radii across Five Orders of Magnitude in Mass and Stellar Insolation", ApJ 659, 1661 — https://arxiv.org/abs/astro-ph/0612671
39. Chen, J. & Kipping, D. M. (2017) "Probabilistic Forecasting of the Masses and Radii of Other Worlds", ApJ 834, 17 — https://arxiv.org/abs/1603.08614
40. Spiegel, D. S., Burrows, A. & Milsom, J. A. (2011) "The Deuterium-Burning Mass Limit for Brown Dwarfs and Giant Planets", ApJ 727, 57 — https://arxiv.org/abs/1008.5150
41. IAU Working Group on Extrasolar Planets (WGESP), 2003 — Definition of a "Planet" — https://aboss.dtm.carnegiescience.edu/iau/working-group-on-extrasolar-planets-definition-of-a-planet
42. IAU (2006) — Resolution 5A/5B/6A/6B, "Definition of a Planet in the Solar System" (tam metin) — https://www.iau.org/IAU/News/PR2006/iau-resolution-planet-definition-voting.aspx
43. Wikipedia — "White dwarf" (yoğunluk ~10⁶ g/cm³, 10⁴–10⁷ g/cm³) — https://en.wikipedia.org/wiki/White_dwarf
44. Wikipedia — "Osmium" (yoğunluk 22.587 g/cm³, CRC) — https://en.wikipedia.org/wiki/Osmium
45. Wikipedia — "Ice" (yoğunluk 0.9167 g/cm³, CRC) — https://en.wikipedia.org/wiki/Ice
46. Wikipedia — "Iron" (yoğunluk 7.874 g/cm³) — https://en.wikipedia.org/wiki/Iron
47. Verma, A. K., Margot, J.-L. & Greenberg, A. H. (2017) "Prospects of Dynamical Determination of GR Parameter β and Solar Quadrupole Moment J₂...", ApJ 845, 166 (J₂⊙ = 2.2×10⁻⁷) — https://iopscience.iop.org/article/10.3847/1538-4357/aa8308
48. Carbognani, A. (2019) "The Spin-Barrier Ratio for S and C-Type Main Asteroids Belt", arXiv:1903.11876 (Planet. Space Sci. 147, 1) — https://arxiv.org/abs/1903.11876
49. Fulchignoni, M. et al. (2005) "In situ measurements of the physical characteristics of Titan's environment", Nature 438, 785–791 (yüzey basıncı 1467±1 hPa, 93.65 K) — https://www.nature.com/articles/nature04314
50. Wikipedia — "Roche limit" (rijit 1.26, akışkan 2.44 formülleri; Quaoar istisnası) — https://en.wikipedia.org/wiki/Roche_limit
51. NJIT Phys 320 Lecture 8 — "Our Solar System" (Jeans ölçütü: 6 v_th kuralı, v_th = √(3kT/m)) — https://web.njit.edu/~cao/Phys320_L8.pdf
52. Lopez, E. D. & Fortney, J. J. (2016) "Re-inflated Warm Jupiters Around Red Giants", ApJ 818, 4 (soğuk dev ≤ ~1.2 R_J; sıcak Jüpiterler ~2 R_J) — https://arxiv.org/abs/1510.00067

---

## 11. Belirsizlikler, doğrulanmamış noktalar ve açık işler

1. **Jüpiter $J_2$:** NASA fact sheet 14 736×10⁻⁶ [7] ile not 07'nin kullandığı 14 696.43×10⁻⁶ arasında %0.27 fark var. Bu notta fact sheet değeri tabloda verildi; karar verilince tek kaynağa sabitlenmeli.
2. **Satürn dönmesi:** 10.656 h System III [8]; 1 bar referanslı dönme (10.57 h) ve iç dönme farkı biliniyor; tek değer seçilmeli.
3. **Ceres $J_2$'si** bu notta yok (Park vd. [25] tam metnine erişilmedi; yalnızca özet okundu). Gerekirse makalenin tablolarından alınmalı.
4. **Mimas'ın hidrostatik durumu tartışmalı:** şekil küresele yakın [29][30] ama zorlanmış librasyon $(B-A)/C=0.088$ [28] hidrostatikten uzak gösteriyor; "en küçük hidrostatik cisim Mimas mı?" sorusu bu notta **kapatılmadı**. Ceres (470 km) kesin, Hygiea (217 km) güçlü aday.
5. **Viskozite değerleri (§5.3)** bir kaynaktan doğrulanmadı; yalnızca mertebe göstergesi.
6. **Haumea yoğunluğu/kütlesi** [13] gezegen tablosundan (4006×10²¹ kg, 2600 kg/m³, $R_V$ 715 km) alındı; SBDB `phys-par` yalnızca dönme periyodunu verdi [23].
7. **Chariklo, Psyche, Pallas** için kütle/yoğunluk belirsizliği %1–2; "gezengenek" preset'i olarak kullanılırken $\pm$ aralık gösterilmeli.
8. **"Beyaz cüce yoğunluğu" ifadesi** (10 km, 3.5×10⁶ kg/m³) düzeltildi (§4.4); kaynak [43] tipik beyaz cüce için 10⁶ g/cm³ = 10⁹ kg/m³ der.
9. **Sun'nun $J_2$'si** 2.2×10⁻⁷ [47]; güneş yüzeyi için "yüzey" tanımı fotosferdir ve basınç (optik derinlik 1: 0.125 bar) [12] gezegen yüzeyi tanımıyla aynı değildir.
10. **Doğrulanamayan:** "gezengenek" teriminin literatürde standart bir karşılığı yok; bu notta "küre varsayımıyla tanımlanmış, kullanıcı yapımı küçük gezegen" anlamında kullanıldı.
11. **Europa/Ganymede/Enceladus ekzosferleri** tabloda "eser" olarak geçti; sayısal basınç değerleri bu notta bir kaynaktan doğrulanmadı (atmosfer modeli için önemsiz; $p_0$ girilirse 0 kullanılmalı).
12. **Merkür basıklığı** (NASA 0.0009) §7.1'de şüpheli işaretlendi; oblate mod için yalnızca $J_2=50.3\times10^{-6}$ [2] kullanılmalı.
13. **Preset kapsamı:** Kullanıcının istediği 20 cisim + Güneş tabloda mevcut; "eksik" görünen bir şey yok. Ek öneri (opsiyonel): Hygiea, Haumea, Chariklo, Eros — yukarıda değerleriyle verildi.
