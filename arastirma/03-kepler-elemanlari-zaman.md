# 03 — Kepler Yasaları, Anomaliler, Yörünge Elemanları ve Zaman Çözümü

**Proje:** Gezegen etrafında yatay/eğik fırlatılan nesnenin yörüngesi
**Alt araştırma:** 03/13
**Erişim tarihi:** 2026-12-27
**Bağlam:** Bu not, `arastirma/02-iki-cisim-yorunge-denkligi.md` içinde kurulan iki-cisim denkleminin, enerji ve açısal momentum bağıntılarının zaman boyutunu ve yörünge elemanları cebrini tamamlar. Sayısal örnekler ve round-trip kontrolleri bu not için 2026-12-27'de Python ile üretildi; kullanılan yerçekimi parametresi Dünya için $\mu=398600.4418\ \mathrm{km^3/s^2}$'dir. Arka plan ve doğrulama için standart ders kitapları: Curtis [14], Vallado [15], Battin [16], Bate–Mueller–White [17], Prussing–Conway [18].

---

## 0. Kısa özet

1. Kepler'in üç yasası, ters-kare merkezî kuvvetli iki-cisim probleminden türetilir: **2. yasa** açısal momentumun korunumudur ($\dot A=h/2$); **1. yasa** odağı çekim merkezinde olan konik kesittir; **3. yasa** $T^2=4\pi^2a^3/\mu$ olarak ortalama hareketle $n=\sqrt{\mu/a^3}$ birleşir.
2. Yörünge altı klasik elemanla tanımlanır: $a,e,i,\Omega,\omega$ ve konumu veren $\nu$ (ya da epoch ortalama anomalisi $M_0$ veya periapsis geçiş zamanı $t_p$). Perifokal çerçeveden atalet çerçevesine geçiş $Q=R_3(\Omega)R_1(i)R_3(\omega)$ dönüşümüdür.
3. Durum vektöründen $(\mathbf r,\mathbf v)$ elemanlara geçiş $\mathbf h=\mathbf r\times\mathbf v$, $\mathbf n=\hat{\mathbf z}\times\mathbf h$ ve $\mathbf e=(\mathbf v\times\mathbf h)/\mu-\mathbf r/r$ vektörleriyle yapılır; açılar `atan2` ile kadran belirsizliği olmadan hesaplanır.
4. Zaman çözümü üç ayrı denklem ailesidir: elips $M=E-e\sin E$, hiperbol $M=e\sinh H-H$, parabol (Barker) $M_p=\tfrac12D+\tfrac16D^3$. Elips ve hiperbol denklemleri kapalı formda çözülemez; Newton/Halley ve iyi bir başlangıç tahmini gerekir. Parabol denklemi Cardano formülüyle kapalı çözülür.
5. Çok turlu yörüngede $M(t)=M_0+n(t-t_0)$; $2\pi$'nin katları ayrılarak her tur aynı Kepler denklemine indirgenir. Periapsis geçişleri $t=t_p+kT$, aynı noktadan geçişler $T$ aralıklıdır; belirli bir irtifa elipslerde tur başına genellikle iki kez, hiperbol/parabolda ise periapsis sonrası yalnızca bir kez geçilir (giriş dalı geçmişte kalır).
6. Yüksek $e$ ($0.99$+) ve $e\to1$ bölgesinde Kepler denklemi kötü koşullanır: $M\to0$ için $E\sim(6M/e)^{1/3}$; çift hassasiyette Newton yinelemesinin hata tabanı $\sim\varepsilon/\sqrt{2(1-e)}$ mertebesindedir. Uygulamada önce $M$ $2\pi$'ye indirgenmeli, kritik bölgede aralık-korumalı Newton veya ikiye bölme kullanılmalıdır.

---

## 1. Semboller

| Sembol | Anlam | Birim / not |
|---|---|---|
| $\mu$ | Yerçekimi parametresi $\mu=G(m_1+m_2)$ | $\mathrm{m^3/s^2}$ (bu notta $\mathrm{km^3/s^2}$) |
| $\mathbf r,\mathbf v$ | Çekim merkezine göre bağıl konum ve hız | km, km/s |
| $r=\lvert\mathbf r\rvert$ | Yarıçap | km |
| $\mathbf h=\mathbf r\times\mathbf v$ | Özgül açısal momentum vektörü | km²/s |
| $h=\lVert\mathbf h\rVert$ | Özgül açısal momentum | km²/s |
| $\varepsilon$ | Özgül mekanik enerji, $\varepsilon=v^2/2-\mu/r$ | km²/s² |
| $p=h^2/\mu$ | Yarı-latus rektum | km |
| $q=r_p$ | Periapsis uzaklığı | km |
| $a$ | Yarı-büyük eksen; hiperbolde **negatif** | km |
| $e$ | Eksantriklik | — |
| $i$ | Eğim | rad (0…π) |
| $\Omega$ | Çıkış düğümünün sağ açıklığı (RAAN) | rad (0…2π) |
| $\omega$ | Periapsis argümanı | rad (0…2π) |
| $\nu$ (veya $f,\theta$) | Gerçek anomali | rad |
| $E$ | Eksantrik anomali (elips) | rad |
| $H$ (bazı kaynaklarda $F$) | Hiperbolik anomali | — |
| $D=\tan(\nu/2)$ | Barker parametresi (parabol) | — |
| $M$ | Ortalama anomali | rad |
| $n=\sqrt{\mu/a^3}$ | Ortalama hareket | rad/s |
| $T=2\pi/n$ | Yörünge periyodu | s |
| $t_p$ | Periapsis geçiş zamanı | s |
| $R_1,R_3$ | x ve z ekseni etrafında dönme matrisleri | — |

---

## 2. Kepler yasaları ve iki-cisim probleminden türetilmeleri

### 2.1 Hareket denklemi

İki cisim, karşılıklı ters-kare çekimle bağlıysa bağıl hareket denklemi

$$
\ddot{\mathbf r}=-\frac{\mu}{r^3}\mathbf r,\qquad \mu=G(m_1+m_2)
$$

olur. Gezegen merkezli bir uydu için $m_2\ll m_1$ ise $\mu\simeq Gm_1$. Bu notta $\mu$ sabit alınır; gezegenin basıklığı, atmosfer ve üçüncü cisim etkileri kapsam dışıdır (bkz. 07, 08).

### 2.2 İkinci yasa: alan hızının sabitliği

Denklemin iki yanını $\mathbf r$ ile vektörel çarparsak

$$
\frac{d\mathbf h}{dt}=\frac{d}{dt}(\mathbf r\times\dot{\mathbf r})
=\mathbf r\times\ddot{\mathbf r}=\mathbf 0
\quad\Longrightarrow\quad \mathbf h=\mathbf r\times\mathbf v=\text{ sabit}.
$$

Düzlem kutupsal koordinatlarda $\mathbf r=r\hat{\mathbf e}_r$ ve
$\mathbf v=\dot r\hat{\mathbf e}_r+r\dot\theta\hat{\mathbf e}_\theta$
yazılırsa $h=r^2\dot\theta$ elde edilir. Burada $\theta$ düzlemde seçilen referans eksenden ölçülen açıdır; referans periapsis yönü seçilirse $\theta=\nu$ olur. Yarıçap vektörünün $dt$ süresinde süpürdüğü alan

$$
dA=\tfrac12 r^2\,d\theta
\quad\Longrightarrow\quad
\dot A=\tfrac12 r^2\dot\theta=\frac{h}{2}=\text{ sabit}.
$$

Bu, **Kepler'in ikinci yasasıdır**: eşit zamanlarda eşit alan. Bu sonuç ters-kare kuvvetten çok daha geneldir; herhangi bir merkezî kuvvet için açısal momentum korunur [2], [4]. İkinci yasanın pratik sonucu, gök cisminin periapsiste hızlı, apoapsiste yavaş hareket etmesidir [1].

### 2.3 Birinci yasa: yörünge denklemi ve odak

Kutupsal hareket denkleminin radyal bileşeni

$$
\ddot r-r\dot\theta^2=-\frac{\mu}{r^2}
$$

ile $h=r^2\dot\theta$ birlikte kullanılır. $u=1/r$ ve $d/dt=(h/r^2)d/d\theta=h u^2 d/d\theta$ dönüşümüyle

$$
\frac{d^2u}{d\theta^2}+u=\frac{\mu}{h^2}
$$

doğrusal denklemi elde edilir [2]. Genel çözüm

$$
u(\theta)=\frac{\mu}{h^2}\left[1+e\cos(\theta-\omega)\right]
$$

olup, $\theta\equiv\nu$ ve $\omega$ keyfî faz sabiti olmak üzere

$$
\boxed{\;r=\frac{p}{1+e\cos\nu},\qquad p=\frac{h^2}{\mu}\;}
$$

konik denklemine döner [2], [3]. Burada $e$ ve $\omega$ integral sabitleridir; $e$'nin vektörel karşılığı

$$
\boxed{\;\mathbf e=\frac{\mathbf v\times\mathbf h}{\mu}-\frac{\mathbf r}{r}
=\frac{(v^2-\mu/r)\mathbf r-(\mathbf r\cdot\mathbf v)\mathbf v}{\mu}\;}
$$

vektörüdür ve periapsis yönünü gösterir [11]. $e<1$ için denklem, odağı orijinde olan bir elipstir: **Kepler'in birinci yasası**. $e=0$ çember, $e=1$ parabol, $e>1$ hiperbol verir. Elipsin yarı-büyük ve yarı-küçük eksenleri

$$
a=\frac{p}{1-e^2},\qquad b=a\sqrt{1-e^2}
$$

ve odak uzaklığı $ae$'dir. $r$'nin uç değerleri

$$
r_p=a(1-e),\qquad r_a=a(1+e),\qquad
a=\frac{r_p+r_a}{2},\qquad e=\frac{r_a-r_p}{r_a+r_p}.
$$

Enerji cinsinden

$$
\varepsilon=\frac{v^2}{2}-\frac{\mu}{r}=-\frac{\mu}{2a}
\quad\Longleftrightarrow\quad
a=-\frac{\mu}{2\varepsilon},
\qquad
e=\sqrt{1+\frac{2\varepsilon h^2}{\mu^2}}.
$$

Bu nedenle $e<1\Leftrightarrow\varepsilon<0$, $e=1\Leftrightarrow\varepsilon=0$, $e>1\Leftrightarrow\varepsilon>0$ olur [10], [11].

### 2.4 Üçüncü yasa: periyot ve $T^2\propto a^3$

Elipsin alanı $A=\pi ab$'dir. İkinci yasa gereği alan sabit hızla $\dot A=h/2$ ile süpürülür; tam bir turda

$$
T=\frac{A}{\dot A}=\frac{2\pi ab}{h}.
$$

$b=a\sqrt{1-e^2}$ ve $h=\sqrt{\mu p}=\sqrt{\mu a(1-e^2)}$ yerine konursa

$$
T=\frac{2\pi a^2\sqrt{1-e^2}}{\sqrt{\mu a(1-e^2)}}
=2\pi\sqrt{\frac{a^3}{\mu}},
\qquad
\boxed{\;T^2=\frac{4\pi^2}{\mu}a^3\;}
$$

elde edilir [2], [3], [4]. Bu **Kepler'in üçüncü yasasıdır**; sabiti $\mu$'dür ve iki cisimli bağıl harekette $\mu=G(m_1+m_2)$ alınır. Ortalama hareket

