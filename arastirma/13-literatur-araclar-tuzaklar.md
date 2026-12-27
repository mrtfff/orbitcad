# 13 — Literatür, Mevcut Simülatörler/Araçlar, Yaygın Hatalar ve TR–EN Terim Sözlüğü

> **Durum:** Derin araştırma notu (13/15). **Tarih:** 2026-12-27. **Kapsam:** proje (`orbit_tool`) için kaynak hiyerarşisi, açık kaynak yazılım seçimi, eğitim amaçlı simülatörlerle karşılaştırma, kaynaklı kavram yanılgıları, tarihsel birincil kaynaklar, doğrulanmış sabitler ve 80+ terimlik TR–EN sözlük.
> **Yöntem notu:** Bu oturumda SearXNG motorları (duckduckgo, google cse, brave, qwant) geçici olarak askıya alındığı için aramalar yerleşik web aramasıyla, künye/DOI/lisans doğrulamaları ise doğrudan **Open Library API**, **Crossref API**, **GitHub API** ve resmî PDF/sayfa okumalarıyla yapıldı. Okunmayan sayfa kaynakçaya alınmadı; "doğrulanamadı" işaretleri açıkça yazıldı.

---

## 0. Yönetici özeti (TL;DR)

- **Kaynak hiyerarşisi net:** türetme ve formül için Curtis (lisans) + Vallado (uygulama) + Bate–Mueller–White (klasik vektörel); zaman/koordinat/bozulma ayrıntısı için Vallado + Montenbruck–Gill; matematiksel derinlik için Battin; tarihsel iddialar için Principia/Treatise + SEP.
- **Kritik sabit düzeltmesi:** Kullanıcının "IAU nominal `GM⊕ = 3.986004418e14`" ifadesi iki farklı şeyi birleştiriyor. **IAU 2015 B3 nominal değeri `3.986004e14`** (tam, dönüşüm çarpanı); **`3.986004418e14`** ise IERS 2010 / WGS 84'ün *TCG-uyumlu en iyi tahmini* (belirsizlik ±8×10⁵). Aynı ayrım yarıçapta da var: IAU nominal `R_eE = 6.3781e6` m, WGS 84 `a = 6378137` m. Bu notta ikisi de tablolanır ve hangisinin nerede kullanılacağı yazılır (§6.2).
- **poliastro arşivlendi** (14 Ekim 2023, GitHub `archived: true`); yerine **hapsira** (MIT, 0.18.0, Aralık 2023) çatalı var ama son push Mayıs 2024 — ikisi de bu projenin çekirdek bağımlılığı olmamalı, yalnızca çapraz doğrulama kaynağı olabilir.
- **Bağımlılık kararı:** çekirdek `numpy + scipy` (`solve_ivp`, DOP853) + `matplotlib`; N-cisim/REBOUND, Astropy, Orekit, GMAT, SPICE **opsiyonel doğrulama**; SPICE "açık kaynak lisanslı" değil (NAIF kuralları yeniden dağıtımı sınırlıyor) — bu yüzden ürüne gömülmez.
- **Eğitim simülatörleri** (PhET G&O, PhET MSS, NASA Eyes, KSP, Universe Sandbox, Orbiter, SpaceEngine) farklı varsayımlar kullanır: PhET sabit küçük zaman adımı + 2–4 cisim Newton; KSP patched conic + SOI; SpaceEngine "ray üstünde" Kepler + analitik efemeris; Universe Sandbox gerçek N-cisim + RK4/Euler + zaman adımı hatası. Hiçbiri bu projenin "tek ekonomik model + iki çıkış eşiği (enerji ve SOI) + dönme/J2/atmosfer/sekme anahtarları" birleşimini sunmuyor.
- **En sinsi hata** dönen gezegende kaçış hızı: doğru ifade doğuya teğetsel fırlatmada **`v_esc − u`**, yanlış olan `sqrt(v_esc² − u²) − u` (iki farklı sınır durumunun birleştirilmesi). Ekvatorda fark ~9.7 m/s; kavram olarak yanlış (§4).
- **Kavram yanılgıları** için en güçlü iki kaynak: Kavanagh & Sneider (2006/2007, *Astronomy Education Review*) — 8 yanılgıyı listeler ve üniversite öğrencileri/öğretmenlerde bile yaygın olduğunu gösterir; NASA "Basics of Space Flight" Bölüm 3 — yörüngede yerçekiminin hâlâ baskın olduğunu açıkça yazar.
- **Fark edilen kaynak tutarsızlığı:** JPL SSD "Astrodynamic Parameters" sayfası AU'yu "IAU 2012 Resolution B1" diye etiketliyor; resmî PDF **Resolution B2**'dir [9][10]. Bu tür etiket hataları kaynak tablolarında bulunur; hangi çözünürlük numarası doğru, kontrol edilmeli.

---

## 1. Standart ders kitapları ve referanslar

### 1.1 Künye tablosu

| # | Eser (yazar) | Basım / yıl / yayıncı | ISBN / DOI | Hangi konuda otorite |
|---|---|---|---|---|
| 1 | **Curtis**, *Orbital Mechanics for Engineering Students* | 4. baskı, 2020, Butterworth-Heinemann (Elsevier) | ISBN 978-0-08-102133-0 [23] | Lisans düzeyi iki-cisim, zaman denklemi, yörünge manevraları, MATLAB algoritmaları; **notasyon ve örnek problem** kaynağı |
| 1b | aynı eser, 3. baskı (2014) | 2014, Elsevier | ISBN 978-0-12-374778-5 [24] | Eski baskı; bölüm numaraları 4. baskıda kayabilir |
| 2 | **Vallado**, *Fundamentals of Astrodynamics and Applications* | 5. baskı, 2022, Microcosm Press, 1122 s. | ISBN 978-1-881883-21-0 (karton kapak), 978-1-881883-22-7 (ciltli) [17] | **Uygulamalı astrodinamik başvuru kitabı**: koordinat/zaman sistemleri, bozulmalar, ilk yörünge tayini, TLE/SGP4; karar için 1 numaralı başvuru |
| 3 | **Bate, Mueller & White**, *Fundamentals of Astrodynamics* | 1971, Dover | ISBN 978-0-486-60061-1 [24] | Klasik vektörel türetmeler, fırlatma/kaçış geometrisi, manevralar; "mühendislik klasiği" |
| 4 | **Battin**, *An Introduction to the Mathematics and Methods of Astrodynamics* (Revised ed.) | 1999, AIAA | ISBN 978-1-56347-342-5; DOI 10.2514/4.861543 [18][25] | Matematiksel derinlik: Lambert, sınır-değer problemi, hipergeometrik fonksiyonlar, sayısal yöntemler; MIT 16.346 ders kitabı |
| 5 | **Prussing & Conway**, *Orbital Mechanics* | 2. baskı, 2012, Oxford University Press | ISBN 978-0-19-983770-0 [24] | Kısa, öz lisansüstü ders kitabı; manevra optimizasyonu |
| 6 | **Murray & Dermott**, *Solar System Dynamics* | 1999/2000, Cambridge University Press | ISBN 978-0-521-57597-3; DOI 10.1017/CBO9781139174817 [25] | N-cisim, seküler bozulmalar, rezonans, Hill/Laplace yarıçapları, CR3BP — `15` numaralı notun omurgası |
| 7 | **Danby**, *Fundamentals of Celestial Mechanics* | 2. baskı, 1988, Willmann-Bell | ISBN 978-0-943396-20-0 [24] | Klasik gök mekaniği, sayısal yöntemlerin tarihsel bağlamı |
| 8 | **Montenbruck & Gill**, *Satellite Orbits: Models, Methods and Applications* | 2000, Springer | ISBN 978-3-540-67280-7; DOI 10.1007/978-3-642-58351-3 [25] | Uydu yörünge modelleri: atmosfer modelleri, J2 ve üstü, GPS, uydu dinamiği — `07`/`08` için birincil |
| 9 | **Taylor**, *Classical Mechanics* | 2005, University Science Books | ISBN 978-1-891389-22-1 [24] | Lagrangian/Hamiltonian formalizmi, merkezî kuvvet, pertürbasyon teorisi (öğretici türetme) |
| 10 | **Goldstein, Poole & Safko**, *Classical Mechanics* | 3. baskı, 2002, Addison-Wesley | ISBN 978-0-201-65702-9 [24] | Lisansüstü klasik mekanik başvurusu; semplektik yapı ve korunum yasaları |
| 11 | **Kleppner & Kolenkow**, *An Introduction to Mechanics* | 2. baskı, 2014, Cambridge University Press | ISBN 978-0-521-19811-0 [24] | Yeni başlayan için sezgisel ama titiz mekanik; yörünge kavram yanılgılarını kırmada iyi |
| 12 | **Hairer, Lubich & Wanner**, *Geometric Numerical Integration* | 2. baskı, 2006, Springer | ISBN 978-3-540-30663-4; DOI 10.1007/3-540-30666-8 [25] | Semplektik entegratörler, uzun süreli enerji davranışı — `11` için teorik omurga |
| 13 | **Press, Teukolsky, Vetterling & Flannery**, *Numerical Recipes* | 3. baskı, 2007, Cambridge University Press | ISBN 978-0-521-88068-8 [24] | Sayısal tarifler, kök bulma, adaptif RK; "pratik mutfak" |
| 14 | **OpenStax**, *University Physics Volume 1* | 2016, OpenStax (Rice University), CC BY 4.0 | ISBN 978-1-938168-27-7 (basılı), 978-1-947172-20-3 (PDF) [21][22] | Ücretsiz, atıf serbest lisans düzeyi mekanik; evrensel çekim ve uydu yörüngeleri bölümleri |
| 15 | **MIT OCW 16.07 Dynamics** | Güz 2009, Prof. Widnall, Deyst, Greitzer | ocw.mit.edu/courses/16-07-dynamics-fall-2009 [19] | Merkezî kuvvet, Kepler, yörünge transferleri, dönen çerçeve ders notları (CC BY-NC-SA) |
| 16 | **MIT OCW 16.346 Astrodynamics** | Güz 2008, Prof. Richard Battin | ocw.mit.edu/courses/16-346-astrodynamics-fall-2008 [18] | Battin'in kendi ders notları: Lambert, patched conics, J2, RK, 3-cisim; **lisans CC BY-NC-SA** |
| 17 | **MIT OCW 12.400 The Solar System** | Bahar 2006, Prof. Richard Binzel | ocw.mit.edu/courses/12-400-the-solar-system-spring-2006 [20] | Gezegen bilimi bağlamı; "cirit fırlatma" problemi (yörüngeye giriş) |
| 18 | **NASA/JPL**, *Basics of Space Flight* | Bölüm 3 (Gravity & Mechanics), Bölüm 5 (Planetary Orbits); güncel sayfa 2023 | science.nasa.gov/learn/basics-of-space-flight [58][59][60] | Operasyonel dile çevrilmiş kavramlar; "yörüngede yerçekimi hâlâ baskın" ifadesi |
| 19 | **ESA Education**, "2. Orbit", "Marble-ous ellipses", CESAR Orbits, Classroom tools | 2010– | education.esa.int, cesar.esa.int [80]–[84]; CESAR [81] | Avrupa'da okul düzeyi yörünge anlatımı (CESAR: Kepler yasaları laboratuvarı); **ama** "merkezkaç kuvveti" dilini kullanır (bkz. §4.2) |

