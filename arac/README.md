# orbit-tool — Python hesap ve grafik aracı

Gezegen etrafında fırlatılan bir nesnenin yörüngesini **analitik Kepler**, **DOP853** ve
**RK4** yöntemleriyle hesaplayan; küresel/dönen/basık (J2) gezegen, opsiyonel atmosfer,
impuls veya sürekli itki, opsiyonel sekme, enerji eşiği ve SOI çıkışı tanımlarını
destekleyen komut satırı aracı.

## Kurulum / çalıştırma

Bağımlılıklar: `numpy`, `scipy`, `matplotlib`, `pytest` (bu makinede kurulu).

```bash
cd spor-grafik-animasyon   # depoyu klonladığınız klasör
python3 arac/hesapla.py --help

# preset listesi
python3 arac/hesapla.py presets

# örnek simülasyon
python3 arac/hesapla.py run --config arac/ornekler/01-dunya-400km-dairesel.json

# yatay fırlatma hız taraması
python3 arac/hesapla.py sweep --preset earth --rotation-mode static --altitude-km 400 --n 120

# doğrulama paketi (19 kontrol)
python3 arac/hesapla.py verify

# pytest
python3 -m pytest arac/tests -q
```

Alternatif: `PYTHONPATH=arac python3 -m orbit_tool ...`

## Özellikler

| Özellik | Açıklama |
|---|---|
| Gezegen modeli | `Planet`; R, M, g, rho'dan tam olarak ikisi verilir, diğerleri türetilir (hepsi bağlantılı) |
| Dönme/şekil | `static` (dönen yok, küre), `rotating` (dönen küre), `rotating_oblate` (dönen + basık + J2); ayrıca `oblate_static` test için |
| Yerçekimi | Newton `-mu r/r^3`; oblate modda J2 potansiyeli ve ivmesi (ekvatoral yarıçap referansı) |
| Atmosfer | Opsiyonel üstel atmosfer `rho(h)=rho0 exp(-h/H)`; sürükleme `a_D=-0.5 rho C_D A/m |v_rel| v_rel`; atmosfer gezegenle döner |
| Fırlatma | Açı (elevation), azimut, enlem, boylam, platform yüksekliği, hız (yüzeye göre veya inertial), kütle, top yarıçapı |
| İtki | `impulse` (anlık Δv) veya `constant` (F, Isp, yakıt kütlesi, süre); yön: prograde/retrograde/radial/tangential/fixed |
| Çarpışma/sekme | Küre/oblate yüzeyle çarpışma; opsiyonel sekme: restitüsyon `e_n`, Coulomb sürtünme `mu`; dönen yüzey hızı dahil |
| Çıkış tanımları | (1) enerji eşiği `epsilon >= 0` ⇔ `v >= v_esc`; (2) SOI yarıçapı geçişi; ayrı ayrı raporlanır |
| Çok turlu | Periyot, tur sayısı, periapsis/apoapsis geçiş zamanları; DOP853'te çok turlu entegrasyon |
| Yöntemler | `kepler` (analitik), `dop853` (adaptif), `rk4` (sabit adım), `all` (üçü + karşılaştırma) |
| Tanılama | Enerji ve açısal momentum korunum sapmaları; J2'de enerji ve h_z korunur; sürtünme/itkide enerji değişir |
| Çıktılar | JSON özet, CSV örneklem, PNG grafikler (2B yörünge, 3B, özet paneller), ölçülü teknik SVG (`{prefix}_teknik.svg`), DXF R12 teknik çizim (`{prefix}_teknik.dxf`), Markdown doğrulama raporu |
| Birimler | İç hesap SI; raporlarda R⊕, M⊕, g⊕ katları |

## Kullanım: hazır JSON ile

```bash
python3 arac/hesapla.py run --config arac/ornekler/02-dunya-yatay-firlatma-eliptik.json \
  --outdir arac/cikti/ornek-02 --prefix eliptik
```

JSON şeması (`config_file.py`):
```json
{
  "planet": {"preset": "earth", "rotation_mode": "static",
             "atmosphere": {"enabled": false}},
  "launch": {"altitude": 400000, "latitude_deg": 0, "azimuth_deg": 0,
             "elevation_deg": 0, "speed": 8200, "speed_frame": "inertial"},
  "object": {"name": "top", "mass": 0.43, "radius": 0.11, "drag_coefficient": 0.47},
  "atmosphere_enabled": false,
  "revolutions": 2,
  "method": "all"
}
```

`planet` alternatifleri:
- `{"preset": "earth", "R_m": ..., "M_kg": ...}` → iki bağlantılı parametre ile değiştirme
- `{"preset": "mars", "rotation_period_h": 24.6, "shape": "oblate", "flattening": 0.0059, "j2": 0.00196}`
- `{"name": "Özel", "R_m": 1e6, "rho_kg_m3": 2700, "rotation_mode": "static"}` (preset yoksa iki parametre zorunlu)
- `"soi_radius_m"`, `"hill_radius_ref_m"`

Diğer anahtarlar: `thrust`, `bounce`, `restitution`, `friction`, `use_j2`, `soi_radius_m`,
`duration_s`, `stop_radius_m`, `max_bounces`, `rtol`, `atol_pos_m`, `atol_vel_m_s`, `rk4_dt_s`, `n_samples`.

## Kullanım: bayraklarla

```bash
python3 arac/hesapla.py run --preset earth --rotation-mode static \
  --altitude-km 400 --speed-kms 8.2 --azimuth-deg 0 --elevation-deg 0 \
  --speed-frame inertial --no-atmosphere --revolutions 2 --method all \
  --outdir arac/cikti/hizli --prefix deneme
```

