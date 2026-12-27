# 03 — Fırlatma Geometrisi, Newton'ın Topu, Kaçış ve Etki Küresi

> **Kapsam:** Bir nesnenin gezegen yüzeyinden/yüksekliğinden istenen açı, azimut ve hızla fırlatılması; hızı artırıldığında yörüngenin düşme → elips → daire → elips → parabol → hiperbol olarak değişmesi; "yörüngeden çıkış"ın iki farklı tanımı (enerji eşiği ve SOI). Dönen gezegende yüzey hızı düzeltmesi burada özetlenir, ayrıntı 01/06'dadır.
>
> **İlgili dosyalar:** `arastirma/04-firlatma-newton-topu.md`, `arastirma/05-kacis-hiperbolik-soi.md`; formüller `L01–L09`, `E01–E10`; kod `launch.py`, `analysis.py`, `elements.py`, `kepler.py`, `simulate.py`.

## 3.1 Fırlatma geometrisi ve başlangıç durumu

### 3.1.1 Yerel çerçeve

Küresel gezegen için enlem $\varphi$, boylam $\lambda$ noktasında yerel birim vektörler:

$$\hat u=(\cos\varphi\cos\lambda,\ \cos\varphi\sin\lambda,\ \sin\varphi)\quad(\text{yukarı}),$$
$$\hat e=(-\sin\lambda,\ \cos\lambda,\ 0)\quad(\text{doğu}),\qquad \hat n=(-\sin\varphi\cos\lambda,\ -\sin\varphi\sin\lambda,\ \cos\varphi)\quad(\text{kuzey}).$$

Oblate gezegende $\varphi$ **jeodezik enlem**dir ve $\hat u$ elipsoidin yüzey normalidir; yüzey noktası $\vec r_s=(N\cos\varphi\cos\lambda,\ N\cos\varphi\sin\lambda,\ N(1-e_s^2)\sin\varphi)$, $N=R_e/\sqrt{1-e_s^2\sin^2\varphi}$, $e_s^2=2f-f^2$.

### 3.1.2 Fırlatma parametreleri

- `altitude` $h$: fırlatma platformunun (topun alt noktasının) yüzeyden yüksekliği. Top yarıçapı $r_{\rm top}$ ise merkez yarıçapı $r_0=r_s+h+r_{\rm top}$ (+ olay tespiti için 1 µm ofset).
- `azimuth_deg` $A$: kuzeyden saat yönünde (0 = kuzey, 90 = doğu, 180 = güney, 270 = batı).
- `elevation_deg` $\gamma$: yerel yatayın üstündeki açı (0 = tam yatay, 90 = dik yukarı, negatif = aşağı).
- `speed` $v$: varsayılan `speed_frame="surface"` yüzeye göre hız; `"inertial"` ise inertial çerçevede hız.
- Yön birim vektörü: $\hat d=\cos\gamma(\sin A\,\hat e+\cos A\,\hat n)+\sin\gamma\,\hat u$.

### 3.1.3 Dönen gezegende inertial hız

$$\vec v_{\rm in}=\vec v_{\rm rel}+\vec\Omega\times\vec r_0,\qquad |\vec\Omega\times\vec r_0|=\Omega r_0\cos\varphi\quad(\text{küre; }r_0\text{ yüzeyde ise }u=\Omega R\cos\varphi).$$

Dünya ekvatorunda $u=\Omega R_e=465.101$ m/s. Doğuya fırlatma bu hızı ekler, batıya fırlatma çıkarır. Dönmeyen (static) modelde $\Omega=0$ olduğundan $v_{\rm in}=v_{\rm rel}$.

### 3.1.4 Başlangıç yörünge elemanları

Inertial başlangıç hızı $\vec v_0$ ile:

$$h=r_0v_0\cos\gamma\quad(\text{yerel yataya göre}),\qquad \varepsilon=\frac{v_0^2}{2}-\frac{\mu}{r_0},\qquad e=\sqrt{1+\frac{2\varepsilon h^2}{\mu^2}},\qquad p=\frac{h^2}{\mu}.$$

Yatay bileşenin eğimi belirlemesi (küre, dönme yok / inertial hız):

$$\boxed{\cos i=\sin A\cos\varphi}\qquad(\cos\gamma\ne0).$$