$$
\boxed{\;n=\frac{2\pi}{T}=\sqrt{\frac{\mu}{a^3}}\;}
$$

olur. Hiperbolde periyot yoktur; $a<0$ olduğundan zaman ölçeği $\sqrt{|a|^3/\mu}$ ile tanımlanır. Parabolde $a=\infty$ olduğundan bu ölçek kullanılmaz; $p$ veya $q$ üzerinden gidilir [8].

### 2.5 Konik türleri, enerji ve eleman özeti

| Durum | $e$ | $\varepsilon$ | $a$ | $p$ | $r_p$ | Zaman ölçeği |
|---|---|---|---|---|---|---|
| Çember | $0$ | $<0$ | $>0$ | $a$ | $a$ | $T=2\pi\sqrt{a^3/\mu}$ |
| Elips | $0<e<1$ | $<0$ | $>0$ | $a(1-e^2)$ | $a(1-e)$ | $T=2\pi\sqrt{a^3/\mu}$ |
| Parabol | $1$ | $0$ | $\infty$ | $h^2/\mu=2q$ | $q=p/2$ | $\tfrac12\sqrt{p^3/\mu}$ ölçeği |
| Hiperbol | $e>1$ | $>0$ | $<0$ | $\lvert a\rvert(e^2-1)$ | $\lvert a\rvert(e-1)$ | $\sqrt{\lvert a\rvert^3/\mu}$ ölçeği |

---

## 3. Yörünge elemanları

### 3.1 Altı klasik eleman

Bir iki-cisim yörüngesi 6 bağımsız sayıyla belirlenir. Klasik (Keplerian) küme:

| Eleman | Anlamı | Aralık | Tanımsız olduğu durum |
|---|---|---|---|
| $a$ | Boyut (yarı-büyük eksen); hiperbolde negatif | — | Hiçbir zaman (parabolde $\infty$) |
| $e$ | Şekil (eksantriklik) | $[0,\infty)$ | Hiçbir zaman |
| $i$ | Yörünge düzleminin eğimi, $\cos i=h_z/h$ | $[0,\pi]$ | Hiçbir zaman |
| $\Omega$ | Çıkış düğümünün sağ açıklığı (RAAN), $\hat{\mathbf x}$'ten düğüme | $[0,2\pi)$ | $i=0$ veya $\pi$ (ekvatoral) |
| $\omega$ | Periapsis argümanı, düğümden periapsise | $[0,2\pi)$ | $e=0$ veya ekvatoral |
| $\nu$ | Gerçek anomali, periapsisten cisme | $[0,2\pi)$ | $e=0$ (dairesel) |
| $M_0$ | Epoch $t_0$'daki ortalama anomali | $\mathbb R$ (mod $2\pi$) | Alternatif: $t_p$ veya $\nu_0$ |

Kaynaklar: [13], [23], [11]. Elemanlardan biri olan $\nu$ zamanla değişir; iki-cisim yaklaşımında diğer beş eleman sabittir. $M_0$ ile $t_p$ arasında

$$
M_0=n(t_0-t_p)\pmod{2\pi},
\qquad
t_p=t_0-\frac{M_0}{n}
$$

bağıntısı vardır. Böylece altıncı eleman $\nu$ (epoch), $M_0$ veya $t_p$ olarak saklanabilir [6], [13], [22], [24].

### 3.2 Perifokal çerçeve

Perifokal çerçevenin birim vektörleri

$$
\hat{\mathbf p}=\frac{\mathbf e}{e}\ \ (\text{periapsis yönü}),\qquad
\hat{\mathbf w}=\frac{\mathbf h}{h}\ \ (\text{yörünge normali}),\qquad
\hat{\mathbf q}=\hat{\mathbf w}\times\hat{\mathbf p}
$$

şeklindedir; $\hat{\mathbf p},\hat{\mathbf q},\hat{\mathbf w}$ sağ-el sistemi kurar [10]. Bu çerçevede yörünge $z=0$ düzlemindedir ve

$$
\mathbf r_{pf}=\frac{p}{1+e\cos\nu}
\begin{pmatrix}\cos\nu\\ \sin\nu\\ 0\end{pmatrix},
\qquad
\mathbf v_{pf}=\sqrt{\frac{\mu}{p}}
\begin{pmatrix}-\sin\nu\\ e+\cos\nu\\ 0\end{pmatrix}.
$$

$\nu$ yerine eksantrik anomaliyle yazılırsa (elips)

$$
x_{pf}=a(\cos E-e),\qquad
y_{pf}=a\sqrt{1-e^2}\sin E,\qquad
r=a(1-e\cos E)
$$

olur; elipsin merkezi perifokal çerçevede $(-ae,0)$ noktasındadır, odak orijindedir [5]. Hiperbolde ($a<0$)

$$
x_{pf}=a(\cosh H-e),\qquad
y_{pf}=-a\sqrt{e^2-1}\sinh H,\qquad
r=a(1-e\cosh H)=|a|(e\cosh H-1)
$$

yazılır. Burada $y_{pf}$'nin pozitif kalması için eksi işareti kritiktir ($a<0$ olduğuna dikkat).

### 3.3 Üç boyutlu dönüşüm: $R_3(\Omega)R_1(i)R_3(\omega)$

Perifokal çerçeveden atalet çerçevesine geçiş üç ardışık dönüştür:

1. $\hat{\mathbf w}$ etrafında $\omega$ kadar: $\hat{\mathbf p}$ düğüm çizgisine gelir.
2. Düğüm çizgisi (yeni $\hat{\mathbf x}$) etrafında $i$ kadar: yörünge düzlemi referans düzlemiyle çakışacak biçimde eğilir; $\hat{\mathbf w}$ ekseni $\hat{\mathbf z}$ ile hizalanır.
3. $\hat{\mathbf z}$ etrafında $\Omega$ kadar: düğüm çizgisi doğru sağ açıklığa taşınır.

Aktif dönüş matrisleriyle

$$
R_3(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta&0\\ \sin\theta&\cos\theta&0\\ 0&0&1\end{pmatrix},
\qquad
R_1(\theta)=\begin{pmatrix}1&0&0\\ 0&\cos\theta&-\sin\theta\\ 0&\sin\theta&\cos\theta\end{pmatrix}
$$

ve

$$
\boxed{\;\mathbf r_I=Q\,\mathbf r_{pf},\quad \mathbf v_I=Q\,\mathbf v_{pf},
\quad Q=R_3(\Omega)\,R_1(i)\,R_3(\omega)\;}
$$

olur. Açık matris:

$$
Q=\begin{pmatrix}
c_\Omega c_\omega-s_\Omega s_\omega c_i & -c_\Omega s_\omega-s_\Omega c_\omega c_i & s_\Omega s_i\\
s_\Omega c_\omega+c_\Omega s_\omega c_i & -s_\Omega s_\omega+c_\Omega c_\omega c_i & -c_\Omega s_i\\
s_\omega s_i & c_\omega s_i & c_i
\end{pmatrix},
$$

burada $c_\theta=\cos\theta$, $s_\theta=\sin\theta$. Üçüncü sütun $\hat{\mathbf w}=\mathbf h/h$'nin atalet bileşenleridir; iyi bir kod testidir. $Q$ ortogonaldır ($Q^TQ=I$, $\det Q=1$); ters dönüşüm

$$
Q^{-1}=Q^T=R_3(-\omega)\,R_1(-i)\,R_3(-\Omega).
$$

**İşaret uyarısı:** Bazı kaynaklar *pasif* (eksen döndüren) matrislerle çalışır: [14] atalet→perifokal dönüşümü $[Q]_{X\bar x}=R_3(\omega)R_1(i)R_3(\Omega)$ diye yazar; [33] ise perifokal→atalet için $Q=R_3(-\Omega)R_1(-i)R_3(-\omega)$ verir. Bunlar yukarıdaki aktif $Q$'nun transpozudur/eşdeğeridir ve aynı fiziksel sonucu verir. Bir kod yazılırken tek bir konvansiyonda kalınmalı ve test edilmelidir [13], [33], [34]. Bu notta $\mathbf r_I=Q\mathbf r_{pf}$ konvansiyonu kullanıldı ve §8'de sayısal olarak doğrulandı.

### 3.4 Elemanlardan başlangıç durumuna (ters yön) — Algorithm A

Girdi: $a$ (veya $p$), $e$, $i$, $\Omega$, $\omega$, epoch $t_0$'da $\nu_0$ veya $M_0$/ $t_p$. Çıktı: $\mathbf r(t),\mathbf v(t)$.

1. $p=a(1-e^2)$; sayısal olarak daha güvenli tercih $p=h^2/\mu$ veya verilmişse $p$.
2. Epoch'ta $\nu_0$ verilmişse elips için
   $$
   E_0=2\operatorname{atan2}\!\left(\sqrt{1-e}\,\sin\frac{\nu_0}{2},\ \sqrt{1+e}\,\cos\frac{\nu_0}{2}\right),
   \qquad M_0=E_0-e\sin E_0.
   $$
   Hiperbol için
   $$
   H_0=2\operatorname{atanh}\!\left(\sqrt{\frac{e-1}{e+1}}\tan\frac{\nu_0}{2}\right),
   \qquad M_{h0}=e\sinh H_0-H_0.
   $$
3. $M(t)=M_0+n(t-t_0)$ (elips) veya $M_h(t)=M_{h0}+n_h(t-t_0)$ (hiperbol); $n=\sqrt{\mu/a^3}$, $n_h=\sqrt{\mu/|a|^3}$.
4. Kepler denklemini çözüp $E(t)$ (veya $H(t)$) bul; $\nu(t)$'yi
   $$
   \tan\frac{\nu}{2}=\sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2}
   \quad\text{(elips)},\qquad
   \tan\frac{\nu}{2}=\sqrt{\frac{e+1}{e-1}}\tanh\frac{H}{2}
   \quad\text{(hiperbol)}
   $$
   ile hesapla (kadran için `atan2` kullan).
