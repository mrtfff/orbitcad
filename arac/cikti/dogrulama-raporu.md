# Doğrulama Raporu / Verification Report

- Tarih / Date: 2026-12-27 (otomatik üretim)
- Sonuç / Result: **19/19 kontrol geçti** (PASS) — 1.52 s
- Araç sürümü / Tool version: orbit_tool 0.1.0

| # | Kontrol | Sonuç | Ölçülen özet |
|---|---|---|---|
| 1 | 01 Dünya temel büyüklükler (GM/R², v_c, v_esc, rho) | ✅ PASS | {"g": 9.820250487063928, "v_c": 7909.792402654085, "v_esc": 11186.135691389076, "rho": 5513.414289732337} |
| 2 | 02 Bağlantılı parametre dönüşümleri (R,M,g,rho) | ✅ PASS | {"max_rel_error": 1.8088616687458753e-15} |
| 3 | 03 Durum vektörü ↔ klasik elemanlar round-trip | ✅ PASS | {"elliptic": 1.5522042910257975e-15, "circular": 2.66092164175851e-16, "hyperbolic": 2.8560558954874676e-15} |
| 4 | 04 Dairesel yörünge: DOP853 vs analitik Kepler (5 tur) | ✅ PASS | {"position_max_diff_m": 7.211486510335334e-05, "velocity_max_diff_m_s": 7.894230773322959e-08, "energy_rel_max_dev": 2.3268521531842875e-12, "h_vec_rel_max_dev": 1.163401493596913e-12, "period_s": 5544.855095983248} |
| 5 | 05 Parabolik ve hiperbolik yörüngede analitik–sayısal uyum + v_∞ | ✅ PASS | {"parabolic": {"pos_max": 1.7566428550584214e-05, "vel_max": 2.5059835642684814e-08, "v_inf_expected": 0.0, "v_inf_measured": 0.004170090540170587, "conic": "parabolic"}, "hyperbolic": {"pos_max": 1.5233285441236428e-... |
| 6 | 06 RK4 4. mertebe yakınsama (hata oranı ≈ 16) | ✅ PASS | {"dt1_s": 36.96570063987195, "err1_m": 3.718928365288717, "dt2_s": 18.482850319935974, "err2_m": 0.21002788126532435, "ratio": 17.70683179244504} |
| 7 | 07 Dönen gezegen: ekvator yüzey hızı, eğim formülü, doğu/batı farkı | ✅ PASS | {"equatorial_surface_speed_m_s": 465.09838681507296, "inclination_deg_for_lat45_east": 45.0, "thresholds": {"latitude_deg": 0, "r0_m": 6378100.0, "v_circular_inertial_m_s": 7905.388648892164, "v_escape_inertial_m_s": ... |
| 8 | 08 Yatay fırlatma: 0.9 v_c (çarpar) → v_c (dairesel) → 1.1 v_c (elips) → v_esc (parabol) → 1.1 v_esc (hiperbol) | ✅ PASS | {"thresholds": {"R_mean_m": 6371000.0, "r0_m": 6771000.0, "v_circular_m_s": 7672.598648385013, "v_min_no_impact_m_s": 7554.931829363375, "v_escape_m_s": 10850.693067191563, "v_circular_km_s": 7.672598648385013, "v_min... |
| 9 | 09 DOP853 20 tur LEO: faz hatası ve enerji/açısal momentum korunumu | ✅ PASS | {"final_phase_error_m": 0.0007286548050343669, "energy_rel_max_dev": 2.997987948555821e-11, "h_vec_rel_max_dev": 1.4989845222536037e-11, "total_time_s": 110897.10191966497} |
| 10 | 10 J2 (oblate Dünya): düğüm presesyonu sayısal vs seküler formül; enerji ve h_z korunumu | ✅ PASS | {"d_raan_numeric_deg": -6.432152186049032, "d_raan_theory_deg": -6.417257377000261, "relative_error": 0.002321055269211119, "energy_rel_max_dev": 3.3282896868116216e-11, "hz_rel_max_dev": 1.6629404890989936e-11, "h_ve... |
| 11 | 11 Etkin yüzey çekimi (Dünya): ekvator ≈ 9.7803, kutup ≈ 9.8322 m/s² | ✅ PASS | {"g_equator_m_s2": 9.780284039269914, "g_pole_m_s2": 9.832069378482709} |
| 12 | 12 Atmosfer sürüklemesi: enerji kaybı ve yavaşlama | ✅ PASS | {"energy_final_no_drag_J_kg": -62509996.06385557, "energy_final_drag_J_kg": -62564621.38370743, "energy_loss_J_kg": 54625.31985185295, "status_drag": "impact", "status_no_drag": "impact", "final_speed_no_drag_m_s": 33... |
| 13 | 13 İmpuls itki: prograde 1000 m/s → yeni apoapsis vis-viva ile uyumlu | ✅ PASS | {"a_new_km": 9373.634816669985, "ra_new_km": 11976.269633338969, "rp_new_km": 6771.000000001, "e_new": 0.27765481241497514} |
| 14 | 14 Sürekli itki (roket): Tsiolkovsky, kütle akışı, yanma sonu | ✅ PASS | {"mass_flow_kg_s": 0.003399054043259761, "burn_time_s": 147.09975, "ideal_delta_v_m_s": 1192.876320728679, "numeric_speed_gain_m_s": 1124.0370338257171, "m_mid": 1.25, "m_end": 1.0} |
| 15 | 15 Sekme: e_n=0.5 → v_n' = -e_n v_n, ardışık sekmeler ve durma | ✅ PASS | {"bounce_count": 9, "status": "rest", "first_bounces": [{"applied": true, "normal": [1.0, 0.0, 0.0], "surface_velocity": [-0.0, 0.0, 0.0], "vn_before": -14.014446871559002, "vn_after": 7.007223435779501, "vt_before": ... |
| 16 | 16 Çıkış tanımları ayrı: enerji eşiği (t=0) ve SOI geçişi (t>0) | ✅ PASS | {"events": {"impact_times_s": [], "impact_time_s": null, "bounces": [], "bounce_count": 0, "energy_zero_time_s": 0.0, "soi_crossing_time_s": 5294.441120890389, "stop_radius_time_s": 11922.496805665245, "end_reason": "... |
| 17 | 17 Hill ve Laplace etki küresi (Dünya) | ✅ PASS | {"hill_m": 1496558533.586585, "hill_km": 1496558.533586585, "laplace_m": 924646795.104645, "laplace_km": 924646.795104645} |
| 18 | 18 Küçük gezengenek: g=(4/3)πGρR; Dünya-g için gereken yoğunluk | ✅ PASS | {"g_1km_rock_m_s2": 0.0007548455465227567, "rho_needed_1m_earth_g": 35077314984.465836, "rho_needed_1000km_earth_g": 35077.31498446583} |
| 19 | 19 'all' yöntemi: DOP853 + RK4 + analitik Kepler karşılaştırması | ✅ PASS | {"rk4_vs_dop853": {"position_max_abs_diff_m": 2.0883414957169752, "velocity_max_abs_diff_m_s": 0.002366415411062058, "final_position_diff_m": 0.00020993201860442323}, "kepler_vs_dop853": {"position_max_abs_diff_m": 0.... |

## Ayrıntılar

### 1. 01 Dünya temel büyüklükler (GM/R², v_c, v_esc, rho)

- Sonuç: **PASS**
- Açıklama: R_mean=6371 km, M=5.9722e24 kg → g≈9.8203 m/s², v_c≈7908.7 m/s, v_esc≈11185.7 m/s, rho≈5513.4 kg/m³
- Ölçülen: `{"g": 9.820250487063928, "v_c": 7909.792402654085, "v_esc": 11186.135691389076, "rho": 5513.414289732337}`

### 2. 02 Bağlantılı parametre dönüşümleri (R,M,g,rho)

- Sonuç: **PASS**
- Açıklama: R+M ↔ R+g ↔ g+rho ↔ M+rho round-trip rel. hata < 1e-12
- Ölçülen: `{"max_rel_error": 1.8088616687458753e-15}`

### 3. 03 Durum vektörü ↔ klasik elemanlar round-trip

- Sonuç: **PASS**
- Açıklama: Eliptik, dairesel ve hiperbolik elemanlarda geri dönüş hatası < 1e-9
- Ölçülen: `{"elliptic": 1.5522042910257975e-15, "circular": 2.66092164175851e-16, "hyperbolic": 2.8560558954874676e-15}`

### 4. 04 Dairesel yörünge: DOP853 vs analitik Kepler (5 tur)

- Sonuç: **PASS**
- Açıklama: 5 tur LEO (400 km) sonunda konum/hız farkı ve enerji korunumu
- Ölçülen: `{"position_max_diff_m": 7.211486510335334e-05, "velocity_max_diff_m_s": 7.894230773322959e-08, "energy_rel_max_dev": 2.3268521531842875e-12, "h_vec_rel_max_dev": 1.163401493596913e-12, "period_s": 5544.855095983248}`

### 5. 05 Parabolik ve hiperbolik yörüngede analitik–sayısal uyum + v_∞

- Sonuç: **PASS**
- Açıklama: Barker ve hiperbolik Kepler çözümü DOP853 ile karşılaştırıldı
- Ölçülen: `{"parabolic": {"pos_max": 1.7566428550584214e-05, "vel_max": 2.5059835642684814e-08, "v_inf_expected": 0.0, "v_inf_measured": 0.004170090540170587, "conic": "parabolic"}, "hyperbolic": {"pos_max": 1.5233285441236428e-05, "vel_max": 1.8933493768742354e-08, "v_inf_expected": 4972.412232313791, "v_inf_measured": 4972.412232315539, "conic": "hyperbolic"}}`

### 6. 06 RK4 4. mertebe yakınsama (hata oranı ≈ 16)

- Sonuç: **PASS**
- Açıklama: Bir tur LEO'da dt ve dt/2 için konum hatası oranı (beklenen 2^4=16)
- Ölçülen: `{"dt1_s": 36.96570063987195, "err1_m": 3.718928365288717, "dt2_s": 18.482850319935974, "err2_m": 0.21002788126532435, "ratio": 17.70683179244504}`

### 7. 07 Dönen gezegen: ekvator yüzey hızı, eğim formülü, doğu/batı farkı

- Sonuç: **PASS**
- Açıklama: u=ΩR_e≈465.1 m/s; cos i = sin A cos φ → i=45°; doğu/batı rel. hız farkı 2u
- Ölçülen: `{"equatorial_surface_speed_m_s": 465.09838681507296, "inclination_deg_for_lat45_east": 45.0, "thresholds": {"latitude_deg": 0, "r0_m": 6378100.0, "v_circular_inertial_m_s": 7905.388648892164, "v_escape_inertial_m_s": 11179.907843093617, "surface_speed_east_m_s": 465.09838681499997, "v_rel_circular_east_m_s": 7440.290262077165, "v_rel_circular_west_m_s": 8370.487035707165, "v_rel_escape_east_m_s": 10714.809456278617, "v_rel_escape_west_m_s": 11645.006229908617, "v_rel_escape_radial_m_s": 11170.229311462153, "v_rel_circular_radial_m_s": 7891.695203225678, "v_min_no_impact_inertial_m_s": 7905.388648892164}}`

### 8. 08 Yatay fırlatma: 0.9 v_c (çarpar) → v_c (dairesel) → 1.1 v_c (elips) → v_esc (parabol) → 1.1 v_esc (hiperbol)

- Sonuç: **PASS**
- Açıklama: Küresel Dünya, 400 km irtifa; sınıflandırma ve yüzeyi sıyırma koşulu
- Ölçülen: `{"thresholds": {"R_mean_m": 6371000.0, "r0_m": 6771000.0, "v_circular_m_s": 7672.598648385013, "v_min_no_impact_m_s": 7554.931829363375, "v_escape_m_s": 10850.693067191563, "v_circular_km_s": 7.672598648385013, "v_min_no_impact_km_s": 7.554931829363375, "v_escape_km_s": 10.850693067191564}, "cases": {"0.9vc": {"v_km_s": 6.905338783546512, "e": 0.18999999999999995, "rp_km": 4608.831932773111, "ra_km": 6771.000000000001, "conic": "elliptic", "clears": false, "energy_MJ_kg": -35.026918161423716}, "1.0vc": {"v_km_s": 7.672598648385013, "e": 0.0, "rp_km": 6770.999999999999, "ra_km": 6770.999999999999, "conic": "circular", "clears": true, "energy_MJ_kg": -29.434385009599765}, "1.1vc": {"v_km_s": 8.439858513223514, "e": 0.2100000000000002, "rp_km": 6770.999999999999, "ra_km": 10370.772151898736, "conic": "elliptic", "clears": true, "energy_MJ_kg": -23.25316415758381}, "1.0vesc": {"v_km_s": 10.850693067191564, "e": 1.0, "rp_km": 6770.999999999999, "ra_km": null, "conic": "parabolic", "clears": true, "energy_MJ_kg": 0.0}, "1.1vesc": {"v_km_s": 11.93576237391072, "e": 1.42, "rp_km": 6771.0, "ra_km": null, "conic": "hyperbolic", "clears": true, "energy_MJ_kg": 12.362441704031907}}}`

### 9. 09 DOP853 20 tur LEO: faz hatası ve enerji/açısal momentum korunumu

- Sonuç: **PASS**
- Açıklama: 20 tur sonunda başlangıç noktasına dönüş hatası (mutlak), rel. enerji ve h sapması
- Ölçülen: `{"final_phase_error_m": 0.0007286548050343669, "energy_rel_max_dev": 2.997987948555821e-11, "h_vec_rel_max_dev": 1.4989845222536037e-11, "total_time_s": 110897.10191966497}`

### 10. 10 J2 (oblate Dünya): düğüm presesyonu sayısal vs seküler formül; enerji ve h_z korunumu

- Sonuç: **PASS**
- Açıklama: i=51.6°, 400 km, 20 tur (yaklaşık 1.2 gün); dΩ/dt = -(3/2) n J2 (Re/p)² cos i
- Ölçülen: `{"d_raan_numeric_deg": -6.432152186049032, "d_raan_theory_deg": -6.417257377000261, "relative_error": 0.002321055269211119, "energy_rel_max_dev": 3.3282896868116216e-11, "hz_rel_max_dev": 1.6629404890989936e-11, "h_vec_rel_max_dev": 0.08792868157281179, "j2_used": 0.00108262668}`

### 11. 11 Etkin yüzey çekimi (Dünya): ekvator ≈ 9.7803, kutup ≈ 9.8322 m/s²

- Sonuç: **PASS**
- Açıklama: J2 + dönme (merkezkaç) ile yüzeyde |g_eff|
- Ölçülen: `{"g_equator_m_s2": 9.780284039269914, "g_pole_m_s2": 9.832069378482709}`

### 12. 12 Atmosfer sürüklemesi: enerji kaybı ve yavaşlama

- Sonuç: **PASS**
- Açıklama: Eğik atış (45°, 300 m/s, 1 km irtifa, futbol topu); sürüklemeli vs sürüklemesiz 100 s
- Ölçülen: `{"energy_final_no_drag_J_kg": -62509996.06385557, "energy_final_drag_J_kg": -62564621.38370743, "energy_loss_J_kg": 54625.31985185295, "status_drag": "impact", "status_no_drag": "impact", "final_speed_no_drag_m_s": 331.1154149271085, "final_speed_drag_m_s": 19.666679909520095}`

### 13. 13 İmpuls itki: prograde 1000 m/s → yeni apoapsis vis-viva ile uyumlu

- Sonuç: **PASS**
- Açıklama: LEO 400 km dairesel yörüngede 1000 m/s prograde impuls; periapsis sabit, apoapsis yükselir
- Ölçülen: `{"a_new_km": 9373.634816669985, "ra_new_km": 11976.269633338969, "rp_new_km": 6771.000000001, "e_new": 0.27765481241497514}`

### 14. 14 Sürekli itki (roket): Tsiolkovsky, kütle akışı, yanma sonu

- Sonuç: **PASS**
- Açıklama: F=10 N, Isp=300 s, yakıt 0.5 kg, kuru kütle 1 kg; mdot≈0.0034 kg/s, tb≈147.1 s, ideal Δv≈1193 m/s
- Ölçülen: `{"mass_flow_kg_s": 0.003399054043259761, "burn_time_s": 147.09975, "ideal_delta_v_m_s": 1192.876320728679, "numeric_speed_gain_m_s": 1124.0370338257171, "m_mid": 1.25, "m_end": 1.0}`

### 15. 15 Sekme: e_n=0.5 → v_n' = -e_n v_n, ardışık sekmeler ve durma

- Sonuç: **PASS**
- Açıklama: 10 m'den serbest düşüş (küresel Dünya, atmosfersiz); sekme sayısı, vn oranı, durma
- Ölçülen: `{"bounce_count": 9, "status": "rest", "first_bounces": [{"applied": true, "normal": [1.0, 0.0, 0.0], "surface_velocity": [-0.0, 0.0, 0.0], "vn_before": -14.014446871559002, "vn_after": 7.007223435779501, "vt_before": 0.0, "vt_after": 0.0, "normal_impulse_per_mass": 21.021670307338503, "friction_impulse_per_mass": 0.0, "relative_speed_before": 14.014446871559002, "relative_speed_after": 7.007223435779501, "relative_energy_loss_per_mass": 73.65177041840622, "time_s": 1.4270996671313618, "index": 0, "r_impact": [6371000.0, 0.0, 0.0], "v_before": [-14.014446871559002, 0.0, 0.0], "v_after": [7.007223435779501, 0.0, 0.0]}, {"applied": true, "normal": [1.0, 0.0, 0.0], "surface_velocity": [-0.0, 0.0, 0.0], "vn_before": -7.0072248371536405, "vn_after": 3.5036124185768207, "vt_before": 0.0, "vt_after": 0.0, "normal_impulse_per_mass": 10.510837255730461, "friction_impulse_per_mass": 0.0, "relative_speed_before": 7.0072248371536405, "relative_speed_after": 3.5036124185768207, "relative_energy_loss_per_mass": 18.412949969408572, "time_s": 2.8541972369751605, "index": 1, "r_impact": [6371000.0, 0.0, 0.0], "v_before": [-7.0072248371536405, 0.0, 0.0], "v_after": [3.5036124185768207, 0.0, 0.0]}, {"applied": true, "normal": [1.0, 0.0, 0.0], "surface_velocity": [-0.0, 0.0, 0.0], "vn_before": -3.5036152213338707, "vn_after": 1.7518076106669356, "vt_before": 0.0, "vt_after": 0.0, "normal_impulse_per_mass": 5.255422832000806, "friction_impulse_per_mass": 0.0, "relative_speed_before": 3.5036152213338707, "relative_speed_after": 1.7518076106669356, "relative_energy_loss_per_mass": 4.603244857185896, "time_s": 3.567746098655902, "index": 2, "r_impact": [6371000.0, 0.0, 0.0], "v_before": [-3.5036152213338707, 0.0, 0.0], "v_after": [1.7518076106669356, 0.0, 0.0]}]}`

### 16. 16 Çıkış tanımları ayrı: enerji eşiği (t=0) ve SOI geçişi (t>0)

- Sonuç: **PASS**
- Açıklama: Hiperbolik fırlatma (1.1 v_esc, 400 km): SOI=4e7 m, durdurma 8e7 m
- Ölçülen: `{"events": {"impact_times_s": [], "impact_time_s": null, "bounces": [], "bounce_count": 0, "energy_zero_time_s": 0.0, "soi_crossing_time_s": 5294.441120890389, "stop_radius_time_s": 11922.496805665245, "end_reason": "stop_radius"}, "escape_definitions": {"energy_threshold": {"definition": "v >= v_esc  <=>  specific_energy >= 0 (Phi(inf)=0)", "reached": true, "time_s": 0.0, "initial_energy_J_kg": 12362441.704040602}, "soi": {"definition": "r >= SOI radius (kullanici/preset tanimli)", "configured_radius_m": 40000000.0, "crossed": true, "time_s": 5294.441120890389}}, "status": "escaped"}`

### 17. 17 Hill ve Laplace etki küresi (Dünya)

- Sonuç: **PASS**
- Açıklama: r_H = a (m/3M)^(1/3) ≈ 1.496e6 km; r_SOI = a (m/M)^(2/5) ≈ 0.925e6 km
- Ölçülen: `{"hill_m": 1496558533.586585, "hill_km": 1496558.533586585, "laplace_m": 924646795.104645, "laplace_km": 924646.795104645}`

### 18. 18 Küçük gezengenek: g=(4/3)πGρR; Dünya-g için gereken yoğunluk

- Sonuç: **PASS**
- Açıklama: R=1 km kaya (ρ=2700): g≈7.55e-4 m/s²; R=1 m'de g⊕ için ρ≈3.51e10 kg/m³ (fiziksel olarak imkânsız); R=1000 km'de ρ≈3.51e4 kg/m³ (osmiyumdan yüksek)
- Ölçülen: `{"g_1km_rock_m_s2": 0.0007548455465227567, "rho_needed_1m_earth_g": 35077314984.465836, "rho_needed_1000km_earth_g": 35077.31498446583}`

### 19. 19 'all' yöntemi: DOP853 + RK4 + analitik Kepler karşılaştırması

- Sonuç: **PASS**
- Açıklama: Bir tur dairesel yörünge; üç yöntem ortak zaman ızgarasında kıyaslanır
- Ölçülen: `{"rk4_vs_dop853": {"position_max_abs_diff_m": 2.0883414957169752, "velocity_max_abs_diff_m_s": 0.002366415411062058, "final_position_diff_m": 0.00020993201860442323}, "kepler_vs_dop853": {"position_max_abs_diff_m": 0.00023408305185205135, "velocity_max_abs_diff_m_s": 2.3297531218342377e-07, "final_position_diff_m": 0.00020542555459940207}, "rk4_vs_kepler": {"position_max_abs_diff_m": 2.088344164076016, "velocity_max_abs_diff_m_s": 0.002366417429731231, "final_position_diff_m": 4.628791951433092e-06}}`
