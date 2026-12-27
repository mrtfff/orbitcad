# Gezegen Yörüngesi Araştırma + Hesap Aracı / Planetary Orbit Research + Calculation Tool

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

Gezegen etrafında fırlatılan bir nesnenin (topun) hareketini **sıfırdan türetmeli** olarak inceleyen iki dilli (TR/EN) dokümantasyon, 15 araştırma notu, 114 formüllük makine okunabilir kayıt; çalışan bir Python hesap + grafik aracı (`orbit_tool`) ve **OrbitCAD** web/CAD uygulaması (`web/`: Three.js 3B simülasyon, 2B teknik çizim, formül kütüphanesi, doğrulama).

> Durum (2026-12-27): 15 araştırma notu (toplam ~15.500 satır), iki dilli dokümantasyon (01–09), 114 formüllük kayıt, Python hesap + grafik aracı (19/19 doğrulama, 26 pytest), teknik SVG + DXF R12 çıktısı ve **web/CAD uygulaması** tamamlandı. Web: 12 hazır senaryo, 23 gezegen preseti, 21 nesne şablonu, 3B viewport (katmanlar, 4 kamera modu, sürükle-bırak fırlatma, PNG/GLB/JSON), 2B teknik çizim (SVG/PNG/DXF), 114 formül (KaTeX), 16 tarayıcı içi doğrulama; JS birim testleri 14/14, Playwright uçtan uca 170/170. Sıradaki aşama: ek CAD yetenekleri (STEP/STL/3MF, ölçüm araçları, gelişmiş ölçülendirme).

## Klasör yapısı

