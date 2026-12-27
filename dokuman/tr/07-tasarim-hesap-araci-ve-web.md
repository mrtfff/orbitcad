# 07 — Tasarım: Python Hesap Aracı ve Sonraki Web Uygulaması

> **Kapsam:** Kullanıcı kararları doğrultusunda kurulan mimari: önce Python hesap + grafik aracı, sonra web (Three.js ve teknik çizim ayrı sayfalarda). Bu bölüm "nasıl kuruldu" ve "web nasıl kurulacak" sorularını yanıtlar; formüller 01–06 bölümlerindedir.
>
> **İlgili dosyalar:** `tasarim/00-MIMARI.md`, `arac/README.md`, `arac/orbit_tool/`, `arac/ornekler/`, `web/` (henüz boş).

## 7.1 Gereksinim özeti (kullanıcı kararları)

| Konu | Karar |
|---|---|
| Çıktı sırası | Önce aşırı ayrıntılı araştırma + iki dilli dokümantasyon; sonra formül çıkarımı + doğrulama; tasarım; prototip. Şu an araştırma + doküman + Python prototipi tamamlanmıştır; web sonraki adımdır. |
| Dil | TR + EN. Teknik derinlik: türetme + tablo + kod; ikincil adım adım türetme. |
| Fizik kapsamı | Gezegen etrafında atılan nesne; saf 2-cisim Newton. J2 basıklık, dönen çerçeve, opsiyonel atmosfer, impuls/sürekli itki, opsiyonel sekme ayrı modeller. |
| Gezegen girdileri | R, M, g, ρ hepsi bağlantılı; dört nicelikten herhangi ikisi bağımsız. |
| Dönme/şekil | (A) sabit küre, (B) dönen küre, (C) dönen + basık (J2) ayrı ayrı seçilebilir. |
| Fırlatma | Açı (elevation) tamamen ayarlanabilir; yüzeyden veya yükseklikten; hız, kütle, top yarıçapı, enlem, azimut vb. |
| Çarpışma | Çarpışma + opsiyonel sekme (restitüsyon, sürtünme). |
| Çıkış | İki ayrı tanım: enerji eşiği ($\varepsilon\ge0$) ve SOI geçişi. |
| Yöntemler | Analitik Kepler + DOP853 + RK4 + `all` (karşılaştırmalı doğrulama). |
| Birimler/ölçek | SI + Dünya katı; gerçekçi gezegenler + küçük gezengenekler. |
| Arayüz (web) | Three.js ve teknik çizim ayrı sayfalar; kamera kullanıcı seçimli; slider + sürükle-bırak + presetler + gezegen kaydetme; göstergeler filtrelenebilir; ses/video yok; tema önemsiz. |
| Teknoloji | Önce Python (hesaplama + grafik), sonra web. |

## 7.2 Python çekirdeği mimarisi

```
Girdi (JSON / CLI / Python API)
  └─► config_file.py → SimulationConfig
        ├─ planet.py      Planet, Atmosphere   (R↔M↔g↔ρ, şekil, J2, yüzey, potansiyel)
        ├─ launch.py      LaunchConfig → r0, v0 (ENU, jeodezik/jeosentrik, dönen yüzey)
        ├─ forces.py      ObjectSpec, ThrustSpec, sürükleme, itki
        ├─ elements.py    durum ↔ elemanlar, yüzeyi sıyırma, Hill/Laplace
        ├─ kepler.py      analitik elips/parabol/hiperbol
        └─ simulate.py    DOP853 | RK4 | kepler | all; olaylar; sekme
              ├─ analysis.py   yatay fırlatma eşikleri, çıktı özetleri
              ├─ plots.py      PNG (2B, 3B, özet paneller)
              └─ verify.py     19 kontrol + rapor
```

### 7.2.1 Ana veri yapıları