5. $\mathbf r_{pf},\mathbf v_{pf}$'yi §3.2'deki formüllerle kur.
6. $\mathbf r_I=Q\mathbf r_{pf}$, $\mathbf v_I=Q\mathbf v_{pf}$ (işaret konvansiyonu §3.3'teki gibi; [30] pasif gösterimi kullanır).

Elips için doğrudan $M_0$ verilmişse 2. adım atlanır. Periapsis geçiş zamanı $t_p$ verilmişse $M=n(t-t_p)$, $M_0=-n(t_p-t_0)$ alınır.

### 3.5 Durum vektöründen elemanlara — Algorithm B

Girdi: $t_0$'da $\mathbf r,\mathbf v$ ve $\mu$. Çıktı: $a,e,i,\Omega,\omega,\nu$ (ve $M_0,t_p$).

1. Büyüklükler: $r=|\mathbf r|$, $v=|\mathbf v|$, $v_r=\mathbf v\cdot\mathbf r/r$.
2. Açısal momentum: $\mathbf h=\mathbf r\times\mathbf v$, $h=|\mathbf h|$.
3. Düğüm vektörü:
   $$
   \boxed{\;\mathbf n=\hat{\mathbf z}\times\mathbf h=(-h_y,\ h_x,\ 0)\;}
   $$
   (çıkış düğümüne doğru; $n=|\mathbf n|$).
4. Eksantriklik vektörü:
   $$
   \mathbf e=\frac{\mathbf v\times\mathbf h}{\mu}-\frac{\mathbf r}{r}
   =\frac{(v^2-\mu/r)\mathbf r-r v_r\mathbf v}{\mu},\qquad e=|\mathbf e|.
   $$
5. Enerji ve yarı-büyük eksen: $\varepsilon=v^2/2-\mu/r$, $a=-\mu/(2\varepsilon)$ ($e\ne1$; parabolde $a=\infty$). Yarı-latus: $p=h^2/\mu$.
6. Eğim:
   $$
   \boxed{\;i=\arccos\frac{h_z}{h}\in[0,\pi]\;}
   $$
   (kadran belirsizliği yok).
7. RAAN:
   $$
   \Omega=\operatorname{atan2}(n_y,n_x)\pmod{2\pi},
   $$
   ya da $\arccos(n_x/n)$ ve $n_y<0$ ise $2\pi-\Omega$ [11].
8. Periapsis argümanı: $\hat{\mathbf h}=\mathbf h/h$ olmak üzere
   $$
   \boxed{\;\omega=\operatorname{atan2}\!\left((\mathbf n\times\mathbf e)\cdot\hat{\mathbf h},\ \mathbf n\cdot\mathbf e\right)\pmod{2\pi}\;}
   $$
   (klasik kaynaklarda $\arccos[(\mathbf n\cdot\mathbf e)/(ne)]$ ve $e_z<0$ ise $2\pi-\omega$ [11], [29]).
9. Gerçek anomali:
   $$
   \boxed{\;\nu=\operatorname{atan2}\!\left((\mathbf e\times\mathbf r)\cdot\hat{\mathbf h},\ \mathbf e\cdot\mathbf r\right)\pmod{2\pi}\;}
   $$
   (klasikte $\arccos[(\mathbf e\cdot\mathbf r)/(er)]$ ve $\mathbf r\cdot\mathbf v<0$ ise $2\pi-\nu$ [11], [32]).
10. Ortalama anomali: elips için $E$'yi §3.4'teki yarım-açı formülüyle $\nu$'den bul, $M_0=E-e\sin E$; $t_p=t_0-M_0/n$. Hiperbol için $H_0$ ve $M_{h0}=e\sinh H_0-H_0$. Parabol için $D=\tan(\nu/2)$, $M_{p0}=\tfrac12D+\tfrac16D^3$ ve $t_p=t_0-M_{p0}h^3/\mu^2$ (bkz. §4.4).

Alternatif e hesabı: $e=\sqrt{1+2\varepsilon h^2/\mu^2}$; $e\to1$ yakınında vektörel $\mathbf e$ genellikle daha kararlıdır. $a$ hesabında $\varepsilon\approx0$ ise $a=\infty$ kabul edilip $p$ ile çalışılmalıdır. $e$ çok küçükse $\mathbf e$'nin yönü gürültülü olur; §3.6'daki yedek tanımlar kullanılır.

### 3.6 Tekil durumlar ve alternatif elemanlar

**Dairesel ($e\approx0$):** Periapsis yönü yoktur; $\omega$ ve $\nu$ tanımsızdır. Yerine düğümden ölçülen **enlem argümanı**

$$
u=\omega+\nu
$$

kullanılır; $e=0$ limitinde $\omega=0$ seçilip $\nu$ düğümden ölçülür [33].

**Ekvatoral ($i\approx0$ veya $i\approx\pi$):** Düğüm çizgisi yoktur; $\Omega$ tanımsızdır. Yerine $\hat{\mathbf x}$'ten ölçülen **periapsis boylamı**

$$
\varpi=\Omega+\omega
$$

kullanılır. Hem dairesel hem ekvatoral ise tek anlamlı açı **gerçek boylam**

$$
\lambda_{\text{true}}=\Omega+\omega+\nu
$$

olur [33].

**Kod pratiği:** $e<10^{-10}$ (veya seçilen tolerans) ise dairesel; $n<10^{-10}h$ ise ekvatoral kabul edilir; hangi yedek açının kullanıldığı dokümante edilir [33]. Bu eşikler fiziksel değil sayısal konvansiyonlardır; yörünge yine iyi tanımlıdır, yalnızca eleman parametrizasyonu tekildir.

**Equinoctial elemanlar:** Broucke ve Cefola'nın [19] önerdiği küme, $e=0$ ve $i=0$ (ve 90°) tekil noktalarını kaldırır. Bir modern "modified equinoctial" (MEE) tanımı [20]:

$$
p=a(1-e^2),\quad
f=e\cos(\omega+\Omega),\quad
g=e\sin(\omega+\Omega),\quad
h=\tan\frac{i}{2}\cos\Omega,\quad
k=\tan\frac{i}{2}\sin\Omega,\quad
L=\Omega+\omega+\nu,
$$

ve Kepler denklemi eksantrik boylam $F=E+\omega+\Omega$ cinsinden

$$
\lambda=F+g\cos F-f\sin F,
\qquad r=a\left[1-g\sin F-f\cos F\right],
\qquad \lambda=M+\omega+\Omega
$$

yazılır [20]. Bu küme dairesel ve ekvatoral yörüngelerde düzenli davranır; yalnızca $i=\pi$ (geri-yönlü ekvatoral) civarında $h,k$ büyür [20]. Orijinal equinoctial küme $p$ yerine $a$'yı, $L$ yerine ortalama boylam $\lambda$'yı kullanır [19], [21]. Uygulamada klasik elemanlar görselleştirme ve raporlama için, equinoctial ise yörünge iyileştirme/pertürbasyon entegrasyonu için tercih edilir [20], [21]; JPL'nin "modified equinoctial elements" dokümanı da bu dönüşümleri ve tersini açıkça listeler [35].

### 3.7 Round-trip doğrulaması

Eleman → durum → eleman dönüşümü için tipik test: rastgele $a,e,i,\Omega,\omega,\nu$ üret, $Q$ ile durum kur, Algorithm B ile geri al ve karşılaştır. Bu notta $a=12000$, $e=0.4$, $i=45^\circ$, $\Omega=30^\circ$, $\omega=60^\circ$, $\nu=150.325^\circ$ için geri dönen elemanlar hata sınırı içinde aynıdır (bkz. §8.5). Ayrıca $\mathbf h$ yönü, $|\mathbf h|=\sqrt{\mu p}$, $\varepsilon=-\mu/(2a)$ ve $Q^TQ=I$ ayrı ayrı test edilmelidir.

---

## 4. Anomaliler

### 4.1 Gerçek anomali $\nu$

$\nu$, periapsis yönünden (odak merkezli) cisme olan açıdır; yörünge hareketi yönünde ölçülür [6], [13]. Yörünge denklemi $r=p/(1+e\cos\nu)$'dür. $\nu$'nün değişim hızı sabit değildir: $h=r^2\dot\nu$ olduğundan periapsiste en hızlı, apoapsiste en yavaştır.

### 4.2 Elips: eksantrik anomali $E$ ve ortalama anomali $M$

Elipsin merkezli, yarıçapı $a$ olan yardımcı (çevrel) çemberi çizilir; elips üzerindeki bir noktadan büyük eksene dik çizgi çemberi kestiğinde, merkezden bu çember noktasına giden açı $E$'dir [7], [5]. Geometriden (burada $x$ elipsin **merkezinden** ölçülür)

$$
x=a\cos E,\qquad y=b\sin E,\qquad b=a\sqrt{1-e^2}
$$

yazılır. Odakta $r+ex=a$ olduğundan

$$
\boxed{\;r=a(1-e\cos E)\;}
$$

elde edilir [5]. Odak merkezli perifokal koordinata geçmek için $x_{pf}=x-ae=a(\cos E-e)$ konur; bu, §3.2'deki ifadeyle aynıdır.

$\nu$ ile $E$ arasındaki ilişki için $r=p/(1+e\cos\nu)$ ile $r=a(1-e\cos E)$ eşitlenir. $1-\cos\nu$ ve $1+\cos\nu$ yarım-açı formülleriyle oranlanınca

$$
\boxed{\;\tan\frac{\nu}{2}=\sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2}\;}
\label{eq:nuE}
$$

bulunur [5], [7]. Ters yön:

$$
\boxed{\;\cos\nu=\frac{\cos E-e}{1-e\cos E},\qquad
\sin\nu=\frac{\sqrt{1-e^2}\,\sin E}{1-e\cos E}\;}
$$

ve $E$ için eşdeğer ters formül

$$
\tan\frac{E}{2}=\sqrt{\frac{1-e}{1+e}}\tan\frac{\nu}{2}.
$$

Yarım-açı biçimi $E$ ve $\nu$ aynı yarı düzlemdeyken kadran belirsizliğini de giderir; $[-\pi,\pi]$ dışına çıkan açılar için `atan2` kullanılmalıdır.

Zaman denklemi: $\nu$ ile $E$ arasındaki diferansiyel bağıntı $r\,d\nu=b\,dE$'dir [5]. Açısal momentum $h=r^2\dot\nu$ ve $r\,d\nu=b\,dE$ kullanılırsa

$$
h\,dt=r^2 d\nu=b\,r\,dE=ab(1-e\cos E)\,dE.
$$

$h/(ab)=\sqrt{\mu/a^3}=n$ olduğundan

$$
n\,dt=(1-e\cos E)\,dE
\;\Longrightarrow\;
n(t-t_p)=E-e\sin E.
$$

Böylece **Kepler denklemi** elde edilir:

$$
\boxed{\;M=E-e\sin E,\qquad M\equiv n(t-t_p)=2\pi\frac{t-t_p}{T}\;}
$$

[5], [7], [24]. Denklem Kepler'in adını taşır; 1609 Astronomia Nova ve 1621 Epitome'de ele alınmıştır [31]. $M$ sabit hızla artar; "ortalama" adı buradan gelir. $e=0$ ise $M=E=\nu$, $r=a$ olur [7]. $M$'nin bir tam turu $2\pi$'dir: $M(T)=2\pi$.

Türevler: $dE/dt=n/(1-e\cos E)$; $dM/dE=1-e\cos E$. Periapsiste ($E=0$) $dE/dt=n/(1-e)$, apoapsiste $n/(1+e)$'dir. $d\nu/dM$ periapsiste $\sqrt{1+e}/(1-e)^{3/2}$ ile ıraksar; bu, yüksek $e$'de görselleştirme örneklemesinin neden $\nu$ veya $M$'de zorlandığını açıklar (§7.3).

### 4.3 Hiperbol: hiperbolik anomali $H$ ve $M_h$

Hiperbol için $e>1$ ve $a<0$'dır. Hiperbolik anomali $H$ (bazı kaynaklarda $F$), $b=|a|\sqrt{e^2-1}$ olmak üzere perifokal $(x,y)$ koordinatlarıyla

$$
\sinh H=\frac{y}{b},\qquad \cosh H=e+\frac{x}{a}\quad(a<0)
$$

şeklinde tanımlanır; $H=0$ periapsistir ($x=r_p$, $\cosh H=1$). $x=a(\cosh H-e)$, $y=-a\sqrt{e^2-1}\sinh H$ ve $r=a(1-e\cosh H)$ bağıntılarından

$$
\boxed{\;r=a(1-e\cosh H)=|a|(e\cosh H-1)\;}
$$

ve $r=p/(1+e\cos\nu)$ ile karşılaştırarak