Önemli bayraklar: `--altitude-km --speed-kms --latitude-deg --azimuth-deg --elevation-deg
--mass-kg --ball-radius-m --rotation-mode --rotation-period-h --shape --flattening
--soi-km --stop-radius-km --atmosphere/--no-atmosphere --no-j2 --bounce --restitution
--friction --thrust-mode --delta-v-ms --thrust-N --isp-s --propellant-kg --method`.

## Modüller

| Modül | İş |
|---|---|
| `constants.py` | G, Dünya/IAU sabitleri, birim yardımcıları |
| `planet.py` | `Planet`, `Atmosphere`; bağlantılı R-M-g-rho, şekil, yüzey, çekim, J2, potansiyel, kaçış hızı |
| `launch.py` | `LaunchConfig`, `launch_state`; ENU yerel çerçeve, jeodezik/jeosentrik enlem, dönen yüzey |
| `elements.py` | Durum vektörü ↔ yörünge elemanları, enerji, h, e-vektörü, yüzeyi sıyırma, Hill/Laplace |
| `kepler.py` | Analitik yayılım: eliptik, hiperbolik, parabolik; Kepler/Barker çözücüleri |
| `forces.py` | `ObjectSpec`, `ThrustSpec`, sürükleme, itki, toplam ivme |
| `simulate.py` | `SimulationConfig`, `SimulationResult`, `run_simulation`, DOP853/RK4/Kepler/all, olaylar, sekme |
| `analysis.py` | Yatay fırlatma eşikleri, yüzey hızı düzeltmeleri, durum özeti |
| `presets.py` | Gerçekçi gezegen/uydular + küçük gezengenekler |
| `plots.py` | PNG grafikler |
| `cad_export.py` | Ölçülü teknik SVG çizimi (ölçek çubuğu, P/A işaretleri, 2a ölçüsü, başlık bloğu) + ASCII DXF R12 (`export_dxf`; FreeCAD'de içe aktarımı doğrulandı) |
| `config_file.py` | JSON → `SimulationConfig` |
| `cli.py` | Komut satırı |
| `verify.py` | 19 kontrollük doğrulama paketi + Markdown/JSON rapor |

## Doğrulama

`python3 arac/hesapla.py verify` → `arac/cikti/dogrulama-raporu.md` ve `dogrulama-sonuclari.json`.
Son çalıştırma: **19/19 PASS**. Kapsam: bağlantılı parametreler, eleman round-trip, Kepler–DOP853
karşılaştırması (eliptik/parabolik/hiperbolik), RK4 4. mertebe yakınsama, 20 tur faz hatası,
J2 düğüm presesyonu (sayısal vs seküler formül, rel. hata ≈ %0.23), etkin yüzey çekimi,
atmosfer sürüklemesi, impuls ve roket denklemi, sekme, SOI/enerji çıkış tanımları, Hill/Laplace,
küçük gezengenek fiziği, `all` modu.

pytest: `arac/tests/` altında 26 test (sabitler, bağlantılı parametreler, eleman/Kepler, simülasyon, J2, itki, sekme, SOI/enerji durumu, dönen doğu/batı eşikleri, konfigürasyon, teknik SVG, formül kayıt bütünlüğü).

## Örnekler ve çıktılar

- `arac/ornekler/01..10-*.json` — 10 hazır senaryo
- `arac/cikti/ornek-*/` — çalıştırılmış çıktılar (JSON, CSV, PNG, `*_teknik.svg`, `*_teknik.dxf`)
- `arac/cikti/ornek-sweep/` — hız taraması (`sweep.csv`, `sweep.png`)
- `arac/cikti/dogrulama-raporu.md` — doğrulama raporu

## Teknik çizim / CAD ilk sürümü

Her `run` çalıştırması `{prefix}_teknik.svg` ve `{prefix}_teknik.dxf` üretir: yörünge düzlemi izdüşümü,
gezegen (küre/elipsoit), yörünge, başlangıç/bitiş/çarpışma/SOI işaretleri, periapsis/apoapsis, `2a` ölçüsü,
ölçek çubuğu ve veri bloğu. DXF (R12, metre; ORBIT/PLANET/LABELS/ANNOT katmanları) FreeCAD headless ile
içe aktarılarak doğrulandı (1502 nesne). STEP/STL/3MF dışa aktarımı ve web CAD viewport'u yol haritasındadır
(`tasarim/00-MIMARI.md` §6.4).

## Notlar / sınırlar

- Analitik `kepler` yöntemi yalnızca saf iki-cisim içindir; J2, atmosfer, sürekli itki veya
  sekme varsa `all` modunda analitik karşılaştırma atlanır (uyarı mesajı verilir).
- Sekme modeli topun dönüşünü (spin) içermez; normal impuls + Coulomb sürtünme kullanır.
- Oblate modelde yükseklik radyal yüzeyden ölçülür; fırlatma jeodezik enlem ve yüzey normali
  ile yapılır; çarpışma yüzeyi elipsoidin radyal yönde `r_top` kadar ofsetidir (yaklaşık).
- Atmosfer modeli üstel ve tek katmanlıdır; gerçek US Standard Atmosphere değildir.
- Çok büyük kütle oranları/çok küçük gezengeneklerde sayısal koşullama için `all` yerine
  `dop853` kullanmak ve `rtol/atol` ayarlamak gerekebilir.