Örnek: enlem 45°, doğuya ($A=90^\circ$) → $i=45^\circ$; kuzeye ($A=0$) → $i=90^\circ$ (kutup yörüngesi); ekvatordan doğuya ($A=90^\circ,\varphi=0$) → $i=0$ (ekvatoral). Dönme hızı eklenince düzlem/eğim değişebilir; kesin değer `launch_state → orbit_elements` zinciriyle hesaplanır.

## 3.2 Yatay fırlatma ve Newton'ın topu

### 3.2.1 Hız arttıkça ne olur?

Tam yatay ($\gamma=0$) fırlatmada $h=r_0v_0$; $x\equiv r_0v_0^2/\mu$:

- $v_0<v_c$: $e=1-x<1$; periapsis $r_p=r_0\,x/(2-x)$ (başlangıç noktası apoapsistir). $r_p<R_{\rm eff}=R+r_{\rm top}$ ise yörünge yüzeyi keser → **çarpma**.
- $v_0=v_c=\sqrt{\mu/r_0}$: $e=0$; $r_p=r_a=r_0$ → **dairesel yörünge** (teorik olarak yüzeyi sıyırır; pratikte dağ/atmosfer gerekir).
- $v_c<v_0<v_{\rm esc}$: $0<e<1$; başlangıç noktası **periapsis** ($r_p=r_0$), apoapsis $r_a=p/(1-e)>r_0$ → **elips**; yüzeyi sıyırmaz.
- $v_0=v_{\rm esc}=\sqrt{2\mu/r_0}$: $e=1$, $\varepsilon=0$ → **parabol** (sınır kaçış).
- $v_0>v_{\rm esc}$: $e>1$, $\varepsilon>0$ → **hiperbol**; $v_\infty=\sqrt{v_0^2-v_{\rm esc}^2}$.

**Yüzeyi sıyırma eşiği (yatay, küre).** $r_p\ge R_{\rm eff}$ koşulundan:

$$\boxed{v_{\min}^2=\frac{2\mu}{r_0}\frac{R_{\rm eff}}{r_0+R_{\rm eff}}},\qquad r_0=R_{\rm eff}+h,\quad R_{\rm eff}=R+r_{\rm top}.$$

- $h=0$ (top nokta, $r_{\rm top}\to0$): $v_{\min}=v_c=\sqrt{\mu/R}$; yüzeyden atılan yatay cisim ya hemen çarpar ya da tam dairesel hızda sıyırır.
- Yüksek irtifada $v_{\min}<v_c$: örn. Dünya 400 km'de $v_{\min}=7.5549$ km/s, $v_c=7.6726$ km/s. Yani 7.6 km/s'lik yatay atış yüzeyi sıyıran eliptik bir yörünge verir, dairesel değil.
- **Eğik fırlatma:** aynı $r_0$ ve $v_0$ için yörüngeye girmenin **en düşük hızı yatay atıştadır** ($\gamma=0$). Genel eğim koşulu ($R_{\rm eff}=R$ için; top yarıçapıyla $R\to R_{\rm eff}$):
$$\cos^2\gamma\ \ge\ \frac{R\left[\,2\mu\left(1-\frac{R}{r_0}\right)+Rv_0^2\,\right]}{r_0^2v_0^2}.$$
Örneğin Dünya 400 km'de dairesel hız 7.6726 km/s iken izinli bant $\gamma\in[-3.39^\circ,+3.39^\circ]$; kaçış hızı 10.851 km/s iken $\gamma\in[-14.03^\circ,+14.03^\circ]$ (parabolik sınırda). $\gamma=90^\circ$ (dik) durumunda $h=0$ → yörünge oluşmaz; $v<v_{\rm esc}$ ise çıkıp düşer, $v>v_{\rm esc}$ ise radyal kaçar. Yüzeyden ($r_0=R_{\rm eff}$) yapılan $v_c$ hızındaki her $\gamma>0$ atış yüzeye çarpar; yüzeyden yörünge sınırına yalnızca tam yatay atış ulaşabilir.

### 3.2.2 Tarihsel bağlam: Newton'ın topu

Newton, *Philosophiae Naturalis Principia Mathematica* (1687) ve *A Treatise of the System of the World* (1728) eserlerinde yüksek bir dağdan yatay olarak atılan bir topu düşünür: hız arttıkça top yere daha uzakta düşer; yeterince hızlıysa Dünya'nın eğriliği yüzünden hiç yere değmez ve yörüngeye girer. Bu düşünce deneyi, "yörünge = sürekli düşme" fikrinin klasik anlatımıdır. (Ayrıntılı tarihsel kaynaklar: araştırma notu 04.)

