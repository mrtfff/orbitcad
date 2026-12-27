# Araştırma Planı / Research Plan

Proje: Gezegen etrafında yatay/eğik fırlatılan nesnenin yörüngesi — aşırı derin fizik/matematik araştırma + iki dilli dokümantasyon + Python hesap aracı (sonra web).

Kullanıcı kararları (2026-12-27):
- Çıktı: önce kapsamlı dokümantasyon + araştırma; sonra hesaplama aracı (Python öncelik, sonra web).
- Dil: TR + EN.
- Derinlik: türetme + tablo + kod; ikincil adım adım türetme.
- Kapsam: gezegen etrafında atılan nesne; saf 2-cisim Newton.
- Gezegen girdileri: R, M, g, ρ hepsi bağlantılı.
- Dönüş: (a) sabit, (b) dönen, (c) dönen + basıklık (J2) ayrı modeller.
- Atmosfer: opsiyonel aç/kapa.
- Fırlatma: açı, yükseklik, hız, kütle vb. tamamen ayarlanabilir.
- Çarpışma: çarpışma + opsiyonel sekme.
- İtki: impuls ve sürekli itki/roket modu seçilebilir.
- Çok turlu yörüngeler: periyot, tur sayısı, tekrar geçişler.
- Göstergeler: hepsi, kullanıcı filtreleyebilir.
- Çıkış: enerji eşiği (v ≥ v_kaçış) ve etki küresi (SOI) ayrı ayrı.
- Hesaplama: analitik Kepler + sayısal RK4 + enerji/açısal momentum korunumu karşılaştırmalı.
- Birim: SI + Dünya katı.
- Ölçek: gerçekçi gezegenler + küçük gezengenekler.
- Görsel: Three.js ve teknik çizim ayrı sayfalarda; kamera kullanıcı seçimli; etkileşim hepsi + gezegen kaydetme.
- Ses/video yok. Tema önemsiz (hesap aracı).
- Kaynak: açık kaynaklar + standart kitaplar (Curtis, Vallado, Bate–Mueller–White) + NASA/ESA/arXiv.
- İş sırası: araştırma → formül çıkarımı + doğrulama → tasarım → prototip.

## Alt ajan araştırma başlıkları

| No | Dosya | Konu |
|---|---|---|
| 01 | `arastirma/01-gravitasyon-temelleri.md` | Newton çekimi, kabuk teoremi, potansiyel, g, yoğunluk, kaçış hızı temelleri |
| 02 | `arastirma/02-iki-cisim-yorunge-denkligi.md` | İki-cisim problemi, indirgenmiş kütle, enerji, açısal momentum, eksantriklik vektörü, konik denklem |
| 03 | `arastirma/03-kepler-elemanlari-zaman.md` | Kepler yasaları, anomaliler, Kepler denklemi, yörünge elemanları, periyot, çok turlu geçişler |
| 04 | `arastirma/04-firlatma-newton-topu.md` | Yatay/eğik fırlatma geometrisi, Newton'ın topu, minimum yörünge hızı, yüzeye çarpma |
| 05 | `arastirma/05-kacis-hiperbolik-soi.md` | Kaçış hızı, parabolik/hiperbolik yörünge, v_∞, çarpışma parametresi, Hill/Laplace etki küresi |
| 06 | `arastirma/06-donen-gezegen-cerceve.md` | Dönen gezegen, merkezkaç/Coriolis, dönen çerçeve, ekvator fırlatma, etkin kaçış hızı |
| 07 | `arastirma/07-basiklik-j2.md` | Basıklık, J2 potansiyeli, yüzey çekimi, yörünge presesyonu, kritik eğim, Maclaurin |
| 08 | `arastirma/08-atmosfer-suruklenme.md` | Üstel atmosfer, sürükleme, balistik katsayı, yörünge bozunması, yeniden giriş |
| 09 | `arastirma/09-itti-roket-oberth.md` | İmpuls, Tsiolkovsky, sürekli itki, yerçekimi kaybı, Oberth etkisi, sonlu yanma |
| 10 | `arastirma/10-carpisma-sekme.md` | Küreye çarpma, restitüsyon, sürtünme, dönen yüzey, sekme dinamiği |
| 11 | `arastirma/11-sayisal-yontemler-dogrulama.md` | RK4, DOP853, semplektik, adım kontrolü, olay tespiti, enerji/açısal momentum testleri |
| 12 | `arastirma/12-kucuk-gezegenler-presetler.md` | Küçük gezengenek fiziksel sınırları, yoğunluk, hidrostatik denge, gerçekçi preset verileri |
| 13 | `arastirma/13-literatur-araclar-tuzaklar.md` | Literatür, mevcut simülatörler, yaygın hatalar, TR-EN terim sözlüğü |
| 14 | `arastirma/14-zaman-cerceveleri-koordinatlar.md` | Zaman ölçekleri (UTC/TAI/TT/TDB/GMST), ECI/ECEF/ENU, yer izi, güneş-senkron, tekrar geçişli yörüngeler (kullanıcı genişletmesi) |
| 15 | `arastirma/15-ileri-konular-iki-cisim-otesi.md` | CR3BP/Lagrange, Hohmann/bi-elliptik, düzlem değiştirme, Lambert, düşük itki, yerçekimi yardımı, SRP/gelgit/J4/görelilik mertebeleri (kullanıcı genişletmesi) |

> Kullanıcı notu (2026-12-27): "sadece bunlar değil, bunlar dışında araştırılması gereken ne varsa onları da araştırtabilirsin" → 14 ve 15 numaralı notlar eklendi. Toplam 15 araştırma başlığı; alt ajanlar en fazla 4'erli paralel çalıştırılır.