> **Künye doğrulaması:** ISBN'ler Open Library API [24], DOI'ler Crossref API [25] üzerinden 2026-12-27'de doğrulandı. Curtis 4. baskı künyesi MathWorks [23] ve kütüphane kataloglarında aynı ISBN ile görünüyor.

### 1.2 Hangi kaynağı hangi işte kullanırız (yetki haritası)

| İş | Birincil | İkincil | Neden |
|---|---|---|---|
| Vektörel iki-cisim türetmesi (e-vektörü, konik, vis-viva) | Bate–Mueller–White; Curtis | Vallado §2, Battin | Klasik türetmeler en temiz burada; sembol tanımları karşılaştırmalı okunur |
| Yörünge elemanları ↔ durum vektörü (3B) | Vallado (Alg. 9, 10) | Curtis Böl. 4 | Vallado tekil durumları (i≈0, e≈0) açıkça ele alır |
| Kepler denklemi çözücüleri | Battin; Curtis | Vallado | Battin yakınsama/kararlılık analizini verir |
| Hiperbol, v∞, C3, Barker | Curtis; Bate–Mueller–White | Vallado | Sayısal örnek ve tablolar |
| SOI/Hill tanımı | Vallado; Murray & Dermott | Battin (patched conics) | "Hangi yarıçap" sorusu ancak tanım farklarıyla açık kalır |
| J2 potansiyeli ve seküler oranlar | Vallado §8; Montenbruck & Gill | Curtis Böl. 10 | İşaret konvansiyonları burada karşılaştırılır |
| Atmosfer ve sürüklenme | Montenbruck & Gill; Vallado §8.6 | Curtis (balistik giriş) | Ölçek yüksekliği, Cd rejimleri |
| Roket denklemi, yerçekimi kaybı | Taylor (değişken kütle); Goldstein | Curtis Böl. 11 | Lisans düzeyi türetme |
| Sayısal entegrasyon | Hairer–Lubich–Wanner; SciPy belgeleri | Numerical Recipes | Semplektik/adaptif ayrımı |
| Tarihsel iddialar | Principia (1687), Treatise (1728), Astronomia Nova (1609), Harmonices Mundi (1619) | SEP, Smithsonian | Birincil metin olmadan "Newton şunu demişti" yazılmaz |

### 1.3 Baskı/sürüm notları (bizim notlarda kullanılan kural)

- Kitap bölümüne atıf yaparken **baskı numarası + yıl** yazılır (Curtis 4e 2020, Vallado 5e 2022); aksi hâlde bölüm numarası uyuşmaz.
- MIT OCW ders notları **CC BY-NC-SA**; ürüne metin kopyalanmaz, yalnızca okunur ve kendi sembolümüzle yeniden yazılır.
- OpenStax **CC BY 4.0**; görsel/şekil bile alıntılanabilir ama atıf zorunlu.

---

## 2. Açık kaynak yazılımlar ve kütüphaneler

### 2.1 Karşılaştırma tablosu (lisans ve durum 2026-12-27'de GitHub API [26] ile doğrulandı)

| Yazılım | Tür | Lisans | Durum (son push / sürüm) | Doğruluk sınıfı | Projede karar |
|---|---|---|---|---|---|
| **numpy + scipy** (`solve_ivp` DOP853, RK45, `solve_ivp` olayları) | Sayısal çekirdek | BSD-3-Clause [41] | Aktif (SciPy ana dal 2026-12-26) | Yüksek (8(7). mertebe gömülü adaptif) | **Çekirdek bağımlılık** — `11`'de test edildi |
| **matplotlib** | Grafik | Matplotlib (PSF tabanlı, BSD uyumlu) [42] | Aktif (2026-12-25) | — | **Çekirdek** (PNG/SVG üretimi) |
| **poliastro** | Astrodinamik | MIT | **Arşivli** (son push 2023-10-14) [27][28] | Orta (patched conic + sayısal) | Yalnızca eski sonuçlarla karşılaştırma; **kullanılmaz** |
| **hapsira** | poliastro çatalı | MIT | 0.18.0 (2023-12-24), son push 2024-05-09 [29][30] | Orta | Referans okuma; bağımlılık değil |
| **REBOUND** | N-cisim (C + Python) | GPL-3.0 [32] | Aktif, v5.2.5 [32] | Çok yüksek (IAS15, WHFast, MERCURIUS) [31][33] | **GPL uyumluluğu** nedeniyle ürüne gömülmez; 3-cisim doğrulama deneyi için harici |
| **Astropy** | Birim/sabit/koordinat | BSD-3-Clause [6] | Aktif (2026-12-21) | Referans sabitler (IAU 2015/2012, CODATA 2022) [5] | Sabit çapraz kontrolü; üründe bağımlılık gereksiz (sabitler gömülü) |
| **Orekit** | Uçuş dinamiği (Java) | Apache-2.0 [34] | Aktif (2026-12-11) | Yüksek (tam kuvvet modeli, J2..J_n, üçüncü cisim) | Yalnızca ileri seviye referans; Java bağımlılığı istemiyoruz |
| **GMAT (NASA)** | Görev analizi (C++, GUI) | Apache-2.0 [35] | Aktif (son push 2026-11-10) | Yüksek (tam sayısal, optimizasyon) | Akademik doğrulama hedefi; uygulamaya gömülmez |
| **SPICE / CSPICE / SpiceyPy** | Efemeris/koordinat | NAIF "SPICE Rules" (OSI açık kaynak **değil**, yeniden dağıtım izne bağlı) [36][38]; SpiceyPy MIT [40] | Toolkit N0067 (2022) [37] | Yüksek (DE440 vb. çekirdekler) | Efemeris gerekirse dışarıdan okunur; gömülmez |
| **python-sgp4** | TLE → konum | MIT [39] | Aktif (2026-11-09) | TLE çağına bağlı (km düzeyi) | Sadece "gerçek uydu" örneği için opsiyonel |
| **solve_ivp / RK4 kendi kodumuz** | — | — | — | — | **Ana motor**: analitik Kepler + DOP853 + sabit adım RK4 üçlü karşılaştırma |

### 2.2 Neyi neden kullanırız / kullanmayız

**Kullanırız**
- `scipy.integrate.solve_ivp(method="DOP853")`: gömülü 8(7) mertebe, `rtol=1e-12` mertebesinde enerji korunumu; olay fonksiyonu (`events=`) ile yüzey/SOI/enerji sıfırı tespiti `11`'de doğrulandı.
- `matplotlib`: teknik SVG + PNG; `cad_export.py` ile ölçülü çizim.
- `numpy`: vektörleştirilmiş Kepler çözücü ve parametre taraması (sweep).
- **Kendi sabit tablomuz**: `arastirma/01` ve `12`'deki doğrulanmış değerler; Astropy yalnızca çapraz kontrol.

**Kullanmayız (gerekçe)**
- **poliastro**: arşivli; kırılgan bağımlılık zinciri (numba, astropy, plotly); API 0.18'de geriye uyumsuz değişti [28][30].
- **REBOUND**: GPL-3.0 türev eser lisansı; ticari/dağıtım senaryosunda bulaşma riski. Ayrıca bizim problemimiz iki-cisim + bozulma; N-cisim motoru gereksiz.
- **Orekit/GMAT**: JVM/C++ GUI ağırlığı; bir web/CLI hesap aracı için taşınamaz. Ancak "tam model" referansı olarak üçüncü aşama doğrulamada değerli.
- **SPICE**: lisans OSI uyumlu değil, yeniden dağıtım NAIF'ın yazılı iznine bağlı [36]; ayrıca bizim gezegen presetleri sabit GM/R ile tanımlı, efemeris gerekmiyor.

### 2.3 poliastro vakası (kısa tarihçe ve ders)

- poliastro 0.17.0 son resmî sürüm; `main` 14 Ekim 2023'te arşivlendi; README "No Maintenance Intended" diyor [27]. Gerekçe: bakımcı zamanı ve bağımlılık yükü (issue #1640) [28].
- **hapsira** 17 Kasım 2023'te çatallandı; 0.18.0 (24 Aralık 2023) "poliastro main'in yeniden markalanmış hâli"; çizim altyapısı geriye uyumsuz [29][30]. Son push Mayıs 2024 — canlılığı sınırlı.
- Ders: **tek bakımcılı bilimsel kütüphaneye çekirdek bağımlılık yazılmaz**; bizim aracın bağımlılığı yalnızca NumPy/SciPy/Matplotlib ile sınırlı tutulur, formüller kendi kodumuzda.

---

## 3. Etkileşimli simülatörler ve oyunlar

### 3.1 Varsayım ve model tablosu

