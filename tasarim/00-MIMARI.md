# Tasarım: orbit-tool (Python) ve sonraki web uygulaması

Tarih: 2026-12-27 · Durum: Python çekirdeği ve CLI uygulandı; web arayüzü tasarlandı, henüz kodlanmadı.

## 1. İlkeler

1. **Tek fizik çekirdeği, çoklu arayüz:** Formüller ve sabitler tek bir kayıtta (`formuller/formuller.json`) ve tek bir Python çekirdeğinde (`arac/orbit_tool/`) yaşar. CLI, grafikler ve gelecekteki web arayüzü aynı denklemleri kullanır.
2. **Doğrulanabilirlik:** Her simülasyon çıktısı enerji/açısal momentum sapmasını ve mümkünse analitik Kepler karşılaştırmasını raporlar. `verify` komutu 19 kontrolü otomatik çalıştırır.
3. **Açıkça ayrılmış modeller:** (A) sabit küre, (B) dönen küre, (C) dönen + basık (J2) modeli ayrı ayrı seçilir; J2 dönen küreye gizlice eklenmez. Atmosfer, itki ve sekme bağımsız anahtarlardır.
4. **SI iç hesap, çoklu gösterim:** Tüm iç hesaplar SI; rapor ve arayüzde SI + Dünya katı (R⊕, M⊕, g⊕, ρ/ρ⊕) birlikte gösterilir.
5. **Kullanıcıya görünür belirsizlik:** Model sınırları (noktasal top, üstel atmosfer, J2 kesmesi, sekmede spin yok) dokümantasyonda ve arayüz bilgi kutularında yazılır.

## 2. Katmanlar

```
[Girdi]  JSON / CLI bayrakları / (web form+slider+preset)
   │
   ▼
[Yapılandırma]  config_file.py → SimulationConfig (Planet, LaunchConfig, ObjectSpec, ThrustSpec, olaylar)
   │
   ├──► [Analitik]   kepler.py + elements.py  (saf iki-cisim; elips/parabol/hiperbol; Kepler/Barker)
   ├──► [Sayısal]    simulate.py: DOP853 (solve_ivp, olaylar) | RK4 (sabit adım) | all (üçü)
   │        └── forces.py: −μr/r³ + J2 + sürükleme + itki; planet.py: potansiyel/yüzey/etkin g
   │
   ▼
[Sonuç]  SimulationResult: status, elemanlar, escape_definitions, events, diagnostics,
         multi_revolution, comparisons, samples (t, r, v, irtifa, enerji, h)
   │
   ├──► [Rapor]  JSON özet + CSV örneklem + Markdown/terminal özet
   └──► [Grafik] plots.py: 2B yörünge izdüşümü, 3B, özet panelleri (matplotlib)
```

## 3. Python çekirdeği — modül sözleşmeleri

| Modül | Girdi | Çıktı | Kritik nokta |
|---|---|---|---|
| `planet.py` | R,M,g,ρ'den 2'si; `shape`, `flattening`, `j2`, `omega`, `atmosphere` | `Planet`: bağlantılı parametreler, yüzey/yüzey normali, gravitasyon, J2 potansiyel/ivme, kaçış hızı | `g=GM/R²` (ortalama R), oblate'te `R_e=R(1−f)^(−1/3)`; `J2` verilmezse `(2f−f²)/5` |
| `launch.py` | enlem, boylam, azimut, elevation, platform yüksekliği, hız, `speed_frame` | `r0, v0`, meta (yüzey hızı, eğim, yön) | Küre→jeosentrik; oblate→jeodezik + yüzey normali; `v_in = v_rel + Ω×r` |
| `elements.py` | `r, v, μ, planet` | `OrbitElements` (a,e,i,Ω,ω,ν,h,ε,rp,ra,T,...) | Tekil durumlar: e≈0, i≈0, h=0 (radyal); yüzeyi sıyırma örneklemesi |
| `kepler.py` | `r0,v0,μ,t` | `r(t), v(t)` + anomali bilgisi | Eliptik: Kepler Newton; hiperbol: `e sinhH−H`; parabol: Barker; çok turlu mod 2π |
| `forces.py` | geometri + `ObjectSpec` + `ThrustSpec` | ivme | Sürükleme göreli hız `v−Ω×r`; kütle sürekli itkide `m0−ṁt` |
| `simulate.py` | `SimulationConfig` | `SimulationResult` | Olaylar: yüzey, ε=0, SOI, durdurma yarıçapı; sekme döngüsü; `all` karşılaştırmaları |
| `analysis.py` | gezegen + irtifa/enlem | yatay fırlatma eşikleri, doğu/batı düzeltmeleri | `v_min` periapsis koşulundan; dönen gezegende `u=Ωr cosφ` |
| `presets.py` | — | 13 gerçekçi cisim + 6 küçük gezengenek | Değerler NASA/JPL/IAU; SOI = Laplace; `soi_radius` opsiyonel |
| `plots.py` | `SimulationResult` | PNG | Agg arka uç; 3B opsiyonel (mpl_toolkits uyumu düzeltildi) |
| `verify.py` | — | 19 kontrol + Markdown/JSON rapor | Toleranslar ve beklenen değerler kodda açık |

