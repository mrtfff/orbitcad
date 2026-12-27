"""08-formul-referansi-ve-kaynakca.md dosyalarını üretir (TR + EN).

Kaynaklar:
- formuller/formuller.json (formül tablosu Markdown'ları)
- Bu dosyadaki sembol, terim sözlüğü ve toplu kaynakça listeleri
"""
from __future__ import annotations

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORM = os.path.join(ROOT, "formuller")

SYMBOLS = [
    ("$G$", "Evrensel kütleçekim sabiti / gravitational constant", "m³ kg⁻¹ s⁻²"),
    ("$\\mu$", "Standart gravitasyonel parametre $GM$ / gravitational parameter", "m³/s²"),
    ("$R, M$", "Hacim ortalaması yarıçap, kütle / mean radius, mass", "m, kg"),
    ("$R_e, R_p$", "Ekvatoral ve kutupsal yarıçap / equatorial and polar radius", "m"),
    ("$f$", "Basıklık $(R_e-R_p)/R_e$ / flattening", "—"),
    ("$g$", "Gravitasyonel yüzey çekimi $GM/R^2$ / gravitational surface acceleration", "m/s²"),
    ("$\\rho$", "Ortalama yoğunluk / mean density", "kg/m³"),
    ("$\\Omega, \\omega$", "Dönme açısal hızı (veya periapsis argümanı; bağlama dikkat) / rotation rate (or argument of periapsis)", "rad/s"),
    ("$J_2$", "İkinci zonsal harmonik / second zonal harmonic", "—"),
    ("$\\vec r, \\vec v$", "Konum ve hız (inertial) / position and velocity", "m, m/s"),
    ("$r, v$", "Büyüklükler / magnitudes", "m, m/s"),
    ("$\\vec h$", "Özgül açısal momentum $\\vec r\\times\\vec v$ / specific angular momentum", "m²/s"),
    ("$\\varepsilon$", "Özgül mekanik enerji $v^2/2-\\mu/r$ / specific mechanical energy", "J/kg = m²/s²"),
    ("$\\vec e$", "Eksantriklik (LRL) vektörü; $e=|\\vec e|$ / eccentricity vector and scalar", "—"),
    ("$a$", "Yarı büyük eksen (hiperbolde negatif) / semi-major axis", "m"),
    ("$p$", "Yarı-latus rektum $h^2/\\mu=a(1-e^2)$ / semi-latus rectum", "m"),
    ("$r_p, r_a$", "Periapsis ve apoapsis yarıçapları / periapsis and apoapsis radii", "m"),
    ("$T$", "Yörünge periyodu / orbital period", "s"),
    ("$n$", "Ortalama hareket $\\sqrt{\\mu/a^3}$ / mean motion", "rad/s"),
    ("$i, \\Omega, \\omega, \\nu$", "Eğim, düğüm açısı, periapsis argümanı, gerçek anomali / inclination, RAAN, argument of periapsis, true anomaly", "rad (rapor: °)"),
    ("$E, H, D$", "Eksantrik, hiperbolik anomali, Barker değişkeni / eccentric, hyperbolic anomaly, Barker variable", "rad, —"),
    ("$M$", "Ortalama anomali / mean anomaly", "rad"),
    ("$\\gamma$", "Uçuş yolu açısı (yerel yataydan) / flight-path angle", "rad (rapor: °)"),
    ("$A, \\varphi, \\lambda$", "Azimut (kuzeyden doğuya), enlem, boylam / azimuth, latitude, longitude", "rad/°"),
    ("$h$ (küçük)", "Yükseklik / altitude (ayrıca Planck sabiti bağlamı)", "m"),
    ("$r_{\\rm top}$", "Top/nesne yarıçapı / object radius", "m"),
    ("$v_{\\rm esc}, v_c, v_\\infty$", "Kaçış, dairesel, hiperbolik artık hız / escape, circular, hyperbolic excess speed", "m/s"),
    ("$r_{\\rm SOI}, r_H$", "Laplace etki küresi, Hill küresi / Laplace SOI, Hill sphere", "m"),
    ("$\\beta$", "Balistik katsayı $m/(C_DA)$ / ballistic coefficient", "kg/m²"),
    ("$C_D, A$", "Sürükleme katsayısı, kesit alanı / drag coefficient, cross-section", "—, m²"),
    ("$H$ (ölçek)", "Atmosfer ölçek yüksekliği / atmospheric scale height", "m"),
    ("$I_{\\rm sp}, v_e$", "Özgül impuls, egzoz hızı / specific impulse, exhaust velocity", "s, m/s"),
    ("$F, \\dot m$", "İtki, kütle akış hızı / thrust, mass flow rate", "N, kg/s"),
    ("$e_n, \\mu_f$", "Restitüsyon katsayısı, Coulomb sürtünme katsayısı / restitution, friction coefficient", "—"),
    ("$\\delta_\\varepsilon, \\delta_h, \\delta_{h_z}$", "Korunum tanılama sapmaları / conservation diagnostic deviations", "—"),
]