| Araç | Fizik modeli | Varsayımlar / sınırlar | Eğitimde güçlü yönü | Zayıf yönü / bizden farkı |
|---|---|---|---|---|
| **PhET "Gravity and Orbits"** (Colorado) [43][44] | 2B Newton, sabit küçük adım (zaman adımı oynatma hızıyla ölçeklenir) | Model ekranı **ölçekli değil**; çarpışma/atmosfer yok; dönme yok; J2 yok; "To Scale" ekranında mesafe ölçekli | Kütle, hız, yerçekimi aç-kapa, kuvvet/hız vektörleri; "yerçekimini kapatınca ne olur?" | Yörünge enerjisi/SOI/kaçış eşiği raporlamaz; **oynatma hızı yakın geçişlerde yolu değiştirir** (kılavuzda açıkça yazılı) [44] |
| **PhET "My Solar System"** [45][46] | 2–4 cisim, Newton, sabit adım; kütle aralığı 1 Jüpiter–1.5 Güneş | Çarpışmada küçük cisim kaybolur, momentum korunur (gerçekçi değil); ön ayarlar uzun sürede kararlı kalmayabilir [46] | 4 cisme kadar serbest kurulum, kütle merkezi, "Lab" ön ayarları | Gerçek Dünya–Güneş sistemi kütle oranı aralık dışı; rötatif/fiziksel ayrıntı yok |
| **NASA/JPL "Eyes"** [47][48] | Efemeris tabanlı görselleştirme (SPICE verisi), gerçek görev verisi | Simülasyon değil, **veri görselleştirme**; fizik motoru yok | 1950–2050 gerçek görev yolları, 126+ görev; güvenilir veri | Kullanıcı serbest parametre değiştiremez; "ne olsaydı" yok |
| **Kerbal Space Program** [55][51] | **Patched conic**: her an tek çekici; SOI geçişinde kaynak değişir | N-cisim yok → Lagrange noktaları, bozulmalar, gelgit yok [55][56]; gezegenler birbirini çekmez | Oyuncuya manevra düğümü, Hohmann, SOI kavramını sezdirir; çok başarılı sezgisel öğretim | SOI "gerçek sınır" gibi öğretilir; çarpışma/atmosfer modelleri kabaca; bilimsel hesap aracı değil |
| **Universe Sandbox** [49][50] | Gerçek N-cisim; RK4 (ve eski Euler) seçenekleri | Zaman adımı büyükse enerji hatası; "yörüngeler dağılır" (kullanıcı hatası) [49][51] | Kütle/çarpışma/atmosfer oyuncak kutusu; N-cisim sezgisi | Deterministik doğrulama ve korunum raporu yok; parametre belirsizliği |
| **Orbiter** [54] | N-cisim Newton entegrasyonu; ekranda **osculating** 2-cisim elemanları | Görüntülenen yörünge her an 2-cisim yaklaşımıyla çizilir, gerçek hareket N-cisim | Gerçekçi uçuş simülasyonu; "osculating eleman" kavramını kazandırır | Eğitim için ağır; cevap/doğrulama çıktısı yok |
| **SpaceEngine** [52][53] | Gezegenler **"ray üstünde"** (Kepler + VSOP87/DE436 analitik efemeris); gemi için Newton | Gezegen-gezegen N-cisim yok; kapsam dışı zamanlarda Kepler ekstrapolasyonu [52] | 1:1 ölçekli evren, keşif; efemeris doğruluğu yüksek | Fizik deneyi aracı değil; etkileşimli "ne olsaydı" yok |
| **"Newton's cannon" web demoları** (PhET G&O "To Scale" benzeri, tek top animasyonları) | 2B sabit g, düz Dünya ya da küresel Newton | Çoğu düz zemin + sabit g; çarpışma yok; sürtünme yok | Sezgi verir; kavramı ilk kez görmek için iyi | Yörünge eğriliğini/yüzey kesişimini yanlış öğretebilir (düz zemin yaklaşımı) |

### 3.2 Eğitim açısından güçlü/zayıf yönler (sentez)

- **Güçlü:** PhET çifti (G&O, MSS) sınıf içi kullanım için tasarlanmış; vektör gösterimi ve kütle sürgüleri sezgisel. NASA Eyes güvenilir "gerçek veri" referansı. KSP patched conic kavramını oyuncuya *yaşatarak* öğretir.
- **Zayıf:** Hiçbiri **enerji eşiği ile SOI'yi iki ayrı çıkış tanımı** olarak sunmaz; hiçbiri dönme (Coriolis/Eötvös), J2 presesyonu, atmosfer ölçek yüksekliği ve sekme restitüsyonunu *aynı arayüzde anahtar* olarak açmaz; hiçbiri çıktı olarak enerji/açısal momentum korunum tanılaması vermez.
- **PhET'in açıkça kabul ettiği iki tuzak bizim tasarımımıza ders:** (i) zaman adımı oynatma hızına bağlanırsa yakın geçişlerde yörünge değişir [44]; (ii) "Model" ekranı ölçekli değil — öğrenci ölçek/animasyon hızını gerçek zamanla karıştırabilir. Bizde: zaman adımı **hızdan bağımsız**, ölçek çubuğu ve "gerçek zaman / simülasyon zamanı" oranı ayrı gösterge.

### 3.3 Bizim araçtan (planlanan) fark matrisi

| Yetenek | PhET G&O | PhET MSS | KSP | Universe Sandbox | **orbit_tool** |
|---|---|---|---|---|---|
| Serbest R, M, g, ρ (bağlantılı) | kısmi | kısmi | preset | preset | **var** |
| Dönme (sabit/dönen) | – | – | dolaylı | dolaylı | **var (model seçimi)** |
| J2 basıklık | – | – | – | kısmi | **var** |
| Atmosfer (aç/kapa, üstel) | – | – | kaba | kaba | **var** |
| İmpuls / sürekli itki (Tsiolkovsky) | – | – | oyun içi | kısmi | **var** |
| Çarpışma + sekme (restitüsyon, Coulomb) | – | yalnız momentum | kaba | kaba | **var** |
| Enerji eşiği **ve** SOI ayrı rapor | – | – | dolaylı | – | **var** |
| Analitik Kepler ↔ DOP853 ↔ RK4 karşılaştırma | – | – | – | – | **var** |
| Korunum tanılaması (E, h) | – | – | – | – | **var** |
| Çok turlu geçiş / tekrar zamanları | – | – | – | – | **var** |

---

## 4. Yaygın kavram yanılgıları (kaynaklı)

### 4.1 Yanılgı tablosu

| # | Yanılgı | Doğrusu | Kaynak | Araçta nasıl ele alınır |
|---|---|---|---|---|
| 1 | "Uzayda/yerçekimi yoktur; ISS'de yerçekimi sıfırdır" | Yörüngede yerçekimi **baskın** kuvvettir; merkezî ivmeyi o sağlar. ISS'de g ≈ 8.7 m/s². "Ağırlıksızlık" serbest düşüştür | NASA BSF Ch3 [58]; Kavanagh & Sneider [61]; Irish öğrenci çalışması: 1. sınıf %76.7 "uzayda yerçekimi yok" [64] | Serbest düşüş göstergesi: "yerçekimi ivmesi r'de", "ağırlık = 0, g ≠ 0" ayrı |
| 2 | "Yörüngede kalmak için sürekli itki gerekir" | İnertial hareket + yerçekimi yeterli; itki yalnız sürüklenme/bozulma telafisi (station-keeping) | Kavanagh & Sneider (yanılgı listesinde: "force is needed to keep an object in orbit") [61]; NASA BSF ("no more propulsion is necessary") [58] | "İtkisiz serbest uçuş" varsayılan; itki kapalıyken de yörünge korunur |
| 3 | "Kaçış için sonsuz hız / sonsuz enerji gerekir" | Sonlu `v_esc = sqrt(2GM/R)`; enerji kriteri `ε ≥ 0`; parabolik yörünge `v∞ = 0` | `arastirma/05` §2; Curtis; Vallado | Enerji eşiği ayrı gösterge; `ε` sayısal ve renkli |
| 4 | "Kaçış hızı yönden bağımsızdır" | **Enerji kriteri** yönden bağımsızdır (dönme/atmosfer hariç); ama yön çarpışmayı ve yörünge tipini belirler: yüzeyden teğetsel en verimli, radyal en kötü | `arastirma/05` §2.3; `arastirma/04` §5.4 | Fırlatma açısı ↔ `r_p/R` haritası (sweep); "yüzeye çarpar" etiketi |
| 5 | "Ağır cisimler daha hızlı düşer" | Boşlukta kütleden bağımsız; havada sürükleme nedeniyle belirgin fark. Apollo 15'te çekiç–tüy aynı anda düştü | `arastirma/10`; AJP 2009 [65]; Phys. Educ. 2014 [67]; PMC 2023 [68]; Vicovaro 2014 [69] | Atmosfer aç/kapa ile aynı parametrelerde iki koşu |
| 6 | "Sıfır yerçekimi uzay istasyonu" | "Mikrogravity" serbest düşüş ortamı; yerçekimi var | NASA BSF Ch3 [58] | Panelde "etkin g"/"g_yerel" ve "serbest düşüş" ayrı |
| 7 | "Yerçekimi atmosferin üstünde biter / hava varsa yerçekimi var" | Ters kare yasası sonsuz uzanır; hava gerekmez | Kavanagh & Sneider [61]; EJMSTE [64]; ERIC [70] | Atmosfer kapalıyken de çekim aynı; iki model ayrı anahtar |
| 8 | "Merkezkaç kuvveti gerçek bir kuvvettir" | İnertial çerçevede yoktur; dönen çerçevede hayalî kuvvet. İnertial açıklama: yerçekimi merkezî ivmeyi verir | `arastirma/06` §3; Taylor/Goldstein | İki çerçeve yan yana; etiket "hayalî kuvvet (dönen çerçeve)" |
| 9 | "Yatay fırlatmada kaçmak için yukarı bakmak gerekir" | Yatay (teğetsel) fırlatma, verilen hızda en büyük `r_p`'yi ve en düşük gerekli hızı verir; dik atış yörünge vermez | `arastirma/04` §5.4, §6 | Aynı hızla farklı açı → karşılaştırmalı yörünge; `γ_max` hesabı |
| 10 | "Yüzeyden 7.9 km/s ile fırlatılan cisim hemen yörüngeye girer" | 7.9 km/s **yüzeyde dairesel hız**; atmosfer, dağ ve eğrilik nedeniyle yüzeyi sıyıran yörünge gerçekte mümkün değil; en az ~150 km irtifa gerekir. 400 km'de dairesel hız 7.67 km/s | NASA BSF Ch3 [58]; `arastirma/04` §7.4 | İrtifa sürgüsü + "yüzey kesişimi" uyarısı; 7.9 vs 7.67 açıkça |
| 11 | "Doğuya fırlatma kaçışı kolaylaştırır: `sqrt(v_esc² − u²) − u`" | Doğuya **teğetsel** fırlatmada doğru ifade `v_esc − u`; dikey fırlatmada `sqrt(v_esc² − u²)`. İkisini birleştiren kareköklü-çıkarmalı ifade yanlıştır | `arastirma/06` §5.5; `arastirma/05` §2.5 | Ekvatorda 10.7148 vs yanlış 10.7051 km/s; araçta formül etiketli |
| 12 | "Animasyon hızı = gerçek zaman; ekrandaki ölçek = gerçek ölçek" | Görselleştirme zamanı sıkıştırır; PhET kılavuzu oynatma hızının zaman adımını değiştirdiğini ve yakın geçişlerde sonucu etkilediğini açıkça yazar [44] | PhET G&O kılavuzu [44]; Universe Sandbox blog [49] | Zaman ölçek çubuğu (log), "1 s sim = X s gerçek", adım boyu bağımsız |
| 13 | "Küçük gezengenekte kütleçekimi her yerde aynıdır" | Yüzeyde `g = (4/3)πGρR`; dışarıda `1/r²`; küçük cisimde şekil küre değil, `J2` büyük, `v_esc` m/s mertebesi | `arastirma/12`; `arastirma/01` | Küçük cisim preset'lerinde `g` ve `v_esc` açıkça m/s |
| 14 | "Yörünge elemanları (a, e) cismin gerçek sabitleri" | Osmik (osculating) elemanlar iki-cisim varsayımına bağlıdır; J2/sürüklenme/itki altında değişir | `arastirma/07` §6; Orbiter forumu [54] | Eleman paneli "osculating" etiketli; J2 açıkken kayma grafiği |
| 15 | "Patched conic gerçeğin aynısı; SOI kesin bir sınır" | SOI bir **konvansiyon** (Laplace/Hill farklı); Lagrange noktaları ve yakın bozulmalar kapsam dışı; sınırda hız süreksizliği yapay | Vallado; Murray & Dermott; Wikipedia SOI [57]; patched conic [56] | SOI yarıçapı seçilebilir (Laplace/Hill); "tanım farkı" notu |
| 16 | "Yörüngeler daireseldir / hız sabittir" | Kepler 2: alan hızı sabit, sürat değişir; çoğu yörünge elipstir | ESA "Marble-ous ellipses" (yaygın yanılgı olarak açıkça yazar) [83]; Kavanagh & Sneider [61] | `v(t)` grafiği; periapsis/apoapsis hızları |
| 17 | "Daha hızlı dönen gezegenin çekimi daha çoktur; Güneş'e yakın gezegenin çekimi daha çoktur" | Çekim kütle ve uzaklığa bağlı; dönme yalnızca etkin yüzey değerini ve enerji bütçesini değiştirir | Kavanagh & Sneider (yanılgı listesi) [61] | Kütle ↔ dönme ayrı sürgü; "dönme çekim alanını değiştirmez" notu |
| 18 | "Dünya Ay'ı daha çok çeker (etki-tepki farklıdır)" | Newton'un 3. yasası: kuvvetler eşit ve zıt; ivmeler kütle oranıyla farklı | Kavanagh & Sneider [61] | İki cisim gösteriminde eşit kuvvet okları (opsiyonel) |
| 19 | "Jeostasyoner yörünge her enlemde ve her yükseklikte mümkündür" | Yalnız ekvator düzleminde, tek yarıçapta (42 240 km); eğik jeosenkron sekiz çizer | `arastirma/06` §6.3, §8.3 | GEO düğmesi yalnız ekvator + doğru yarıçap |
| 20 | "Yörünge hızı irtifayla artar" | Dairesel hız `sqrt(GM/r)` — irtifayla **azalır** | `arastirma/04` §9.1; NASA BSF Ch3 [58] | Hız–irtifa eğrisi |