## 4. Olay ve zamanlama modeli

1. **Otomatik süre:** Bağlı eliptik yörünge → `revolutions × period`; bağlı olmayan → durdurma yarıçapına analitik ulaşma süresi × 1.05. Kullanıcı `duration_s` verirse o kullanılır.
2. **Olaylar (DOP853):** `impact` (terminal; `clearance=altitude−r_top=0`), `energy_zero` (ε işareti −→+), `soi` (r−r_SOI işareti −→+, opsiyonel), `stop_radius` (terminal). Sekme açıksa çarpışmadan sonra hız güncellenir ve entegrasyon aynı `t`'den yeniden başlar; dinlenme eşiği `rest_tolerance`.
3. **Çıkış tanımları ayrı raporlanır:** `energy_threshold` (v≥v_esc ⇔ ε≥0; başlangıçta zaten sağlanıyorsa `t=0`) ve `soi` (r≥r_SOI). İkisi farklı zamanlarda gerçekleşebilir.
4. **Sekme:** normal impuls `J_n=−(1+e_n)v_n`, Coulomb teğetsel impuls `J_t=min(|v_t|, μ_f J_n)`; yüzey hızı `u=Ω×r` dahil; spin yok.
5. **Tanılama:** `energy_relative_max_deviation`, `h_vector_relative_max_deviation`, `hz_relative_max_deviation`; J2'de ε ve h_z korunur, h vektörü korunmaz; sürükleme/itkide ε değişir.

## 5. Doğrulama mimarisi

- `arac/tests/` (pytest): 26 test — sabitler, bağlantılı parametreler, eleman round-trip, Kepler çözücüleri, analitik yayılım, simülasyon senaryoları, J2 presesyonu, itki, sekme, konfigürasyon.
- `orbit_tool/verify.py`: 19 kontrol + ölçülen değerlerle Markdown raporu (`arac/cikti/dogrulama-raporu.md`).
- Altın değerler: Dünya `g=9.8203 m/s²`, `v_c(R_mean)=7.9098 km/s`, `v_esc(R_mean)=11.1862 km/s`, etkin yüzey `g` ekvator 9.7803 / kutup 9.8321 m/s²; J2 presesyonu rel. hata ~%0.23; RK4 yakınsama oranı ~17.7 (teorik 16); 20 tur DOP853 faz hatası ~0.7 mm.
- Kayıt: `arastirma/` altındaki 13 derin not + `formuller/formuller.json` (114 formül) + `dokuman/` iki dilli sentez.

## 6. Web uygulaması tasarımı (uygulandı — 2026-12-27)

> **Durum:** Bu bölümdeki tasarım `web/` altında çalışır hâlde uygulandı: 3B Three.js sayfası (`web/index.html`),
> 2B teknik çizim (`web/teknik.html`, SVG/PNG/DXF R12), formül kütüphanesi (`web/formuller.html`, KaTeX) ve doğrulama
> (`web/dogrulama.html`, 16 kontrol). Ayrıntı ve çalıştırma: `web/README.md`. Aşağıdaki metin tasarım gerekçesini korur;
> uygulamada bazı adlar değişti (ör. `localStorage` anahtarı `orbitcad.savedPlanets.v1`, DOP853 yerine RK45).

Kullanıcı kararları: Three.js görünümü ve teknik çizim **ayrı sayfalarda**; kamera kullanıcı seçimli; etkileşim (slider + sürükle-bırak + presetler + gezegen kaydetme); göstergeler filtrelenebilir; tema önemsiz; ses/video yok; önce Python sonra web.

### 6.1 Sayfalar

