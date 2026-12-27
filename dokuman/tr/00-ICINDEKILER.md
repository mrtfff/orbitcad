# Yörünge Fiziği ve Hesap Aracı — Dokümantasyon (Türkçe)

Bu klasör, gezegen etrafında fırlatılan bir nesnenin yörüngesini **lisans/liseüstü seviyeden araştırma seviyesine kadar** türetmeli olarak anlatan iki dilli dokümantasyonun Türkçe bölümüdür. İngilizce karşılıkları `dokuman/en/` altındadır.

## Bölümler

| # | Dosya | İçerik |
|---|---|---|
| 01 | [01-gezegen-modelleri.md](01-gezegen-modelleri.md) | Gravitasyon temelleri; R, M, g, ρ bağlantısı; (A) sabit küre, (B) dönen küre, (C) dönen + basık (J2) modelleri; dönen çerçeve; basıklık ve J2; hidrostatik denge. |
| 02 | [02-yorunge-matematigi.md](02-yorunge-matematigi.md) | İki-cisim problemi; enerji, açısal momentum, eksantriklik vektörü; konik denklem; vis-viva; yörünge elemanları; Kepler denklemi, anomaliler; elips/parabol/hiperbol; çok turlu yörünge. |
| 03 | [03-firlatma-ve-kacis.md](03-firlatma-ve-kacis.md) | Fırlatma geometrisi (açı, azimut, yükseklik, dönme); Newton'ın topu; kritik hızlar; kaçış hızı; parabol/hiperbol; v∞; Hill/Laplace SOI; iki çıkış tanımı; örnek tablolar. |
| 04 | [04-atmosfer-itti-carpisma.md](04-atmosfer-itti-carpisma.md) | Üstel atmosfer ve sürükleme; impuls, roket denklemi, sürekli itki, Oberth etkisi; çarpışma, restitüsyon, sürtünme, sekme; birleşik hareket denklemi. |
| 05 | [05-sayisal-yontemler-dogrulama.md](05-sayisal-yontemler-dogrulama.md) | RK4, DOP853, analitik Kepler, semplektik yöntemler; olay tespiti; korunum tanılaması; 19 kontrollük doğrulama ve sonuçları. |
| 06 | [06-kucuk-gezegenler-ve-presetler.md](06-kucuk-gezegenler-ve-presetler.md) | Küçük gezengenek fiziği; Dünya çekimi için gereken yoğunluk; hidrostatik yuvarlaklaşma; dönme kırılması; kütle–yarıçap ilişkileri; gerçekçi preset tabloları. |
| 07 | [07-tasarim-hesap-araci-ve-web.md](07-tasarim-hesap-araci-ve-web.md) | Python hesap aracı mimarisi, CLI/JSON kullanımı, örnek senaryolar; web uygulaması tasarımı (Three.js + teknik çizim ayrı sayfalar, kamera modları, filtreleme, gezegen kaydetme). |
| 08 | [08-formul-referansi-ve-kaynakca.md](08-formul-referansi-ve-kaynakca.md) | 114 formüllük aranabilir kayıt (ID, LaTeX, değişkenler, varsayımlar, kod eşlemesi), sembol sözlüğü, TR–EN terim sözlüğü, toplu kaynakça. |
| 09 | [09-ileri-konular-ve-cerceveler.md](09-ileri-konular-ve-cerceveler.md) | Zaman ölçekleri, ECI/ECEF/ENU dönüşümleri, yer izi, güneş-senkron/tekrar geçişli yörüngeler, CR3BP/Lagrange, Hohmann/bi-elliptik/Lambert, yerçekimi yardımı, ihmal edilen etkilerin mertebeleri. |

## Hızlı bağlantılar

- Formül tablosu: [`formuller/formul-tablosu-tr.md`](../../formuller/formul-tablosu-tr.md) · makine okunabilir: [`formuller/formuller.json`](../../formuller/formuller.json)
- Araştırma notları (15 konu): [`arastirma/`](../../arastirma/) — her konuda 200–1.000+ satır, URL'li kaynakça. Konular: 01–13 temel yörünge fiziği + araçlar; 14 zaman/çerçeve/yer izi; 15 iki-cisim ötesi ve ileri konular.
- Python aracı: [`arac/README.md`](../../arac/README.md); `python3 arac/hesapla.py --help`
- Web/CAD uygulaması (OrbitCAD): [`web/README.md`](../../web/README.md) — `cd web && python3 -m http.server 8080` → `http://127.0.0.1:8080/`
- Doğrulama raporu: [`arac/cikti/dogrulama-raporu.md`](../../arac/cikti/dogrulama-raporu.md)
- Tasarım belgesi: [`tasarim/00-MIMARI.md`](../../tasarim/00-MIMARI.md)
- Örnek JSON senaryoları: [`arac/ornekler/`](../../arac/ornekler/)

## Nasıl okunmalı?

1. **Fizik temeli olmayan / hızlı özet:** 03. bölüm (Newton'ın topu, hız–yörünge tabloları) → 06. bölüm (gezengenekler) → 07. bölüm (araç kullanımı).
2. **Formül ve türetme arayan:** 01 → 02 → 03 → 04; her bölümde kabul edilen varsayımlar ve sınırlar açıkça yazılıdır.
3. **Kodu doğrulamak / geliştirmek isteyen:** 05 → 07 → `formuller/formuller.json` → `arac/orbit_tool/` → `arac/tests/`.
4. **Araştırma düzeyinde ayrıntı:** `arastirma/` altındaki ilgili not (ör. `arastirma/07-basiklik-j2.md`).

## Varsayımlar ve kapsam sınırı

- **Fizik:** Newton mekaniği; saf 2-cisim (gezegen + nesne); ışık hızı sonsuz; görelilik, gelgit, üçüncü cisim, gezegenin kendi yıldız yörüngesi kapsam dışı (SOI yalnızca raporlama amaçlıdır).
- **Gezegen:** küre veya basık elipsoit; sabit veya dönen; J2'e kadar zonsal harmonikler; düzgün/eksenel simetrik mod.
- **Nesne:** noktasal kütle + sonlu yarıçap (çarpışma için); sekmede spin yok; kütle itkiyle değişebilir.
- **Atmosfer:** tek katmanlı üstel model; rüzgâr yok; sabit $C_D$.
- **Sayısal:** DOP853 varsayılan; RK4 karşılaştırma; analitik Kepler saf iki-cisim için.
- **Birim:** iç hesap SI; raporlarda Dünya katları (R⊕ = 6371.0 km, g⊕ = GM⊕/R⊕² ≈ 9.8203 m/s²).

## Sürüm ve tarih

- Dokümantasyon ve araç sürümü: 27 Aralık 2026, `orbit_tool 0.1.0`.
- Kaynak erişim tarihi: 2026-12-27.
- Durum: 15 araştırma notu (4'erli alt ajan gruplarıyla), 01–09 dokümantasyonu, 114 formül, Python hesap aracı, doğrulama paketi, teknik SVG + DXF R12 çizimi tamamlandı. Sıradaki aşama: STEP/STL/3MF dışa aktarımı ve web/CAD uygulaması (Three.js 3B viewport + 2B teknik çizim).