| Yol | İçerik |
|---|---|
| `arastirma/` | 15 derin araştırma notu (TR, LaTeX, URL'li kaynakça) + `00-PLAN.md` |
| `dokuman/tr/`, `dokuman/en/` | İki dilli teknik dokümantasyon (01–09) + içindekiler |
| `formuller/` | `formuller.json` (114 formül), `formul-tablosu-tr.md`, `formul-tablosu-en.md`, üretici `formul_kayitlari.py` |
| `arac/` | Python hesap aracı: `orbit_tool/` paketi, CLI (`hesapla.py`), 10 JSON örnek, testler, doğrulama paketi, grafik çıktıları |
| `tasarim/` | Mimari ve web tasarım belgesi (`00-MIMARI.md`) |
| `web/` | **OrbitCAD** web/CAD uygulaması: `index.html` (3B), `teknik.html`, `formuller.html`, `dogrulama.html`; JS çekirdek, Three.js/KaTeX (yerel vendor), testler (`web/README.md`) |

## Hızlı başlangıç

```bash
cd spor-grafik-animasyon   # depoyu klonladığınız klasör

# Presetler
python3 arac/hesapla.py presets

# Dairesel yörünge (DOP853 + RK4 + analitik Kepler karşılaştırmalı)
python3 arac/hesapla.py run --config arac/ornekler/01-dunya-400km-dairesel.json

# Yatay fırlatma: hız → yörünge tipi taraması (sweep.csv + sweep.png)
python3 arac/hesapla.py sweep --preset earth --rotation-mode static --altitude-km 400 --n 120

# Doğrulama (19 kontrol) + testler
python3 arac/hesapla.py verify
python3 -m pytest arac/tests -q
```

### Web/CAD uygulaması (OrbitCAD)

```bash
cd web
python3 -m http.server 8080      # http://127.0.0.1:8080/
node --test tests/core.test.mjs  # 14 JS testi
python3 tests/e2e_web.py         # 170 Playwright kontrolü (ayrı terminalde sunucu açıkken)
```

Ayrıntılar, sayfa sayfa özellikler ve dosya haritası: [`web/README.md`](web/README.md).

## Neler var?

- **Fizik:** Newton iki-cisim; bağlantılı $R,M,g,\rho$; üç gezegen modeli (sabit küre / dönen küre / dönen + basık + J2); opsiyonel üstel atmosfer sürüklemesi; impuls veya sürekli itki (Tsiolkovsky, Oberth); opsiyonel sekme (restitüsyon + Coulomb sürtünme); enerji eşiği ve SOI ile iki ayrı "yörüngeden çıkış" tanımı; çok turlu geçişler.
- **Yöntemler:** Analitik Kepler (elips/parabol/hiperbol), DOP853 adaptif, sabit adım RK4, `all` (üçünü karşılaştırır); olay tespiti (yüzey, enerji sıfırı, SOI, durdurma yarıçapı); enerji/açısal momentum tanılaması.
- **Araştırma:** 01 gravitasyon, 02 iki-cisim, 03 Kepler, 04 fırlatma/Newton'ın topu, 05 kaçış/SOI, 06 dönen gezegen, 07 basıklık/J2, 08 atmosfer, 09 itki, 10 çarpışma/sekme, 11 sayısal/doğrulama, 12 küçük gezegenler/presetler, 13 literatür/araçlar/sözlük, 14 zaman/çerçeve/yer izi, 15 iki-cisim ötesi ve ileri konular.
- **Doğrulama:** 19/19 kontrol PASS; 26 pytest; DOP853–Kepler 5 turda 7.2e-5 m; 20 tur faz hatası 0.73 mm; J2 düğüm presesyonu rel. hata %0.23; etkin yüzey çekimi 9.780284/9.832069 m/s²; RK4 yakınsama oranı 17.7.
- **Örnekler:** 10 JSON senaryosu (`arac/ornekler/`), çıktılar `arac/cikti/ornek-*/` (JSON, CSV, PNG, `*_teknik.svg`, `*_teknik.dxf`), hız taraması `arac/cikti/ornek-sweep/`.
- **CAD ilk sürümü:** `cad_export.py` her senaryo için ölçülü teknik SVG ve DXF R12 üretir (ölçek çubuğu, P/A işaretleri, 2a ölçüsü, başlık bloğu; DXF FreeCAD'de içe aktarımı doğrulandı). Kullanıcı notu doğrultusunda nihai hedef gerçek anlamda CAD sınıfı bir yörünge tasarım yazılımıdır: parametrik model, katmanlar, 3B viewport, 2B teknik resim, STEP/STL/3MF/DXF/glTF dışa aktarım (bkz. `tasarim/00-MIMARI.md` §6.4).
- **OrbitCAD web/CAD uygulaması (`web/`):**
  - **3B sayfası:** JS hesap motoru (bağlantılı R/M/g/ρ, 4 gezegen modeli, J2, atmosfer, impuls/sürekli itki, sekme, RK45/RK4/Kepler/`all`, enerji ve SOI kaçış tanımları, çok tur); Three.js 0.188 viewport (gezegen/oblate elipsoit + **dönen prosedürel yüzey dokusu**, **tüm hesaplanan turları çizen** yörünge tüpü, uçulan iz, hız vektörü, apsisler, SOI, dönen yer izi, olay işaretleri); **görsel dönüş fiziksel ω·t açısıyla** (HUD’da anlık açı; "Dönme / 8 sn" oynatma hızı); **zaman çubuğunda hızlı Tur sayısı** (kaç tur hesaplanacağı; otomatik süre = tur × periyot) ve **görüntü aralığı** (Göster [ilk]–[son] tur: 100 tur içinden 10–20 veya 20–30 gibi aralıklar ya da Tümü; zaman çubuğu, oynatma, tüp, iz, yer izi ve işaretler o pencereye süzülür); 12 hazır senaryo, 23 gezegen preseti, 21 nesne şablonu (8 spor topu + 13 malzeme bilyesi; kütle = ρ·V, ağırlık = m·g_eff); sürükle-bırak fırlatma (dönen gezegende gövde çerçevesine dönüşümlü); 4 kamera modu; 8 katman; 22 filtreli gösterge; tanılama/karşılaştırma; gezegen kaydetme (`localStorage`); JSON/PNG/**GLB** dışa aktarım.
  - **Teknik çizim sayfası:** ölçekli yörünge düzlemi izdüşümü (ızgara, gezegen/küre veya elips, yörünge, P/A, `2a` ölçüsü, ölçek çubuğu, antet bloğu); 7 katman; **SVG, PNG, DXF R12** indirme (web DXF FreeCAD'de 1208 nesneyle doğrulandı); yazdırma.
  - **Formüller:** 114 formül, 13 kategori, yerel KaTeX, arama, TR/EN adlar. **Doğrulama:** 16/16 kontrol tarayıcıda canlı (~80 ms).
  - **Test:** Node 14/14 (`web/tests/core.test.mjs`), Playwright uçtan uca 170/170 (`web/tests/e2e_web.py`; 12 örnek, 23 preset, 21 şablon, formlar, sürükle-bırak, indirmeler, 4 sayfa, mobil).

## Dokümantasyon haritası

- Türkçe: [`dokuman/tr/00-ICINDEKILER.md`](dokuman/tr/00-ICINDEKILER.md)
- English: [`dokuman/en/00-INDEX.md`](dokuman/en/00-INDEX.md)
- Formül tablosu: [`formuller/formul-tablosu-tr.md`](formuller/formul-tablosu-tr.md) · [`formul-tablosu-en.md`](formuller/formul-tablosu-en.md)
- Araç kılavuzu: [`arac/README.md`](arac/README.md)
- Web/CAD uygulaması: [`web/README.md`](web/README.md)
- Doğrulama raporu: [`arac/cikti/dogrulama-raporu.md`](arac/cikti/dogrulama-raporu.md)

## Yol haritası

| Aşama | Durum |
|---|---|
| Araştırma notları (15 konu, 4'erli alt ajan grupları) | Tamam (15.482 satır) |
| Formül kayıtları (114) + tablolar | Tamam |
| Python çekirdeği + CLI + grafik + 10 örnek | Tamam |
| Doğrulama paketi (19/19) + pytest (26) | Tamam |
| Python teknik SVG + DXF R12 çizimi (`cad_export.py`; DXF FreeCAD'de doğrulandı) | Tamam (CAD ilk sürümü) |
| İki dilli dokümantasyon (01–09) | Tamam |
| Web/CAD: JS çekirdek portu (RK45/RK4/Kepler, olaylar, tanılama) + Three.js 3B viewport | Tamam (`web/index.html`) |
| Web/CAD: formlar, sürükle-bırak fırlatma, kamera, katmanlar, göstergeler, localStorage, JSON/PNG/GLB | Tamam (`web/js/app3d.js`, `viewer3d.js`) |
| Web/CAD: teknik çizim (SVG/PNG/DXF) + formül (KaTeX) + doğrulama sayfaları | Tamam (`teknik.html`, `formuller.html`, `dogrulama.html`) |
| Web/CAD testleri: Node 14 + Playwright 170 kontrol | Tamam (`web/tests/`) |
| Web/CAD ek CAD yetenekleri: STEP/STL/3MF, ölçüm araçları, gelişmiş ölçülendirme, PDF | Sıradaki |
| Python CAD dışa aktarımı: STEP/STL/3MF + gelişmiş ölçülendirme | Sıradaki |

## Kapsam sınırları

Saf 2-cisim Newton (üçüncü cisim, gelgit, relativistik düzeltmeler yok); gezegen modelleri J2'de kesilir; atmosfer tek katmanlı üstel; sekmede topun dönüşü (spin) yok; "g" gravitasyonel $GM/R^2$ olarak bağlantılı parametredir, etkin yüzey çekimi ayrıca raporlanır. Ayrıntılar ve gerekçeler `dokuman/tr/01-...`, `05-...`, `07-...` bölümlerindedir.

## Lisans

Bu proje **MIT + NO CLAUDE License (MITNC-1.0)** ile lisanslanır ([`LICENSE`](LICENSE)). MIT benzeri izinler (kullanma, kopyalama, değiştirme, dağıtma, alt lisanslama, satma) **Anthropic, PBC** ve hariç tutulan taraflar dışında herkese açıktır; Anthropic, PBC ve iştirakleri, onlar adına hareket edenler ile sahip oldukları/ kontrol ettikleri crawler, eğitim ve değerlendirme hatları, ürünler ve iç araştırma modelleri (Claude, Claude Code, ClaudeBot vb.) için hiçbir hak tanınmaz ve metin/maden verisi çıkarma hakları saklıdır. Lisans metni kaynak-erişilebilir (source-available) olup OSI onaylı açık kaynak değildir (OSD §5). Özgün lisans: [`the-shop/mitnc` v1.0](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE); aynı projenin davranış testine dayalı 1.1 sürümü ayrı bir sürümdür.

Üçüncü taraf bileşenler kendi lisanslarını korur: `web/vendor/three` (Three.js, MIT — `web/vendor/three/LICENSE`) ve `web/vendor/katex` (KaTeX, MIT — `web/vendor/katex/LICENSE`).