| Sayfa | URL önerisi | İçerik |
|---|---|---|
| Hesaplama / 3B | `/` | Three.js sahnesi: gezegen (küre/oblate), yörünge izi, top, hız vektörü, kamera seçici; sol panel parametreler; alt panel filtrelenebilir telemetri; zaman çizelgesi ve oynat/duraklat; olay işaretleri (çarpışma, ε=0, SOI) |
| Teknik çizim | `/teknik` | Canvas 2D/ SVG: yörünge düzlemi izdüşümü, ölçek çubuğu, vektör diyagramı, Kepler elemanları, periapsis/apoapsis işaretleri, faz portresi, irtifa/hız/enerji grafikleri; yazdırılabilir/PDF |
| Formüller | `/formuller` | `formuller.json`'dan üretilen aranabilir formül kartları (TR/EN), sembol sözlüğü, kod eşlemesi |
| Doğrulama | `/dogrulama` | `verify` çıktısının web görünümü; benchmark kartları ve hata grafikleri |

### 6.2 Ortak arayüz

- **Girdi paneli:** gezegen preset seçici + "Özel" (R/M/g/ρ'den iki bağımsız alan, kalanı otomatik; şekil: sabit küre / dönen küre / dönen+basık; f, J2, Ω; atmosfer aç/kapa + ρ0, H, h_top; SOI); fırlatma (yükseklik, enlem, azimut, elevation, hız, `speed_frame`, kütle, top yarıçapı, C_D); itki (yok/impuls/sürekli; F, Isp, yakıt); sekme (e_n, μ_f); yöntem (`kepler`/`dop853`/`rk4`/`all`).
- **Sürükle-bırak fırlatma:** 2B/3B görünümde yön vektörü sürüklenir; hız büyüklüğü slider veya sayısal giriş; başlangıç noktası yüzeyde seçilen enlem/boylamda; dönen gezegende yüzey hızı gösterilir.
- **Göstergeler (filtrelenebilir):** hız (inertial/yüzeye göre), irtifa, r, a, e, i, Ω, ω, ν, rp, ra, T, ε, h, h_z, v_esc(r), v_c(r), v∞, yörünge sınıfı, kaçış tanımları (enerji/SOI), sonraki periapsis/apoapsis zamanları, geçen tur.
- **Kamera:** (1) gezegene sabit, (2) top takibi, (3) otomatik zoom/çerçeveleme, (4) serbest orbit/pan/zoom; 2B teknik çizimde ayrıca "tam yörünge" / "gezegen odaklı" / "top odaklı" ölçekler.
- **Gezegen kaydetme:** `localStorage` anahtarı `orbit_tool.planets.v1`; preset + kullanıcı gezegenleri; JSON içe/dışa aktarma.
- **Zaman:** gerçek zamanlı çarpan (1×, 10×, 100×, 1000×, "yörünge periyodunun 1/200'ü"); olaylarda otomatik duraklama seçeneği; çok turlu gösterimde iz azaltma (decimation).

### 6.3 Web'de hesap çekirdeği

- Python çekirdeği JS'e taşınır: `planet.js`, `elements.js`, `kepler.js`, `forces.js`, `simulate.js` (DOP853 yerine başlangıçta RK4 adaptif veya sabit küçük adım; olaylar için adım ikiye bölme). Alternatif: hesap sunucusu (FastAPI) + tarayıcıda görselleştirme; ilk sürüm için istemci tarafı JS önerilir (kurulum yok, çevrimdışı).
- Sayısal doğrulama: JS portu, Python `all` çıktılarıyla aynı benchmark setinde karşılaştırılır (tolerans: konum rel. < 1e-6).
- Three.js sahnesi: gezegen küresi/oblate ölçekli; yörünge izi `Line2`/tüp; top yolu; `requestAnimationFrame` ile örneklem oynatma (fizik önceden hesaplanır, sonra oynatılır → kararlı 60 fps ve geri sarma).
- Teknik çizim sayfası: SVG/Canvas 2D, `formuller.json`'daki ölçek ve işaretler; PNG/SVG dışa aktarım.

### 6.4 CAD katmanı (kullanıcı genişletmesi, 2026-12-27)

Kullanıcı notu: "gerçek anlamda bir çeşit CAD yazılımı gerekiyor". Bu nedenle nihai ürün yalnızca bir simülasyon değil, **yörünge tasarımı için CAD sınıfı bir araç** olarak ele alınacaktır. Hesap çekirdeği (bu proje) CAD katmanının motorudur.

| CAD yeteneği | Tasarım |
|---|---|
| Parametrik modelleme | Gezegen (R, M, g, ρ, f, J2, Ω), fırlatma (enlem, boylam, irtifa, azimut, elevation, hız) ve yörünge elemanları (a, e, i, Ω, ω, ν) parametrik girdiler; bağlantılı parametreler otomatik türetilir; tasarım değişkenleri kaydedilir/geri yüklenir. |
| 3B viewport | Three.js/Babylon ile milimetre hassasiyetinde değil, yörünge ölçeğinde (log-derinlik, çift hassasiyetli CPU hesabı + GPU görselleştirme) CAD benzeri gezinme: orbit/pan/zoom, standart görünümler (ön/üst/yan/izometrik), kesit düzlemi, ızgara, ölçek çubuğu, ekran görüntüsü. |
| Katmanlar (layers) | Yörünge izi, hız/konum vektörleri, yer izi, gezegen yüzeyi/ekvator, ızgara, etiketler, olay işaretleri, ölçü çizgileri ayrı katmanlar; aç/kapa, renk, kalınlık. |
| 2B teknik resim | Ölçekli yörünge düzlemi izdüşümü, periapsis/apoapsis/odak işaretleri, ölçülendirme (rp, ra, a, b, e, T), açı ölçüleri (i, Ω, ω, ν), imleç koordinatı; SVG/PNG/PDF/DXF dışa aktarım. |
| 3B dışa aktarım | Yörünge eğrisi STEP/DXF/glTF çizgisi; gezegen küre/elipsoit katı modeli STEP/STL/3MF/OBJ/glTF; teknik çizim SVG/DXF; senaryo JSON. (Python: `build123d`/FreeCAD headless; hızlı mesh: `sculta`.) |
| Ölçüm ve sorgulama | Nokta ekleme, iki nokta arası mesafe, yörünge üzerinde zaman/konum sorgusu, belirli tarihte true anomaly, irtifa, hız; "örnekle ve ölç" araçları. |
| Tasarım çalışma alanı | Senaryo ağacı (gezegen → fırlatma → itki → sekme → çözüm), geri al/yinele, karşılaştırma (iki senaryo yan yana), dışa/içe aktarım. |
| Doğrulama | Her CAD çıktısı `orbit_tool` hesap motorunun doğrulama paketinden (19 kontrol) ve JS portunun benchmarkından geçer. |

**Python CAD dışa aktarımı (mevcut modül `arac/orbit_tool/cad_export.py`):** `export_technical_svg` (ölçek çubuğu, P/A işaretleri, 2a ölçüsü, veri bloğu) ve `export_dxf` (ASCII DXF R12; ORBIT/PLANET/LABELS/ANNOT katmanları; metre; FreeCAD headless ile 1502 nesne olarak içe aktarıldı). `run` komutu her senaryoda `{prefix}_teknik.svg` ve `{prefix}_teknik.dxf` üretir. **Sıradaki:** `build123d`/FreeCAD ile yörünge eğrisi (BSpline) ve gezegen elipsoidi STEP/STL/3MF dışa aktarımı; gelişmiş ölçülendirme; web CAD viewport'u.

### 6.5 Yol haritası

| Aşama | Çıktı | Durum |
|---|---|---|
| 1 | Araştırma notları (15 konu; 4'erli gruplar) | Tamam (15.482 satır) |
| 2 | Formül kayıtları (114) + doğrulama paketi (19/19) | Tamam |
| 3 | Python hesap aracı (çekirdek + CLI + grafik + 10 örnek) | Tamam |
| 4 | İki dilli dokümantasyon (bu klasör) | Tamam (01–09) |
| 5 | Python CAD: SVG + DXF R12 teknik çizim (tamam); STEP/STL/3MF + gelişmiş ölçülendirme | Kısmen tamam / STEP-STL sıradaki |
| 6 | Web/CAD: JS çekirdek portu + Three.js 3B viewport (katmanlar, kamera, sürükle-bırak, GLB/PNG, localStorage) | Tamam (`web/index.html`) |
| 7 | Web/CAD: 2B teknik resim sayfası + formül/doğrulama sayfaları | Tamam (`web/teknik.html`, `formuller.html`, `dogrulama.html`) |
| 8 | Web/CAD ek CAD yetenekleri: STEP/STL/3MF, ölçüm araçları, gelişmiş ölçülendirme, PDF | Sıradaki |
| 9 | Kullanıcı testi, erişilebilirlik, performans | Sonraki (temel mobil + klavye kısayolları ve E2E hazır) |
