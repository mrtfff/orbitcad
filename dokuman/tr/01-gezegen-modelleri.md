# 01 — Gezegen Modelleri: Gravitasyon, Bağlantılı Parametreler, Dönme ve Basıklık (J2)

> **Kapsam:** Aracın kullandığı üç gezegen modeli ve bunların fiziği:
> **(A) Sabit küre** — dönmeyen, küresel; **(B) Dönen küre** — kendi etrafında döner, şekli küre kalır; **(C) Dönen + basık (oblate) + J2** — ekvatoral şişkinlik ve ikinci zonsal harmonik.
> Her modelde $R, M, g, \rho$ bağlantılıdır; geçişli dönüşümler, potansiyel, yüzey çekimi, dönen çerçeve, yörünge presesyonu ve doğrulama değerleri verilir.
>
> **İlgili dosyalar:** `arastirma/01-gravitasyon-temelleri.md`, `arastirma/06-donen-gezegen-cerceve.md`, `arastirma/07-basiklik-j2.md`; formüller `G01–G12`, `R01–R08`, `O01–O13`; kod `planet.py`, `forces.py`, `simulate.py`.

## 1.1 Gravitation temelleri

### 1.1.1 Newton yasası ve süperpozisyon

Noktasal kütleler için:

$$\vec F_{12}=-G\frac{m_1m_2}{|\vec r_2-\vec r_1|^3}(\vec r_2-\vec r_1),\qquad \vec g(\vec r)=-\sum_i G\frac{m_i}{|\vec r-\vec r_i|^3}(\vec r-\vec r_i).$$