### 4.2 Öğretim literatüründen iki sayı ve bir uyarı

- Kavanagh & Sneider (2006/2007) derlemesi, yanılgıların "üniversite öğrencileri ve öğretmenler arasında bile şaşırtıcı derecede yaygın" olduğunu yazar; listelenen 8 yanılgı §4.1'deki 1, 2, 7, 17, 18 ile birebir örtüşür [61][62].
- İrlanda ortaokul çalışmasında 498 öğrencinin **%82.5'i** astronotların "uzayda yerçekimi olmadığı için" yüzdüğünü söylüyor; 1. sınıfta bu oran %76.7 [64]. Bu, aracın en görünür panelinin "g(r) ve ağırlık" olması gerektiğini gösterir.
- Diğer iki çalışma aynı yöne bakar: Hırvat lise/üniversite öğrencilerinde "yakın olan daha güçlü çeker" (closer-is-stronger) yordamı baskın; öğretmenler öğrencilerin başarısını belirgin şekilde fazla tahmin ediyor [63]. Güney Afrika'da birinci sınıf fizik öğrencilerinde "ağır cisim daha hızlı düşer" yanılgısı, soru yönü değiştirildiğinde bile sistematik olarak çıkıyor [66].
- **Uyarı — anakronik retorik:** "Newton'ın topu yörüngeyi kanıtladı" demek tarihsel olarak fazla iddialıdır; SEP, Principia'nın Kepler yasalarını *açıklamak* için değil, invers-kare problemini çözmek için yazıldığını ve Kepler kurallarının o tarihte yalnızca yaklaşık olduğunu vurgular [71]. Ayrıca *Treatise* 1728'de **ölümünden sonra** yayımlandı [77][79].
- **ESA uyarısı:** ESA Education'ın "2. Orbit" sayfası ve "Earth observation" kitapçığı "yerçekimi ile merkezkaç kuvveti dengelenir" dilini kullanır [82][84]. Bu, dönen çerçevede doğru olsa da inertial çerçevede yanıltıcıdır ve yukarıdaki 8. yanılgıyı besler; bizim notlar bu dili **çerçeve etiketiyle** kullanır (`06` §2, §3).

---

## 5. Bilimsel ve tarihsel birincil kaynaklar

### 5.1 Newton: Principia (1687) ve System of the World (1728)

- **Philosophiæ Naturalis Principia Mathematica**, 1. baskı yaz 1687, Londra (Royal Society'nin öncülüğünde; Halley'in çabasıyla). Kitap 1 hareket yasaları, Kitap 3 sistem uygulaması. Yayım kronolojisi ve içerik için SEP maddesi [71]; Newton'un felsefesi bağlamı için SEP [73].
- **Newton'ın topu illüstrasyonu** Principia'nın 1. baskısında yoktur; **De mundi systemate** (Latince) ve **A Treatise of the System of the World** (İngilizce, F. Fayram, Londra, 1728) içinde, sayfa 6'da yer alır [74][75][79]. Efsane: dağın tepesindeki top, hız arttıkça daha uzağa düşer, sonunda Dünya'yı dolanır [55][77].
- **Görsel kaynağı:** Smithsonian Libraries, "Newton's cannonball from A treatise of the system of the world" (public domain) [74]; Wikimedia Commons SVG türevi [75]; Cambridge "Lines of Thought" sergisi sayfa 6'yı sergiler [76].
- **Önemli nüans:** Resim Newton tarafından çizilmemiş olabilir (İngilizce çeviriye eklendiği belirtilir) [74][76]; "Newton'ın kendi çizimi" demek doğrulanamaz.
- "Gezegenler neden düşmez?" sorusunun tarihsel cevabı: Hooke'un 1679 mektubu ve Halley'in 1684 sorusu → *De Motu* (Kasım 1684) → Principia [71][73].

### 5.2 Kepler: Astronomia Nova (1609), Harmonices Mundi (1619)

- **Astronomia Nova** (Prag, 1609): ilk iki yasa (elips + alan yasası). Tam başlık "…physica coelestis, tradita commentariis de motibus stellae Martis" — Kepler bunu *fizik* olarak sunar [72].
- **Harmonices Mundi** (Linz, 1619), Kitap 5, Bölüm 3, madde 8: `(T1/T2)² = (a1/a2)³` — üçüncü yasa burada, neredeyse tesadüfen ifade edilir [72].
- **Künye/görsel:** Smithsonian Libraries dijital koleksiyonu her iki eserin 1609/1619 baskılarını listeler [78].
- **Düzeltme:** Üçüncü yasa 1619'da yayımlandı ama 1609'daki Astronomia Nova'da *yoktur*; "Kepler üç yasayı 1609'da buldu" ifadesi yanlıştır.

### 5.3 Tarih yazımı için güvenilir kaynaklar (bizim "kaynak hiyerarşisi")

1. Birincil metin/çeviri (Principia Cohen–Whitman çevirisi; Astronomia Nova Donahue çevirisi) — SEP notlarında atıf standardı [71].
2. Stanford Encyclopedia of Philosophy: *Newton's Principia* [71], *Kepler* [72], *Newton's Philosophy* [73].
3. Müze/kütüphane dijital koleksiyonları: Smithsonian Libraries [74][78], Cambridge [76], Oklahoma Galileo sergisi [79].
4. NASA/JPL tarih sayfaları (ör. BSF anlatısı [58]) — popüler anlatım, birincil metin yerine geçmez.
5. **Einstein/görelilik:** kapsam dışı; yalnızca "mertebe" notu (`15`): Dünya yüzeyinde `GM/(Rc²) ≈ 7×10⁻¹⁰`, yörünge hızında `v²/c² ≈ 10⁻¹⁰`; GPS'te günlük ~38 µs düzeltme. Bu notta ayrıntı yok, `15`'e bırakıldı.

---

## 6. Doğrulanmış sabitler ve dönüşümler

### 6.1 Tablo (erişim 2026-12-27)

| Büyüklük | Sembol | Değer | Belirsizlik / durum | Kaynak |
|---|---|---|---|---|
| Newton çekim sabiti | `G` | `6.67430 × 10⁻¹¹ m³ kg⁻¹ s⁻²` | ±0.00015×10⁻¹¹ (rel. 2.2×10⁻⁵); 2018 ile **aynı** (yeni veri yok) | CODATA 2022 [3][4] |
| Yer kütleçekim parametresi (TCG-uyumlu en iyi tahmin) | `GM⊕` | `3.986004418 × 10¹⁴ m³ s⁻²` | ±8×10⁵ (rel. 2.0×10⁻⁹) | IERS 2010 Tablo 1.1 [7][8]; WGS 84 [13] |
| Aynı, TT-uyumlu | `GM⊕` | `3.986004415 × 10¹⁴ m³ s⁻²` | türetilmiş | IERS 2010 §1.2 [7] |
| Aynı, TDB-uyumlu | `GM⊕` | `3.986004356 × 10¹⁴ m³ s⁻²` | türetilmiş | IERS 2010 §6.1 [7] |
| **IAU 2015 nominal** yer kütle parametresi | `(GM)_E^N` | `3.986004 × 10¹⁴ m³ s⁻²` | **tam** (dönüşüm çarpanı) | IAU 2015 B3 [1][2] |
| IAU 2009 sistemi (TCB) | `GM⊕` | `3.98600442099 × 10¹⁴` (TCB) / `3.986004418 × 10¹⁴` (TDB) | — | Luzum et al. 2011 [14] |
| **IAU 2015 nominal** Dünya ekvator yarıçapı | `R_eE^N` | `6.3781 × 10⁶ m` | **tam** | IAU 2015 B3 [1][2] |
| IAU 2015 nominal kutup yarıçapı | `R_pE^N` | `6.3568 × 10⁶ m` | tam | IAU 2015 B3 [1] |
| WGS 84 ekvator yarıçapı | `a` | `6 378 137.0 m` | tanımlı | NGA WGS 84 [13] |
| Earth yarıçapı (JPL SSD, kaçınmış "D" değeri) | — | `6 378.1366 km` ±0.0001 | gözlemsel | JPL SSD [11] |
| IERS 2010 ekvator yarıçapı (zero-tide) | `a_E` | `6 378 136.6 m` | ±0.1 m | IERS 2010 [7] |
| Standart yerçekimi ivmesi | `g0` | `9.80665 m/s²` | **tam** (tanım) | CODATA/NSSDC [12] |
| Astronomik birim | `au` | `149 597 870 700 m` | **tam** (IAU 2012 B2) | IAU 2012 [9]; JPL [10] |
| Gün | `d` | `86 400 s` | tam | JPL [10] |
| Jülyen yılı | `y` | `365.25 d = 31 557 600 s` | tam (tanım) | JPL [10] |
| Yıldız yılı | — | `365.25636 d` (JPL) / `365.256363004 d` (IMCCE) | gözlemsel | JPL [10]; EOC [15] |
| Tropik yıl | — | `365.242190402 d` | gözlemsel | EOC [15] |
| Ortalama yıldız günü | — | `86 164.0905 s` (23h 56m 04.0905s) | — | JPL [10]; EOC [15] |
| Ay/Dünya kütle oranı | `μ` | `0.0123000371` (= 1/81.300569…) | ±4×10⁻¹⁰ | IERS 2010 [7] |
| Ay/Dünya (IAU 2009) | `M_M/M_E` | `1/81.3005678` (0.0123000371) | ±2.7×10⁻⁶ | Luzum et al. [14] |
| Astropy varsayılanı (IAU 2015) | — | `GM_earth=3.986004e14`, `R_earth=6.3781e6`, `G=6.6743e-11` (CODATA 2022), `M_earth=5.97216787e24 kg` | tam/türetilmiş | Astropy [5] |
| Işık hızı | `c` | `299 792 458 m/s` | tam | CODATA 2022 [3] |
| Dünya `J2` | `J2⊕` | `1.0826359 × 10⁻³` (zero-tide) | ±1×10⁻¹⁰ | IERS 2010 [7]; NSSDC `J2=1082.63×10⁻⁶` [12] |