GLOSSARY = [
    ("Yörünge", "Orbit", "Bir cismin kütleçekimi altındaki kapalı veya açık yolu"),
    ("Yörünge elemanları", "Orbital elements", "$a,e,i,\\Omega,\\omega,\\nu$ (veya $M_0$) ile tanımlanan altı parametre"),
    ("Yarı büyük eksen", "Semi-major axis", "Elipsin büyük ekseninin yarısı; enerjiyle $a=-\\mu/(2\\varepsilon)$"),
    ("Basıklık", "Flattening", "$f=(R_e-R_p)/R_e$; oblate gezegenin şişkinlik ölçüsü"),
    ("Dışmerkezlik / eksantriklik", "Eccentricity", "Yörüngenin konik tipini belirleyen $e$"),
    ("Periapsis / apoapsis", "Periapsis / apoapsis", "En yakın / en uzak yörünge noktası (Dünya: perigee/apogee)"),
    ("Gerçek anomali", "True anomaly", "$\\nu$: periapsisten ölçülen açı"),
    ("Eksantrik anomali", "Eccentric anomaly", "$E$: elipsin çevrel çemberindeki açı"),
    ("Hiperbolik anomali", "Hyperbolic anomaly", "$H$: hiperbolde $M_h=e\\sinh H-H$"),
    ("Ortalama anomali", "Mean anomaly", "$M$: zamana doğrusal bağlı anomali; $M=E-e\\sin E$"),
    ("Kaçış hızı", "Escape velocity", "$v_{\\rm esc}=\\sqrt{2\\mu/r}$; enerji eşiği"),
    ("Dairesel hız", "Circular velocity", "$v_c=\\sqrt{\\mu/r}$"),
    ("Hiperbolik artık hız", "Hyperbolic excess velocity", "$v_\\infty=\\sqrt{2\\varepsilon}$; sonsuzdaki hız"),
    ("Etki küresi", "Sphere of influence (SOI)", "Laplace yaklaşımı $r_{\\rm SOI}=a(m/M)^{2/5}$"),
    ("Hill küresi", "Hill sphere", "$r_H=a(m/3M)^{1/3}$; üç-cisim dengesi"),
    ("Çarpışma parametresi", "Impact parameter", "$b=h/v_\\infty$; saçılma geometrisi"),
    ("Sapma açısı", "Deflection angle", "$\\delta=2\\arcsin(1/e)$; hiperbolik saçılma"),
    ("Vis-viva", "Vis-viva equation", "$v^2=\\mu(2/r-1/a)$"),
    ("Uçuş yolu açısı", "Flight-path angle", "$\\gamma$: hızın yerel yatayla açısı"),
    ("Yükselti", "Elevation", "Fırlatma açısı; ufkun üstünde"),
    ("Azimut", "Azimuth", "Kuzeyden saat yönünde yatay fırlatma yönü"),
    ("Yerel ENU çerçevesi", "Local ENU frame", "Doğu–Kuzey–Yukarı yerel dik çerçeve"),
    ("Inertial çerçeve", "Inertial frame", "Dönmeyen, gezegen merkezli referans çerçevesi"),
    ("Dönen çerçeve", "Rotating frame", "Gezegenle birlikte dönen çerçeve; Coriolis ve merkezkaç"),
    ("Merkezkaç ivmesi", "Centrifugal acceleration", "Dönen çerçevede dışa doğru $\\Omega^2 s$"),
    ("Coriolis ivmesi", "Coriolis acceleration", "Dönen çerçevede $-2\\vec\\Omega\\times\\vec v_{\\rm rel}$"),
    ("Jacobi integrali", "Jacobi integral", "Dönen çerçevede enerji benzeri korunum"),
    ("Jeosentrik / jeodezik enlem", "Geocentric / geodetic latitude", "Merkezden ölçülen / yüzey normaliyle ölçülen enlem"),
    ("Jeostasyoner yörünge", "Geostationary orbit", "Dönme periyodu gezegenle aynı, ekvatoral dairesel yörünge"),
    ("Dönme kırılması", "Rotational breakup", "Ekvatoral etkin çekimin sıfır olduğu $\\Omega_{\\max}$"),
    ("Oblate gezegen", "Oblate planet", "Basık elipsoit; kutupları basık, ekvatoru şişkin"),
    ("Zonsal harmonik", "Zonal harmonic", "Eksenel simetrik yerçekimi açılım katsayıları ($J_2,J_4,\\dots$)"),
    ("Presesyon", "Precession", "Düğüm/apsis doğrultusunun yavaş dönmesi (J2)"),
    ("Kritik eğim", "Critical inclination", "$i_c=63.435^\\circ$; J2'de $\\dot\\omega=0$"),
    ("Güneş-senkron yörünge", "Sun-synchronous orbit", "Düğüm presesyonu Güneş'in görünür hareketiyle eşlenen yörünge"),
    ("Yer izi (ground track)", "Ground track", "Yörüngenin dönen gezegen yüzeyindeki izdüşümü"),
    ("Tekrar geçişli yörünge", "Repeat ground-track orbit", "Belirli tur/gün oranında aynı yer izini yineleyen yörünge"),
    ("Atmosferik sürükleme", "Atmospheric drag", "$F_D=\\frac12\\rho C_DA v^2$; harekete zıt"),
    ("Balistik katsayı", "Ballistic coefficient", "$\\beta=m/(C_DA)$"),
    ("Ölçek yüksekliği", "Scale height", "Yoğunluğun $e$ kat azaldığı yükseklik $H$"),
    ("Terminal hız", "Terminal velocity", "Sürükleme = ağırlık olduğunda hız"),
    ("Yörünge bozunması", "Orbital decay", "Sürükleme nedeniyle yarıçapın küçülmesi"),
    ("Yeniden giriş", "Re-entry", "Atmosfere giriş; ısınma ve yavaşlama"),
    ("İmpuls", "Impulse", "Anlık hız değişimi $\\Delta\\vec v$"),
    ("Özgül impuls", "Specific impulse", "$I_{\\rm sp}=v_e/g_0$; yakıt verimliliği"),
    ("Roket denklemi", "Rocket equation", "$\\Delta v=v_e\\ln(m_0/m_1)$"),
    ("Yerçekimi kaybı", "Gravity loss", "İtki sırasında yerçekiminin hız kazancını azaltması"),
    ("Oberth etkisi", "Oberth effect", "Aynı $\\Delta v$'nin yüksek hızda daha çok enerji kazandırması"),
    ("Sürekli itki", "Continuous thrust", "Sonlu süreli sabit itki; kütle azalır"),
    ("Düşük itkili sarmal", "Low-thrust spiral", "Teğetsel düşük itkiyle yavaş yörünge yükseltme"),
    ("Restitüsyon katsayısı", "Coefficient of restitution", "$e_n$: normal hızın yansıma oranı"),
    ("Coulomb sürtünmesi", "Coulomb friction", "Temas yüzeyinde teğetsel impuls sınırı"),
    ("Sekme", "Bounce", "Çarpışma sonrası yüzeyden ayrılma"),
    ("Dinlenme eşiği", "Rest tolerance", "Sekme sonrası durma için normal hız sınırı"),
    ("Sayısal entegrasyon", "Numerical integration", "ODE çözümünün adım adım hesabı"),
    ("RK4", "RK4", "Klasik dördüncü mertebe Runge–Kutta"),
    ("DOP853", "DOP853", "8(5,3) mertebe adaptif Dormand–Prince"),
    ("Semplektik entegratör", "Symplectic integrator", "Hamilton sistemlerde enerjiyi sınırlı salınımla koruyan yöntem"),
    ("Olay tespiti", "Event detection", "Yüzey, enerji sıfırı, SOI gibi köklerin bulunması"),
    ("Tolerans", "Tolerance", "rtol/atol: sayısal hata kabul sınırı"),
    ("Yakınsama", "Convergence", "Adım küçüldükçe hatanın teorik oranda azalması"),
    ("Osculating elemanlar", "Osculating elements", "Bir andaki duruma karşılık gelen iki-cisim elemanları"),
    ("Kütle–yarıçap ilişkisi", "Mass–radius relation", "Kompozisyona göre $M(R)$ veya $R(M)$ bağıntısı"),
    ("Hidrostatik denge", "Hydrostatic equilibrium", "Kendi kütleçekimiyle basınç dengesi; yuvarlaklaşma"),
    ("Roche limiti", "Roche limit", "Gelgit kuvvetinin uyduyu parçaladığı yakınlık sınırı"),
    ("CR3BP", "Circular restricted three-body problem", "Dairesel kısıtlı üç-cisim problemi; Lagrange noktaları"),
    ("Lagrange noktası", "Lagrange point", "Üç-cisim sisteminde dengelenmiş beş nokta"),
    ("Hohmann transferi", "Hohmann transfer", "İki dairesel yörünge arası iki impulsli en verimli transfer"),
    ("Lambert problemi", "Lambert's problem", "Verilen iki konum ve süre için yörünge belirleme"),
    ("Yerçekimi yardımı", "Gravity assist / slingshot", "Gezegen etrafında yakın geçişle hız/enerji değişimi"),
    ("Güneş radyasyon basıncı", "Solar radiation pressure", "Foton momentumuyla oluşan küçük itki (SRP)"),
    ("Yarkovsky etkisi", "Yarkovsky effect", "Küçük cisimlerde anizotropik termal ışıma itkisi"),
]