Sürekli bir kütle dağılımı için $\vec g(\vec r)=-G\int\rho(\vec r')\frac{\vec r-\vec r'}{|\vec r-\vec r'|^3}d^3r'$. Alan korunumludur ($\nabla\times\vec g=0$), potansiyel $\Phi$ ile $\vec g=-\nabla\Phi$; Poisson denklemi $\nabla^2\Phi=4\pi G\rho$ (boşlukta $\nabla^2\Phi=0$).

- $G=6.67430(15)\times10^{-11}$ m³ kg⁻¹ s⁻² (CODATA 2022); bağıl belirsizlik $2.2\times10^{-5}$.
- Gezegen dinamiğinde **$\mu=GM$** birincil niceliktir; Dünya için IERS 2010 / WGS 84 en iyi tahmini $GM_\oplus=3.986004418\times10^{14}$ m³/s²'dir (IAU 2015 Resolution B3'ün *nominal* yuvarlanmış değeri $3.986004\times10^{14}$'tür; ikisi karıştırılmamalıdır). $GM$, $G$'nin belirsizliğinden çok daha hassastır. Aracımızda `Planet.mu = G*M`; Dünya presetinde $M=GM_\oplus/G$ alınır.
- Geçerlilik: $v/c\ll1$, $|\Phi|/c^2\ll1$ (Dünya yüzeyinde $6.96\times10^{-10}$); bu araç tamamen Newton limitindedir.

### 1.1.2 Kabuk teoremi (shell theorem)

Küresel simetrik yoğunluk $\rho(r)$ için:

- **Dış nokta ($r\ge R$):** alan, tüm kütlenin merkezde toplandığı nokta kütle gibidir: $\vec g=-\frac{Gm(r)}{r^2}\hat r$, $\Phi(r)=-\frac{Gm(r)}{r}-\int_r^\infty 4\pi G\rho(r')r'\,dr'$ (dışarısı boşsa $\Phi=-GM/r$; $m(r)=M$).
- **İç nokta ($r<R$):** yalnızca $r$ içindeki kütle çeker: $\vec g(r)=-\frac{Gm(r)}{r^2}\hat r$, $m(r)=4\pi\int_0^r\rho(r')r'^2dr'$. Dış kabukların içte alanı sıfırdır; ancak potansiyelleri sabit $-\frac{G\,dm}{r_{\rm kabuk}}$ ekler (potansiyel sıfır değildir!).
- **Düzgün yoğunluk ($\rho$ sabit, $r\le R$):**
$$\vec g(r)=-\frac{4}{3}\pi G\rho\,r=-\frac{GM}{R^3}\vec r,\qquad \Phi(r)=-\frac{GM}{2R^3}(3R^2-r^2),\qquad \Phi(R)=-\frac{GM}{R}.$$
- **İnce kabuk içinde** $\vec g=0$, $\Phi=-GM_{\rm shell}/R_{\rm shell}$ sabit.
- İçeriden kaçış hızı: $v_{\rm esc}^2(r)=-2\Phi(r)$; düzgün kürede $v_{\rm esc}^2(r)=\frac{GM}{R^3}(3R^2-r^2)$, merkezde yüzeydekinin $\sqrt{3/2}\approx1.2247$ katı. (Bu araçta fırlatma yüzeyden veya üstünden yapılır; iç nokta formülü teorik referanstır.)
- **Küre içinde serbest düşme (tünel):** $\ddot r+\omega^2r=0$, $\omega=\sqrt{GM/R^3}=\sqrt{\frac43\pi G\rho}$; tüm akorlar aynı periyoda sahiptir: $T_{\rm shm}=2\pi/\omega=\sqrt{3\pi/(G\rho)}$. Dünya için 84.35 dk (tek yön 42.17 dk).

### 1.1.3 Bağlanma enerjisi

Düzgün yoğunluklu kürenin kendi kütleçekim bağlanma enerjisi, kabuk kabuk toplama yöntemiyle:

$$\boxed{U=-\frac{3GM^2}{5R}},\qquad |U|=\frac{3GM^2}{5R}.$$

Dünya için $2.24\times10^{32}$ J ($\approx37.5$ MJ/kg); gerçek Dünya'nın yoğunluk profiliyle (PREM) daha büyüktür. Küçük cisimlerde bağlanma enerjisi malzeme dayanımına kıyasla zayıftır: 1 km kaya gezengeneğinin $|U|\sim10^{15}$ J mertebesi, fırlatma/çarpma enerjileriyle karşılaştırılabilir.

## 1.2 Bağlantılı parametreler: R, M, g, ρ

| Sembol | Anlam | Birim |
|---|---|---|
| $R$ | hacim ortalaması yarıçap (kürede yarıçap; oblate'te $R=(R_e^2R_p)^{1/3}$) | m |
| $M$ | kütle | kg |
| $g$ | gravitasyonel yüzey çekimi $GM/R^2$ (merkezkaç/J2 hariç) | m/s² |
| $\rho$ | ortalama yoğunluk $M/(\frac43\pi R^3)$ | kg/m³ |

$$g=\frac{GM}{R^2}=\frac43\pi G\rho R,\qquad \rho=\frac{3M}{4\pi R^3},\qquad M=\frac{gR^2}{G}=\frac43\pi\rho R^3.$$

| Verilen ikili | Türetilenler |
|---|---|
| $R,M$ | $g=GM/R^2$, $\rho=3M/(4\pi R^3)$ |
| $R,g$ | $M=gR^2/G$, $\rho=3g/(4\pi GR)$ |
| $R,\rho$ | $M=\frac43\pi\rho R^3$, $g=\frac43\pi G\rho R$ |
| $M,\rho$ | $R=(3M/(4\pi\rho))^{1/3}$, $g=GM/R^2$ |
| $M,g$ | $R=\sqrt{GM/g}$, $\rho=3g/(4\pi GR)$ |
| $g,\rho$ | $R=3g/(4\pi G\rho)$, $M=gR^2/G=9g^3/(16\pi^2G^3\rho^2)$ |

**Dünya sayısal değerleri (araç):** $R=6371.0$ km, $GM=3.986004418\times10^{14}$ m³/s², $M=5.97221967\times10^{24}$ kg, $g=9.82025$ m/s², $\rho=5513.4$ kg/m³, $\omega=7.2921150\times10^{-5}$ rad/s, $R_e=6378.136$ km, $R_p=6356.752$ km, $f=1/298.257223563$, $J_2=1.08262668\times10^{-3}$. Etkin yüzey çekimi (J2 + dönme): ekvator 9.780284, kutup 9.832069 m/s².

**İki farklı "g":** (1) bağlantılı parametre $g=GM/R^2$ (gravitasyonel, küresel, ortalama $R$); (2) yüzeyde ölçülen **etkin** çekim (gravitasyon + J2 + merkezkaç; ekvator/kutup farkı, jeodezik enlemle değişir). Aracımız ikisini ayrı raporlar: `g_gravitational_m_s2` ve `equatorial/polar_effective_gravity_surface_m_s2`. Kullanıcı "yüzey çekimi"ni girdiğinde hangi tanımı kastettiği arayüzde açıkça belirtilmelidir; Python `from_parameters(g=...)` gravitasyonel $g$'yi kullanır.

## 1.3 Model A — Sabit küre (dönmeyen, static)

- Parametreler: $R, M$ (veya iki bağlantılı parametre); $\Omega=0$, $f=0$, $J_2=0$.
- Alan ve potansiyel: $\vec g=-\mu\vec r/r^3$, $\Phi=-\mu/r$.
- Yüzey: $\vec r_s=R\hat r$; yükseklik $h=|\vec r|-R$; normal $\hat r$.
- Dairesel hız $v_c=\sqrt{\mu/r}$; kaçış hızı $v_{\rm esc}=\sqrt{2\mu/r}$; yüzeyde $v_c=\sqrt{gR}$, $v_{\rm esc}=\sqrt{2gR}$.
- Kullanım: en sade referans model; analitik Kepler çözümüyle birebir; "hepsi" doğrulama modu; ders/örnek senaryoları.
- Kod: `rotation_mode="static"` veya `Planet(shape="sphere", omega=0.0)`.

## 1.4 Model B — Dönen küre (şekil küre kalır)

Şekil küre kabul edilir; gezegen sabit $\vec\Omega=\Omega\hat z$ ile döner (Ω işaretli; Venüs/Uranüs gibi retrograd için negatif). Dönme, yüzey hızı, dönen çerçeve ve merkezkaç etkileri getirir; basıklık yoktur.

### 1.4.1 Dönen çerçevede hareket denklemi

Inertial çerçevede hareket $\ddot{\vec r}=-\mu\vec r/r^3$; dönen çerçevede ($\vec r_{\rm rel}=R^T(t)\vec r$):

$$\boxed{\ddot{\vec r}_{\rm rel}=-\frac{\mu}{r^3}\vec r-2\vec\Omega\times\dot{\vec r}_{\rm rel}-\vec\Omega\times(\vec\Omega\times\vec r)},\qquad \vec\Omega=\Omega\hat z.$$

- $-2\vec\Omega\times\vec v_{\rm rel}$: **Coriolis** ivmesi (hareket eden cismi sağa/sola saptırır).
- $-\vec\Omega\times(\vec\Omega\times\vec r)=+\Omega^2(x,y,0)$: **merkezkaç** ivmesi (eksenden dışa).
- Dönen çerçevede enerji benzeri **Jacobi integrali**: $E_{\rm rot}=\frac12|\vec v_{\rm rel}|^2-\frac{\mu}{r}-\frac12\Omega^2s^2$ sabit ($s^2=x^2+y^2$); etkin potansiyel $\Phi_{\rm eff}=-\mu/r-\frac12\Omega^2s^2$. Inertial niceliklerle özdeşlik: $E_{\rm rot}=E_{\rm in}-\Omega h_z$.
- Inertial çerçevede ise $\varepsilon$ ve $\vec h$ ayrı ayrı korunur (dönme bir kuvvet değil, çerçeve dönüşümüdür); küresel potansiyelde Jacobi yeni bağımsız bilgi vermez, ancak sayısal hata denetimi için iyi bir ölçüttür. Aracımızda entegrasyon **inertial çerçevede** yapılır; dönen çerçeve yalnızca analiz/görselleştirme içindir.

### 1.4.2 Yüzey hızı ve etkin çekim

$$u(\varphi)=\Omega R\cos\varphi,\qquad u_{\rm ekvator}=\Omega R\approx465.1\ \mathrm{m/s}\ (\text{Dünya, }R_e),$$

$$g_{\rm eff,radyal}(\varphi)=\frac{\mu}{R^2}-\Omega^2R\cos^2\varphi,\qquad g_{\rm eff,ekvator}=\frac{\mu}{R^2}-\Omega^2R.$$

Dünya'da merkezkaç terimi $\Omega^2R_e=0.03392$ m/s², $g$'nin %0.346'sıdır. Kutuplarda $\cos\varphi=0$ → merkezkaç yok. Model B'de $R=R_{\rm mean}$ alınırsa $g_{\rm eff,ekvator}=9.82025-0.03388=9.78637$ m/s²; $R=R_e$ alınırsa 9.7644 m/s² çıkar. Gerçek ekvator değeri 9.780284 m/s²'ye kalan ~0.016 m/s² katkı basıklıktan (J2) gelir; bu yüzden Model C gereklidir.

### 1.4.3 Dönme sınırları ve jeostasyoner yörünge

$$\Omega_{\max}=\sqrt{\frac{\mu}{R^3}}=\sqrt{\frac{4\pi G\rho}{3}},\qquad T_{\min}=\sqrt{\frac{3\pi}{G\rho}};\qquad r_{\rm geo}=\left(\frac{\mu}{\Omega^2}\right)^{1/3}.$$

Dünya: $T_{\min}=1.406$ sa (84.35 dk) — gerçek dönme 23.93 sa, güvenli; $r_{\rm geo}=42164$ km (irtifa 35,786 km), dönme periyodu 23.9345 sa. Mars'ın areostasyoner yarıçapı ~20,428 km, irtifa ~17,032 km'dir (Mars günü 24.62 sa).

### 1.4.4 Dönen çerçevede gözlemler

- Yüzeyle birlikte dönen bir cisim (masa üstünde duran top) inertial hızı $u=\Omega R\cos\varphi$'dir; bu hız ekvatorda dairesel yörünge hızının ($\sim7.9$ km/s) çok altındadır; serbest bırakılırsa yüzeye düşer (suborbital). Dünya ekvatorunda serbest bırakılan cisim $u=465$ m/s ile doğuya gider; merkezkaç onu hafifçe yükseltir, hava sürtünmesi/yüzey engeller.
- Düşen cisim hafifçe **doğuya** sapar: $\Delta x\approx\frac13\Omega g t^3\cos\varphi=\frac13\Omega\sqrt{8h^3/g}\cos\varphi$ (küçük yükseklik, ilk mertebe; 100 m'den düşüşte Dünya'da ~2 cm). Dikey atılan cisim batıya düşer ($\Delta x\approx\frac43\Omega v_0^3/g^2$ mertebesi). Doğuya hızlı giden cisim Eötvös etkisiyle hafifçe yükselir ($2\Omega v\cos\varphi$ düşey ivme azalması).
- Inertial yörünge dairesel/elips iken dönen çerçevede rozet (episikloid benzeri) görünür; yüzey izi (ground track) her turda batıya/doğuya kayar.
- Fırlatma: yüzeye göre hız $\vec v_{\rm rel}$ verilirse inertial hız $\vec v_{\rm in}=\vec v_{\rm rel}+\vec\Omega\times\vec r_0$; doğuya fırlatma hız kazandırır (03. bölüm).

## 1.5 Model C — Dönen + basık (oblate) + J2

### 1.5.1 Geometri

$$\boxed{f=\frac{R_e-R_p}{R_e}},\qquad e_s=\sqrt{1-\frac{R_p^2}{R_e^2}}=\sqrt{2f-f^2},\qquad \boxed{R=(R_e^2R_p)^{1/3}}=R_e(1-f)^{1/3},$$

$$R_e=R(1-f)^{-1/3},\qquad R_p=R_e(1-f),\qquad r_s(\theta)=\left(\frac{\sin^2\theta}{R_e^2}+\frac{\cos^2\theta}{R_p^2}\right)^{-1/2},$$

burada $\theta$ kutup açısıdır (colatitude; $\cos\theta=z/r$). Yüzey denklemi $\frac{x^2+y^2}{R_e^2}+\frac{z^2}{R_p^2}=1$; dış normal $\hat n\propto(x/R_e^2,\ y/R_e^2,\ z/R_p^2)$. Jeodezik enlem $\varphi$ (yüzey normalinin ekvator düzlemiyle açısı) ile jeosentrik enlem $\varphi'$ farklıdır: $\tan\varphi'=(1-e_s^2)\tan\varphi$ (kutuplarda/ekvatorda eşit).

### 1.5.2 J2 tanımı

$$J_2=\frac{C-A}{MR_e^2};\qquad \text{düzgün yoğunluklu elipsoit: } \boxed{J_2=\frac{R_e^2-R_p^2}{5R_e^2}=\frac{2f-f^2}{5}\approx\frac25f}.$$

Gerçek gezegenlerde yoğunluk merkeze doğru arttığı için $J_2$ ile $f$ ilişkisi bu orandan sapar; Dünya'da $f=0.0033528$, $J_2=1.08262668\times10^{-3}$ ($\approx0.3229f$, düzgün elipsoidin 0.4f'inden küçük). Aracımızda presetlerde ölçülen $J_2$ ve $f$ ayrı verilir; kullanıcı yalnızca $f$ verirse düzgün elipsoit yaklaşımı $J_2=(2f-f^2)/5$ kullanılır.

### 1.5.3 J2 potansiyeli ve ivmesi

Zonsal harmonik açılımı (J2 terimine kadar):

$$\boxed{\Phi(r,\theta)=-\frac{\mu}{r}\left[1-J_2\left(\frac{R_e}{r}\right)^2P_2(\cos\theta)\right]},\qquad P_2(x)=\frac12(3x^2-1).$$

İvme $\vec a=-\nabla\Phi=\vec a_{\rm nokta}+\vec a_{J_2}$:

$$a_r=-\frac{\mu}{r^2}+3\frac{\mu J_2R_e^2}{r^4}P_2(\cos\theta),\qquad a_\theta=3\frac{\mu J_2R_e^2}{r^4}\sin\theta\cos\theta,$$

$$\boxed{\vec a_{J_2}=\frac32\frac{J_2\mu R_e^2}{r^5}\begin{pmatrix}x(5z^2/r^2-1)\\ y(5z^2/r^2-1)\\ z(5z^2/r^2-3)\end{pmatrix}}.$$

Kontrol: ekvatorda ($z=0$) $\vec a_{J_2}$ içe doğru ek $-\frac32J_2\mu R_e^2/r^4$ ekler (şişkinlik ekvatoru daha çok çeker); kutupta ($x=y=0,z=r$) $+\frac{3J_2\mu R_e^2}{r^4}$ dışa doğru (daha az çeker). $\Phi_{J_2}$ statik ve eksenel simetrik olduğundan **enerji $\varepsilon$ ve $h_z$ korunur**, toplam $\vec h$ vektörü korunmaz (yönü döner). Aracımızda `_diagnostics` bunu raporlar (doğrulama 10: $\delta_\varepsilon=3.3\times10^{-11}$, $\delta_{h_z}=1.7\times10^{-11}$, $\delta_h=4.4\%$).

**Oblate yüzeyde etkin çekim (Dünya):**

| Katkı | Ekvator | Kutup |
|---|---|---|
| Nokta-kütle $GM/r^2$ (oblate yüzeyde $r=R_e$ / $R_p$) | 9.798288 | 9.864323 |
| J2 düzeltmesi | +0.015912 | −0.032254 |
| Merkezkaç (yalnız ekvator, $\Omega^2R_e$) | −0.033916 | 0 |
| **Toplam** | **9.780284** | **9.832069** |

"Küre + dönme" modeli ekvatoru 9.764 verir; basıklık düzeltmesi (+0.016 m/s²) dönmenin yarısı kadardır ve göz ardı edilemez. Aracımızın oblate modeli 9.780284 / 9.832069 verir (NASA 9.780 / 9.832).

### 1.5.4 Yörünge üzerindeki seküler etkiler (J2 birinci mertebe)

Ortalama elemanlar için, $n=\sqrt{\mu/a^3}$, $p=a(1-e^2)$:

$$\boxed{\dot\Omega=-\frac32 nJ_2\left(\frac{R_e}{p}\right)^2\cos i},\qquad \boxed{\dot\omega=\frac34 nJ_2\left(\frac{R_e}{p}\right)^2\left(5\cos^2 i-1\right)},\qquad \dot i\approx0.$$

- Kritik eğim: $\cos^2 i_c=1/5\Rightarrow i_c=63.435^\circ$ → $\dot\omega=0$ (apsis çizgisi sabit; "donmuş yörünge" eğilimi).
- Güneş-senkron yörünge: düğüm presesyonu $\dot\Omega=+2\pi/365.2422$ gün⁻¹ olacak şekilde eğim seçilir (retrograd, $i\gtrsim98^\circ$, irtifaya bağlı).
- Dünya 400 km, $i=51.6^\circ$ (ISS benzeri): 20 turda (≈1.2 gün) sayısal $\Delta\Omega=-6.432^\circ$, seküler formül $-6.417^\circ$ → rel. hata %0.23 (doğrulama 10).
- Presesyon oranları $\propto a^{-7/2}$ hızla azalır; alçak yörüngede belirgindir. J2'nin kaçış hızına etkisi oblate potansiyeli nedeniyle küçüktür ama konuma bağlıdır ($v_{\rm esc}=\sqrt{-2\Phi_{J_2}(\vec r)}$; yüzeyde ekvator/kutup farkı J2 + $R_e/R_p$ ile hesaplanır).

**Hidrostatik dönme (Maclaurin elipsoidi, kısa):** düzgün yoğunluklu, kendi kütleçekimiyle dengede dönen homojen sıvı cisim için

$$\frac{\Omega^2}{\pi G\rho}=\frac{2\sqrt{1-e_s^2}}{e_s^3}\left[(3-2e_s^2)\arcsin e_s-3e_s\sqrt{1-e_s^2}\right];$$

küçük $e_s$ için $f\approx\frac54q$, $q=\Omega^2R^3/(GM)$ (Dünya'da $q=0.00346$, $\frac54q=0.00433>f=0.00335$; Dünya tam akışkan değildir). Bu formül oblate modelin fiziksel arka planıdır; aracımızda $f$ ve $J_2$ bağımsız girdilerdir.

### 1.5.5 Oblate modelde fırlatma, yüzey ve kaçış

- Fırlatma noktası jeodezik enlem ve elipsoit normali ile kurulur (`launch.launch_point`): $\vec r_s=(N\cos\varphi\cos\lambda,\ N\cos\varphi\sin\lambda,\ N(1-e_s^2)\sin\varphi)$, $N=R_e/\sqrt{1-e_s^2\sin^2\varphi}$; yukarı yönü $\hat u=(\cos\varphi\cos\lambda,\cos\varphi\sin\lambda,\sin\varphi)$.
- İrtifa platformdan normal yönde ölçülür; top merkezi $\vec r_0=\vec r_s+(h+r_{\rm top})\hat u$ (+1 µm ofset). Çarpışma olayı `clearance = planet.altitude(r) - r_top` radyal yüzey farkıyla bulunur (normal yönlü fırlatmada fark $O(fh)$; küçük).
- Kaçış hızı $v_{\rm esc}(\vec r)=\sqrt{-2\Phi_{J_2}(\vec r)}$; J2 potansiyeli dahil. Dünya oblate modelinde yüzeyde ekvator 11.18290 km/s, kutup 11.19256 km/s (nokta-kütle ortalama değeri 11.1862 km/s'ten sapma +3.0/−6.1 m/s, yani %0.03–0.06); fark `escape_speed_surface_equator_m_s`, `..._pole_m_s` alanlarında raporlanır. 400 km yörüngede J2'nin kaçış hızına etkisi ihmal edilebilir düzeydedir; ancak enerji mutlaka $\Phi_{J_2}$ ile hesaplanmalıdır (yoksa $O(J_2)\sim0.1\%$ yapay enerji kayması görülür).
- J2 kuvveti `forces.total_acceleration` içinde `use_j2` bayrağıyla eklenir; `use_j2=None` ise gezegen oblate ise otomatik açıktır. `rotation_mode="rotating_oblate"` (C), `"rotating_sphere"` (B), `"static"` (A), `"oblate_static"` (dönmeyen ama basık test modeli).

## 1.6 Üç modelin karşılaştırması

| Özellik | A: Sabit küre | B: Dönen küre | C: Dönen + basık + J2 |
|---|---|---|---|
| Şekil | küre $R$ | küre $R$ | elipsoit $R_e,R_p$; $R=(R_e^2R_p)^{1/3}$ |
| Dönme $\Omega$ | 0 | $\ne0$ | $\ne0$ (veya oblate_static'te 0) |
| Çekim | $-\mu\vec r/r^3$ | $-\mu\vec r/r^3$ | $-\mu\vec r/r^3+\vec a_{J_2}$ |
| Potansiyel | $-\mu/r$ | $-\mu/r$ | $-\mu/r[1-J_2(R_e/r)^2P_2(\cos\theta)]$ |
| Yüzey | küre | küre | elipsoit; jeodezik/jeosentrik enlem farkı |
| Yüzey hızı | 0 | $\Omega R\cos\varphi$ | $\Omega\times$elipsoit nokta |
| Etkin $g$ | $GM/R^2$ | $GM/R^2-\Omega^2R\cos^2\varphi$ | J2 + merkezkaç (ekvator/kutup farkı) |
| Korunanlar | $\varepsilon,\vec h$ | $\varepsilon,\vec h$ (inertial) | $\varepsilon,h_z$; $\vec h$ yönü döner |
| Kaçış hızı | $\sqrt{2\mu/r}$ | $\sqrt{2\mu/r}$ (inertial) | $\sqrt{-2\Phi_{J_2}(\vec r)}$ |
| Analitik Kepler | evet | evet (inertial) | hayır (J2 pertürbasyonu; sayısal) |
| Kullanım | temel ders/doğrulama | dönme etkisi, doğu/batı fırlatma | gerçekçi Dünya/Mars/Jüpiter, presesyon |

## 1.7 Doğrulama ve Python eşlemesi

| Kontrol | Ölçülen |
|---|---|
| 01 Dünya temel | $g=9.82025$ m/s², $v_c=7.9098$ km/s, $v_{\rm esc}=11.1862$ km/s, $\rho=5513.4$ kg/m³ |
| 02 Bağlantılı parametreler | maks rel. hata $1.8\times10^{-15}$ |
| 07 Dönen gezegen | $u=465.098$ m/s; $\cos i=\sin A\cos\varphi$; doğu/batı farkı $2u$ |
| 10 J2 presesyonu | sayısal vs seküler rel. hata %0.23; $\varepsilon,h_z$ korunumu |
| 11 Etkin yüzey çekimi | ekvator 9.780284, kutup 9.832069 m/s² |

| Görev | Kod |
|---|---|
| Gezegen kurma (iki parametre) | `Planet.from_parameters(R=..., M=..., g=..., rho=..., shape=..., flattening=..., j2=..., omega=...)` |
| Bağlantılı değiştirme | `planet.with_linked(R=..., g=...)` |
| Yüzey/irtifa/normal | `planet.surface_radius_dir`, `planet.altitude`, `planet.surface_normal` |
| Çekim/potansiyel | `planet.gravity_accel`, `planet.potential`, `planet.effective_gravity` |
| Dönen küre özellikleri | `planet.surface_velocity`, `planet.escape_speed` |
| Mod seçimi | `rotation_mode`: `static` / `rotating` / `rotating_oblate` / `oblate_static`; `SimulationConfig.use_j2` |

```python
from orbit_tool import constants as C
from orbit_tool.planet import Planet
earth = Planet.from_parameters(name="Dünya", R=C.EARTH_MEAN_RADIUS, M=C.EARTH_MASS,
                               omega=C.EARTH_OMEGA, shape="oblate",
                               flattening=C.EARTH_FLATTENING, j2=C.EARTH_J2)
print(earth.summary())
```

## 1.8 Model sınırları

- **Küresel simetri:** Model A/B ve J2'siz kısım küresel simetriye dayanır; düzensiz cisimlerde (asteroit, küçük gezengenek) şekil ve yoğunluk dağılımı sapma yaratır.
- **J2 kesmesi:** Yalnızca $J_2$ terimi tutulur; $J_4$, $J_6$, tesseral harmonikler, üçüncü cisim, gelgit, relativistik düzeltmeler yoktur. Yüksek hassasiyetli uydu yörüngeleri için (ör. SWOT, GRACE) ek harmonikler gerekir.
- **Katı dönüş:** $\Omega$ sabittir, gezegen katıdır; gelgit yavaşlaması, presesyon/nütasyon, mevsimsel kütle taşınımı yoktur.
- **Radyal yükseklik:** Model C'de çarpışma/yüzey olayı radyal yüzey farkıyla (`planet.altitude`) hesaplanır; fırlatma noktası ise jeodezik enlem ve yüzey normali boyunca kurulur. Bu iki tanım yüzeyde birebir örtüşür (clearance = 0); yükseklikte normal ile radyal yön arasındaki açı $O(f)$ olduğundan fark $O(h f^2)$ mertebesindedir: Dünya'da 400 km irtifada 45° enlemde radyal clearance, platform yüksekliğinden yalnızca ~2.1 m fazladır (ekvator/kutuplarda ~0). Arayüzde "irtifa radyal/normal" tanımı belirtilmelidir; araç `config_summary.launch.altitude` ve `initial_state.meta` alanlarında kullanılan tanımı raporlar.
- **"g" tanımı:** Kullanıcı arayüzünde hangi $g$'nin (gravitasyonel $GM/R^2$ veya etkin yüzey) girildiği açık olmalıdır; bu doküman ve Python API gravitasyonel $g$'yi bağlantılı parametre olarak kullanır.

## 1.9 Kaynaklar (seçme)

- NIST CODATA 2022: G — https://physics.nist.gov/cgi-bin/cuu/Value?bg ; g_n — https://physics.nist.gov/cgi-bin/cuu/Value?gn
- NASA Planetary Fact Sheets — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
- IAU 2015 Resolution B3 (nominal constants), arXiv:1510.07674 — https://arxiv.org/abs/1510.07674
- OpenStax University Physics Vol. 1, ch. 13 — https://openstax.org/books/university-physics-volume-1/pages/13-1-newtons-law-of-universal-gravitation
- J. Bovy, *Dynamics and Astrophysics of Galaxies* §2.1–2.4 — https://galaxiesbook.org/chapters/I-01.-Gravitation_1-Matter-and-the-gravitational-field.html
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, 2020 (J2, dönen çerçeve, presesyon).
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, 2013 (J2 seküler oranlar, jeodezi).
- O. Montenbruck, E. Gill, *Satellite Orbits: Models, Methods and Applications*, Springer, 2000.
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, 1999 (Maclaurin, Hill, gelgit).
- Ayrıntılı notlar: `arastirma/01-gravitasyon-temelleri.md`, `arastirma/06-donen-gezegen-cerceve.md`, `arastirma/07-basiklik-j2.md`.
