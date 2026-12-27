# web/ — OrbitCAD: Web + CAD arayüzü

`tasarim/00-MIMARI.md` §6 ve `dokuman/tr/07-tasarim-hesap-araci-ve-web.md` §7.5'te tasarlanan web/CAD uygulamasının
**çalışan** hâli. Tamamı tarayıcıda çalışır; sunucu tarafı yoktur, tüm kütüphaneler `vendor/` altında yereldir (çevrimdışı).
Arayüz dili Türkçe; dokümantasyon TR/EN'dir.

## Çalıştırma

`file://` ile değil, basit bir HTTP sunucusuyla açın (ES modülleri ve importmap için gerekli):

```bash
cd web
python3 -m http.server 8080
# tarayıcı: http://127.0.0.1:8080/
```

| Sayfa | İçerik |
|---|---|
| `index.html` — **3B Simülasyon** | Three.js 0.188 3B viewport: gezegen (küre / oblate elipsoit; **dönen prosedürel yüzey dokusu** — kıtalar, kraterler, gaz bantları; ekvator, eksen), **tüm hesaplanan turları kapsayan** yörünge tüpü + uçulan iz, top, hız vektörü, periapsis/apoapsis, SOI küresi, yer izi, olay işaretleri, yıldız alanı; parametre paneli; zaman çubuğu, **hızlı Tur sayısı**, **görüntü aralığı (Göster ilk–son tur, Tümü)** ve oynatma; kamera modları; filtreli göstergeler; tanılama/karşılaştırma; dışa aktarım |
| `teknik.html` — **Teknik Çizim (2B CAD)** | Yörünge düzlemi izdüşümü: ızgara, gezegen (oblate ise elips), yörünge, başlangıç/bitiş/çarpışma/SOI işaretleri, P/A etiketleri, `2a` ölçüsü, ölçek çubuğu, antet bloğu; 7 katman aç/kapa; **SVG, PNG (1600×1052), DXF R12** indirme; yazdırma |
| `formuller.html` — **Formüller** | 114 formül, 13 kategori; yerel KaTeX ile dizgi; ad/id/LaTeX/değişken/kod üzerinde arama; kategori çipleri; TR/EN ad değişimi; URL ile paylaşılabilir durum (`?q=&cat=&lang=`) |
| `dogrulama.html` — **Doğrulama** | JS hesap motorunun 16 kontrolü canlı çalışır (16/16 geçer, ~70–90 ms); ölçülen değerler JSON olarak; yeniden çalıştır düğmesi |

## Özellikler

### Hesap motoru (`js/`)

- **Fizik:** Newton iki-cisim; bağlantılı $R,M,g,\rho$ (4'ten 2'si bağımsız, diğerleri otomatik); 4 gezegen modeli
  (sabit küre / dönen küre / dönen+basık J2 / basık sabit); J2 potansiyeli `(2f−f²)/5` otomatik veya elle;
  isteğe bağlı üstel atmosfer; impuls veya sürekli itki (roket denklemi, yakıt kütlesi); sekme (restitüsyon + Coulomb sürtünme);
  iki ayrı kaçış tanımı (enerji eşiği $\varepsilon\ge0$ ve SOI geçişi); çok turlu yörüngeler.
- **Çözücüler:** adaptif Dormand–Prince **RK45** (varsayılan, `rtol=1e-11`), sabit adım **RK4**, analitik **Kepler**
  (elips/hiperbol/parabol, Barker denklemi) ve `all` (RK45 + RK4 + Kepler karşılaştırması; pertürbasyon varsa Kepler atlanır ve nedeni yazılır).
  Olay tespiti: yüzey çarpması, enerji sıfırı, SOI geçişi, durdurma yarıçapı; tanılama: enerji ve $\vec h$ korunumu.
- **Python paritesi:** çekirdek `python` `arac/orbit_tool/` mantığının portudur; `validation-checks.js` içindeki kontroller
  analitik çözümleri ve Python çıktılarını (ör. sürüklemeli çarpışma süreleri 47.557 s / 57.111 s) birebir doğrular.

### 3B sayfası