### 6.2 `GM⊕` kafa karışıklığı — düzeltme ve kural

| Kaynak | Değer (m³/s²) | Adlandırma |
|---|---|---|
| IAU 2015 Res. B3 | `3.986004e14` | **nominal** (tam, dönüşüm çarpanı) |
| IERS 2010 / WGS 84 | `3.986004418e14` | **en iyi tahmin** (TCG-uyumlu) |
| IERS 2010 TT-uyumlu | `3.986004415e14` | türetilmiş |
| IERS 2010 TDB-uyumlu | `3.986004356e14` | türetilmiş |
| GRS80 | `3.986005e14` | konvansiyonel |
| NSSDC Earth Fact Sheet | `0.39860 × 10⁶ km³/s²` = `3.9860e14` | yuvarlanmış |
| IAU 2009 TDB | `3.986004418e14` | IAU 2009 "best estimate" |

Aynı dağınıklık ikincil tablolarda da görünür: Wikipedia "Astronomical constant" maddesi `GM⊕` için bir yerde `3.986004418e14`, başka bir yerde `3.986004391e14` (Standish 1998 / DE405) verir [16]. Ders: ikincil tablo kullanılmaz, IERS/IAU belgesine gidilir.

**Kural (bu proje için):** `3.986004418e14` kullanılacaksa adı **"IERS 2010 / WGS 84 değeri"** olmalı; "IAU nominal" denmemeli. "IAU nominal" denince `3.986004e14` anlaşılır. İkisi arasındaki bağıl fark `1.05×10⁻⁷` — sayısal sonuçlarda görünmez, ama **belge doğruluğu** için ayrım şart. Aynı şey yarıçap için geçerli: `6.3781e6` (nominal) vs `6.378137e6` (WGS 84), fark 37 m (rel. 5.8×10⁻⁶) — 400 km irtifada hızda ~0.004 m/s, yörünge periyodunda ~0.003 s.

### 6.3 `R`, `g`, `ρ` tuzakları (özet; ayrıntı `01`, `07`, `12`)

- Dünya için `g` değerleri: yüzey ortalaması 9.820, ekvator 9.780, kutup 9.832 m/s² (NSSDC) [12]; `GM/R²` = 9.7983 (küresel, küre yüzeyi); etkin ekvator (dönme dahil) = 9.7644 (`06`). **Hangisi "g" diye yazılmış, belirtilmeli.**
- `g = 9.81` bir *ölçüm*; `GM/R²` ise *model*. `g0 = 9.80665` ise **tanım** (standart yerçekimi), Isp hesabında kullanılan `g0` budur [3][12].
- Jeodezik enlem ↔ jeosentrik enlem farkı: WGS 84'te `f = 1/298.257223563`, en büyük fark ~0.19° (45° civarı); `10`'da sayısal doğrulama var.

---

## 7. TR–EN terim sözlüğü (82 terim)

| # | TR | EN | Kısa tanım | İlk dosya |
|---|---|---|---|---|
| 1 | Yörünge | Orbit | Bir cismin çekim altındaki izi; iki-cisimde konik kesiti | 01 |
| 2 | Yörünge elemanları | Orbital elements | `a, e, i, Ω, ω, ν/M` (klasik altılı) | 03 |
| 3 | Yarı büyük eksen | Semi-major axis, `a` | Elipsin büyük ekseninin yarısı; enerjiyi belirler | 02 |
| 4 | Basıklık (yassılaşma) | Flattening / oblateness, `f` | `(R_e − R_p)/R_e`; şekil parametresi | 07 |
| 5 | Dışmerkezlik | Eccentricity, `e` | Yörünge tipini ve şeklini belirten boyutsuz sayı | 02 |
| 6 | Gerçek anomali | True anomaly, `ν` (veya `f`) | Periapsisten ölçülen gerçek açı | 03 |
| 7 | Eksantrik anomali | Eccentric anomaly, `E` | Elipsin yardımcı dairesindeki açı | 03 |
| 8 | Ortalama anomali | Mean anomaly, `M` | Düzgün hareketli hayalî açı; `M = n(t−τ)` | 03 |
| 9 | Periapsis | Periapsis / pericenter | Odak noktasına en yakın nokta | 02 |
| 10 | Apoapsis | Apoapsis / apocenter | Odak noktasından en uzak nokta | 02 |
| 11 | Yerberi / yeröte | Perigee / apogee | Dünya merkezli periapsis/apoapsis | 04 |
| 12 | Dairesel yörünge hızı | Circular orbital speed, `v_c = sqrt(GM/r)` | Dairesel yörünge için gereken hız | 01 |
| 13 | Kaçış hızı | Escape speed/velocity | `sqrt(2GM/r)`; enerji kriteri `ε ≥ 0` | 05 |
| 14 | Etki küresi | Sphere of influence (SOI) | Çekim egemenliğinin geçtiği yarıçap (Laplace/Hill tanımları) | 05 |
| 15 | Hill küresi | Hill sphere | `a(m/3M)^{1/3}` ölçeğinde kararlı bölge | 05 |
| 16 | Hız fazlası | Hyperbolic excess velocity, `v∞` | Sonsuzda kalan hız; `C3 = v∞²` | 05 |
| 17 | Çarpışma parametresi | Impact parameter, `b` | Gelme doğrusunun odak noktasına dik uzaklığı | 05 |
| 18 | Sapma açısı | Deflection / turning angle, `δ` | Hiperbolün asimptotlar arası dönüşü | 05 |
| 19 | Yörünge düzlemi | Orbital plane | Konum ve hız vektörlerinin gerdiği düzlem | 03 |
| 20 | Düğüm çizgisi / çıkan düğüm | Line of nodes / ascending node, `Ω` | Yörüngenin referans düzlemini kuzeye geçtiği nokta | 03 |
| 21 | Presesyon | Precession | Yörünge düzlemi/apsis ekseninin yavaş dönmesi | 07 |
| 22 | Basıklık katsayısı J2 | Second zonal harmonic, `J2` | Ekvator şişkinliğinin çekim potansiyeline katkısı | 07 |
| 23 | Ölçek yüksekliği | Scale height, `H` | Yoğunluğun `e` kat azaldığı yükseklik | 08 |
| 24 | Balistik katsayı | Ballistic coefficient, `m/(C_D A)` | Sürüklenmeye dayanıklılık | 08 |
| 25 | Restitüsyon katsayısı | Coefficient of restitution, `e` | Çarpışmada normal hızın ne kadarının geri döndüğü | 10 |
| 26 | İmpuls (itki) | Impulse, `Δv` | Anlık hız değişimi | 09 |
| 27 | Özgül itki | Specific impulse, `I_sp` | Birim ağırlık-yakıt başına itki; `v_e = g0 I_sp` | 09 |
| 28 | Yerçekimi kaybı | Gravity loss | İtkinin yerçekimini yenmeye harcanan kısmı | 09 |
| 29 | Oberth etkisi | Oberth effect | İmpulsun yüksek hızda (periapsiste) daha çok enerji kazandırması | 09 |
| 30 | Semplektik entegratör | Symplectic integrator | Faz uzayı hacmini koruyan adımlayıcı (örn. Verlet, WHFast) | 11 |
| 31 | Olay tespiti | Event detection | `g(t)=0` anını entegrasyona gömerek bulma (yüzey, SOI, `ε=0`) | 11 |
| 32 | Vis-viva denklemi | Vis-viva equation | `v² = GM(2/r − 1/a)` | 02 |
| 33 | Uçuş yolu açısı | Flight path angle, `γ` | Hızın yerel yataya göre açısı | 02 |
| 34 | Fırlatma azimutu | Launch azimuth, `A` | Kuzeyden doğuya ölçülen fırlatma yönü | 04 |
| 35 | Enlem | Latitude, `φ` | Ekvatordan açı; jeosentrik/jeodezik ayrımına dikkat | 06 |
| 36 | Jeosentrik / jeodezik | Geocentric / geodetic | Merkezden yönelim / elipsoid normali | 06 |
| 37 | Kütle oranı | Mass ratio, `m0/mf` | Roket denkleminde ilk/son kütle | 09 |
| 38 | Hidrostatik denge | Hydrostatic equilibrium | Akışkan cismin dengede alacağı şekil | 12 |
| 39 | Roche limiti | Roche limit | Uydunun gelgit kuvvetiyle parçalandığı yarıçap | 12 |
| 40 | İndirgenmiş kütle | Reduced mass, `μ_r = m1 m2/(m1+m2)` | Bağıl hareketi tek-cisme indiren kütle | 02 |
| 41 | Kütleçekim parametresi | Gravitational parameter, `μ = GM` | Sorunun çekim şiddeti; kitlenin kendisi değil | 01 |
| 42 | Özgül açısal momentum | Specific angular momentum, `h = r × v` | Birim kütle başına moment; alan hızı `h/2` | 02 |
| 43 | Özgül mekanik enerji | Specific mechanical energy, `ε = v²/2 − μ/r` | Yörünge tipini belirler (`ε = −μ/2a`) | 02 |
| 44 | Dışmerkezlik vektörü | Eccentricity vector (LRL vektörü) | Periapsis yönünü gösteren korunumlu vektör | 02 |
| 45 | Kabuk teoremi | Shell theorem | Küresel simetrik kütle dışında noktasal gibi davranır | 01 |
| 46 | Konik kesiti | Conic section | Elips/parabol/hiperbol; odak-dışmerkezlik tanımı | 02 |
| 47 | Odak / doğrultman | Focus / directrix | Konik tanımının odak noktası ve ekseni | 02 |
| 48 | Yarı-latus rektum | Semi-latus rectum, `p = a(1−e²) = h²/μ` | Konik denklemin parametresi | 02 |
| 49 | Parabolik yörünge | Parabolic orbit (`e=1`, `ε=0`) | Tam kaçış sınırı | 02 |
| 50 | Hiperbolik yörünge | Hyperbolic orbit (`e>1`, `a<0`) | Kaçış yörüngesi | 05 |
| 51 | Asimptot | Asymptote | Hiperbolün sonsuzdaki doğrultusu | 05 |
| 52 | Hiperbolik anomali | Hyperbolic anomaly, `H` | `e sinh H − H = M_h` çözümü | 03 |
| 53 | Barker denklemi | Barker's equation | Parabolde zaman–anomali bağıntısı | 03 |
| 54 | Kepler denklemi | Kepler's equation | `M = E − e sin E` | 03 |
| 55 | Yörünge periyodu | Orbital period, `T = 2π sqrt(a³/μ)` | Tam bir tur süresi | 03 |
| 56 | Ortalama hareket | Mean motion, `n = sqrt(μ/a³)` | Ortalama açısal hız | 03 |
| 57 | Yer izi | Ground track | Yörüngenin Dünya yüzeyine izdüşümü | 06 |
| 58 | Dönen çerçeve | Rotating frame | Gezegenle birlikte dönen gözlem çerçevesi | 06 |
| 59 | Merkezkaç / Coriolis kuvveti | Centrifugal / Coriolis force | Dönen çerçevede ortaya çıkan **hayalî** kuvvetler | 06 |
| 60 | Jacobi integrali | Jacobi integral | Dönen çerçevedeki korunumlu enerji benzeri büyüklük | 06 |
| 61 | Etkin potansiyel | Effective potential | Çekim + merkezkaç toplamı | 06 |
| 62 | Jeosenkron / jeostasyoner | Geosynchronous / geostationary | 24 sa periyotlu / ekvatorda sabit görünen | 06 |
| 63 | Kritik eğim | Critical inclination | `cos²i = 1/5` (≈63.435°); apsis sabitlenir | 07 |
| 64 | Güneş-senkron yörünge | Sun-synchronous orbit (SSO) | Düğüm presesyonu yıllık Güneş hareketine eşit | 07 |
| 65 | Düğüm gerilemesi | Nodal regression | `Ω`'nın `J2` ile geriye kayması | 07 |
| 66 | Seküler | Secular | Kısa periyotlu salınımlardan arındırılmış uzun vadeli değişim | 07 |
| 67 | Apsis presesyonu | Apsidal precession | `ω`'nın seküler değişimi | 07 |
| 68 | Sürükleme katsayısı | Drag coefficient, `C_D` | Gövde şekline/rejime bağlı boyutsuz katsayı | 08 |
| 69 | Yeniden giriş | Re-entry | Atmosfere dönüş süreci | 08 |
| 70 | Giriş koridoru | Entry corridor | Güvenli giriş açısı aralığı | 08 |
| 71 | Terminal hız | Terminal velocity | Sürükleme = ağırlık olduğu sabit hız | 08 |
| 72 | Tsiolkovsky denklemi | Rocket equation | `Δv = v_e ln(m0/mf)` | 09 |
| 73 | Sonlu yanma | Finite burn | İmpuls yaklaşımının aksine süreli itki | 09 |
| 74 | Yönlendirme kaybı | Steering loss | İtki yönünün idealden sapmasının maliyeti | 09 |
| 75 | İtki/ağırlık oranı | Thrust-to-weight ratio, `T/W` | Kalkış için kritik oran | 09 |
| 76 | Coulomb sürtünmesi | Coulomb friction | Teğetsel temas kuvveti modeli | 10 |
| 77 | Teğetsel restitüsyon | Tangential restitution, `β` | Çarpışmada teğetsel hızın dönüşü | 10 |
| 78 | Zeno olgusu | Zeno phenomenon | Sonsuz sekme dizisinin sonlu sürede birikmesi | 10 |
| 79 | Yasak bölge | Forbidden region | Verilen enerjide ulaşılamayan uzay bölgesi | 10 |
| 80 | Adım kontrolü / tolerans | Step-size control / tolerance | `rtol`, `atol`; hata denetimi | 11 |
| 81 | Yakınsama mertebesi | Order of convergence | Hata ~ `h^p`; RK4'te `p=4` | 11 |
| 82 | Evrensel değişkenler | Universal variables | Tüm konikler için tek Kepler çözücü | 11 |
| 83 | Stumpff fonksiyonları | Stumpff functions | Evrensel Kepler'de `c2, c3` | 11 |
| 84 | Lagrange `f,g` fonksiyonları | Lagrange f and g functions | Konum/hızı başlangıçtan zamanla taşıyan katsayılar | 03 |
| 85 | Uçuş süresi | Time of flight (TOF) | İki nokta arası geçen süre | 03 |
| 86 | Yörüngeye giriş koşulu | Orbit insertion condition | `r_p ≥ R` (küresel) | 04 |
| 87 | Menzil | Range | Fırlatmadan inişe yatay uzaklık | 04 |
| 88 | Newton'ın topu | Newton's cannonball | 1687/1728 düşünce deneyi | 04 |
| 89 | Yerel ENU çerçevesi | Local ENU frame | Doğu–Kuzey–Yukarı yerel taban | 04 |
| 90 | Tekrarlı yer izi | Repeat ground track | Aynı yer izini tekrarlayan yörünge | 06 |
| 91 | Bağlanma enerjisi | Binding energy | `−ε`; `ε=0`'da bağ yok | 01 |
| 92 | Jeans kaçışı | Jeans escape | Atmosferin yüksek hızlı kuyruk kaybı | 08 |
| 93 | Osmik elemanlar | Osculating elements | Anlık durum vektöründen türetilen 2-cisim elemanları | 07 |
| 94 | Yörünge bozulması | Perturbation | 2-cisim dışı ek ivmeler | 08 |
| 95 | Çöküş (deorbit) yanması | Deorbit burn | Yörüngeden çıkmak için geri yönlü impuls | 08 |