- `Planet`: `mass`, `radius` (hacim ortalaması R), `omega`, `shape` (`sphere`/`oblate`), `flattening`, `j2`, `atmosphere`, `soi_radius`, `hill_radius_ref`; türetilmiş `mu`, `g`, `density`, `equatorial_radius`, `polar_radius`, `rotation_mode`, yüzey/çekim/kaçış fonksiyonları. `from_parameters(R, M, g, rho, ...)` tam iki parametre ister; `with_linked(...)` yeni gezegen döndürür.
- `LaunchConfig`: `altitude` (platform yüksekliği, m), `latitude_deg`, `longitude_deg`, `azimuth_deg` (kuzeyden saat yönü), `elevation_deg` (ufkun üstü), `speed`, `speed_frame` (`surface`/`inertial`).
- `ObjectSpec`: `mass`, `radius`, `drag_coefficient`, `area` (None → $\pi r^2$), `name`.
- `ThrustSpec`: `mode` (`impulse`/`constant`), `delta_v`, `direction` (`prograde`, `retrograde`, `radial_out`, `radial_in`, `tangential`, `fixed`), `fixed_vector`, `thrust_N`, `isp_s`, `propellant_mass_kg`, `max_duration_s`. Sürekli itkide `object.mass` kuru kütledir; başlangıç kütlesi kuru + yakıt.
- `SimulationConfig`: yukarıdakiler + `bounce`, `restitution`, `friction`, `atmosphere_enabled` (`None` → gezegen preset'i), `use_j2` (`None` → oblate ise), `soi_radius`, `duration_s`, `revolutions` (otomatik süre), `stop_radius`, `max_bounces`, `rest_tolerance`, `method`, `rtol`, `atol_pos`, `atol_vel`, `rk4_dt`, `n_samples`.
- `SimulationResult`: `status`, `initial_state`, `planet_summary`, `config_summary`, `initial_elements`, `final_elements`, `escape_definitions`, `events`, `diagnostics`, `multi_revolution`, `samples`, `comparisons`, `messages`; `to_dict`, `save_json`, `save_csv`.

### 7.2.2 Durum ve olay mantığı

`status`: `impact`, `rest`, `escaped`, `orbiting`, `suborbital`, `time_end` (detay 05 §5.4). `escape_definitions` iki bloğu ayrı tutar:

```json
"escape_definitions": {
  "energy_threshold": {"reached": true, "time_s": 0.0, "initial_energy_J_kg": 7256230.0},
  "soi": {"configured_radius_m": 40000000.0, "crossed": true, "time_s": 5888.75}
}
```

Örnek çıktı (örnek 03, hiperbolik kaçış): enerji eşiği başlangıçta sağlanır ($t=0$), SOI 40.000 km'de 5888.75 s'de geçilir, entegrasyon durdurma yarıçapı 80.000 km'de 13685.7 s'de biter.

### 7.2.3 Otomatik süre ve durdurma

- Bağlı eliptik: `duration = revolutions × period` (varsayılan 3 tur; örneklerde 1–20).
- Bağlı olmayan (parabol/hiperbol/radyal kaçış): `stop_radius = kullanıcı değeri veya planet.soi_radius veya 100 R`; bu yarıçapa analitik ulaşma süresi × 1.05 (radyal için sayısal integral).
- Kullanıcı `duration_s` verdiyse o kullanılır; çarpışma/sekme olayları yine erken bitirebilir.
- Bağlı ama yüzeyi kesen yörüngede çarpışma olayı erken durdurur.

## 7.3 Komut satırı ve JSON kullanımı

```bash
# 1) Preset listesi
python3 arac/hesapla.py presets

# 2) Hazır örnek
python3 arac/hesapla.py run --config arac/ornekler/02-dunya-yatay-firlatma-eliptik.json \
  --outdir arac/cikti/ornek-02 --prefix eliptik

# 3) Bayraklarla hızlı senaryo
python3 arac/hesapla.py run --preset earth --rotation-mode static \
  --altitude-km 400 --speed-kms 8.2 --azimuth-deg 0 --elevation-deg 0 \
  --speed-frame inertial --no-atmosphere --revolutions 2 --method all \
  --outdir arac/cikti/hizli --prefix deneme

# 4) Yatay fırlatma hız taraması (hız → yörünge tipi)
python3 arac/hesapla.py sweep --preset earth --rotation-mode static --altitude-km 400 --n 120

# 5) Doğrulama paketi
python3 arac/hesapla.py verify

# 6) Testler
python3 -m pytest arac/tests -q
```

**JSON şeması (özet):**

```json
{
  "planet": {"preset": "earth", "rotation_mode": "static", "atmosphere": {"enabled": false}},
  "launch": {"altitude": 400000, "latitude_deg": 0, "azimuth_deg": 0,
             "elevation_deg": 0, "speed": 8200, "speed_frame": "inertial"},
  "object": {"name": "top", "mass": 0.43, "radius": 0.11, "drag_coefficient": 0.47},
  "thrust": {"mode": "constant", "thrust_N": 10, "isp_s": 300,
             "propellant_mass_kg": 1.0, "direction": "prograde"},
  "atmosphere_enabled": false,
  "use_j2": false,
  "bounce": false, "restitution": 0.5, "friction": 0.0,
  "soi_radius_m": 40000000, "stop_radius_m": 80000000,
  "revolutions": 2, "duration_s": null,
  "method": "all", "rtol": 1e-11, "atol_pos_m": 1e-5, "atol_vel_m_s": 1e-8,
  "n_samples": 2500
}
```

Gezegen bloğu alternatifleri:

- `{"preset": "earth", "R_m": 6371000, "M_kg": 5.97222e24}` → iki bağlantılı parametre değiştirilir.
- `{"preset": "mars", "rotation_period_h": 24.6229, "shape": "oblate", "flattening": 0.00589, "j2": 0.00196045}`.
- `{"name": "Özel", "R_m": 1000000, "rho_kg_m3": 2700, "rotation_mode": "static"}` (preset yoksa iki parametre zorunlu).
- `atmosphere`: `enabled`, `rho0`, `scale_height`, `top_altitude` (veya `rho0_kg_m3`, `scale_height_m`, `top_altitude_m`).
- `rotation_mode`: `static` (dönmeyen küre), `rotating` (dönen küre), `rotating_oblate` (dönen + basık), `oblate_static` (test).

## 7.4 Örnek senaryolar

| # | Dosya | Ne gösterir | Yöntem |
|---|---|---|---|
| 01 | `01-dunya-400km-dairesel.json` | 400 km dairesel LEO; DOP853–RK4–Kepler karşılaştırması | all |
| 02 | `02-dunya-yatay-firlatma-eliptik.json` | 8200 m/s yatay fırlatma → elips ($e=0.142$, $r_a=9016$ km) | all |
| 03 | `03-dunya-kacis-hiperbolik.json` | 11.5 km/s → hiperbol; enerji eşiği $t=0$, SOI 5889 s | dop853 |
| 04 | `04-dunya-atmosfer-sekme.json` | Futbol topu 10 m'den düşer; sürükleme + 10 sekme, rest | dop853 |
| 05 | `05-dunya-roket-surekli-itki.json` | LEO'dan 10 N / 300 s roket; yörünge yükselir | dop853 |
| 06 | `06-dunya-donen-oblate-j2.json` | Dünya oblate + J2, i=51.6°, 10 tur; düğüm presesyonu, h_z korunumu | dop853 |
| 07 | `07-ay-100km-dairesel.json` | Ay etrafında 100 km dairesel (all) | all |
| 08 | `08-gezengenek-1km-kaya.json` | 1 km kaya gezengeneği; $\mu=754.8$ m³/s², $v_c=0.8645$ m/s | all |
| 09 | `09-dunya-egik-atis-suruklemeli.json` | 1 km'den 45°, 2500 m/s, sürüklemeli; 60.4 s'de çarpar | dop853 |
| 10 | `10-dunya-donen-ekvator-dogus.json` | Dönen Dünya ekvatorundan doğuya 7800 m/s (yüzeye göre) → elips | dop853 |

Çıktılar `arac/cikti/ornek-*/` altında JSON, CSV ve PNG olarak; toplu eğri `arac/cikti/ornek-sweep/sweep.png`; doğrulama `arac/cikti/dogrulama-raporu.md`.

## 7.5 Web uygulaması tasarımı (uygulandı — 2026-12-27)

> **Durum:** Bu bölümdeki tasarım `web/` altında uygulandı: saf JS ES modülleri (çekirdek `web/js/`), Three.js 0.188 3B viewport, yerel KaTeX 0.16 formül sayfası, 2B teknik çizim sayfası (SVG + PNG + DXF R12), tarayıcı içi doğrulama (16 kontrol). Tamamı çevrimdışı çalışır (vendor dosyaları `web/vendor/`).
> Çalıştırma: `cd web && python3 -m http.server 8080` → `http://127.0.0.1:8080/`. Sayfalar: `index.html` (3B), `teknik.html`, `formuller.html`, `dogrulama.html`.
> Test: `cd web && node --test tests/core.test.mjs` (14 test) ve `python3 tests/e2e_web.py` (Playwright, 170 kontrol, gerçek tarayıcı). DOP853 yerine adaptif Dormand–Prince RK45 + RK4 + analitik Kepler karşılaştırması uygulandı. 3B görünümde gezegen yüzeyi fiziksel ω·t ile döner; zaman çubuğundaki Tur ve Göster [ilk]–[son] alanlarıyla çok turlu yörüngelerin seçilen tur aralığı görüntülenip oynatılabilir (tam simülasyon korunur). Ayrıntılar `web/README.md`.

### 7.5.1 Sayfalar

| Sayfa | İçerik |
|---|---|
| **3B Simülasyon** (`/`) | Three.js: gezegen (küre/oblate, eksen, ekvator), yörünge izi (tüp/çizgi), top, hız vektörü, yerel yörünge düzlemi; sol parametre paneli; alt telemetri paneli (filtrelenebilir kartlar); zaman çubuğu ve oynat/duraklat; olay işaretleri (çarpışma, $\varepsilon=0$, SOI); kamera seçici. |
| **Teknik Çizim** (`/teknik`) | Canvas 2D/SVG: yörünge düzlemi izdüşümü, ölçek çubuğu, periapsis/apoapsis işaretleri, hız/konum vektörleri, parametre kutusu, irtifa–zaman, hız–zaman, $\varepsilon/h$–zaman grafikleri, çok turlu iz; PNG/SVG indir. |
| **Formüller** (`/formuller`) | `formuller.json` kayıtlarından üretilen aranabilir TR/EN formül kartları, semboller, varsayımlar, kod eşlemesi. |
| **Doğrulama** (`/dogrulama`) | 19 kontrolün kartları ve sayısal karşılaştırma grafikleri; "yeniden çalıştır" (JS çekirdeği ile). |

### 7.5.2 Ortak kontroller

1. **Gezegen:** preset açılır listesi + "Özel"; dört parametreden (R, M, g, ρ) iki bağımsız alan, diğer ikisi otomatik; mod (sabit küre / dönen küre / dönen+basık); Ω periyot veya rad/s; f, J2; atmosfer anahtarı ve $\rho_0, H, h_{\rm top}$; SOI. Uyarılar: "bu R ve g için yoğunluk fiziksel değil", "J2 yalnızca oblate modda etkin".
2. **Fırlatma:** enlem, boylam, azimut, elevation, platform yüksekliği, hız ve `speed_frame`; kütle, top yarıçapı, $C_D$; isteğe bağlı sürükle-bırak fırlatma (yön oku + hız slider'ı).
3. **İtki:** yok / impuls ($\Delta v$, yön) / sürekli ($F$, $I_{sp}$, yakıt, süre, yön).
4. **Sekme:** aç/kapa, $e_n$, $\mu_f$.
5. **Çözüm:** yöntem (`kepler`/`dop853`/`rk4`/`all`), tur sayısı veya süre, SOI/durdurma yarıçapı, ileri düzey toleranslar.
6. **Gezegen kaydetme:** `localStorage` (`orbit_tool.planets.v1`) altında kullanıcı presetleri; JSON içe/dışa aktarma; ilk açılışta 19 hazır preset.

### 7.5.3 Gösterge filtreleme

Tüm nicelikler "gösterge kartı" olarak tanımlanır ve kullanıcı hangilerini göreceğini seçer: temel (hız, irtifa, sınıf), yörünge elemanları ($a,e,i,\Omega,\omega,\nu,r_p,r_a,T$), enerji ($\varepsilon$, $v_\infty$), momentum ($h$, $h_z$), eşikler ($v_c$, $v_{\rm esc}$, $v_{\min}$), olaylar, tanılama ($\delta_\varepsilon$, $\delta_h$, $\delta_{h_z}$), yöntem karşılaştırmaları. Seçim `localStorage`'da saklanır.

### 7.5.4 Kamera modları

- **Gezegene sabit:** kamera merkeze bakar; yörünge büyüdükçe top uzaklaşır.
- **Top takibi:** kamera top merkezli; gezegen arka planda kalır.
- **Otomatik çerçeveleme:** her karede yörünge + gezegen sığacak şekilde mesafe ayarlanır (log ölçekli yumuşatma; çok büyük oranlarda).
- **Serbest:** orbit/pan/zoom (OrbitControls).
- **Teknik çizim ölçekleri:** tam yörünge / gezegen odaklı / top odaklı; ölçek çubuğu km ve R⊕ cinsinden.

### 7.5.5 Web hesap çekirdeği ve performans

- Python mantığı JS modüllerine taşınır: `planet.js`, `elements.js`, `kepler.js`, `forces.js`, `simulate.js` (DOP853 yerine başlangıçta adaptif RK45 veya sabit RK4 + adım ikiye bölme; ileride DOP853 portu).
- Fizik önceden hesaplanır (ör. 2.000–10.000 örnek), sonra `requestAnimationFrame` ile oynatılır; böylece 60 fps, geri sarma ve çoklu turda tutarlılık sağlanır. Çok uzun sürelerde "yörünge periyodunun 1/200'ü adım" seçeneği.
- JS çekirdeği, Python `all` benchmark sonuçlarına karşı otomatik test edilir (konum rel. fark < 1e-6; J2 ve Kepler testleri dahil).
- Three.js: `Line2`/`LineMaterial` (geniş çizgi), `OrbitControls`, `InstancedMesh` (çok turlu izler), uzaklığa göre log derinlik (z-fighting önleme), gezegen için küre veya basık elipsoit ölçekli; oblate gezegenin basıklığı görsel olarak abartılmaz (gerçek f).
- Teknik çizim sayfası saf Canvas 2D veya SVG; yazı tipleri ve ölçüler ekranda net; PNG/SVG dışa aktarım.

### 7.5.6 Erişilebilirlik ve kalite

- Klavye ile tüm kontroller; renk körlüğü dostu palet; sayısal alanlarda birim etiketi; hata mesajları Türkçe + İngilizce.
- Mobil: parametre paneli çekmece; dokunmatik fırlatma; grafiklerde dokunma ile okuma.
- Testler: saf fonksiyonlar için birim testleri; Playwright ile sayfa açılışı, örnek senaryo, PNG indirme; Lighthouse performans hedefi.

### 7.5.7 CAD katmanı (kullanıcı genişletmesi)

Kullanıcı notu (2026-12-27): "gerçek anlamda bir çeşit CAD yazılımı gerekiyor". Nihai ürün yalnızca simülasyon değil, **yörünge tasarımı için CAD sınıfı bir araç** olarak planlanmıştır:

- **Parametrik model:** Gezegen (R, M, g, ρ, f, J2, Ω), fırlatma (enlem, boylam, irtifa, azimut, elevation, hız) ve yörünge elemanları tasarım değişkenleri; bağlantılı parametreler otomatik türetilir.
- **3B viewport:** Three.js/Babylon; standart görünümler, katmanlar (yörünge, vektörler, yer izi, ızgara, etiketler, ölçüler), kesit düzlemi, ölçüm araçları.
- **2B teknik resim:** Ölçekli izdüşüm, periapsis/apoapsis/odak, ölçülendirme ($r_p, r_a, a, b, e, T$, açılar), imleç koordinatı; SVG/PNG/PDF/DXF dışa aktarım.
- **Dışa aktarım:** Yörünge eğrisi STEP/DXF/glTF; gezegen küre/elipsoit STEP/STL/3MF/OBJ/glTF (Python `build123d`/FreeCAD headless, hızlı mesh `sculta`).
- **İlk uygulama:** `arac/orbit_tool/cad_export.py` → `export_technical_svg` ve `export_dxf`; `run` komutu her senaryo için `{prefix}_teknik.svg` ve `{prefix}_teknik.dxf` üretir (ölçek çubuğu, P/A işaretleri, 2a ölçüsü, başlık bloğu; DXF R12 katmanları ORBIT/PLANET/LABELS/ANNOT, metre birimi; FreeCAD headless ile içe aktarımı doğrulandı — 1502 nesne). STEP/STL/3MF ve web CAD viewport'u yol haritasındadır.

## 7.6 Yol haritası ve mevcut durum

| Aşama | Durum |
|---|---|
| Araştırma notları (15 konu, 4'erli alt ajan grupları) | Tamam (15.482 satır) |
| Formül kayıtları (114 formül) + Markdown tablolar | Tamam |
| Python çekirdeği + CLI + grafik + 10 örnek | Tamam |
| Doğrulama paketi (19/19) + pytest (26) | Tamam |
| Python teknik SVG + DXF çizimi (`cad_export.py`, `{prefix}_teknik.svg`, `.dxf`) | Tamam (CAD ilk sürümü) |
| İki dilli dokümantasyon (01–09) | Tamam |
| Web/CAD: JS çekirdek portu (RK45/RK4/Kepler, olaylar, tanılama) + 3B Three.js viewport | Tamam (`web/js/`, `web/index.html`) |
| Web/CAD: gezegen/nesne/itki/sekme formları, sürükle-bırak fırlatma, kamera, katmanlar, göstergeler, localStorage, JSON/PNG/GLB | Tamam (`web/js/app3d.js`, `viewer3d.js`) |
| Web/CAD: 2B teknik çizim sayfası (katmanlar, SVG/PNG/DXF) + formül (KaTeX) + doğrulama sayfaları | Tamam (`teknik.html`, `formuller.html`, `dogrulama.html`) |
| Web/CAD testleri: Node birim (14) + Playwright E2E (170 kontrol) | Tamam (`web/tests/`) |
| Web/CAD ek CAD yetenekleri: STEP/STL/3MF dışa aktarım, ölçüm araçları, gelişmiş ölçülendirme, PDF | Sıradaki |
| Python CAD dışa aktarımı: STEP/STL/3MF + gelişmiş ölçülü teknik resim | Sıradaki |
| Kullanıcı testi, erişilebilirlik, performans | Sonraki |

## 7.7 Tasarım kararları günlüğü

- **Neden ayrı `kepler` yöntemi?** Kullanıcı "hepsi birbirini doğrulasın" istedi; analitik çözüm bağımsız referanstır. Pertürbasyon aktifken geçersiz olduğu açıkça raporlanır.
- **Neden R hacim ortalaması?** Dünya'da $R_{\rm mean}=6371$ km ile $g=9.8203$ m/s² ve NASA ortalama değerleri tutarlıdır; oblate geometride $R_e=R(1-f)^{-1/3}$ ile ekvator yarıçapı türetilir. Gerçek gezegen presetlerinde $M$ ve $R_e$ verileri kullanılır, $g$ bu tanımdan türetilir; ekvator/kutup etkin $g$ ayrıca J2 + merkezkaç ile hesaplanır.
- **Neden `g` iki tanımlı?** `g = GM/R²` (gravitasyonel, bağlantılı parametre) ile yüzeyde ölçülen etkin $g$ (J2 + dönme dahil) farklıdır; rapor ikisini ayrı gösterir. Örn. Dünya: ortalama gravitasyonel 9.82025, ekvator etkin 9.780284, kutup etkin 9.832069 m/s².
- **Neden üstel atmosfer?** Kullanıcı opsiyonel aç/kapa istedi; tek parametre ($\rho_0,H$) ile fiziksel davranış (enerji kaybı, yavaşlama) görülebilir; gerçek US Standard Atmosphere ileride eklenti olarak eklenebilir.
- **Neden sekmede spin yok?** İlk sürümde temel impuls + Coulomb modeli; top dönüşü sonraki sürüm (açısal momentum + yuvarlanma) için ayrılmıştır.
- **Neden Python önce?** Kullanıcı önceliği: Python hesaplama + grafik; web ikinci adım. Python çekirdeği web JS portu için referans ve test oracle'ı olur.