REFS = [
    ("NIST CODATA 2022 — Newtonian constant of gravitation G", "https://physics.nist.gov/cgi-bin/cuu/Value?bg"),
    ("NIST CODATA — standard acceleration of gravity g_n", "https://physics.nist.gov/cgi-bin/cuu/Value?gn"),
    ("Mohr, Newell, Taylor, Tiesinga — CODATA 2022 (arXiv:2409.03787)", "https://arxiv.org/abs/2409.03787"),
    ("IAU 2015 Resolution B3 — nominal solar and planetary conversion constants (arXiv:1510.07674)", "https://arxiv.org/abs/1510.07674"),
    ("NASA NSSDC — Planetary Fact Sheets", "https://nssdc.gsfc.nasa.gov/planetary/factsheet/"),
    ("JPL Solar System Dynamics", "https://ssd.jpl.nasa.gov/"),
    ("IERS Conventions (2010), Technical Note 36 — Earth rotation, WGS 84, GM and J2", "https://www.iers.org/fileadmin/SharedDocs/Publikationen/EN/IERS/Publications/tn/TechnNote36/tn36.pdf"),
    ("OpenStax — University Physics Volume 1, ch. 13 (Gravitation)", "https://openstax.org/books/university-physics-volume-1/pages/13-1-newtons-law-of-universal-gravitation"),
    ("J. Bovy — Dynamics and Astrophysics of Galaxies, ch. 2", "https://galaxiesbook.org/chapters/I-01.-Gravitation_1-Matter-and-the-gravitational-field.html"),
    ("MIT OCW 16.346 Astrodynamics (lecture notes incl. Barker/Kepler)", "https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/"),
    ("B. Weber — Orbital Mechanics & Astrodynamics (open notes)", "https://orbital-mechanics.space/"),
    ("NASA Science — Orbits and Kepler's Laws", "https://science.nasa.gov/solar-system/orbits-and-keplers-laws/"),
    ("H. D. Curtis — Orbital Mechanics for Engineering Students, 4th ed., Butterworth–Heinemann, 2020", "https://www.educate.elsevier.com/book/details/9780128240250"),
    ("D. A. Vallado — Fundamentals of Astrodynamics and Applications, 4th ed., Microcosm Press, 2013", "https://microcosmpress.com/publishing/fundamentals-of-astrodynamics-and-applications-fourth-edition/"),
    ("R. H. Battin — An Introduction to the Mathematics and Methods of Astrodynamics, AIAA, 1999", "https://doi.org/10.2514/4.861543"),
    ("R. R. Bate, D. D. Mueller, J. E. White — Fundamentals of Astrodynamics, 2nd ed., Dover, 2020", "https://www.google.co.uk/books/edition/Fundamentals_of_Astrodynamics/UEC9DwAAQBAJ"),
    ("J. E. Prussing, B. A. Conway — Orbital Mechanics, 2nd ed., Oxford University Press, 2013", "https://global.oup.com/academic/product/orbital-mechanics-9780199837700"),
    ("C. D. Murray, S. F. Dermott — Solar System Dynamics, Cambridge University Press, 1999", "https://doi.org/10.1017/CBO9780511806817"),
    ("O. Montenbruck, E. Gill — Satellite Orbits: Models, Methods and Applications, Springer, 2000", "https://link.springer.com/book/10.1007/978-3-642-58351-3"),
    ("US Standard Atmosphere 1976 (NOAA/NASA/USAF)", "https://ntrs.nasa.gov/citations/19770009539"),
    ("G. P. Sutton, O. Biblarz — Rocket Propulsion Elements, 9th ed., Wiley, 2016", "https://www.wiley.com/en-us/Rocket+Propulsion+Elements%2C+9th+Edition-p-9781118753651"),
    ("S. Seager et al. — Mass–radius relationships for solid exoplanets, ApJ 669, 1279 (2007)", "https://arxiv.org/abs/0707.2895"),
    ("D. Valencia, R. J. O'Connell, D. D. Sasselov — Radius and structure models of super-Earths, ApJ 665, 1413 (2007)", "https://arxiv.org/abs/astro-ph/0610122"),
    ("J. J. Fortney, M. S. Marley, J. W. Barnes — Planetary radii across five orders of magnitude, ApJ 659, 1661 (2007)", "https://arxiv.org/abs/astro-ph/0701038"),
    ("J. Chen, D. Kipping — Probabilistic forecasting of masses and radii, ApJ 834, 17 (2017)", "https://arxiv.org/abs/1603.08031"),
    ("E. Hairer, C. Lubich, G. Wanner — Geometric Numerical Integration, 2nd ed., Springer, 2006", "https://link.springer.com/book/10.1007/3-540-30666-8"),
    ("E. Hairer, S. P. Nørsett, G. Wanner — Solving Ordinary Differential Equations I, 2nd ed., Springer, 1993", "https://link.springer.com/book/10.1007/978-3-540-78862-1"),
    ("W. H. Press et al. — Numerical Recipes, 3rd ed., Cambridge University Press, 2007", "https://numerical.recipes/"),
    ("SciPy — scipy.integrate.solve_ivp documentation", "https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html"),
    ("I. Newton — Philosophiae Naturalis Principia Mathematica (1687); A Treatise of the System of the World (1728)", "https://archive.org/details/treatiseofsystem00newt"),
    ("NASA — Gravity Recovery and Climate Experiment (GRACE) / EGM gravity models (J2 reference)", "https://www2.csr.utexas.edu/grace/"),
    ("B. Weber — Parabolic Trajectories (Barker equation)", "https://orbital-mechanics.space/time-since-periapsis-and-keplers-equation/parabolic-trajectories/"),
    ("B. Weber — Hyperbolic Trajectories", "https://orbital-mechanics.space/time-since-periapsis-and-keplers-equation/hyperbolic-trajectories/"),
    ("R. Schwarz — Cartesian State Vectors to Keplerian Orbit Elements (Memorandum #2)", "https://downloads.rene-schwarz.com/download/M002-Cartesian_State_Vectors_to_Keplerian_Orbit_Elements.pdf"),
    ("NAIF CSPICE `oscelt_c` — orbital elements from state", "https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/cspice/oscelt_c.html"),
]