### 3.2.3 Dünya için sayısal eşikler (ortalama yarıçap $R=6371.0$ km)

| İrtifa $h$ | $v_{\min}$ (sıyırma) | $v_c$ (dairesel) | $v_{\rm esc}$ | Dairesel periyot |
|---|---|---|---|---|
| 0 km | 7.910 km/s | 7.910 km/s | 11.186 km/s | 84.35 dk |
| 100 km | 7.818 km/s | 7.848 km/s | 11.099 km/s | 86.34 dk |
| 400 km | 7.555 km/s | 7.673 km/s | 10.851 km/s | 92.41 dk |
| 20 200 km (GPS yüksekliği) | 2.409 km/s | 3.873 km/s | 5.477 km/s | 718.4 dk (≈11.97 sa) |
| 35 786 km (jeostasyoner irtifa) | 1.576 km/s | 3.075 km/s | 4.349 km/s | 1435.7 dk (≈23.93 sa) |

Not: Jeostasyoner yörünge gerçekte ekvatoral yarıçapla ve Dünya'nın yıldızıl dönüş periyoduyla (23.9345 sa) tanımlanır; tablodaki değer ortalama R ile yaklaşıktır. Dönme hızı eklenince yüzeye göre gerekli hızlar değişir (aşağıda).

### 3.2.4 Diğer gezegenlerde yüzey dairesel/kaçış hızları (ortalama R ile)

| Cisim | $v_c(R)$ | $v_{\rm esc}(R)$ |
|---|---|---|
| Dünya | 7.910 km/s | 11.186 km/s |
| Ay | 1.680 km/s | 2.375 km/s |
| Mars | 3.555 km/s | 5.027 km/s |
| Jüpiter | 42.57 km/s | 60.20 km/s |
| Merkür | 3.01 km/s | 4.25 km/s |
| Satürn | 25.52 km/s | 36.10 km/s |
| Ceres | 0.365 km/s | 0.516 km/s |
| 1 km kaya gezengeneği | 0.00061 km/s | 0.00086 km/s |

(Tam liste `python3 arac/hesapla.py presets` ile alınır; Jüpiter'de NASA'nın 59.5 km/s değeri ekvator yarıçapıyla uyumludur.)

### 3.2.5 Düz dünya yaklaşımı ve sınırı

Küçük hız ve menzillerde ($v\ll v_c$, menzil $\ll R$) düz zemin formülleri geçerlidir:

$$R_{\rm flat}=\frac{v_0^2\sin2\gamma}{g},\qquad h_{\max}=\frac{v_0^2\sin^2\gamma}{2g},\qquad t_{\rm uçuş}=\frac{2v_0\sin\gamma}{g}.$$

Birinci mertebe eğrilik düzeltmesi ($v_0^2\cos^2\gamma\ll gR$): $s\approx R_{\rm flat}\left[1+\frac{v_0^2\cos^2\gamma}{gR}\right]$. Örnek: Dünya'da 45°, 7 km/s için düz formül 4990 km, tam konik/Kepler çözümü 7287 km (%46 fark) verir. $v$ arttıkça Dünya'nın eğriliği ve $g$'nin yükseklikle azalması önem kazanır; $v\sim v_c$'de düz yaklaşım tamamen çöker ($R_{\rm flat}\to\infty$ sanır, oysa yörünge kapanır). Aracımız her zaman küresel/elipsoidal modeli kullanır; düz formüller yalnızca sezgi içindir.

## 3.3 Kaçış: enerji kriteri ve hızlar

### 3.3.1 Kaçış hızı

$$\boxed{v_{\rm esc}(r)=\sqrt{\frac{2\mu}{r}}=\sqrt{2}\,v_c(r)},\qquad v_{\rm esc}(R)=\sqrt{2gR}\quad(\text{küre, yüzey});$$

$v_{\rm esc}(r)$ yalnızca $r$'ye bağlıdır; fırlatma yönünden bağımsızdır (vakumda, yüzeye çarpmadıkça). Enerji kriteri:

$$\varepsilon=\frac{v^2}{2}-\frac{\mu}{r}\ge0\iff v\ge v_{\rm esc}(r).$$