- **Senaryolar:** 12 hazır örnek (Dünya LEO, elips, hiperbolik kaçış, atmosfer+sekme, roket, oblate J2, Ay, gezengenek, eğik atış, dönen ekvator, ahşap bilye, Mars); JSON indir / JSON dosyasından yükle; son çalıştırılan senaryo `localStorage`'da saklanır.
- **Gezegen:** 23 hazır preset (Güneş Sistemi + 6 gezengenek); bağlantılı parametre çifti seçilebilir; model, dönme periyodu, retrograd,
  basıklık $f$, $J_2$ (otomatik/elle), SOI yarıçapı, atmosfer ($\rho_0, H$, üst irtifa); olağandışı yoğunluk/dönme uyarıları;
  kullanıcı gezegeni kaydet/sil (`orbitcad.savedPlanets.v1`).
- **Nesne:** 21 şablon — 8 spor topu (FIFA futbol, basketbol, voleybol, tenis, golf, beyzbol, bilardo, masa tenisi) ve
  13 malzeme bilyesi (strafor, çam, meşe, buz, ABS, kauçuk, cam, granit, alüminyum, çelik, kurşun, altın, osmiyum) + özel;
  malzeme bilyelerinde kütle = yoğunluk × küre hacmi (yarıçap değişince güncellenir); kütle, ağırlık ($m\,g_{\rm eff}$ enleme göre), yoğunluk, hacim, $C_D$, alan ve balistik katsayı $\beta=m/(C_D A)$ canlı gösterilir.
- **Fırlatma:** irtifa, enlem, boylam, azimut, yükseliş açısı, hız, hız çerçevesi (yüzey/inertial); hızlı $v_c$, $v_{\rm esc}$, sıyıran yörünge butonları;
  **sürükle-bırak fırlatma:** 3B sahnede gezegene tıkla, yüzeyde sürükle → enlem/boylam, azimut ve yükseliş açısı; bırakınca hesaplar.
  Gezegen dönmüşken (t ≠ 0) tıklanan sahne noktası gövde çerçevesine çevrilir; önizleme oku gezegenle birlikte döner.
- **İtki / sekme / çözüm:** yok / impuls / sürekli (F, Isp, yakıt, azami süre, yön: prograde/retrograde/radyal/normal/sabit vektör);
  sekme aç/kapa, $e_n$, $\mu_f$; yöntem, tur sayısı veya süre, durdurma yarıçapı, azami adım, RK4 dt, örnek sayısı, azami sekme.
- **Göstergeler:** 22 kart (canlı zaman, hız, irtifa, $r$, $\varepsilon$, $h$, konik sınıf, $a$, $e$, $r_p$, $r_a$, $T$, $i$, $v_{\rm esc}$, $v_c$, $v_\infty$,
  kütle, ağırlık, sonuç, enerji eşiği, SOI, sekme sayısı); "Gösterge filtresi" ile aç/kapa, seçim kalıcı.
- **Tanılama sekmesi:** olaylar, entegrasyon süresi, korunum sapmaları, çok turlu geçişler, RK4/Kepler/ RK45 karşılaştırma tablosu, mesajlar.
- **Görsel dönüş:** dönen gezegen modellerinde (dönen küre / dönen + basık J2) yüzey dokusu, başlangıç halkası ve yer izi
  **fiziksel ω·t açısıyla** döner (Three.js +Y = fizik +z; retrogradda ters yön). Yüzey dokusu gezegen türüne göre prosedürel üretilir
  (Dünya: kıtalar + buz kutupları; Mars/Merkür/Ay: kraterler; Jüpiter/Satürn/Uranüs/Neptün: bantlar + leke; Europa/Enceladus/Mimas: çatlaklar; gezengenek: kaya/demir/buz).
  HUD'daki "↻ T = … · açı = …°" satırı anlık dönüş açısını gösterir. Oynatma hızlarında **Dönme / 8 sn** seçeneği (bir tam görsel dönüş 8 s) dönüşü net gösterir.