def build(lang: str):
    if lang == "tr":
        path_table = os.path.join(FORM, "formul-tablosu-tr.md")
        out_path = os.path.join(ROOT, "dokuman", "tr", "08-formul-referansi-ve-kaynakca.md")
        title = "# 08 — Formül Referansı, Sembol Sözlüğü, Terimler ve Kaynakça"
        intro = (
            "Bu bölüm, aracın kullandığı **114 formülün** makine okunabilir kayıttan (`formuller/formuller.json`) "
            "otomatik üretilen tablosunu, sembol sözlüğünü, TR–EN terim sözlüğünü ve toplu kaynakçayı içerir. "
            "Formül tablosundaki `Kod` sütunu ilgili Python modül/fonksiyonunu gösterir; `ID` alanı bölümlerdeki "
            "atıflarla aynıdır. Tam türetmeler ve her konunun kendi URL'li kaynakçası `arastirma/` altındaki 15 nottadır.\n\n"
            "> Not: Formül tablosu ve `formuller.json`, `formuller/formul_kayitlari.py` çalıştırılarak yeniden üretilir.\n"
        )
        sym_h = "## 8.1 Sembol sözlüğü\n\n| Sembol | Anlam | Birim |\n|---|---|---|"
        form_h = "\n## 8.2 Formül kayıtları (114 formül)\n\n"
        gloss_h = "\n## 8.3 TR–EN terim sözlüğü\n\n| Türkçe | English | Kısa tanım |\n|---|---|---|"
        ref_h = "\n## 8.4 Toplu kaynakça (seçme)\n\n"
        note = "\n> Tam kaynakça her araştırma notunun sonundadır; burada en sık kullanılanlar birleştirilmiştir. Erişim tarihi: 2026-12-27.\n"
    else:
        path_table = os.path.join(FORM, "formul-tablosu-en.md")
        out_path = os.path.join(ROOT, "dokuman", "en", "08-formula-reference-bibliography.md")
        title = "# 08 — Formula Reference, Symbols, Glossary and Bibliography"
        intro = (
            "This chapter contains the **114 formulas** generated from the machine-readable registry (`formuller/formuller.json`), "
            "a symbol list, a TR–EN glossary and a consolidated bibliography. The `Code` column maps each formula to the "
            "Python module/function; `ID` values match the citations in the chapters. Full derivations and per-topic URL "
            "bibliographies are in the 15 research notes under `arastirma/` (Turkish text, international sources).\n\n"
            "> The formula table and `formuller.json` are regenerated by running `formuller/formul_kayitlari.py`.\n"
        )
        sym_h = "## 8.1 Symbols\n\n| Symbol | Meaning | Unit |\n|---|---|---|"
        form_h = "\n## 8.2 Formula registry (114 formulas)\n\n"
        gloss_h = "\n## 8.3 TR–EN glossary\n\n| Turkish | English | Short definition |\n|---|---|---|"
        ref_h = "\n## 8.4 Consolidated bibliography (selected)\n\n"
        note = "\n> Each research note ends with its own complete bibliography; this list merges the most frequently used sources. Access date: 2026-12-27.\n"
    with open(path_table, encoding="utf-8") as f:
        table = f.read()
    # Tablo dosyasındaki başlığı (ilk 2 satır) atla; sadece gövdeyi al
    lines = table.splitlines()
    body_start = 0
    for i, ln in enumerate(lines):
        if ln.startswith("## "):
            body_start = i
            break
    table_body = "\n".join(lines[body_start:])
    out = [title, "", intro, sym_h]
    for s, meaning, unit in SYMBOLS:
        out.append(f"| {s} | {meaning} | {unit} |")
    out.append(form_h)
    out.append(table_body)
    out.append(gloss_h)
    for tr, en, desc in GLOSSARY:
        out.append(f"| {tr} | {en} | {desc} |")
    out.append(ref_h)
    for i, (ref, url) in enumerate(REFS, 1):
        out.append(f"{i}. {ref} — <{url}>")
    out.append(note)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("yazıldı:", out_path, "satır:", len(out))


if __name__ == "__main__":
    build("tr")
    build("en")