$$
\boxed{\;\cos\nu=\frac{e-\cosh H}{e\cosh H-1},\qquad
\sin\nu=\frac{\sqrt{e^2-1}\,\sinh H}{e\cosh H-1}\;}
$$

$$
\boxed{\;\tan\frac{\nu}{2}=\sqrt{\frac{e+1}{e-1}}\tanh\frac{H}{2},\qquad
\tanh\frac{H}{2}=\sqrt{\frac{e-1}{e+1}}\tan\frac{\nu}{2}\;}
$$

bulunur [8], [9]. Gerçek anomali $\nu_\infty=\arccos(-1/e)$ asimptotik değerine yaklaşır; $\nu$ bu değeri geçemez [9].

Zaman integrali $\int d\nu/(1+e\cos\nu)^2$'nin $e>1$ formu [9] kullanılarak

$$
\boxed{\;M_h=e\sinh H-H,\qquad
M_h=\sqrt{\frac{\mu}{|a|^3}}(t-t_p)\;}
$$

elde edilir [8], [9], [24]. Denklem, $\nu$ cinsinden de

$$
M_h=\frac{e\sqrt{e^2-1}\sin\nu}{1+e\cos\nu}
-\ln\!\left[\frac{\sqrt{e+1}+\sqrt{e-1}\tan(\nu/2)}
{\sqrt{e+1}-\sqrt{e-1}\tan(\nu/2)}\right]
$$

şeklinde yazılabilir [9]. $H$'nin $M_h$'ye göre türevi $dM_h/dH=e\cosh H-1>0$'dır; $M_h$ monoton artar ve her $M_h\in\mathbb R$ için tek bir $H$ çözümü vardır.

### 4.4 Parabol: Barker denklemi

$e=1$ için $p=2q$ ve $r=p/(1+\cos\nu)=q\sec^2(\nu/2)$. $D\equiv\tan(\nu/2)$ ile

$$
r=q(1+D^2),\qquad x=q(1-D^2),\qquad y=2qD.
$$

Zaman integrasyonu

$$
\frac{\mu^2}{h^3}(t-t_p)=\int_0^\nu\frac{d\nu}{(1+\cos\nu)^2}
=\frac12\tan\frac{\nu}{2}+\frac16\tan^3\frac{\nu}{2}
$$

verir [8]. Buradan **Barker denklemi**

$$
\boxed{\;M_p\equiv\frac12D+\frac16D^3=\frac{\mu^2}{h^3}(t-t_p)\;}
$$

veya eşdeğer olarak $D+\frac13D^3=2M_p$ yazılır. $h^2=\mu p$ olduğundan $\mu^2/h^3=\sqrt{\mu/p^3}$ ve

$$
\boxed{\;t-t_p=\frac12\sqrt{\frac{p^3}{\mu}}\left(D+\frac{D^3}{3}\right)\;}
$$

elde edilir. **Katsayı doğrulaması:** $D^3+3D=6M_p=6\sqrt{\mu/p^3}(t-t_p)$; MIT kaynağındaki $B=3\sqrt{\mu/p^3}(t-\tau)$ ile $D^3+3D=2B$ ve $2B=6\sqrt{\mu/p^3}(t-t_p)$ aynıdır [5]. Bazı kaynaklarda "parabolik ortalama anomali" $M_p=\mu^2(t-t_p)/h^3=\frac12D+\frac16D^3$ olarak tanımlanır [8]; [5]'te denklem doğrudan $D^3+3D=2B$ biçiminde yazılır. İki gösterim arasında 2 çarpanı vardır; kod yazarken hangi $M_p$ tanımının kullanıldığı açıkça belirtilmelidir.

Barker denkleminin kapalı çözümü (Cardano):

$$
z=\sqrt[3]{3M_p+\sqrt{1+9M_p^2}},\qquad
D=z-\frac{1}{z},\qquad
\nu=2\arctan D.
$$

Eşdeğer Viète/Stumpff formu $B=\tfrac32(D+D^3/3)$ için $D=(B+\sqrt{1+B^2})^{1/3}-(B+\sqrt{1+B^2})^{-1/3}$ şeklindedir [5], [8]. $\nu\to\pi$ iken $D\to\infty$, $r\to\infty$, $t\to\infty$; parabol yörüngesi geri dönmez.

### 4.5 Anomali özeti

| Yörünge | Yardımcı anomali | $\nu$ ilişkisi | Yarıçap | Zaman denklemi |
|---|---|---|---|---|
| Elips ($e<1$) | $E$ | $\tan\frac{\nu}{2}=\sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2}$ | $r=a(1-e\cos E)$ | $M=n(t-t_p)=E-e\sin E$ |
| Hiperbol ($e>1$) | $H$ | $\tan\frac{\nu}{2}=\sqrt{\frac{e+1}{e-1}}\tanh\frac{H}{2}$ | $r=a(1-e\cosh H)$ | $M_h=\sqrt{\frac{\mu}{\lvert a\rvert^3}}(t-t_p)=e\sinh H-H$ |
| Parabol ($e=1$) | $D=\tan\frac{\nu}{2}$ | — | $r=q(1+D^2)$ | $\frac{\mu^2}{h^3}(t-t_p)=\frac12D+\frac16D^3$ |

---

## 5. Zaman çözümü

### 5.1 Elips: Kepler denklemini çözme

Verilen $M$ ve $e$ için $E-e\sin E=M$ denkleminin kökü aranır. $f(E)=E-e\sin E-M$, $f'(E)=1-e\cos E$, $f''(E)=e\sin E$.

**Newton–Raphson (kuadratik yakınsama):**

$$
\boxed{\;E_{k+1}=E_k-\frac{E_k-e\sin E_k-M}{1-e\cos E_k}\;}
$$

[7]. **Halley (kübik yakınsama):**

$$
E_{k+1}=E_k-\frac{f(E_k)}{f'(E_k)-\dfrac{f(E_k)f''(E_k)}{2f'(E_k)}}.
$$

Daha yüksek mertebeden iteratörler (Odell–Gooding $\delta_{131}$ gibi) literatürde vardır; A&A çalışması ENRKE'de ilk adımda dördüncü mertebeden bir iteratör, sonra Newton kullanır [26].

**Başlangıç tahminleri:**

- $E_0=M$ veya $E_0=M+e\sin M$; küçük/orta $e$'de birkaç adımda yakınsar [5], [24].
- $e$ büyük ve $|M|$ küçükse $M\approx eE^3/6$ (çünkü $E-e\sin E=(1-e)E+eE^3/6+\cdots$) olduğundan
  $$
  E_0=\left(\frac{6M}{e}\right)^{1/3}
  $$
  çok daha iyidir. AA.quae'deki "küçük anomali" tahmini $M_q\approx E_r+\frac{e}{6}E_r^3$ kübik denkleminin kapalı çözümüdür ve $e\to1$ limitinde Barker formuna indirgenir [24].
- $e\to1$ (parabol sınırı) için $E$ ve $M$ yerine $q$ tabanlı değişkenler kullanmak koşullanmayı iyileştirir [24].

**Yakınsama ve yüksek $e$:** Newton ikinci mertebeden yakınsar, ancak periapsis yakınında ($E\approx0$) $f'(E)=1-e\cos E\approx1-e$ küçüktür; başlangıç tahmini kötüyse ilk adımlar büyük ve salınımlı olabilir. $e\ge0.8$ üzerinde Newton iterasyon sayısı belirgin artar; karşılaştırmalı bir çalışmada $e\ge0.66$ için ortalama 7.5 Newton iterasyonuna karşılık 5.2 Halley iterasyonu bildirilmiştir [36]. Newton yakınsamasının a priori hata sınırları ve başlangıç tahminleri [27]'de, Smale $\alpha$-teorisiyle garanti edilen başlangıçlar [28]'de incelenmiştir. A&A 2022'de $e>0.99$ ve $|M|\lesssim0.0045$ rad kritik bölge olarak tanımlanır [26].

**Sayısal hata tabanı:** Tommasini, klasik/geliştirilmiş Newton uygulamalarının çift hassasiyette hata tabanının

$$
\mathcal E_{\lim}\sim\frac{\varepsilon}{\sqrt{2(1-e)}}\qquad(\varepsilon\approx2.2\times10^{-16})
$$

olduğunu ve $e\to1$'de ıraksadığını göstermiştir; örneğin $e\gtrsim0.976$ ve $M\lesssim0.014$ rad bölgesinde $10^{-15}$ rad iddiası geçersizdir [25]. Bu, fiziksel bir hata değil, denklemin kötü koşullanmasıdır. Çözüm: kritik bölgede türevsiz yöntem (ikiye bölme) veya aralık korumalı Newton; [26] bu amaçla koşullu ikiye bölmeye geçiş kullanır. İkiye bölmede bile $\delta E\gtrsim\varepsilon E$ tabanı vardır [25].