> **Notasyon uyumu:** Bu projede `e` hem dışmerkezlik hem restitüsyon için kullanılır; metinde `e_n` (normal restitüsyon) ve `e` (dışmerkezlik) ayrımı korunur (`10` §4.1). Aynı şekilde `μ` hem kütleçekim parametresi hem indirgenmiş kütle olabilir; bizde `μ = GM` (kütleçekim parametresi), indirgenmiş kütle gerekiyorsa `μ_r` yazılır.

---

## 8. Araştırma boşlukları ve tutarsızlık riskleri

### 8.1 Kaynaklar arasında tutarsız olabilecek formüller ve işaretler

| Konu | Risk | Bizim kararımız | Kontrol |
|---|---|---|---|
| Enerji işareti / `a` işareti | Hiperbolde `a<0`, `ε = −μ/(2a) > 0`; bazı metinler `a>0` alıp `ε = μ/(2|a|)` yazar | `a` işaretli, `ε = −μ/2a` her konik için | `02` §4.7; `05` §4.2 |
| Dışmerkezlik vektörü işareti | `e = (v×h)/μ − r̂`; bazıları `(v×h)/μ − r/r` | İlk biçim, r̂ birim vektör | `02` §3.3 |
| Anomali sembolleri | `ν` vs `f` vs `θ`; `u = ω + ν` (argument of latitude) | `ν` (gerçek), `E`, `M`, `H` | `03` |
| Düğüm/apsis açıları | `Ω` RAAN; `ω` argument of periapsis; `ϖ = Ω + ω` longitude of periapsis; "longitude of periapsis" tanımı | `Ω, ω`; `ϖ` yalnızca düzlemsel/ekvatoral durumda | `03` §3.1 |
| Eğim yönü | `i > 90°` retrograde; bazı yazılımlar `h_z` işaretine göre | `i ∈ [0, 180°]` | `03` |
| SOI tanımı | Laplace `a(m/M)^{2/5}` vs Hill `a(1−e)(m/3M)^{1/3}` vs Chebotarev; `a` gezegenin Güneş etrafındaki yörünge yarıçapı mı, periapsisi mi? | İkisi ayrı; kullanıcı seçer; "yıldızsız gezengenek" için tanımsız | `05` §6.2–6.4 |
| `J2` presesyon işaretleri | `dΩ/dt = −(3/2) n J2 (R/p)² cos i`; `dω/dt = (3/4) n J2 (R/p)² (5cos²i − 1)`; `di/dt` bazı metinlerde 0 değil (`cos i` ile) | İşaretler Vallado/Montenbruck düzeni; sayısal doğrulama `07` §6.8 | `07` §6.3 |
| `J2` tanımı | Jeodezide `J2` (pozitif) vs zonal harmonik `C20 = −J2` | `J2 > 0`, potansiyelde `−J2 (R/r)² P2(sinφ)` | `07` §3.1, §4.2 |
| "g" tanımı | Çekim (GM/R²) / etkin (merkezkaç dahil) / normal (Somigliana) / standart `g0` | Dördü ayrı alan olarak raporlanır | `07` §5.5; `01` §4 |
| Yarıçap seçimi | Ekvator / ortalama hacimsel / kutup; `R_e` bazı tablolarda 6378.1 bazılarında 6378.137 | Preset'te `R_eq`, `R_pol`, `R_mean` ayrı; varsayılan `R_mean` ya da açıkça `R_eq` | `12` §2 |
| `GM` vs `M` | `G`'nin rel. belirsizliği 2.2×10⁻⁵, `GM`'nin 2×10⁻⁹; kütleyi `GM/G` diye türetmek belirsizliği büyütür | Hesapta **daima `μ = GM`**; kütle yalnızca gösterim/roket için | `01` §2.4; [1] |
| "Kaçış hızı" çerçevesi | İnertial hız mı, yüzeye göre hız mı? Dönen gezegende hangisi? | İkisi ayrı; `v_esc` inertial; `v_rel,esc = v_esc − u` (paralel) | `06` §5.3–5.5 |
| "Gün" | Güneş günü 86 400 s vs yıldız günü 86 164.09 s vs yörünge periyodu | Preset'te `rotation_period` = yıldız günü; belgede güneş günü | `06` §11 (tuzak 5) |
| Atmosfer tepe sınırı | 100 km Kármán / 150 km pratik / üstel kesme | Üstel model + `h_cut` parametresi | `08` §3.4 |
| Restitüsyon | Normal `e_n` vs teğetsel `β` vs tek `e` | `e_n`, `β`, `μ_Coulomb` ayrı | `10` §5 |
| Isp tanımı | Kütle akışına göre `v_e = F/ṁ` vs ağırlığa göre `I_sp = v_e/g0`; `g0` tanımı | `I_sp` saniye, `v_e = g0 I_sp` (`g0=9.80665`) | `09` §3.2 |
| Jacobi integrali | `C = 2Ω − v²` vs `J = Ω − v²/2`; faktörler | Tek tanım seçilir, belgede yazılır | `06` §4.3 |
| `v∞` / `C3` | `C3 = v∞²` (km²/s²); işaret her zaman pozitif | Tanım sabit | `05` §4.2 |
| AU çözünürlük numarası | JPL "Resolution B1" diyor, resmî PDF "B2" | **B2** kabul edilir | [9][10] |
| `R_eE` adı | IERS `a_E`, WGS 84 `a`, IAU `R_eE^N` | Sembol + kaynak adı birlikte yazılır | §6.2 |