- Yön, **yörünge tipini** belirler: tam radyal ($h=0$) kaçış doğrusaldır; teğetsel bileşen varsa hiperbol oluşur. $v\ge v_{\rm esc}$ iken bile hızlı ama içe dönük bir yörünge önce gezegene yaklaşıp sonra dönebilir; $r_p$ yüzeyin altındaysa çarpar.
- Dönen gezegende enerji kriteri **inertial hıza** uygulanır. Ekvatorda **yatay** fırlatmada inertial hız, yüzey hızı $\vec u$ ile aynı doğrultuda toplanır (doğuya $v_{\rm in}=u+v_{\rm rel}$, batıya $v_{\rm in}=v_{\rm rel}-u$):

$$v_{\rm rel,east}^{\rm yatay}=v_{\rm esc,in}-u,\qquad v_{\rm rel,west}^{\rm yatay}=v_{\rm esc,in}+u,$$

dikey/radyal fırlatmada ise $\vec u$ hıza dik olduğundan $v_{\rm rel}^{\rm radyal}=\sqrt{v_{\rm esc,in}^2-u^2}$. Genel azimut $A$ (kuzeyden doğuya) için $v_{\rm in}^2=v_{\rm rel}^2+u^2+2v_{\rm rel}u\sin A$ olduğundan

$$v_{\rm rel}(A)=\sqrt{v_{\rm esc,in}^2-u^2\cos^2A}-u\sin A.$$