**Durma ölçütü:** $|\Delta E|<\text{tol}$ (rad) pratikte yeterlidir (animasyon için $10^{-10}$–$10^{-12}$, doğrulama için $10^{-13}$–$10^{-14}$). Daha titiz ölçüt, artık $|f(E)|$'nin makine hassasiyeti mertebesinde olmasını istemektir; ancak $f(E)$'deki yuvarlama $\sim\varepsilon E$ olduğundan durma ölçütü buna göre seçilmelidir [25], [24]. Ayrıca maksimum iterasyon (ör. 50) ve yakınsamama hatası konmalıdır. $M$'yi önce $[-\pi,\pi]$'ye indirgemek (ve $M\in(0,\pi)$ için kökü $[0,\pi]$'de aramak) hem hız hem kararlılık sağlar [24].

### 5.2 Hiperbol: $e\sinh H-H=M_h$

$f(H)=e\sinh H-H-M_h$, $f'(H)=e\cosh H-1>0$ (çünkü $e>1$). Dolayısıyla $f$ kesin monoton artar; tek kök vardır ve ikiye bölme için aralık kolayca kurulur. Newton:

$$
H_{k+1}=H_k-\frac{e\sinh H_k-H_k-M_h}{e\cosh H_k-1}.
$$

Başlangıç: büyük $H$ için $\sinh H\gg H$ olduğundan $H_0=\operatorname{arsinh}(M_h/e)$ iyidir [24]. Küçük $M_h$ ve $e\approx1$ için $M_h\approx(e-1)H+eH^3/6$ olduğundan $H_0\approx(6M_h/e)^{1/3}$ veya kübik tahmin kullanılır [24]. $M_h<0$ ise $H<0$'dır; simetri $H(-M_h)=-H(M_h)$ ile kullanılabilir. $H$ büyükse (ör. $H>700$) $\sinh H$ taşabilir; pratikte bu, $r$'nin inanılmaz büyük olduğu rejimdir ve sahne sınırı (SOI) dışında kalır.

### 5.3 Parabol: Barker'ın kapalı çözümü

$M_p=\frac{\mu^2(t-t_p)}{h^3}$ hesaplanır;

$$
z=\sqrt[3]{3M_p+\sqrt{1+9M_p^2}},\quad
D=z-\frac1z,\quad
D+\frac{D^3}{3}=2M_p,\quad
\nu=2\arctan D.
$$

Tek gerçek kök olduğu için iterasyon gerekmez [8], [5]. Sayısal olarak büyük $M_p$'de $\sqrt{1+9M_p^2}\approx3M_p$ olduğundan $z\approx(6M_p)^{1/3}$; $1/z$ küçüktür, kararlıdır. $M_p<0$ için $D<0$ olur.

### 5.4 Çok turlu yörünge ve $2\pi$ indirgemesi

Epoch $t_0$, ortalama anomali $M_0$:

$$
M_{\text{toplam}}(t)=M_0+n(t-t_0),\qquad
n=\sqrt{\frac{\mu}{a^3}}.
$$

Tur sayısı (epoch'tan bu yana)

$$
N=\left\lfloor\frac{M_{\text{toplam}}-M_0}{2\pi}\right\rfloor
=\left\lfloor\frac{n(t-t_0)}{2\pi}\right\rfloor
=\left\lfloor\frac{t-t_0}{T}\right\rfloor.
$$

Konum için kullanılacak indirgenmiş anomali, $M_0$'ın hangi aralıkta olduğundan bağımsız olarak toplam anomali üzerinden tanımlanır:

$$
M=M_{\text{toplam}}-2\pi\left\lfloor\frac{M_{\text{toplam}}}{2\pi}\right\rfloor\in[0,2\pi).
$$

$M_0\in[0,2\pi)$ ise bu, $M=M_0+n(t-t_0)-2\pi\lfloor M_{\text{toplam}}/2\pi\rfloor$ demektir; $N$ epoch'a göre tur sayısı, $\lfloor M_{\text{toplam}}/2\pi\rfloor$ ise periapsis geçiş sayısıdır. $M$ yerine çözücüde $[-\pi,\pi]$ temsili kullanılabilir; konum periyodik olduğundan sonuç değişmez. Periapsis geçiş zamanları

$$
t=t_p+kT,\qquad k\in\mathbb Z,
$$

apoapsis geçişleri $t=t_p+\left(k+\tfrac12\right)T$'dir. Epoch $t_0$'dan önceki geçişler için $k<0$'a izin verilir.

Pratik öneri: büyük $t$'de $M_{\text{toplam}}$'ı doğrudan $E$'ye çevirmek yerine $(N,M)$ çiftini ayrı tutmak; $t$ yerine $t-t_0$ kullanmak ve tur sayısını ayrı bir tamsayı olarak biriktirmek daha doğrudur. Aksi halde $2\pi N$ eklenmesi float64'te anlamlı basamak kaybına yol açar (ör. $N\sim10^9$ turda $2\pi N\sim6\times10^9$, çift hassasiyette $\sim10^{-6}$ rad çözünürlük). Animasyon için $t=t_p+N T+M/n$ yazıp $N$'i tamsayı, $M$'yi küçük açı olarak tutmak en temizidir.

**Epoch değerlerinin dönüşümü:** $M_0$ girişi yerine $\nu_0$ verilmişse $M_0$ §3.4'teki gibi hesaplanır; $t_p=t_0-M_0/n$. $M$'nin artış yönü $M_0+n(t-t_0)$'dır; $t<t_0$ için negatif $M$ ve $k<0$ periapsis geçişleri doğal olarak çıkar.

### 5.5 Çözücü yöntemleri özeti

| Denklem | Yöntem | Formül / not | Yakınsama |
|---|---|---|---|
| $M=E-e\sin E$ | Newton | $E\leftarrow E-f/f'$ | kuadratik |
| $M=E-e\sin E$ | Halley | $E\leftarrow E-\frac{f}{f'-ff''/(2f')}$ | kübik |
| $M=E-e\sin E$ | Sabit nokta | $E\leftarrow M+e\sin E$ | doğrusal (küçük $e$) |
| Hiperbol | Newton | $H\leftarrow H-\frac{e\sinh H-H-M}{e\cosh H-1}$ | kuadratik |
| Parabol | Kapalı | $z=\sqrt[3]{3M_p+\sqrt{1+9M_p^2}}$, $D=z-1/z$ | kapalı |
| Kritik ($e\to1$) | İkiye bölme / aralık korumalı | $[0,\pi]$ veya $[-\pi,0]$ | garanti |

---

## 6. Konum, hız, Lagrange fonksiyonları ve uçuş süresi

### 6.1 Perifokal konum ve hız

**Elips, $E$ cinsinden:**

$$
x=a(\cos E-e),\qquad y=a\sqrt{1-e^2}\sin E,
$$

$$
\dot E=\frac{n}{1-e\cos E}=\frac{\sqrt{\mu/a^3}}{1-e\cos E},
$$

$$
\boxed{\;\dot x=-\frac{\sqrt{\mu/a}\,\sin E}{1-e\cos E},\qquad
\dot y=\frac{\sqrt{\mu/a}\,\sqrt{1-e^2}\,\cos E}{1-e\cos E}.\;}
$$

**Hiperbol, $H$ cinsinden:**

$$
x=a(\cosh H-e),\quad y=-a\sqrt{e^2-1}\sinh H,\quad
\dot H=\frac{\sqrt{\mu/|a|^3}}{e\cosh H-1},
$$

$$
\boxed{\;\dot x=-\frac{\sqrt{\mu/|a|}\,\sinh H}{e\cosh H-1},\qquad
\dot y=\frac{\sqrt{\mu/|a|}\,\sqrt{e^2-1}\,\cosh H}{e\cosh H-1}.\;}
$$

**Tüm konikler, $\nu$ cinsinden ($p>0$):**

$$
\mathbf r_{pf}=\frac{p}{1+e\cos\nu}
\begin{pmatrix}\cos\nu\\ \sin\nu\\ 0\end{pmatrix},
\qquad
\mathbf v_{pf}=\sqrt{\frac{\mu}{p}}
\begin{pmatrix}-\sin\nu\\ e+\cos\nu\\ 0\end{pmatrix}
=\frac{\mu}{h}\left[-\sin\nu\,\hat{\mathbf p}+(e+\cos\nu)\hat{\mathbf q}\right].
$$

Bu son form, $e$ veya $a$ ne olursa olsun ($p$ pozitif olduğu sürece) geçerlidir [10]. Hız büyüklüğü için vis-viva:

$$
v^2=\mu\left(\frac{2}{r}-\frac{1}{a}\right)
$$

elips ve hiperbol için aynı yazılır (hiperbolde $a<0$); parabolde $1/a=0$ olur.

### 6.2 Lagrange $f,g$ fonksiyonları

Başlangıç durumundan $\Delta\nu$ kadar sonraki durum:

$$
\mathbf r=f\mathbf r_0+g\mathbf v_0,\qquad
\mathbf v=\dot f\mathbf r_0+\dot g\mathbf v_0,
$$

$$
f=1-\frac{\mu r}{h^2}(1-\cos\Delta\nu),\qquad
g=\frac{rr_0}{h}\sin\Delta\nu,
$$

$$
\dot f=\frac{\mu}{h}\frac{1-\cos\Delta\nu}{\sin\Delta\nu}
\left[\frac{\mu}{h^2}(1-\cos\Delta\nu)-\frac{1}{r_0}-\frac{1}{r}\right],
\qquad
\dot g=1-\frac{\mu r_0}{h^2}(1-\cos\Delta\nu),
$$

ve $f\dot g-\dot f g=1$ [12]. Burada $r$ da $\Delta\nu$'nin fonksiyonudur:

$$
r=\frac{h^2}{\mu}\frac{1}{1+\left(\frac{h^2}{\mu r_0}-1\right)\cos\Delta\nu-\frac{h v_{r,0}}{\mu}\sin\Delta\nu}.
$$

$f,g$ fonksiyonları elips/parabol/hiperbol ayrımı yapmaz; tekillik $\Delta\nu=\pi$'de ($\sin\Delta\nu=0$) görünür. Tekillikten kaçınan evrensel değişken (Stumpff $C,S$) formülasyonu için [12], [15] ve 11 numaralı not. Lagrange katsayıları yörünge elemanlarına ihtiyaç duymadan durum yayılımı sağlar.

### 6.3 Uçuş süresi (time of flight)

İki anomali arasındaki süre:

$$
\Delta t=\frac{M_2-M_1}{n}
=\sqrt{\frac{a^3}{\mu}}\left[(E_2-e\sin E_2)-(E_1-e\sin E_1)\right]
\quad(\text{elips}),
$$

$$
\Delta t=\sqrt{\frac{|a|^3}{\mu}}\left[e(\sinh H_2-\sinh H_1)-(H_2-H_1)\right]
\quad(\text{hiperbol}),
$$

$$
\Delta t=\frac12\sqrt{\frac{p^3}{\mu}}\left[\left(D_2+\frac{D_2^3}{3}\right)-\left(D_1+\frac{D_1^3}{3}\right)\right]
\quad(\text{parabol}).
$$

Periapsisden $t_p$'ye kadar alınan süre için $E_1=H_1=D_1=0$ konur. Hiperbolde $a<0$ olduğu için $\sqrt{a^3}$ yerine $\sqrt{|a|^3}$ kullanılır. Elipste $M_2-M_1$ negatif çıkıyorsa uygun $2\pi$ katı eklenir. Parabolde $t-t_p$ büyükken $\Delta t\propto D^3\propto t$, yani $D\propto t^{1/3}$, $\nu\to\pi$; bu, parabolün "yavaşça sonsuza giden" doğasını yansıtır.

---

## 7. Tekrar geçişler ve görselleştirme

### 7.1 Aynı nokta, periapsis ve apoapsis

Kapalı yörüngede (elips, $e<1$) iki-cisim hareketi tam periyodiktir:

$$
\mathbf r(t+T)=\mathbf r(t),\qquad \mathbf v(t+T)=\mathbf v(t),\qquad T=2\pi\sqrt{\frac{a^3}{\mu}}.
$$

Aynı noktadan geçişler arası süre $T$'dir. Periapsis geçişleri $t_p+kT$; apoapsis geçişleri $t_p+(k+\tfrac12)T$. Bu, "tekrar geçiş" sayımının temelidir. Hiperbol ve parabolda yörünge kapalı değildir; aynı noktaya ikinci kez gelinmez.

### 7.2 Belirli bir irtifadan (yarıçaptan) geçişler

Yerdeğiştirme yarıçapı $r_*$ (irtifa $h_*=r_*-R$ ise $r_*=R+h_*$) verilsin. Elips için $r_*=p/(1+e\cos\nu_*)$'den

$$
\boxed{\;\cos\nu_*=\frac{p/r_*-1}{e}\;}
$$

bulunur. Çözüm için $|(p/r_*-1)/e|\le1$ olmalıdır; yani $r_*\in[r_p,r_a]$. $r_*$ iç bölgede ise iki kök vardır: $\nu_*=+\nu_c$ (dışa giderken) ve $-\nu_c$ (içe gelirken). Bunların ortalama anomalileri

$$
E_c=2\operatorname{atan2}\!\left(\sqrt{1-e}\sin\frac{\nu_c}{2},\sqrt{1+e}\cos\frac{\nu_c}{2}\right),
\qquad M_c=E_c-e\sin E_c,
$$

ve geçiş zamanları

$$
\boxed{\;t_{\text{dışarı}}=t_p+\frac{M_c}{n},\qquad
t_{\text{içeri}}=t_p+\frac{2\pi-M_c}{n}=t_p+T-\frac{M_c}{n}.\;}
$$

Simetri kullanılmıştır: $M(2\pi-\nu_c)=2\pi-M(\nu_c)$. Sayım kuralları:

| Durum | Tur başına geçiş | Not |
|---|---|---|
| $r_p<r_*<r_a$ | 2 | biri dışa, biri içe; aralarında $T-2M_c/n$ |
| $r_*=r_p$ | 1 (teğet) | $t=t_p+kT$ (periapsis) |
| $r_*=r_a$ | 1 (teğet) | $t=t_p+(k+\tfrac12)T$ (apoapsis) |
| $r_*<r_p$ veya $r_*>r_a$ | 0 | yörünge bu yarıçapa ulaşmaz |
| Çembersel ($e=0$) | $r_*=a$ ise sürekli | aksi halde 0 |

$N$ tur boyunca geçiş sayısı tipik olarak $2N$'dir (teğet durumlarda $N$). Hiperbolde $r_*\ge r_p$ ise yalnızca bir gelecek geçişi vardır ($\nu_*=\arccos[(p/r_*-1)/e]\in[0,\nu_\infty)$); $H_*$ §4.3'ten, $t_*=t_p+(e\sinh H_*-H_*)/n_h$. Parabolde $D_*=\sqrt{r_*/q-1}$ ve $t_*=t_p+\tfrac12\sqrt{p^3/\mu}(D_*+D_*^3/3)$; $r_*\ge q$ için tek geçiş.

**Örnek (elips):** §8.2'deki $a=12000$, $e=0.4$ yörüngesinde $p=10080$ km. $r_*=10000$ km için $\cos\nu_*=(10080/10000-1)/0.4=0.02$, $\nu_c=88.854^\circ$. $M_c=0.777$ rad ve $n=4.80283\times10^{-4}$ rad/s olduğundan $t_{\text{dışarı}}=t_p+1618.624$ s, $t_{\text{içeri}}=t_p+11463.638$ s; aradaki süre $9845.014$ s, periyot $T=13082.262$ s'dir. Tur başına 2 geçiş vardır.

### 7.3 Çok turlu görselleştirme ve örnekleme stratejileri

**Zaman örneklemesi (marker/animasyon):** Eşit zaman adımları $M$'de eşit adım demektir; fiziksel olarak doğrudur. Ancak yüksek $e$'de periapsis geçişi çok kısadır: $M$'yi eşit örneklemek periapsiste az nokta bırakır, animasyonda sıçrama ve keskin dönüşün kaybolması görülür. Çözüm: her turu periapsis ve apoapsis noktalarında alt aralıklara bölüp periapsis civarında ($|M|<\delta$, ör. $\delta=0.1$ rad) daha sık örneklemek; veya doğrudan $E$ üzerinden örnekleyip zamanı $M=E-e\sin E$ ile etiketlemek.

**Geometri örneklemesi (yörünge eğrisi):** Elipsin çizimi için $E$'de eşit örnekleme çok iyidir:

$$
\frac{ds}{dE}=a\sqrt{1-e^2\cos^2 E}.
$$

Bu türev $E=0,\pi$'de $a\sqrt{1-e^2}=b$'ye (minimum), $E=\pi/2$'de $a$'ya (maksimum) eşittir. Yani $E$'de eşit adım, periapsis/apoapsiste daha küçük yay adımı, dolayısıyla yüksek $e$'de otomatik olarak daha sık nokta üretir. Ayrıca $x=a(\cos E-e)$, $y=b\sin E$ formülleri Kepler çözümü gerektirmez; çizim için en hızlı yoldur. Hiperbolde $ds/dH=|a|\sqrt{e^2\cosh^2 H-1}$, parabolda $ds/dD=2q\sqrt{1+D^2}$'dir; $H$ veya $D$'de eşit örnekleme yine düzgün bir dağılım verir.

**Pratik tarif:**

1. **Yörünge çizgisi:** Bir tur için $N_s$ nokta seç. $e<0.9$ için $N_s=128$–$256$; $e\ge0.9$ için $N_s=512$–$2048$ veya $E$'de eşit örnekleme. Yay-orta nokta sapması (sagitta) $\approx \Delta s^2/(8\rho)$ olduğundan, periapsis civarında $\rho$'nun küçüldüğü yerde ($\rho_{\text{peri}}=p$ elipste) nokta yoğunluğu artırılmalıdır.
2. **Çok tur:** İki-cisim yörüngesi tam periyodiktir; bir turun geometrisi bir kez hesaplanıp $N$ kez çizilebilir. Marker için $(N_{\text{tur}},M)$ tutulur; $t=t_p+N_{\text{tur}}T+M/n$. İz (trail) için tur indeksine göre saydamlık/renk değiştirilebilir.
3. **Bütçe:** Toplam nokta $N_s^{\text{toplam}}=N_{\text{tur}}\cdot N_s$; çok yüksek $N_{\text{tur}}$'da tüm turları ayrı çizmek yerine son $k$ turu gösterip eski turları özetlemek gerekir.
4. **Hiperbol/parabol:** Sahne sınırı $r_{\max}$ (ör. SOI veya görsel sınır) verilir; $H_{\max}=\operatorname{arcosh}[(r_{\max}/|a|+1)/e]$ (hiperbol) veya $D_{\max}=\sqrt{r_{\max}/q-1}$ (parabol) ile aralık belirlenir ve $H$/$D$'de eşit örneklenir.
5. **Kepler çözümü:** Görselleştirmede $M$'yi her karede yeniden çözmek yerine, önceden hesaplanmış $M\to E$ tablosu kullanılabilir; veya 3–4 Halley iterasyonu yeterlidir. Kritik $e\ge0.99$ bölgesinde ikiye bölme yedeği şarttır.

**Neden $M$'de eşit örneklem yetmez?** $d\nu/dM=\sqrt{1+e}/(1-e)^{3/2}$ periapsiste; $e=0.99$ için bu yaklaşık $\sqrt{1.99}/(0.01)^{3/2}\approx1400$ rad/rad. Bir radyanlık $M$ adımı, periapsis civarında gerçek anomalide çok büyük sıçrama demektir. $E$'de eşit adım ise $d\nu/dE=\sqrt{1-e^2}/(1-e\cos E)$ olup bu türevin en büyük değeri periapsiste $\sqrt{(1+e)/(1-e)}$'dir; $e=0.99$'da bu $\approx14$'tür ve $E$ örneklemesi çok daha düzgündür.

---

## 8. Örnek hesaplar

Tüm örneklerde $\mu=398600.4418\ \mathrm{km^3/s^2}$; açılar önce radyan, sunuşta derece. Sayılar Python ile üretildi; nokta değerleri yuvarlanmıştır.

### 8.1 Dairesel yörünge

$a=7000$ km, $e=0$:

$$
T=2\pi\sqrt{\frac{7000^3}{398600.4418}}
=5828.517\ \mathrm{s}\ (97.142\ \mathrm{min}),
\qquad
n=\frac{2\pi}{T}=1.0780076\times10^{-3}\ \mathrm{rad/s}.
$$

Hız $v=\sqrt{\mu/a}=7.546053$ km/s ($v_{\text{kaçış}}=\sqrt{2}\mu^{1/2}a^{-1/2}=10.6717$ km/s). $t=1000$ s'de $M=\nu=nt=1.078008$ rad $=61.765^\circ$; $r=7000$ km, konum perifokal düzlemde $(3500,\ 6062.178)$ km. Dairesel yörüngede $\omega,\nu$ tekil olduğundan gerçek konum için $u=\omega+\nu$ veya doğrudan $M$ kullanılır.

### 8.2 Eliptik yörünge ($e=0.4$)

$a=12000$ km, $e=0.4$, $i=45^\circ$, $\Omega=30^\circ$, $\omega=60^\circ$; epoch $t_0=0$'da $M_0=2\pi/3$.

- $p=a(1-e^2)=10080$ km; $r_p=7200$ km, $r_a=16800$ km; $h=\sqrt{\mu p}=63386.848$ km²/s.
- $T=2\pi\sqrt{a^3/\mu}=13082.262$ s; $n=4.8028278\times10^{-4}$ rad/s; $t_p=-M_0/n=-4360.754$ s (periapsis epoch'tan önce).
- $M=2\pi/3$ için Kepler denklemi: $E=2.372569$ rad $=135.938^\circ$ (4 Newton iterasyonu, $E_0=M+e\sin M$, tolerans $10^{-14}$).
- $\nu=150.325^\circ$; $r=a(1-e\cos E)=15449.231$ km.
- Durum: $\mathbf r=(-8790.864,\ -11444.465,\ -5515.766)$ km; $\mathbf v=(2.337589,\ -2.055409,\ -2.948831)$ km/s; $|\mathbf r|=15449.231$ km, $|\mathbf v|=4.287730$ km/s, $v_r=1.245285$ km/s.
- Kontrol: $|\mathbf h|=63386.848$ km²/s; $\mathbf h$'nin üçüncü bileşeni $h_z=h\cos i=44821.270$ km²/s olmalıdır (hesaplanan: 44821.270).
- Zaman kontrolü: $t(\nu)=M/n=4360.754$ s $=T/3$ (tanım gereği).

### 8.3 Hiperbolik yörünge ($e=1.5$)

$a=-12000$ km, $e=1.5$, $i=45^\circ$, $\Omega=30^\circ$, $\omega=60^\circ$; $t_p=0$, $t=3600$ s.

- $r_p=|a|(e-1)=6000$ km; $p=|a|(e^2-1)=15000$ km; $v_p=\sqrt{\mu(1+e)/r_p}=12.8873$ km/s.
- $n_h=\sqrt{\mu/|a|^3}=4.8028278\times10^{-4}\ \mathrm{s^{-1}}$ (bu $n_h$ bir açısal hız değil, $M_h$'nin zaman türevidir).
- $M_h=n_h t=1.729018$.
- Kepler: $H=1.513760$ rad (7 Newton iterasyonu, $H_0=\operatorname{arsinh}(M_h/e)$, tolerans $10^{-14}$); $e\sinh H-H=1.729018$.
- $\nu=110.046^\circ$ ($\nu_\infty=\arccos(-1/1.5)=131.810^\circ$); $r=|a|(e\cosh H-1)=30874.796$ km.
- Durum: $\mathbf r=(-28222.732,\ -11936.900,\ 3773.707)$ km; $\mathbf v=(-6.142773,\ -4.535423,\ -0.856405)$ km/s; $|\mathbf r|=30874.796$ km, $|\mathbf v|=7.683563$ km/s.
- Enerji: $\varepsilon=v^2/2-\mu/r=16.6084$ km²/s² $=\mu/(2|a|)$; $v_\infty=\sqrt{\mu/|a|}=5.763$ km/s, $v^2=v_\infty^2+2\mu/r$ sağlanır.

### 8.4 Parabolik yörünge ($e=1$)

$q=8000$ km, $p=2q=16000$ km, $h=\sqrt{2\mu q}=79859.922$ km²/s; $t_p=0$, $t=1800$ s; perifokal düzlemde ($i=\Omega=\omega=0$).

- $M_p=\mu^2 t/h^3=1.123030$.
- Barker: $D=1.376564$ (kapalı form); $D+D^3/3=2M_p=2.246060$; kontrol $t=\tfrac12\sqrt{p^3/\mu}(D+D^3/3)=1800.000$ s.
- $\nu=108.0072^\circ$; $r=q(1+D^2)=23159.424$ km.
- Perifokal durum: $\mathbf r=(-7159.424,\ 22025.021,\ 0)$ km; $\mathbf v=(-4.746762,\ 3.448269,\ 0)$ km/s; $|\mathbf r|=23159.424$ km, $|\mathbf v|=5.867053$ km/s; $|\mathbf h|=79859.922$ km²/s; $\varepsilon=0$.
- Durumdan elemanlara: $e=1.0000000000000002$ (yuvarlama), $a=\infty$; $p=h^2/\mu=16000$ km. Parabolde $a$ yerine $p$ ve $q$ saklanmalıdır.

### 8.5 Round-trip sonuçları

§8.2 eliptik ve §8.3 hiperbolik durumlar için `state → elements → state` dönüşümü:

| Örnek | Geri dönen $a$ (km) | $e$ | $i$ | $\Omega$ | $\omega$ | $\nu$ |
|---|---|---|---|---|---|---|
| Elips | 12000.000000000002 | 0.39999999999999997 | 45.000000° | 30.000000° | 59.999999° | 150.325377° |
| Hiperbol | −12000.000000000000 | 1.500000000000000 | 45.000000° | 30.000000° | 60.000000° | 110.046209° |

Farklar $10^{-12}$ mertebesinde yuvarlama gürültüsüdür. Eliptik örnekte $t(\nu)=4360.754$ s $=T/3$, hiperbolikte $e\sinh H-H=M_h=1.729018$ ve $r$ değerleri kapalı formla uyuşur. Bu, §3'teki dönüşüm matrisi ve işaret konvansiyonunun doğru olduğunu gösterir.

---

## 9. Toplu formül tablosu

| Konu | Formül |
|---|---|
| Açısal momentum | $\mathbf h=\mathbf r\times\mathbf v$, $h=r^2\dot\nu$ |
| Alan hızı | $\dot A=h/2$ |
| Yörünge denklemi | $r=\dfrac{p}{1+e\cos\nu}$, $p=h^2/\mu$ |
| Eksantriklik vektörü | $\mathbf e=\dfrac{\mathbf v\times\mathbf h}{\mu}-\dfrac{\mathbf r}{r}$ |
| Enerji | $\varepsilon=\dfrac{v^2}{2}-\dfrac{\mu}{r}=-\dfrac{\mu}{2a}$ |
| Yarı-büyük eksen | $a=-\dfrac{\mu}{2\varepsilon}$ |
| Eksantriklik | $e=\sqrt{1+\dfrac{2\varepsilon h^2}{\mu^2}}$ |
| Periapsis/apoapsis | $r_p=a(1-e)$, $r_a=a(1+e)$ |
| Periyot | $T=2\pi\sqrt{a^3/\mu}$ |
| Ortalama hareket | $n=\sqrt{\mu/a^3}$ |
| Düğüm vektörü | $\mathbf n=\hat{\mathbf z}\times\mathbf h$ |
| Eğim | $i=\arccos(h_z/h)$ |
| RAAN | $\Omega=\operatorname{atan2}(n_y,n_x)$ |
| Periapsis argümanı | $\omega=\operatorname{atan2}((\mathbf n\times\mathbf e)\cdot\hat{\mathbf h},\mathbf n\cdot\mathbf e)$ |
| Gerçek anomali | $\nu=\operatorname{atan2}((\mathbf e\times\mathbf r)\cdot\hat{\mathbf h},\mathbf e\cdot\mathbf r)$ |
| Dönüşüm | $\mathbf r_I=R_3(\Omega)R_1(i)R_3(\omega)\mathbf r_{pf}$ |
| Elips $\nu\leftrightarrow E$ | $\tan\frac{\nu}{2}=\sqrt{\frac{1+e}{1-e}}\tan\frac{E}{2}$ |
| Elips yarıçap | $r=a(1-e\cos E)$ |
| Elips $\cos\nu$ | $\cos\nu=\dfrac{\cos E-e}{1-e\cos E}$ |
| Elips zaman | $M=E-e\sin E$, $M=n(t-t_p)$ |
| Hiperbol | $M_h=e\sinh H-H$, $r=a(1-e\cosh H)$ |
| Hiperbol $\nu\leftrightarrow H$ | $\tan\frac{\nu}{2}=\sqrt{\frac{e+1}{e-1}}\tanh\frac{H}{2}$ |
| Hiperbol $\nu_\infty$ | $\nu_\infty=\arccos(-1/e)$ |
| Parabol | $r=q(1+D^2)$, $D=\tan(\nu/2)$ |
| Barker | $\frac{\mu^2}{h^3}(t-t_p)=\frac12D+\frac16D^3$ |
| Barker zaman | $t-t_p=\frac12\sqrt{\frac{p^3}{\mu}}\left(D+\frac{D^3}{3}\right)$ |
| Elips konum | $x=a(\cos E-e)$, $y=a\sqrt{1-e^2}\sin E$ |
| Lagrange $f,g$ | $\mathbf r=f\mathbf r_0+g\mathbf v_0$, $f=1-\frac{\mu r}{h^2}(1-\cos\Delta\nu)$ |
| Uçuş süresi (elips) | $\Delta t=\sqrt{a^3/\mu}\left[\Delta E-e\Delta(\sin E)\right]$ |
| Uçuş süresi (hiperbol) | $\Delta t=\sqrt{\lvert a\rvert^3/\mu}\left[e\Delta(\sinh H)-\Delta H\right]$ |
| Uçuş süresi (parabol) | $\Delta t=\frac12\sqrt{p^3/\mu}\,\Delta\left(D+\frac{D^3}{3}\right)$ |

---

## 10. Python notları

### 10.1 Genel kurallar

- **Birimler:** İçeride radyan, km, s, km³/s² kullan; dereceyi yalnızca giriş/çıkışta çevir. `math.radians` / `math.degrees`.
- **Açı indirgeme:** $M$'yi çözücüye vermeden önce `math.remainder(M, 2π)` (veya `(M + π) % (2π) - π`) ile $[-\pi,\pi]$'ye indirge. Bu, büyük $t$'de hassasiyet kaybını ve Newton'un uzak salınımını önler [24].
- **Tolerans:** Animasyon için $10^{-10}$ rad; eleman dönüşümü/doğrulama için $10^{-13}$–$10^{-14}$ rad. Mutlak adım ölçütü $|\Delta E|<\text{tol}$; ek olarak maksimum iterasyon (50–100) ve yakınsamama hatası koy.
- **Sıfır bölme korumaları:** $1-e\cos E>0$ elipste; $e\cosh H-1>0$ hiperbolde. $e=0$ özel durumda $E=M$, $\nu=M$ döndür. `math.acos` argümanını $[-1,1]$'e kırp.
- **Kadran:** $\Omega,\omega,\nu$ için `atan2` kullan; `acos` + işaret düzeltmesi yerine `atan2` daha az hataya açıktır [33].
- **Vektörleştirme:** NumPy'de $M$ dizisi için Newton döngüsü; tüm elemanlar yakınsayınca `np.max(np.abs(dE)) < tol` ile dur. Animasyon karelerinde $M$'yi her karede çözmek yerine 3–4 Halley adımı sabit sayıda uygulamak yeterlidir.

### 10.2 Elips çözücü

```python
import math

TWO_PI = 2.0 * math.pi

def solve_kepler_elliptic(M, e, tol=1e-13, nmax=50):
    """e in [0,1); M radyan; E'yi [-pi,pi] döndürür."""
    M = math.remainder(M, TWO_PI)           # [-pi, pi]
    if e == 0.0:
        return M
    if e > 0.8 and abs(M) < 0.1:
        E = math.copysign((6.0 * abs(M) / e) ** (1.0 / 3.0), M)
    else:
        E = M + e * math.sin(M)             # klasik başlangıç
    for _ in range(nmax):
        f  = E - e * math.sin(E) - M
        fp = 1.0 - e * math.cos(E)
        d  = f / fp
        E -= d
        if abs(d) < tol:
            return E
    raise RuntimeError("Kepler (elips) yakınsamadı")
```

Yüksek $e$'de ($e\ge0.99$) periapsis civarında ($|M|<0.005$) bu Newton'un hata tabanı büyür [25]. Üretim kodunda $M\in(0,\pi)$ için $[0,\pi]$ aralığında ikiye bölme veya aralık korumalı Newton kullan:

```python
def solve_kepler_elliptic_safe(M, e, tol=1e-13):
    M = math.remainder(M, TWO_PI)
    if M == 0.0:
        return 0.0
    s = 1.0 if M > 0 else -1.0
    M = abs(M)
    lo, hi = 0.0, math.pi          # f(0) = -M < 0, f(pi) = pi - M > 0
    E = M + e * math.sin(M)
    if e > 0.8 and M < 0.1:
        E = (6.0 * M / e) ** (1.0 / 3.0)
    E = min(max(E, 0.0), math.pi)
    for _ in range(60):
        f = E - e * math.sin(E) - M
        if f > 0:
            hi = E
        else:
            lo = E
        fp = 1.0 - e * math.cos(E)
        E_new = E - f / fp
        if not (lo < E_new < hi):
            E_new = 0.5 * (lo + hi)
        if abs(E_new - E) < tol:
            return s * E_new
        E = E_new
    return s * 0.5 * (lo + hi)
```

`math.cbrt` Python 3.11+ ile mevcuttur; daha eski sürümlerde işaretli üs (`math.copysign(abs(x)**(1/3), x)`) veya `np.cbrt` kullanılabilir. Yukarıdaki Barker çözücüsünde taban her zaman pozitif olduğundan `** (1/3)` yeterlidir.

### 10.3 Hiperbol ve parabol çözücüleri

```python
def solve_kepler_hyperbolic(M, e, tol=1e-13, nmax=100):
    s = -1.0 if M < 0 else 1.0
    M = abs(M)
    if M == 0.0:
        return 0.0
    if e < 1.05 and M < 0.1:
        H = (6.0 * M / e) ** (1.0 / 3.0)   # küçük anomali, e -> 1
    else:
        H = math.asinh(M / e)              # büyük anomali
    for _ in range(nmax):
        f  = e * math.sinh(H) - H - M
        fp = e * math.cosh(H) - 1.0
        d  = f / fp
        H -= d
        if abs(d) < tol:
            return s * H
    raise RuntimeError("Kepler (hiperbol) yakınsamadı")

def solve_barker(Mp):
    """Mp = mu^2 (t-tp) / h^3 = 0.5 D + D^3/6."""
    B = 3.0 * Mp
    u = (B + math.hypot(1.0, B)) ** (1.0 / 3.0)   # pozitif; cbrt gerekmez
    return u - 1.0 / u
```

Hiperbolde $H$ çok büyükse $\sinh H$ taşar; sahne sınırı dışına çıkan nesneler için erken durdurma yapılmalıdır. Parabolde $M_p$ tanımı kaynağa göre 2 katı farklı olabilir; yukarıdaki $M_p=\mu^2(t-t_p)/h^3$ tanımı [8] ile uyumludur ve $D+D^3/3=2M_p$ sağlanır.

### 10.4 NumPy ile vektörleştirme

```python
import numpy as np

def kepler_elliptic_vec(M, e, tol=1e-13, nmax=50):
    M = (np.asarray(M, dtype=float) + np.pi) % (2*np.pi) - np.pi
    e = np.broadcast_to(np.asarray(e, dtype=float), M.shape)
    E = M + e * np.sin(M)
    near = (np.abs(M) < 0.1) & (e > 0.8)
    E[near] = np.cbrt(6.0 * M[near] / e[near])
    for _ in range(nmax):
        f  = E - e * np.sin(E) - M
        fp = 1.0 - e * np.cos(E)
        d  = f / fp
        E -= d
        if np.max(np.abs(d)) < tol:
            break
    return E
```

`e` skaler veya aynı uzunlukta dizi olabilir; `np.broadcast_to` ikisini de destekler. Animasyonda tüm kareler için $M$ dizisini bir kerede çözmek, kare başına Python döngüsünden çok daha hızlıdır.

### 10.5 Doğrulama testleri (öneri)

1. **Round-trip:** Rastgele $(a,e,i,\Omega,\omega,\nu)$ üret; durum kur; elemanlara dön; toleransla karşılaştır. $e=0$ ve $i=0$ özel durumlarında yedek açıların ($u,\varpi,\lambda$) döndüğünü doğrula.
2. **Korunum:** $|\mathbf h|$ sabit ve $\varepsilon$ sabit; RK4/sayısal entegratörle karşılaştırmalı test için 11 numaralı not.
3. **Periyot testi:** $\mathbf r(t+T)-\mathbf r(t)$ ve $\mathbf v(t+T)-\mathbf v(t)$ farkı $\sim10^{-10}$ km ve km/s altında olmalı.
4. **Simetri:** $M(-t)=-M(t)$; $E(-M)=-E(M)$; $H(-M)=-H(M)$; $D(-M_p)=-D(M_p)$.
5. **Sınırlar:** $e\to0$'da $E\to M$, $\nu\to M$, $r\to a$; $e\to1^-$'de $r_p\to0$, $T$ sonlu; $e\to1^+$'de $r_p\to0$, $M_h\approx eH^3/6$ (küçük $H$).
6. **Geometrik:** $Q^TQ=I$, $\det Q=1$; $\mathbf h$ üçüncü sütun yönünde; $r_p=a(1-e)$ ve $r_a=a(1+e)$ ayrı formüllerle.

---

## 11. Kaynaklar

[1] NASA Science, *Orbits and Kepler's Laws*, 2 Mayıs 2024 — https://science.nasa.gov/solar-system/orbits-and-keplers-laws/

[2] R. Fitzpatrick, *Kepler's Laws* (Newtonian Dynamics, 5.2–5.9), University of Texas at Austin — https://farside.ph.utexas.edu/teaching/336k/lectures/node34.html

[3] R. Fitzpatrick, *Kepler's Third Law*, University of Texas at Austin — https://farside.ph.utexas.edu/teaching/336k/lectures/node41.html

[4] A. Freire, *Newton's derivation of Kepler's laws (outline)*, University of Tennessee — https://web.math.utk.edu/~afreire/teaching/m231f08/m142f06NewtonKepler.pdf

[5] MIT OpenCourseWare 16.346 Astrodynamics (Fall 2008), *Lecture 3: Barker's Equation & Kepler's Equation* — https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/379eae1a78cf9ad58247058dffbae3ac_lec_03.pdf

[6] B. Weber, *Time Since Periapsis, Mean Anomaly, and Eccentric Anomaly*, Orbital Mechanics & Astrodynamics — https://orbital-mechanics.space/time-since-periapsis-and-keplers-equation/time-since-periapsis/

[7] B. Weber, *Circular and Elliptical Orbits (e < 1)* — https://orbital-mechanics.space/time-since-periapsis-and-keplers-equation/elliptical-orbits/

[8] B. Weber, *Parabolic Trajectories (e = 1)* — https://orbital-mechanics.space/time-since-periapsis-and-keplers-equation/parabolic-trajectories/

[9] B. Weber, *Hyperbolic Trajectories (e > 1)* — https://orbital-mechanics.space/time-since-periapsis-and-keplers-equation/hyperbolic-trajectories/

[10] B. Weber, *Perifocal Frame* — https://orbital-mechanics.space/classical-orbital-elements/perifocal-frame/

[11] B. Weber, *Classical Orbital Elements and the State Vector* — https://orbital-mechanics.space/classical-orbital-elements/orbital-elements-and-the-state-vector/

[12] B. Weber, *The Lagrange Coefficients* — https://orbital-mechanics.space/time-since-periapsis-and-keplers-equation/the-lagrange-coefficients/

[13] B. Weber, *Classical Orbital Elements* — https://orbital-mechanics.space/classical-orbital-elements/classical-orbital-elements/

[14] H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı (revised reprint), Butterworth–Heinemann, 2020, ISBN 9780128240250 — https://www.educate.elsevier.com/book/details/9780128240250

[15] D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, Microcosm Press, 2013, ISBN 9781881883180 — https://microcosmpress.com/publishing/fundamentals-of-astrodynamics-and-applications-fourth-edition/

[16] R. H. Battin, *An Introduction to the Mathematics and Methods of Astrodynamics*, revised ed., AIAA, 1999 — https://doi.org/10.2514/4.861543

[17] R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, 2. baskı (W. W. Saylor ile), Dover, 2020, ISBN 9780486497044 — https://www.google.co.uk/books/edition/Fundamentals_of_Astrodynamics/UEC9DwAAQBAJ

[18] J. E. Prussing, B. A. Conway, *Orbital Mechanics*, 2. baskı, Oxford University Press, 2013, ISBN 9780199837700 — https://www.vitalsource.com/products/orbital-mechanics-john-e-prussing-bruce-a-v9780197788974

[19] R. A. Broucke, P. J. Cefola, *On the equinoctial orbit elements*, Celestial Mechanics 5, 303–310 (1972) — https://doi.org/10.1007/BF01228432

[20] J. L. Read, A. Bani Younes, J. L. Junkins, *Efficient Orbit Propagation of Orbital Elements Using Modified Chebyshev Picard Iteration Method*, CMES 111(1), 2016 — https://cdn.techscience.cn/files/CMES/2016/v111n1/cmes.2016.111.065.pdf

[21] C. J.-C. Tse, *Continuous Low Thrust Vehicles*, NASA NTRS 19740019056, 1973 — https://ntrs.nasa.gov/api/citations/19740019056/downloads/19740019056.pdf

[22] D. G. Simpson, *NASA Computational Case Study: The Flight of Friendship 7*, NASA GSFC/NTRS 20160000809 — https://ntrs.nasa.gov/api/citations/20160000809/downloads/20160000809.pdf

[23] NASA Goddard, *GDC Orbit Primer* — https://science.nasa.gov/wp-content/uploads/2023/05/GDC_OrbitPrimer.pdf

[24] *Kepler's Equation*, Astronomy Answers (aa.quae.nl), son güncelleme 2025-07-06 — https://www.aa.quae.nl/en/reken/kepler.html

[25] D. Tommasini, *Comment on "An efficient code to solve the Kepler equation. Elliptic case"*, arXiv:2105.13009 (2021) — https://arxiv.org/abs/2105.13009

[26] V. Raposo-Pulido, J. Peláez, *Two fast and accurate routines for solving the elliptic Kepler equation for all values of the eccentricity and mean anomaly*, Astronomy & Astrophysics (2022) — https://www.aanda.org/articles/aa/full_html/2022/02/aa41423-21/aa41423-21.html

[27] A. Elipe, J. I. Montijano, L. Rández, M. Calvo, *An analysis of the convergence of Newton iterations for solving elliptic Kepler's equation* — https://zaguan.unizar.es/record/74913/files/texto_completo.pdf

[28] *Solving Kepler's equation via Smale's α-theory*, arXiv:1401.4681 (2014) — https://arxiv.org/abs/1401.4681

[29] R. Schwarz, *Cartesian State Vectors to Keplerian Orbit Elements* (Memorandum #2) — https://downloads.rene-schwarz.com/download/M002-Cartesian_State_Vectors_to_Keplerian_Orbit_Elements.pdf

[30] R. Schwarz, *Keplerian Orbit Elements to Cartesian State Vectors* (Memorandum #1) — https://downloads.rene-schwarz.com/download/M001-Keplerian_Orbit_Elements_to_Cartesian_State_Vectors.pdf

[31] Wikipedia, *Kepler's equation* — https://en.wikipedia.org/wiki/Kepler%27s_equation

[32] *How to programmatically calculate orbital elements using position/velocity vectors?*, Space Exploration Stack Exchange — https://space.stackexchange.com/questions/1904/how-to-programmatically-calculate-orbital-elements-using-position-velocity-vecto

[33] *Orbital elements and state ↔ elements conversion*, Astronomy and Space Exploration (ders notu) — https://astronomy.geniosdigitales.com/universitaria/mecanica-celeste/02-elementos-orbitales/

[34] *From Orbital Elements to State Vectors*, Orbital Mechanics with R — https://book.orbit-r.com/07-keplerian-elements.html

[35] NASA JPL, *Modified Equinoctial Elements* — https://spsweb.fltops.jpl.nasa.gov/portaldataops/mpg/MPG_Docs/Source%20Docs/EquinoctalElements-modified.pdf

[36] *A hybrid iterative–series method for solving Kepler's equation with enhanced convergence*, JECNAM — https://journal.hmjournals.com/index.php/JECNAM/article/download/6356/4056/11274

---

## 12. Notlar, sınırlar ve doğrulanamayanlar

- **Formül işaretleri:** Elips $\nu\leftrightarrow E$ bağıntısında $\cos\nu=(\cos E-e)/(1-e\cos E)$ kullanıldı. [5]'teki $\cos f=(\cos E-e)/(1-e\cos E)$ ile ve [7]'deki eşdeğer $(e-\cos E)/(e\cos E-1)$ biçimiyle uyumludur (iki ifade aynıdır). Kod yazarken yarım-açı `atan2` formu tercih edilmelidir.
- **Hiperbolde $a$:** $a<0$ olduğu için $r=a(1-e\cosh H)$ ifadesi pozitif sonuç verir; $\sqrt{a^3}$ değil $\sqrt{|a|^3}$ kullanılmalıdır. $p=h^2/\mu=|a|(e^2-1)>0$.
- **Parabolde $M_p$ tanımı:** Kaynaklar arasında 2 katı fark vardır ($\frac12D+\frac16D^3$ ile $D+\frac13D^3$). Bu notta $M_p=\mu^2(t-t_p)/h^3$ ve $D+D^3/3=2M_p$ kullanıldı; [5] ve [8] ile doğrulandı (§4.4).
- **Hassasiyet iddiaları:** [25]'teki $\varepsilon/\sqrt{2(1-e)}$ tabanı, klasik/geliştirilmiş Newton uygulamaları içindir; ikiye bölme ile $E$'nin kendisi daha iyi çözülebilir, ancak zaman/konum duyarlılığı yine $e\to1$'de kötüleşir. Görselleştirme için bu tabanlar ($10^{-12}$ rad mertebesi) fazlasıyla yeterlidir.
- **Doğrulanamayanlar:** Kitap sayfa/denklem numaraları bu notta verilmedi; yalnızca eser künyeleri ve genel içerikleri referans alındı. Bazı ders kitaplarındaki belirli algoritma numaraları (ör. Vallado Algorithm 9, Curtis Algorithm 4.2) üçüncü taraf alıntılarında görüldü; kitabın kendi baskısından doğrulanmadığı için burada numara olarak atıf yapılmadı.
- **Açık konu:** Genel perturbasyonlu (J2, sürükleme, üçüncü cisim) durumda elemanlar zamanla değişir; bu nottaki sabit elemanlı Kepler çözümü yalnızca iki-cisim içindir. Pertürbasyonlu yayılım için 07, 08 ve 11 numaralı notlara bakılmalıdır.