### 8.2 Bu projede daha derin doğrulanması gereken konular

1. **`J2` presesyonunun işaret ve katsayı kontrolü**: Vallado, Montenbruck–Gill ve Curtis üçlüsünde aynı sayısal örnekle karşılaştırma; "SSO eğimi i≈98° seçmede hangi işaret" netleştirilmeli (`07` sayısal doğrulaması %0.23 rel. hatayla yapılmış; ikinci bağımsız kaynakla tekrarlanmalı).
2. **SOI'nin "yıldızsız" cenekte tanımı**: gezengenek bir yıldız etrafında değilse Laplace formülü anlamsız; `05` §6.6'da açık nokta olarak kalmış. Alternatif: kullanıcı `R_SOI` versin ya da Hill benzeri `(m/3M)` yerine dış cisim kütlesi verilsin.
3. **Dönen gezegende "etkin kaçış hızı"nın yayın karşılığı**: Wikipedia ve ESA "11.2 km/s" çevresinde yuvarlanmış değerler veriyor; yayınların çoğu dönmeyi tartışmıyor. `06` kendi türetmesini yaptı; bağımsız hakemli kaynakla karşılaştırma eksik.
4. **Sekme (bounce) parametreleri**: `e_n` ve `μ` için yayın tabloları deneysel ama aralıklar geniş (`10` §11). Arayüzde "tipik değer" etiketiyle mi verilmeli, yoksa boş mu bırakılmalı? Pedagojik karar bekliyor.
5. **Atmosfer yoğunluk modeli**: tek üstel katman vs US Standard Atmosphere 1976 / NRLMSISE; kullanıcı "gerçekçi" mod isterse hangi kaynak? (Montenbruck–Gill ek B; açık veri olarak USSA76 NASA tablosu.) Henüz kaynak seçilmedi.
6. **Zaman ölçekleri ve yer izi**: `14` numaralı not kapsamında; bu notta yalnızca sabit değerler verildi, GMST/ERA dönüşümü oraya bırakıldı.
7. **Küçük gezengenek preset'lerinin kaynak birliği**: NASA Fact Sheet, JPL SSD ve literatür arasında `R` ve `GM` farkları `12` §2.3'te listelendi; hangisinin "tek doğru" sayılacağı belirlenmeli (öneri: JPL SSD + belirsizlik).
8. **Kaynaklı kavram yanılgısı ölçümü**: Türkiye'de yapılmış benzer bir çalışma bulunamadı (SearXNG kesintisi nedeniyle ulusal tez/dergi taraması yapılamadı) — bu, ayrı bir arama işi.
9. **"Patched conic" ile bizim SOI çıkış etiketi**: aracımız SOI'yi yalnızca *rapor* ediyor, patched conic'e geçmiyor; ama "SOI'yi geçince ne olur" sorusu kullanıcıdan gelebilir. `15`'te senaryo olarak tanımlanmalı.
10. **Kaynak sayfaların erişilebilirlik denetimi**: `Basics of Space Flight` eski JPL URL'leri arşivde (web.archive.org) ve yeni `science.nasa.gov` altında; iki sürüm arasında metin farkı var [58][59]. Hangi sürüm resmî referans sayılacağı not edilmeli.

### 8.3 Kaynak hiyerarşisi (çelişki hâlinde hangisi kazanır)

1. **Tanım/sabit:** IAU Resolutions (B3 2015, B2 2012) → CODATA 2022 → IERS Conventions 2010/2017 → WGS 84 → NASA/JPL SSS.
2. **Formül/türetme:** ders kitapları (Curtis, Vallado, Bate–Mueller–White, Battin) → MIT OCW ders notları → NASA BSF (popüler).
3. **Tarih:** birincil metin → SEP → müze/kütüphane kayıtları → Wikipedia (yalnızca yönlendirici, atıf kaynağı değil).
4. **Eğitim/kavram yanılgısı:** hakemli AER/AJP/Phys. Educ. → ERIC raporları → ESA/NASA öğretmen kaynakları.
5. **Yazılım davranışı:** resmî belge + kaynak kod + sürüm → topluluk forumu (ikincil, doğrulanır).

---

## 9. Kaynaklar (erişim: 2026-12-27)