- **Tur sayısı / çok turlu yörünge:** zaman çubuğundaki **Tur** kutusu (veya Çözüm → Tur sayısı) kaç yörünge turunun hesaplanacağını belirler (0.25–100);
  değiştirince sabit süre temizlenir ve otomatik süre = tur × periyot ile yeniden hesaplanır. Motor tüm turları entegre eder, sahne
  **hesaplanan tüm turları** turuncu tüple çizer (J2'de presesyon rozeti); mavi iz yalnızca topun o ana kadar geçtiği yoldur.
  Çok turlu yörüngede örnek yoğunluğu tur başına en az 100 örneğe otomatik çıkar (100 tur → 10000 örnek; `n_samples` üst sınırı 12000).
- **Görüntü aralığı (tur aralığı):** zaman çubuğundaki **Göster [ilk] – [son]** alanları (veya **Tümü** düğmesi) simülasyonun tamamı hesaplanmışken
  görüntüde ve oynatmada yalnızca seçilen turların görünmesini sağlar: örn. Tur 100 iken 10–20 → yalnızca 10.–20. turlar (dahil; `t = (ilk−1)·T … son·T`).
  Zaman çubuğu, oynatma/döngü, yörünge tüpü (Hermite interpolasyonuyla 1500 noktaya yeniden örneklenir), mavi iz, yer izi, apsis işaretleri (pencere başındaki
  osculating elemanlar) ve olay işaretleri/çipleri bu pencereye süzülür; durum çubuğu ve göstergeler canlı değerleri göstermeye devam eder. Aralık seçiliyken
  Tur değiştirilirse aralık yeni toplam tura kırpılır; yeni senaryoda ya da kaçış/çarpma yörüngesinde otomatik olarak tüm süreye döner (kaçışta alanlar devre dışı).
- **Görüntüleme:** kamera modları (otomatik çerçeve, sabit, top takibi, serbest; kısayol 1–4), "Sığdır", 8 katman (gezegen, yörünge, iz,
  hız vektörü, SOI, apsisler, yer izi, yıldızlar) kalıcı; zaman kaydırıcısı, oynat/duraklat (boşluk), hız (1×–1000×, tur/8, **dönme/8**), döngü,
  olay çipleriyle olaya atlama, ok tuşlarıyla adım adım ilerleme.
- **Dışa aktarım:** PNG ekran görüntüsü (WebGL tuvali), **GLB** sahne (gezegen + yörünge + iz + işaretler + top; glTF 2.0 binary), JSON senaryo.
- **Kısayollar:** `Ctrl+Enter` hesapla, `Boşluk` oynat/duraklat, `←/→` (±`Shift` 10 kat) zaman, `1–4` kamera, `Esc` sürükle-bırak iptal; Yardım penceresi.

### Teknik çizim sayfası

- Kaynak: 3B sayfasındaki son hesaplama (tarayıcıda kayıtlı) veya hazır 12 örnekten biri; `?scenario=<id>` ile örnek açılabilir.
- Çizim: viewBox 1400×920; ızgara + km etiketleri, gezegen (küre/küre değilse elips $R_e\times R_p$), yörünge izi, başlangıç/bitiş ve
  P/A işaretleri, çarpışma/SOI işaretleri, `2a` ölçü çizgisi, ölçek çubuğu, antet bloğu (gezegen, model, R, M, g, ρ, yöntem, durum, yörünge, $e, a, r_p, r_a, T, i, h, \varepsilon$, süreler).
- Katmanlar (grid, planet, orbit, markers, labels, dims, title) SVG grup sınıflarıyla (`ly-*`) aç/kapa; ekran ve PNG'de etkili.
- **SVG** (vektör, katmanlı), **PNG** 1600×1052, **DXF R12 (AC1009)** — katmanlar `ORBIT`, `PLANET`, `LABELS`, `ANNOT`; metre birimi.
  Web DXF çıktısı FreeCAD'de içe aktarılarak doğrulandı (1208 nesne).

## Test

```bash
cd web
node --test tests/core.test.mjs        # 14 JS birim/regresyon testi (motor + eksen + senaryolar + CAD)
npm test                                # aynısı (tests/*.test.mjs)

# Playwright uçtan uca (gerçek Chromium; WebGL için swiftshader):
#   pip install playwright && python3 -m playwright install chromium
# Sunucu ayrı terminalde: cd web && python3 -m http.server 8080
python3 tests/e2e_web.py               # 170 kontrol: index, teknik, formüller, doğrulama, mobil
ORBITCAD_BASE=http://127.0.0.1:8765/ python3 tests/e2e_web.py
```

`tests/e2e_web.py` başka bir sunucu adresini `ORBITCAD_BASE`, geçici çıktı klasörünü `ORBITCAD_TMP` ile alır.
Ekran görüntüleri ve indirilen dosyalar (PNG/GLB/JSON/SVG/DXF) oraya yazılır. Testler; 12 örneği, 23 gezegen presetini,
21 nesne şablonunu, bağlantılı parametreleri, dönme/J2/atmosfer/SOI kontrollerini, itki/sekme/yöntemleri, oynatma/kamera/katmanları,
sürükle-bırak fırlatmayı, localStorage kalıcılığını, JSON/PNG/GLB indirmelerini, teknik çizim katman ve indirmelerini,
formül arama/kategori/dilini ve doğrulama sayfasını kapsar.

Python tarafı (değişmedi):

```bash
python3 arac/hesapla.py verify         # 19/19
python3 -m pytest arac/tests -q        # 26 test
```

## Dosyalar

```
web/
├── index.html, teknik.html, formuller.html, dogrulama.html
├── css/style.css
├── js/
│   ├── constants.js        # sabitler, vektör yardımcıları, birim dönüşümleri, Earth oranları
│   ├── planet.js           # Planet sınıfı: bağlantılı parametreler, oblate/J2, atmosfer, etkin g
│   ├── elements.js         # durum vektörü ↔ klasik elemanlar, P/A, Hill/SOI
│   ├── kepler.js           # Kepler denklemi (Newton), hiperbolik, Barker (elastik dal)
│   ├── launch.js           # yerel çerçeve (ENU), fırlatma hızı, dönme katkısı
│   ├── forces.js           # kütleçekim + J2, sürükleme, sürekli itki, kütle akışı
│   ├── simulate.js         # normalize, RK45 (Dormand–Prince), RK4, Kepler, sekme, olaylar, `all` karşılaştırma
│   ├── materials.js        # spor topu + malzeme şablonları, kütle/ağırlık
│   ├── scenarios.js        # buildPlanet, planetDescriptorFromPlanet, 12 örnek, JSON
│   ├── cadExport.js        # teknik SVG + DXF R12 + indirme/PNG dönüştürücü
│   ├── validation-checks.js# 16 tarayıcı içi doğrulama
│   ├── presets-data.js     # (üretilmiş) 23 gezegen preseti — gen_data.py
│   ├── formulas-data.js    # (üretilmiş) 114 formül — gen_data.py
│   ├── viewer3d.js         # Three.js sahnesi, katmanlar, kamera, seçim, GLB/PNG
│   ├── app3d.js            # 3B sayfası denetleyicisi (formlar, oynatma, metrikler, dışa aktarım)
│   ├── drawing2d.js        # teknik çizim sayfası
│   ├── formulas.js         # formül sayfası
│   └── validation.js       # doğrulama sayfası
├── vendor/three/           # three.module.js, three.core.js, addons (OrbitControls, GLTFExporter) — 0.188.0
├── vendor/katex/           # katex.min.js/css + fontlar — 0.16.22
├── tests/core.test.mjs     # Node testleri (14)
├── tests/e2e_web.py        # Playwright uçtan uca (170 kontrol)
├── gen_data.py             # Python preset/formül kayıtlarından JS verisi üretir
└── package.json            # "type": "module"; npm test / npm run serve
```

## Notlar ve sınırlar

- Varsayılan çözücü **RK45**'tir (DOP853 portu yapılmadı); `method: 'all'` RK45 + RK4 + Kepler karşılaştırmasını verir.
  Devre dışı bırakılan eski `dop853` değeri `rk45`'e eşlenir.
- Koordinat eşlemesi: fizik (z = dönme ekseni) → Three.js Y-up: `(X,Y,Z) = (x, z, −y)`; sahne birimi = gezegen ortalama yarıçapı.
- Bağlantılı parametreler: R + M, R + g, R + ρ, M + g, M + ρ, g + ρ çiftlerinden herhangi biri seçilebilir.
- GLB, o anki görünür sahnenin anlık görüntüsüdür (yıldız alanı hariç); parametrik B-Rep STEP/STL/3MF dışa aktarımı henüz yoktur
  (yol haritasında "Sıradaki").
- `localStorage` anahtarları: `orbitcad.savedPlanets.v1`, `orbitcad.currentScenario.v1`, `orbitcad.layers.v1`, `orbitcad.filters.v1`,
  `orbitcad.cameraMode` (eski tasarımdaki `orbit_tool.planets.v1` adı kullanılmadı).
- Preset veya formül kayıtları Python tarafında değişirse: `python3 web/gen_data.py` (ardından `formuller/formul_kayitlari.py` gerekirse).
- Bilinen küçük fark: formül sayfasındaki değişken/varsayım metinleri yalnızca Türkçedir; TR/EN düğmesi formül adlarını değiştirir.