**Uyarı:** Sık tekrarlanan $\sqrt{v_{\rm esc,in}^2-u^2}-u$ ifadesi **yanlıştır**; o ifade yalnızca dikey bileşeni çıkarılmış hız için olurdu. Dünya ekvatorunda $u=465.101$ m/s, $v_{\rm esc,in}=\sqrt{2GM/R_e}=11.1799$ km/s (küresel, J2'siz) → doğuya yatay $10.7148$ km/s, batıya yatay $11.6450$ km/s, dikey $11.1702$ km/s. (Oblate + J2 potansiyeliyle $v_{\rm esc,in}=11.18290$ km/s olur; aynı formüllerle doğuya $10.7178$, batıya $11.6480$ km/s.) Doğu/batı yatay farkı tam $2u=930.202$ m/s'dir; statik $v_{\rm esc}$'e göre doğu kazancı tam $u=465.1$ m/s, batı kaybı tam $u=465.1$ m/s'dir. Aynı şekilde yüzeyde dairesel hız $7.9054$ km/s; yüzeye göre doğuya $7.4403$ km/s, batıya $8.3705$ km/s.

### 3.3.2 Parabolik yörünge (sınır)

$e=1$, $\varepsilon=0$, $a\to\infty$; $p=h^2/\mu$ ve parabolde $r_p=p/2$, dolayısıyla $h=\sqrt{2\mu r_p}$. Barker denklemi (02. bölüm):

$$t-t_p=\frac12\sqrt{\frac{p^3}{\mu}}\left(D+\frac{D^3}{3}\right),\qquad D=\tan\frac{\nu}{2}.$$

Parabolik yörüngede cisim sonsuzda durur ($v_\infty=0$); ulaşma süresi sonsuzdur, ancak pratikte sonlu bir yarıçapta yörüngeden çıkmış sayılır.

### 3.3.3 Hiperbolik yörünge (kaçış fazlası)

$e>1$, $\varepsilon=\mu/(2|a|)>0$, $a<0$:

$$\boxed{v_\infty=\sqrt{2\varepsilon}=\sqrt{v_0^2-v_{\rm esc}^2(r_0)}},\qquad e=\sqrt{1+\frac{2\varepsilon h^2}{\mu^2}},\qquad r_p=\frac{p}{1+e}=\frac{h^2/\mu}{1+e}.$$

- $v_\infty$ (**hyperbolic excess velocity**): sonsuzdaki artık hız. Hızlı fırlatma daha büyük $v_\infty$ verir; $v_0=v_{\rm esc}$'de $v_\infty=0$.
- Asimptot yönü $\nu_\infty=\arccos(-1/e)$; toplam sapma açısı $\delta=2\arcsin(1/e)$.
- Çarpışma parametresi $b=h/v_\infty$; verilen periapsis için $b=\sqrt{r_p^2\left(1+\frac{2\mu}{r_p v_\infty^2}\right)}$, etki kesiti $\sigma=\pi b^2$.

**Örnek (Dünya, $r_p=7000$ km, $e=1.5$):** $a=-14000$ km, $p=17500$ km, $\varepsilon=14.236$ MJ/kg, $v_\infty=5.3359$ km/s, $\delta=83.62^\circ$. Bu, yanından geçen bir cismin ne kadar sapacağını ve hangi hızla uzaklaşacağını verir.

### 3.3.4 Kaçış için gereken hız değişimi (impuls)

Dairesel yörüngeden ($v_c$) teğetsel prograde impuls ile kaçış:

$$\Delta v=(\sqrt2-1)v_c\approx0.4142\,v_c.$$

Dünya 400 km: $v_c=7.6726$ km/s → $\Delta v=3.178$ km/s. Bu, düşük yörüngeden gezegenin etki küresinden çıkmak için kullanılan temel değerdir; gerçekte Ay/Güneş ve Dünya'nın kendi yörüngesi nedeniyle "güneş sisteminden kaçış" için daha fazlası gerekir (bu aracın kapsamı dışı; patched-conic yaklaşımı).

## 3.4 Etki küresi (SOI): Hill ve Laplace

İki-cisim probleminde "gezegenin etki alanı" tanımsızdır; sonsuzda bile çekim sıfıra yaklaşarak sürer. Üçüncü cisim (Güneş/ebeveyn gezegen) varken pratik bir sınır tanımlanır:

$$r_H\approx a\left(\frac{m}{3M}\right)^{1/3}\quad(\text{Hill küresi}),\qquad r_{\rm SOI}\approx a\left(\frac{m}{M}\right)^{2/5}\quad(\text{Laplace etki küresi}),$$

$a$: gezegenin ebeveyn etrafındaki yarı büyük ekseni; $m$ gezegen kütlesi; $M$ ebeveyn kütlesi. Dünya için ($a=1$ AU, $M=M_\odot$): $r_H\approx1.4966\times10^6$ km, $r_{\rm SOI}\approx9.2465\times10^5$ km. Mars: $r_{\rm SOI}\approx5.77\times10^5$ km. Ay (Dünya etrafında): $r_{\rm SOI}\approx6.62\times10^4$ km.

- **Patched-conic**: bir gezegenden kaçışta SOI'ye kadar gezegen merkezli hiperbol, SOI'den sonra ebeveyn merkezli konik kullanılır; iki çözüm SOI'de eşleştirilir. Bizim aracımız SOI'yi yalnızca **raporlama/olay** amacıyla kullanır; kuvvet modeli hâlâ tek gezegen merkezli iki-cisimdir (saf 2-cisim seçimi).
- Yıldızı olmayan "gezengenek" için SOI tanımsızdır; kullanıcı `soi_radius` girmezse yalnızca enerji tanımı kullanılır. İstenirse keyfi bir yarıçap (ör. $100R$) "pratik çıkış" için girilebilir.
- **İki tanım ayrı raporlanır:** enerji eşiği ($\varepsilon\ge0$) ve SOI geçişi ($r\ge r_{\rm SOI}$). Bağlı bir yörünge bile geniş bir elipsle keyfi SOI yarıçapını geçebilir (sonra geri döner); enerjisi pozitif bir cisim ise SOI'ye varmadan önce "kaçmış" (enerji anlamında) sayılır. Bu nedenle aracımız `escape_definitions.energy_threshold` ve `escape_definitions.soi` alanlarını ayrı zamanlarla verir. `status="escaped"` etiketi yalnızca enerji kriteri ($\varepsilon\ge0$) ve çarpışma olmaması durumunda verilir; SOI geçişi tek başına bağlı bir yörüngeyi "escaped" yapmaz (örnek: $v=0.999v_{\rm esc}$ elipsi SOI'yi geçer ama hâlâ bağlıdır; pratikte $v_{\rm esc}$'e çok yakın hızlar bile $r_a\gg r_{\rm SOI}$ üretir).

## 3.5 Yörüngeden çıkışın özeti (nasıl olur?)

1. **Hızı artır (yatay, düşük irtifa):** $v<v_{\min}$ → yüzeye çarpar. $v_{\min}\le v<v_c$ → yüzeyi sıyıran elips (başlangıç apoapsis). $v=v_c$ → dairesel yörünge. $v_c<v<v_{\rm esc}$ → elips (başlangıç periapsis); hız arttıkça apoapsis uzar.
2. **Kaçış eşiği:** $v=v_{\rm esc}(r_0)=\sqrt{2\mu/r_0}$ → parabol; $\varepsilon=0$. Bu andan itibaren cisim (vakumda) geri dönmez; $v_\infty=0$.
3. **Hiperbolik fazlalık:** $v>v_{\rm esc}$ → hiperbol; $v_\infty=\sqrt{v^2-v_{\rm esc}^2}$. Enerji eşiği başlangıçta aşılmıştır; cisim hâlâ gezegen yakınındadır. SOI'yi (tanımlıysa) daha sonra geçer.
4. **Dönme avantajı:** Dünyada ekvatordan doğuya yatay fırlatma 465.1 m/s bedava hız kazandırır; yüzeye göre gerekli kaçış hızı doğuda 10.7148 km/s, batıda 11.6450 km/s'dir (fark 2u = 930.2 m/s).
5. **Basıklık (J2):** oblate gezegende yüzey çekimi kutuplarda daha büyük, ekvatorda daha küçüktür (Dünya: 9.832 vs 9.780 m/s²); kaçış hızı yüzey noktasına ve J2 potansiyeline göre hafifçe değişir. J2 ayrıca yörünge düzlemini yavaşça döndürür (düğüm presesyonu, 01/06).
6. **Atmosfer:** sürükleme enerjiyi azaltır ($\dot\varepsilon<0$); düşük irtifadan kaçış için daha yüksek hız/itki gerekir; üstel atmosferde $\rho$ ile hız kaybı hızla artar. Aracımızda enerji eşiği sürüklemeli senaryoda da anlık $\varepsilon\ge0$ olarak izlenir; sürükleme yüzünden ε tekrar negatife düşebilir.
7. **İtki:** impuls veya sürekli itki enerji ekler; kaçış için gereken ideal $\Delta v$ roket denklemiyle (09) hesaplanır; Oberth etkisi düşük periapsiste itkiyi daha verimli kılar.

## 3.6 Sayısal örnek: 400 km'den yatay fırlatma (Dünya, küre, dönen yok)

`arac/ornekler/02...` ve `03...` senaryoları: $r_0=6771$ km, $v_{\rm esc}=10.8507$ km/s.

| $v_0$ | Sonuç | $e$ | $r_p$ | $r_a$ | Not |
|---|---|---|---|---|---|
| 7.00 km/s | çarpar | 0.1676 | 4826.8 km | > r0 | $v<v_{\min}$; yörünge yüzeyi keser |
| 7.5549 km/s | yüzeyi sıyıran elips | 0.0304 | 6371.0 km | 6771.0 km | $v_{\min}$; $r_p=R$ |
| 7.6726 km/s | dairesel | 0 | 6771 km | 6771 km | $T=92.41$ dk |
| 8.20 km/s | elips | 0.1422 | 6771 km | 9015.9 km | $T=116.32$ dk |
| 10.8507 km/s | parabol | 1 | 6771 km | ∞ | $v_\infty=0$ |
| 11.50 km/s | hiperbol | 1.2465 | 6771 km | ∞ | $v_\infty=\sqrt{11.5^2-10.8507^2}=3.8095$ km/s; SOI 40.000 km'de $t=5888.75$ s |

(`sweep` komutu 120 hız için tam eğriyi `sweep.csv` ve `sweep.png` olarak üretir; bkz. `arac/cikti/ornek-sweep/`.)

## 3.7 Python eşlemesi

| Görev | Fonksiyon / komut |
|---|---|
| Başlangıç durumu | `launch.launch_state(planet, LaunchConfig, ball_radius)` |
| Yatay eşikler | `analysis.horizontal_orbit_thresholds(planet, altitude, ball_radius)` |
| Dönen gezegen doğu/batı | `analysis.surface_launch_thresholds(planet, altitude, latitude_deg, ball_radius)` |
| Yörünge sınıfı | `elements.orbit_elements`, `elements.orbit_clears_surface` |
| Kaçış/SoI | `simulate.SimulationResult.escape_definitions`, `events` |
| Hız taraması | `python3 arac/hesapla.py sweep ...` |
| Doğrulama | `verify.py` kontroller 07, 08, 16, 17 |

## 3.8 Kaynaklar (seçme)

- Isaac Newton, *Philosophiae Naturalis Principia Mathematica* (1687); *A Treatise of the System of the World* (1728) — Newton'ın topu.
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, 2020 — fırlatma, kaçış, hiperbolik yörünge.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, 2013 — SOI, patched conics, launch.
- R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, 2. baskı, 2020.
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, Cambridge University Press, 1999 — Hill/Laplace.
- NASA Planetary Fact Sheets — https://nssdc.gsfc.nasa.gov/planetary/factsheet/
- Ayrıntılı kaynakça: `arastirma/04-firlatma-newton-topu.md`, `arastirma/05-kacis-hiperbolik-soi.md` ve bölüm 08.