1. IAU, *Resolution B3 on recommended nominal conversion constants for selected solar and planetary properties*, 2015 — https://www.iau.org/common/Uploaded%20files/IAUGA2015-Resolution-B3-recommended-nominal-conversion.pdf
2. Prša, A. et al., "Nominal Values for Selected Solar and Planetary Quantities: IAU 2015 Resolution B3", *AJ* 152, 41 (2016), DOI 10.3847/0004-6256/152/2/41 — https://iopscience.iop.org/article/10.3847/0004-6256/152/2/41
3. CODATA, *Recommended Values of the Fundamental Physical Constants: 2022* (NIST SP 961 wall chart) — https://physics.nist.gov/cuu/pdf/wall_2022.pdf
4. Mohr, P. J., Newell, D. B., Taylor, B. N., Tiesinga, E., "CODATA recommended values of the fundamental physical constants: 2022", *J. Phys. Chem. Ref. Data* 54, 033105 (2025), DOI 10.1063/5.0279860 — https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf
5. Astropy, "Constants (astropy.constants)" — https://docs.astropy.org/en/stable/constants/index.html
6. Astropy GitHub deposu — https://github.com/astropy/astropy
7. Petit, G., Luzum, B. (eds.), *IERS Conventions (2010)*, IERS Technical Note 36 — https://www.iers.org/fileadmin/SharedDocs/Publikationen/EN/IERS/Publications/tn/TechnNote36/tn36.pdf
8. IERS Conventions, Chapter 1 "General definitions and numerical standards" (2017-11-16) — https://iers-conventions.obspm.fr/content/chapter1/icc1.pdf
9. IAU, *Resolution B2 on the re-definition of the astronomical unit of length*, 2012 — https://syrte.obspm.fr/iau/IAU_resolutions/Res_IAU2012_B2.pdf
10. NASA/JPL Solar System Dynamics, "Astrodynamic Parameters" — https://ssd.jpl.nasa.gov/astro_par.html
11. NASA/JPL Solar System Dynamics, "Planetary Physical Parameters" — https://ssd.jpl.nasa.gov/planets/phys_par.html
12. NASA NSSDC, *Earth Fact Sheet* (güncelleme 15.11.2024) — https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
13. NGA, *World Geodetic System 1984 (WGS 84)* — https://earth-info.nga.mil/?action=wgs84&dir=wgs84
14. Luzum, B. et al., "The IAU 2009 system of astronomical constants", *Celest. Mech. Dyn. Astron.* 110, 293 (2011), DOI 10.1007/s10569-011-9352-4 — https://aa.usno.navy.mil/downloads/reports/Luzumetal2011.pdf
15. IMCCE/EOC, "Useful Constants" tablosu — https://eoc.obspm.fr/models/constants.html
16. Wikipedia, "Astronomical constant" (ikincil; yalnızca çapraz okuma) — https://en.wikipedia.org/wiki/Astronomical_constant
17. Microcosm Press, *Fundamentals of Astrodynamics and Applications, Fifth Edition* (Vallado) künye sayfası — https://microcosmpress.com/vallado/
18. MIT OpenCourseWare, *16.346 Astrodynamics, Fall 2008* (Prof. Richard Battin) — https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/
19. MIT OpenCourseWare, *16.07 Dynamics, Fall 2009* — https://ocw.mit.edu/courses/16-07-dynamics-fall-2009/
20. MIT OpenCourseWare, *12.400 The Solar System, Spring 2006* — https://ocw.mit.edu/courses/12-400-the-solar-system-spring-2006/
21. OpenStax, *University Physics Volume 1* (2016) — https://openstax.org/details/books/university-physics-volume-1
22. OpenStax, *University Physics Volume 1* PDF (ISBN ve CC BY 4.0 bilgisi) — https://d3bxy9euw4e147.cloudfront.net/oscms-prodcms/media/documents/UniversityPhysicsVolume1-LR.pdf
23. MathWorks, "Orbital Mechanics for Engineering Students, 4th edition" künyesi — https://www.mathworks.com/academia/books/orbital-mechanics-for-engineering-students-curtis.html
24. Open Library Search API (ISBN doğrulaması) — https://openlibrary.org/search.json?q=Orbital+Mechanics+for+Engineering+Students
25. Crossref REST API (DOI doğrulaması) — https://api.crossref.org/works?query.bibliographic=Satellite+Orbits+Montenbruck
26. GitHub REST API (lisans/arşiv doğrulaması) — https://api.github.com/repos/poliastro/poliastro
27. poliastro GitHub deposu (arşivli) — https://github.com/poliastro/poliastro
28. poliastro issue #1640, "The future of the project (imminent archival)" — https://github.com/poliastro/poliastro/issues/1640
29. hapsira GitHub deposu — https://github.com/pleiszenburg/hapsira
30. hapsira belgeleri — https://hapsira.readthedocs.io/en/stable/
31. Rein, H., Liu, S.-F., "REBOUND: an open-source multi-purpose N-body code for collisional dynamics", *A&A* 537, A128 (2012), DOI 10.1051/0004-6361/201118085 — https://www.aanda.org/articles/aa/full_html/2012/01/aa18085-11/aa18085-11.html
32. REBOUND GitHub deposu (v5.2.5, GPL-3.0) — https://github.com/hannorein/rebound
33. Rein, H., Spiegel, D. S., "IAS15: a fast, adaptive, high-order integrator…", *MNRAS* 446, 1424 (2015), DOI 10.1093/mnras/stu2164 — https://academic.oup.com/mnras/article/446/2/1424/2892331
34. Orekit GitHub deposu — https://github.com/CS-SI/Orekit
35. NASA GMAT GitHub deposu — https://github.com/nasa/GMAT
36. NAIF, "Rules Regarding Use of SPICE" — https://naif.jpl.nasa.gov/naif/rules.html
37. NAIF, "The SPICE Toolkit" — https://naif.jpl.nasa.gov/naif/toolkit.html
38. JPL-PDS, "Open Source Software Policy" (SPICE muafiyeti) — https://nasa-pds.github.io/collaborate/jpl-pds-oss-policy.html
39. python-sgp4 GitHub deposu — https://github.com/brandon-rhodes/python-sgp4
40. SpiceyPy GitHub deposu — https://github.com/AndrewAnnex/SpiceyPy
41. SciPy GitHub deposu (BSD-3) — https://github.com/scipy/scipy
42. Matplotlib LICENSE dosyası — https://github.com/matplotlib/matplotlib/blob/main/LICENSE/LICENSE
43. PhET, "Gravity and Orbits" — https://phet.colorado.edu/en/simulations/gravity-and-orbits
44. PhET, "Gravity and Orbits — Tips for Teachers" (Rouinfar, Kasım 2021) — https://phet.colorado.edu/files/teachers-guide/gravity-and-orbits-html-guide_en.pdf
45. PhET, "My Solar System" — https://phet.colorado.edu/en/simulations/my-solar-system
46. PhET, "My Solar System — Tips for Teachers" (López & Rouinfar, Mayıs 2023) — https://phet.colorado.edu/files/teachers-guide/my-solar-system-html-guide_en.pdf
47. NASA, "Eyes on the Solar System" — https://science.nasa.gov/eyes/
48. NASA/JPL, "NASA Gives Public New Internet Tool to Explore the Solar System" (02.09.2011) — https://www.jpl.nasa.gov/news/nasa-gives-public-new-internet-tool-to-explore-the-solar-system/
49. Universe Sandbox, "Working Through the N-Body Problem in Universe Sandbox²" (26.02.2016) — https://universesandbox.com/blog/2016/02/n-body-problem/
50. Universe Sandbox forum, "Guide to Universe Sandbox (2.1.4)" — https://universesandbox.com/forum/index.php?topic=5335.0
51. PC Gamer, "Recreating gravity in games is harder than you'd think" (04.04.2022) — https://www.pcgamer.com/how-to-build-a-black-hole/
52. SpaceEngine, "Planet ephemerides" (18.08.2017) — https://spaceengine.org/news/blog180817/
53. Steam topluluk tartışması, "How does this program compare to Universe sandbox?" — https://steamcommunity.com/app/314650/discussions/0/3190242354888143980/
54. Orbiter Forum, "True and analytic orbit in Orbiter" (2022) — https://www.orbiter-forum.com/threads/true-and-analytic-orbit-in-orbiter.40331/
55. Wikipedia, "Kerbal Space Program" — https://en.wikipedia.org/wiki/Kerbal_Space_Program
56. Wikipedia, "Patched conic approximation" — https://en.wikipedia.org/wiki/Patched_conic_approximation
57. Wikipedia, "Sphere of influence (astrodynamics)" — https://en.wikipedia.org/wiki/Sphere_of_influence_(astrodynamics)
58. NASA, *Basics of Space Flight*, "Chapter 3: Gravity & Mechanics" — https://science.nasa.gov/learn/basics-of-space-flight/chapter3-4
59. NASA/JPL, *Basics of Space Flight*, "Chapter 5: Planetary Orbits" (arşiv) — https://web.archive.org/web/20120611064749/http://www2.jpl.nasa.gov/basics/bsf5-1.php
60. NASA, *Basics of Space Flight* giriş sayfası — https://science.nasa.gov/learn/basics-of-space-flight/
61. Kavanagh, C., Sneider, C., "Learning about Gravity II. Trajectories and Orbits…", *Astronomy Education Review* 5(2), 53–102 (2006/2007), DOI 10.3847/aer2006019 — https://doi.org/10.3847/aer2006019
62. ERIC EJ843456, aynı makalenin kaydı — https://eric.ed.gov/?id=EJ843456
63. *Revista Mexicana de Física E* 60(1), "Probing students' conceptual knowledge of satellite motion through the use of diagrams" — https://www.scielo.org.mx/pdf/rmfe/v60n1/v60n1a6.pdf
64. *EJMSTE*, "Alternative Conceptions of Astronomy: How Irish Secondary Students Understand Gravity, Seasons, and the Big Bang" — https://www.ejmste.com/download/alternative-conceptions-of-astronomy-how-irish-secondary-students-understand-gravity-seasons-and-the-10780.pdf
65. "The status of Galileo's law of free-fall and its implications for physics education", *Am. J. Phys.* (2009), DOI 10.1119/1.3096643 — https://doi.org/10.1119/1.3096643
66. "Alternative Conceptions: Turning Adversity into Advantage", *Research in Science Education* (2017), DOI 10.1007/s11165-017-9638-y — https://link.springer.com/article/10.1007/s11165-017-9638-y
67. "The equivalence principle comes to school—falling objects and other middle school investigations", *Phys. Educ.* 49, 425 (2014), DOI 10.1088/0031-9120/49/4/425 — https://doi.org/10.1088/0031-9120/49/4/425
68. "An understanding of falling bodies across schooling and experience based on the conceptual prevalence framework", *Front. Psychol.* (2023), PMC10249391 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10249391/
69. Vicovaro, M., "Intuitive physics of free fall…", *Psicológica* 35, 463–477 (2014) — https://files.eric.ed.gov/fulltext/EJ1046022.pdf
70. ERIC EJ1110246, "Threshold Concepts in Learning" (Bar, Sneider & Martimbeau 1987 aktarımıyla) — https://files.eric.ed.gov/fulltext/EJ1110246.pdf
71. Stanford Encyclopedia of Philosophy, "Newton's Philosophiae Naturalis Principia Mathematica" — https://plato.stanford.edu/entries/Newton-principia/
72. Stanford Encyclopedia of Philosophy, "Johannes Kepler" — https://plato.stanford.edu/entries/kepler/
73. Stanford Encyclopedia of Philosophy, "Newton's Philosophy" — https://plato.stanford.edu/entries/Newton-philosophy/
74. Smithsonian Libraries, "Newton's cannonball from A treatise of the system of the world" — https://library.si.edu/image-gallery/100299
75. Wikimedia Commons, "File:Newton's cannonball.svg" (1728 baskısından, sayfa n35) — https://commons.wikimedia.org/wiki/File:Newton%27s_cannonball.svg
76. Cambridge University Library, "Orbiting the earth 2" (Lines of Thought sergisi) — https://exhibitions.lib.cam.ac.uk/linesofthought/artifacts/orbit-2/
77. Wikipedia, "Newton's cannonball" — https://en.wikipedia.org/wiki/Newton%27s_cannonball
78. Smithsonian Libraries Digital Library, "Kepler, Johannes" (Astronomia Nova 1609; Harmonices Mundi 1619) — https://library.si.edu/digital-library/author/kepler-johannes
79. University of Oklahoma, "A Treatise of the System of the World" (Galileo sergisi) — https://galileo.ou.edu/exhibits/treatise-system-world.html
80. ESA Education, "Classroom tools" — https://education.esa.int/classroom_tools/
81. ESA CESAR, "Orbits" laboratuvarı — https://cesar.esa.int/index.php?ChangeLang=en&Section=Orbits
82. ESA Education, "2. Orbit" — https://education.esa.int/2-_orbit/
83. ESA Education, "Marble-ous ellipses — speed and time of orbiting bodies" — https://education.esa.int/marble-ous-ellipses-speed-and-time-of-orbiting-bodies-teach-with-space-p02/
84. ESA Education, "1- Earth observation satellites" (Watching over the Earth PDF) — https://assets.ctfassets.net/pc40tpn1u6ef/file-22266/be9d16eb49a4d69ffac2f55f118fa43e/18684-EO_topic01_EN.pdf

---

## Ek A — Arama yöntemi ve doğrulama notları

- **Araçlar:** bu oturumda SearXNG 0.8890 motorları (duckduckgo, google cse, brave, qwant) art arda askıya alındı; `searxng_instance_info` sağlıklı görünürken aramalar "Search Degraded" döndü. Bu yüzden: (i) yerleşik `websearch` (sonuç snippet'leri + sayfa içerikleri) kullanıldı; (ii) sayfa okumaları doğrudan `curl`/fetch ile yapıldı; (iii) künye/lisans için Open Library, Crossref, GitHub REST API'leri sorgulandı.
- **Doğrulama örnekleri:**
  - `poliastro`: GitHub API `archived=true`, `pushed_at=2023-10-14T15:30:47Z`; README "as of October 2023 unmaintained & archived" [26][27].
  - `REBOUND`: GitHub API `GPL-3.0`, README v5.2.5, integrators: WHFast, SEI, LEAPFROG, EOS, MERCURIUS, TRACE, SABA, IAS15 [26][32].
  - `SPICE`: NAIF sayfası "SPICE and Open Source — NAIF elected not to accept external open-source contributions"; yeniden dağıtım yazılı izne bağlı [36]; JPL-PDS politikası SPICE'ı Apache 2.0'dan muaf tutuyor [38].
  - `Curtis 4e`: ISBN 978-0-08-102133-0, 2020, Butterworth-Heinemann [23]; Open Library 4e kaydı ve 3e ISBN 978-0-12-374778-5 [24].
  - IAU B3 değerleri: resmî PDF'ten birebir okundu [1]; Astropy `iau2015` sabitleriyle uyumlu (`GM_earth=3.986004e14`, `R_earth=6378100`) [5].
  - `GM⊕=3.986004418e14` IERS 2010 Tablo 1.1'den (±8×10⁵, TCG-uyumlu) [7][8].
- **Doğrulanamayanlar:**
  - Newton'ın topu illüstrasyonunun **kim tarafından çizildiği** (Newton mı, çevirmen mi) — kaynaklarda "resim Newton'a atfedilmez" deniyor [74][76]; kesin atıf yapılmadı.
  - "Newton'ın topu" illüstrasyonunun 1687 Principia'da **olmadığı** — metinler 1728 *De mundi systemate*/Treatise'a işaret ediyor [55][77]; Principia'nın 1. baskısında cannonball figürü bulunmadığı doğrudan birincil taranarak teyit edilmedi.
  - Türkiye'de kavram yanılgısı ölçümü — arama motoru kesintisi nedeniyle taranamadı.
  - KSP'nin SOI yarıçap formülünün tam olarak Laplace mı Hill mi olduğu — topluluk wiki'si doğrudan okunamadı (yalnızca Wikipedia ve forumlar).
- **Sayısal çapraz kontrol:** `v_esc − u` (ekvator, doğu) = 11.1799 − 0.4651 = **10.7148 km/s**; hatalı `sqrt(v_esc²−u²) − u` = 10.7051 km/s; dikey doğru `sqrt(v_esc²−u²)` = 11.1702 km/s (`06` §5.5 ile aynı).
