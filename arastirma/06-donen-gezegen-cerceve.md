---
title: "06 — Dönen Gezegen, Dönen Çerçeve Dinamiği ve Jacobi İntegrali"
date: 2026-12-27
tags: [arastirma, orbita, donen-cerceve, coriolis, merkezkac, jacobi, jeosonron, firlatma]
status: tamam
kaynak_tarama: "web araması + doğrudan sayfa okuma (2026-12-27)"
---

# 06 — Dönen Gezegen, Dönen Çerçeve Dinamiği ve Jacobi İntegrali

> **Kapsam.** Sabit açısal hız $\Omega$ ile dönen **küresel** gezegen (şekil küre kabul edilir; basıklık
> `07-basiklik-j2.md`'de): dönen çerçevede hareket denklemi, Coriolis ve merkezkaç terimlerinin türetimi,
> Jacobi integrali (dönen çerçevede enerji benzeri büyüklük), simetri muhasebesi, yerel çerçevede fırlatma
> (doğu / batı / kuzey / dikey), "yüzeye göre hız" ile "inertial hız" ayrımı, etkin yerçekimi, ayrılma
> (breakup) açısal hızı, jeosonron yörünge, dönen çerçevede serbest cisimler (düşen, atılan, Foucault),
> yörüngelerin dönen çerçevedeki görünümü ve ground track, sayısal örnekler, Python notları.
> **Proje bağlamı:** Gezegen etrafında yatay/eğik fırlatılan nesne (saf 2-cisim Newton modeli);
> bu not üç dönüş modundan ikincisini (dönen) kurar. Modlar: **(a)** sabit (dönmeyen), **(b)** dönen,
> **(c)** dönen + basıklık (`07`).
>
> **Sembol uyarısı.** $\mu\equiv G(M+m)\approx GM_{\rm gez}$ yerçekimi parametresidir (km³/s²). $\Omega$ **gezegenin
> kendi** dönüş hızıdır; $\omega_{\rm orb}=\sqrt{\mu/a^3}$ yörünge ortalama hareketiyle karıştırılmamalıdır.
> $\mathbf h=\mathbf r\times\mathbf v$ **inertial** hızdan hesaplanır; $\mathbf v_{\rm rel}$ dönen çerçevedeki hızdır.
>
> **Erişim tarihi:** 2026-12-27. Tüm URL'ler bu tarihte okundu; numaralar `[n]` kaynakçadadır.
> **İlgili notlar:** `01`–`05`, `07` (basıklık), `08` (atmosfer), `10` (çarpışma), `11` (sayısal doğrulama).
>
> **Sayısal doğrulama.** Bu nottaki tüm sayılar `μ=398600.4418` km³/s², `R=6378.137` km,
> `Ω=7.2921150×10⁻⁵` rad/s (yıldız günü 86 164.0905 s) ile hesaplandı; dönen çerçeve entegrasyonu
> RK4 ve DOP853 ile iki bağımsız yoldan doğrulandı (Jacobi kayması $\sim10^{-13}$; §10).

---

## 0. Semboller, sabitler ve referans değerler

| Sembol | Anlam | Birim |
|---|---|---|
| $\mathbf r$ | Gezegen merkezinden cisme konum (her iki çerçevede aynı vektör) | m / km |
| $\mathbf v_{\rm in}=\dot{\mathbf r}_{\rm in}$ | **İnertial** (eylemsiz) hız — Kepler/enerji bu hızla | m/s / km/s |
| $\mathbf v_{\rm rel}=\dot{\mathbf r}_{\rm rot}$ | **Dönen çerçeveye** (zemine) göre hız | m/s / km/s |
| $\boldsymbol\Omega=\Omega\hat{\mathbf z}$ | Gezegenin sabit dönüş vektörü (kuzey kutbu $+\hat{\mathbf z}$) | rad/s |
| $s$ | Dönme eksenine dik uzaklık, $s=r\cos\varphi$ | m / km |
| $\varphi$ | Enlem (ekvator $0°$, kutup $90°$) | rad / ° |
| $A$ | Fırlatma azimutu, **kuzeyden doğuya** (doğu $=90°$) | rad / ° |
| $\mathbf u=\boldsymbol\Omega\times\mathbf r_0$ | Yüzey noktasının inertial hızı (doğu) | m/s |
| $u=\Omega R\cos\varphi$ | Bunun büyüklüğü | m/s |
| $\Phi=-\mu/r$ | Yerçekimi potansiyeli (özgül) | m²/s² |
| $\Phi_{\rm cf}=-\tfrac12\Omega^2s^2$ | Merkezkaç potansiyeli (özgül) | m²/s² |
| $\Phi_{\rm eff}=\Phi+\Phi_{\rm cf}$ | Etkin potansiyel | m²/s² |
| $E_{\rm rot}$ | Jacobi enerjisi (dönen çerçevede enerji benzeri integral) | m²/s² |
| $C_{\rm J}$ | Jacobi sabiti, $C_{\rm J}=-2E_{\rm rot}$ (astrodinamik gelenek) | m²/s² |
| $r_{\rm geo}$ | Jeosonron (sabit) yörünge yarıçapı | km |
| $\Omega_{\max}$ | Ayrılma (breakup) açısal hızı | rad/s |
| $\rho$ | Ortalama yoğunluk | kg/m³ |

**Dünya sabitleri** (NASA föyü [23]): $GM=0.39860\times10^{6}$ km³/s², ekvator yarıçapı 6378.137 km,
kutuplar 6356.752 km, ortalama yoğunluk 5513 kg/m³, yıldız günü 23.9345 h, yüzey ivmesi ekvator 9.780 /
kutup 9.832 m/s², kaçış hızı 11.186 km/s, $J_2=1.08263\times10^{-3}$.

**Türetilmiş referans değerler (bu not, küresel model):**

| Büyüklük | Değer |
|---|---|
| $\Omega$ | $7.2921150\times10^{-5}$ rad/s (= 360° / 86 164.0905 s) |
| $u_{\rm eq}=\Omega R$ | 465.101 m/s = 1674.4 km/h |
| $\mu/R^2$ ("çıplak" yüzey çekimi) | 9.79829 m/s² |
| $\Omega^2R$ | 0.033916 m/s² (≈ 1/289 $g$) |
| $\Omega^2R^3/\mu$ | $3.461\times10^{-3}$ |
| $v_c(R)=\sqrt{\mu/R}$ | 7.90537 km/s |
| $v_{\rm esc}(R)=\sqrt{2\mu/R}$ | 11.17988 km/s |
| $r_{\rm geo}$ | 42 164.17 km (irtifa 35 786.04 km) |

---

## 1. Kısa özet (proje için çıkarımlar)

1. Dönen çerçevede hareket denklemi
   $\ddot{\mathbf r}=-\mu\mathbf r/r^3-2\boldsymbol\Omega\times\dot{\mathbf r}-\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r)$;
   ilk ek terim **Coriolis**, ikincisi **merkezkaç**tır [1][2][3][4].
2. Coriolis kuvveti hıza diktir, **iş yapmaz**; merkezkaç ise $\Phi_{\rm cf}=-\tfrac12\Omega^2s^2$
   potansiyelinden gelir. Bu yüzden dönen çerçevede $E_{\rm rot}=\tfrac12v_{\rm rel}^2-\mu/r-\tfrac12\Omega^2s^2$
   **korunur** (Jacobi integrali) [12][13][14].
3. $E_{\rm rot}=E_{\rm in}-\Omega\,h_z$; yani Jacobi integrali inertial enerji ile $z$ açısal momentumunun
   doğrusal bileşimidir [12]. **Küresel** gezegenimizde potansiyel eksenel (hatta küresel) simetrik
   olduğundan $E_{\rm in}$ ve $\mathbf h$ ayrı ayrı da korunur; Jacobi burada yeni bağımsız bilgi vermez,
   ama sayısal hata denetimi için mükemmel bir ölçüttür. Eksenel simetrisi **olmayan** dönen potansiyelde
   (çift yıldız / bar) $E$ ve $\mathbf h$ korunmaz, sadece Jacobi korunur [12].
4. Yerel çerçevede (enlem $\varphi$) yüzey hızı $u=\Omega R\cos\varphi$: ekvatorda **465.10 m/s**,
   $28.5°$'de 408.74 m/s, $51.6°$'de 288.90 m/s, kutuplarda 0 [23][32].
5. İnertial hız her zaman $\mathbf v_{\rm in}=\mathbf v_{\rm rel}+\boldsymbol\Omega\times\mathbf r_0$.
   Kepler elemanları, enerji ve kaçış ölçütü **daima $\mathbf v_{\rm in}$** ile yazılır; "yüzeye göre hız"
   yalnız fırlatma/atmosfer/yer istasyonu ilişkilerinde kullanılır [32][18].
6. Ekvatordan **doğuya** yatay fırlatmada kaçış için gereken yüzeye-göre hız **tam olarak**
   $v_{\rm rel}=v_{\rm esc}-u$; **batıya** $v_{\rm esc}+u$; **dikey** (radyal) $v_{\rm rel}=\sqrt{v_{\rm esc}^2-u^2}$.
   Genel azimut $A$ için $v_{\rm rel}=\sqrt{v_t^2-u^2\cos^2A}-u\sin A$ (§5.4).
   *(Sık tekrarlanan $\sqrt{v_{\rm esc}^2-u^2}-u$ ifadesi **yanlıştır** — bkz. §5.5.)*
7. Yörünge hızı için aynı: yüzeyde dairesel hız 7.9054 km/s; doğuya yüzeye göre **7.4403**, batıya
   **8.3705** km/s; 100 km irtifada 7.8441 km/s (doğuya 7.3717). Ekvatorda doğuya kaçış yüzeye göre
   **10.7148**, batıya **11.6450** km/s [18].
8. Etkin yerçekimi (küresel dönen model): $g_{\rm eff}(\varphi)=\mu/R^2-\Omega^2R\cos^2\varphi$; ekvator
   9.7644, kutup 9.7983 m/s² (gerçek Dünya: 9.780 / 9.832 — farkın kalanı basıklıktan, `07`) [34][4].
9. Ayrılma hızı $\Omega_{\max}=\sqrt{\mu/R^3}=\sqrt{g/R}=\sqrt{4\pi G\rho/3}$; Dünya için
   $T_{\min}=\sqrt{3\pi/(G\rho)}=$ **84.49 dk ≈ 1.406 h** (yoğunluğa bağlı, yarıçapa değil) [37][42].
10. Jeosonron: $r_{\rm geo}=(\mu/\Omega^2)^{1/3}=$ **42 164.17 km** (irtifa 35 786.04 km), hız 3.0747 km/s,
    periyot bir yıldız günü [19]. Mars (areostationary): 20 427.7 km / irtifa 17 031.5 km [26].
11. Yüzeyde duran cisim inertial hız $u=465.1$ m/s ile 7.905 km/s'in %5.9'undadır: dairesel yörünge için
    yetersizdir, **suborbital** yarıçap içi bir elips buradaymış gibi düşer (ekvator için $a=3195$ km,
    $r_p=11$ km) — onu yüzeyde normal kuvvet tutar.
12. Dönen çerçevede **doğuya giden cisim hafifler** (Eötvös: $2\Omega v\cos\varphi$ yukarı) [21]; serbest
    düşen cisim **doğuya** sapar ($\tfrac13\Omega g t^3\cos\varphi$) [28][29]; **dikey atılan** cisim
    **batıya** düşer [43]; Foucault düzlemi $24/\sin\varphi$ saatlik periyotla döner [7].
13. Dönen çerçevede dairesel ekvatoral yörünge $n-\Omega$ açısal hızıyla görünür: $r<r_{\rm geo}$ ise doğuya
    (prograde), $r>r_{\rm geo}$ ise **batıya** (apparent retrograde) [20]. Elipsler dönen çerçevede
    rozet çizer; tam kapanma ancak $T/T_{\rm sid}$ rasyonel ise.
14. Yörünge düzlemi inertial uzayda sabit kalır; zemin döndüğü için ground track her turda
    $\Delta\lambda=-360°\,T/T_{\rm sid}$ kadar batıya kayar (400 km'de $-23.2°$/tur) [30][31].

---

## 2. Neden ayrı bir model? (dönen ≠ dönmeyen)

Küresel, homojen ya da kütle merkezine göre küresel simetrik bir gezegenin **dış** çekim alanı dönmesinden
bağımsızdır (kabuk teoremi, `01`): $\Phi=-\mu/r$. Dolayısıyla dönme, **yörünge fiziğini** değiştirmez;
değiştirdiği şey **başlangıç koşulu** ve **ölçüm çerçevesidir**:

- Fırlatma yüzeyden yapılır; yüzey inertial hız $\mathbf u=\boldsymbol\Omega\times\mathbf r_0$ ile hareket eder.
  Yüzeye göre verilen hız, inertial hıza bu vektör eklenerek çevrilir [32].
- Gözlemci/yer istasyonu dönen çerçevededir; "yukarı", "doğu", "gün", "coğrafi boylam" bu çerçevededir.
  Dönen çerçevede sahte kuvvetler (Coriolis, merkezkaç) belirir [1][2][3].
- Dönen çerçevede **enerji korunumu inertial çerçevedeki enerjinin** korunumu değildir; yerine
  $E_{\rm rot}=E-\Omega h_z$ (Jacobi) vardır [12].

Modelin varsayımları: $\boldsymbol\Omega$ **sabit** (yön ve büyüklük), çerçevenin orijini gezegen merkezinde
sabit (öteleme ivmesi yok), gezegen küre ($\Phi=-\mu/r$), başka kuvvet yok, gezegenin kendi ekseni etrafındaki
dönüşü jeodezik etki yapmaz (Newton yerçekimi, GR yok). Basıklık, gelgit, çekim harmonikleri, atmosfer
`07`/`08`'de.

---

## 3. Dönen çerçeve kinematiği ve hareket denklemi

### 3.1 Vektör türevi (dönen taban)

$\{\hat{\mathbf e}_1,\hat{\mathbf e}_2,\hat{\mathbf e}_3\}$ tabanı $\boldsymbol\Omega$ ile dönsün. Herhangi bir
$\mathbf A$ vektörü için klasik bağıntı [1][2][3]:

$$
\left(\frac{d\mathbf A}{dt}\right)_{\!\rm in}
=\left(\frac{d\mathbf A}{dt}\right)_{\!\rm rot}+\boldsymbol\Omega\times\mathbf A .
\tag{6.1}
$$

**Adım 1 — konum.** $\mathbf r$ bir vektör, bileşenleri çerçeveye göre değişir; $\mathbf r_{\rm in}\equiv\mathbf r_{\rm rot}=\mathbf r$ (aynı nokta):

$$
\mathbf v_{\rm in}\equiv\left(\frac{d\mathbf r}{dt}\right)_{\!\rm in}
=\mathbf v_{\rm rel}+\boldsymbol\Omega\times\mathbf r .
\tag{6.2}
$$

**Adım 2 — hız.** (6.1)'i $\mathbf v_{\rm in}$'e uygula, $\dot{\boldsymbol\Omega}=0$:

$$
\mathbf a_{\rm in}
=\left(\frac{d\mathbf v_{\rm in}}{dt}\right)_{\!\rm in}
=\left(\frac{d\mathbf v_{\rm rel}}{dt}\right)_{\!\rm in}+\boldsymbol\Omega\times\mathbf v_{\rm in}
=\underbrace{\dot{\mathbf v}_{\rm rel}+\boldsymbol\Omega\times\mathbf v_{\rm rel}}_{\mathbf a_{\rm rel}}
+\boldsymbol\Omega\times\mathbf v_{\rm rel}
+\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r),
$$

$$
\boxed{\;\mathbf a_{\rm in}=\mathbf a_{\rm rel}
+2\,\boldsymbol\Omega\times\mathbf v_{\rm rel}
+\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r)\;}
\tag{6.3}
$$

$\boldsymbol\Omega$ sabitse $\dot{\boldsymbol\Omega}\times\mathbf r$ terimi **yoktur**; değişkense "azimutal kuvvet"
$-m\dot{\boldsymbol\Omega}\times\mathbf r$ eklenir [1] (proje kapsamı dışında: $\Omega$ sabit).

### 3.2 Dönen çerçevede Newton II

İnertial çerçevede $\mathbf a_{\rm in}=-\mu\,\mathbf r/r^3+\mathbf F_{\rm diğer}/m$. (6.3)'ü yerine koyup
$\mathbf a_{\rm rel}$ için çöz:

$$
\boxed{\;\ddot{\mathbf r}
=-\frac{\mu}{r^3}\mathbf r
-2\,\boldsymbol\Omega\times\dot{\mathbf r}
-\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r)\;}
\tag{6.4}
$$

### 3.3 Terimlerin geometrik anlamı

- **Coriolis:** $-2\boldsymbol\Omega\times\mathbf v_{\rm rel}$. Büyüklük $2\Omega v_{\rm rel}\sin\theta$ ($\theta$:
  $\boldsymbol\Omega$ ile $\mathbf v_{\rm rel}$ arası açı); her zaman $\mathbf v_{\rm rel}$ ve $\boldsymbol\Omega$'ya dik.
  $\mathbf v_{\rm rel}=0$ ise **yoktur**; hıza diktir, $\mathbf v_{\rm rel}\cdot(-2\boldsymbol\Omega\times\mathbf v_{\rm rel})=0$ →
  **iş yapmaz** [14]. Kuzey yarımkürede yatay harekette sağa saptırır ($f=2\Omega\sin\varphi$).
- **Merkezkaç:** $-\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r)$; hayali kuvvetlerin tam listesi
  (merkezkaç, Coriolis, azimutal, öteleme) için [44]. İkili çarpım özdeşliğiyle
  $$
  \boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r)
  =\boldsymbol\Omega(\boldsymbol\Omega\cdot\mathbf r)-\Omega^2\mathbf r
  =-\Omega^2 s\,\hat{\mathbf s},
  \qquad s=r\cos\varphi ,
  \tag{6.5}
  $$
  yani $-(-\,\Omega^2s\hat{\mathbf s})=+\Omega^2s\hat{\mathbf s}$ **eksenden dışarı** (ekvator düzleminde radyal).
- **Yerçekimi:** $-\mu\mathbf r/r^3$.

Üç terimin dengesi ekvatorda yüzeyde: $\mu/R^2-\Omega^2R$ (§6.1). Denge noktası $r_{\rm geo}$'dadır (§6.3).

### 3.4 Etkin potansiyel

Bir kuvvetin potansiyelden gelmesi: $\mathbf F=-\nabla\Phi$ (özgül). Merkezkaç için

$$
\Phi_{\rm cf}=-\tfrac12\Omega^2 s^2
=-\tfrac12\left|\boldsymbol\Omega\times\mathbf r\right|^2,
\qquad
-\nabla\Phi_{\rm cf}=+\Omega^2s\,\hat{\mathbf s},
\tag{6.6}
$$

$$
\boxed{\;\Phi_{\rm eff}(\mathbf r)=-\frac{\mu}{r}-\tfrac12\Omega^2 s^2\;}
\tag{6.7}
$$

Dönen çerçevede potansiyel **zamandan bağımsızdır** (yalnız $\mathbf r$) ve $\hat{\mathbf z}$ etrafında
eksenel simetriktir: $s$'nin değeri boylamdan bağımsız. (6.4) bu yüzden
$\ddot{\mathbf r}=-\nabla\Phi_{\rm eff}-2\boldsymbol\Omega\times\dot{\mathbf r}$ biçimindedir.

### 3.5 Ters dönüşüm (inertial ↔ dönen)

$\mathbf Q(t)$: $\mathbf r_{\rm in}=\mathbf Q(t)\mathbf r_{\rm rot}$ rotasyon matrisi (z ekseni etrafında $\Omega t$).
Sayısal pratikte iki eşdeğer yol:
(6.2) + türevi; ya da simülatörde **durumu inertial çerçevede tutmak** ve her çıktı adımında
dönen koordinatlara çevirmek. Dönüşüm ilişkileri:

$$
\mathbf r_{\rm rot}=\mathbf Q^{\!\top}\mathbf r_{\rm in},\qquad
\mathbf v_{\rm rel}=\mathbf Q^{\!\top}\left(\mathbf v_{\rm in}-\boldsymbol\Omega\times\mathbf r_{\rm in}\right),\qquad
\mathbf a_{\rm rel}=\mathbf Q^{\!\top}\mathbf a_{\rm in}-2\boldsymbol\Omega\times\mathbf v_{\rm rel}+\Omega^2s\hat{\mathbf s}.
\tag{6.8}
$$

---

## 4. Korunum yasaları, simetriler ve Jacobi integrali

### 4.1 İnertial çerçevede: $E$ ve $\mathbf h$ ayrı ayrı

Potansiyel **zamandan bağımsız** (Noether: zaman öteleme) ve **küresel simetrik** (Noether: $SO(3)$):

$$
E_{\rm in}=\tfrac12 v_{\rm in}^2-\frac{\mu}{r}=\varepsilon=\text{sabit},\qquad
\mathbf h=\mathbf r\times\mathbf v_{\rm in}=\text{sabit vektör}.
\tag{6.9}
$$

Bunlar `02` notundaki hareket sabitleridir; Kepler uzayı bu ikisini kullanır. Dönme bu iki sabiti
**değiştirmez**, çünkü küresel gezegenin dış alanı dönmeden bağımsızdır.

### 4.2 Jacobi integralinin türetimi (iş-enerji)

(6.4)'ü $\mathbf v_{\rm rel}$ ile skaler çarp. Coriolis terimi düşer (aşağıda); merkezkaç terimi için
$\dot s=\mathbf v_{\rm rel}\cdot\hat{\mathbf s}$ olduğundan
$\mathbf v_{\rm rel}\cdot(-\nabla\Phi_{\rm cf})=+\Omega^2s\,\dot s=\frac{d}{dt}(\tfrac12\Omega^2s^2)$:

$$
\mathbf v_{\rm rel}\cdot\ddot{\mathbf r}
=-\mathbf v_{\rm rel}\cdot\nabla\Phi
\underbrace{-2\mathbf v_{\rm rel}\cdot(\boldsymbol\Omega\times\mathbf v_{\rm rel})}_{=0}
-\mathbf v_{\rm rel}\cdot\nabla\Phi_{\rm cf}
$$

$$
\Rightarrow\qquad
\frac{d}{dt}\left[\tfrac12 v_{\rm rel}^2+\Phi+\Phi_{\rm cf}\right]=0
\quad\Rightarrow\quad
\boxed{\;E_{\rm rot}=\tfrac12 v_{\rm rel}^2-\frac{\mu}{r}-\tfrac12\Omega^2 s^2=\text{sabit}\;}
\tag{6.10}
$$

Astrodinamik gelenekte işaret tersine çevrilip sabit $C_{\rm J}=-2E_{\rm rot}$ ("Jacobi sabiti") olarak
yazılır [12][13][14][8]. Bazı kaynaklar $\Omega^2r^2$ yerine $|\boldsymbol\Omega\times\mathbf r|^2=\Omega^2s^2$
kullanır; bu, eksene dik uzaklık $s$ demektir [12].

### 4.3 Jacobi integrali = $E_{\rm in}-\Omega h_z$

(6.2)'yi (6.9)'a koy ve $|\boldsymbol\Omega\times\mathbf r|^2=\Omega^2s^2$ özdeşliğini kullan:

$$
E_{\rm in}
=\tfrac12\left|\mathbf v_{\rm rel}+\boldsymbol\Omega\times\mathbf r\right|^2-\frac{\mu}{r}
=\tfrac12 v_{\rm rel}^2+\mathbf v_{\rm rel}\cdot(\boldsymbol\Omega\times\mathbf r)+\tfrac12\Omega^2s^2-\frac{\mu}{r}.
$$

$\mathbf v_{\rm rel}\cdot(\boldsymbol\Omega\times\mathbf r)=\boldsymbol\Omega\cdot(\mathbf r\times\mathbf v_{\rm rel})$ ve
$\mathbf r\times(\boldsymbol\Omega\times\mathbf r)=\Omega s^2\hat{\mathbf z}$ olduğundan
$\mathbf h=\mathbf r\times\mathbf v_{\rm in}=\mathbf r\times\mathbf v_{\rm rel}+\Omega s^2\hat{\mathbf z}$, dolayısıyla

$$
\mathbf h\cdot\boldsymbol\Omega=\boldsymbol\Omega\cdot(\mathbf r\times\mathbf v_{\rm rel})+\Omega^2s^2
$$

ve

$$
\boxed{\;E_{\rm rot}=E_{\rm in}-\boldsymbol\Omega\cdot\mathbf h=E_{\rm in}-\Omega\,h_z\;}
\tag{6.11}
$$

Sayısal kontrol (test yörüngesi $R$'de doğuya 7 km/s): iki taraf da **−38.102967** km²/s²; $R+100$ km'de
durgun cisim için **−61.641681** (her iki ifade, programla doğrulandı §10).

### 4.4 Simetri muhasebesi — dönen çerçevede "ne kaldı"?

| Simetri / ilke | İnertial çerçeve | Dönen çerçeve | Sonuç |
|---|---|---|---|
| Zaman öteleme ($t\to t+c$) | Evet ($\Phi$ statik) | Evet (autonom) | $E_{\rm in}$; dönen çerçevede **$E_{\rm rot}$** |
| $SO(3)$ dönme | Evet (küresel $\Phi$) | **Hayır**; $\boldsymbol\Omega$ bir yön seçer → $SO(2)$ | $\mathbf h$ (3 bileşen); dönen çerçevede **$h_z$** |
| $SO(2)$ ($\hat{\mathbf z}$ etrafında) | Evet | Evet | $h_z$ her iki çerçevede korunur |
| Kepler gizli simetrisi ($SO(4)$ / LRL) | Evet | Bileşenleri açıkça $\Omega t$'ye bağlı | Vektör döner, büyüklük sabit |
| Çeviri | Hayır ($\Phi$ merkezi) | Hayır | — |

Kritik nokta: **eksenel simetrik** bir potansiyelde $E$ ve $h_z$ ayrı ayrı korunur (aksiyon $p_\varphi=h_z$
bir ilk integraldir [16]); o zaman Jacobi integrali $E-\Omega h_z$ bunların doğrusal bileşimidir, yani
**bağımsız yeni bir integral değildir**. Jacobi'nin gücü, potansiyel dönerken **eksenel simetrisini
kaybettiğinde** ortaya çıkar: iki kütleli (CR3BP) ya da bar potansiyelinde inertial $E$ ve $\mathbf h$
korunmaz, sadece $E_{\rm J}=H-\boldsymbol\Omega\cdot\mathbf L$ korunur [12][13][14][39]. Bizim modelimizde
Jacobi'yi kullanma nedenimiz bu değil, **sayısal hata denetimi** ve dönen çerçevede enerji benzeri
büyüklüğü türetmektir.

### 4.5 "Dönen çerçevede enerji korunmaz" ne demek?

Genel bir dönen çerçevede, inertial enerji tek başına korunmaz, çünkü çerçeve ivmelidir (hayali kuvvetler
iş yapar). Burada iki şey aynı anda doğrudur: (i) $E_{\rm in}$ yine de bir sabittir (potansiyel statik ve
dönüşüm yalnız ilişkiyi değiştirir); (ii) dönen çerçevede türetilen "enerji fonksiyonu" $E_{\rm rot}$'tur
ve (6.10) ile korunur. Eksenel simetrisi olmayan dönen potansiyelde (i) bozulur, (ii) tek integral olarak
kalır [12]. Simülatörde bu ayrımı karıştırmamak için: **inertial entegrasyonda $E$ ve $\mathbf h$,
dönen çerçeve entegrasyonunda $E_{\rm rot}$ (ve $h_z$) izlenir.**

---

## 5. Yerel çerçeve: fırlatma, "yüzeye göre hız" ve "inertial hız"

### 5.1 Yerel ENU tabanı ve yüzey hızı

İnertial eksenler: $\hat{\mathbf x}$ fırlatma meridyeni yönünde ekvator düzleminde, $\hat{\mathbf z}$ kuzey
kutbu, $\hat{\mathbf y}=\hat{\mathbf z}\times\hat{\mathbf x}$ (doğu). Enlem $\varphi$'deki yüzey noktası [34]:

$$
\mathbf r_0=R(\cos\varphi,\,0,\,\sin\varphi),\qquad
\hat{\mathbf u}=(\cos\varphi,0,\sin\varphi)\ (\text{yukarı}),\quad
\hat{\mathbf e}=(0,1,0)\ (\text{doğu}),\quad
\hat{\mathbf n}=(-\sin\varphi,0,\cos\varphi)\ (\text{kuzey}),
\tag{6.12}
$$

$$
\boldsymbol\Omega=\Omega(0,\ \cos\varphi,\ \sin\varphi)_{\rm ENU},\qquad
\mathbf u=\boldsymbol\Omega\times\mathbf r_0=\Omega R\cos\varphi\,\hat{\mathbf e}.
\tag{6.13}
$$

| Enlem $\varphi$ | $u=\Omega R\cos\varphi$ (m/s) | Not |
|---|---|---|
| $0°$ (ekvator) | **465.10** | Kourou 5.2°: 463.19 |
| $28.5°$ | 408.74 | Cape Canaveral sınıfı |
| $45°$ | 328.88 | Baikonur sınıfı (46°) |
| $51.6°$ | 288.90 | ISS eğimi |
| $90°$ (kutup) | 0 | Dönme yardımı yok |

### 5.2 Temel ilişki

$$
\boxed{\;\mathbf v_{\rm in}=\mathbf v_{\rm rel}+\mathbf u=\mathbf v_{\rm rel}+\boldsymbol\Omega\times\mathbf r_0\;}
\tag{6.14}
$$

Yörünge **fiziği** (Kepler, enerji, kaçış) $\mathbf v_{\rm in}$ ile; fırlatıcı/atmosfer/yer ile ilişkiler
$\mathbf v_{\rm rel}$ ile yazılır [32][18]. İkisini karıştırmak bu notun en sık hatasıdır (§11).

### 5.3 Enerji ölçütü ve kaçış

Yüzeyden ($r=R$) atılan cisim kaçacaksa $\varepsilon=\tfrac12v_{\rm in}^2-\mu/R\ge0$:

$$
v_{\rm in}\ge v_{\rm esc}=\sqrt{\frac{2\mu}{R}} .
\tag{6.15}
$$

Bu ölçüt **yönden bağımsızdır** (enerji skaler) [33]; dönme, $v_{\rm esc}$'i değiştirmez, yalnız
$\mathbf v_{\rm rel}$'e çevirirken $\mathbf u$ eklenir. Bu nedenle "dönen gezegende etkin kaçış hızı"
ifadesi kafa karıştırıcıdır: **inertial çerçevede kaçış hızı aynıdır**; değişen, yüzeye göre gereken hızdır.

### 5.4 Genel azimut formülü (yatay fırlatma)

Yatay $\mathbf v_{\rm rel}$'in doğu bileşeni $v_{\rm rel}\sin A$, kuzey bileşeni $v_{\rm rel}\cos A$; $\mathbf u=u\hat{\mathbf e}$.
$\hat{\mathbf e}\perp\hat{\mathbf n}$ olduğundan

$$
v_{\rm in}^2=v_{\rm rel}^2+u^2+2uv_{\rm rel}\sin A .
\tag{6.16}
$$

Hedef inertial hız $v_t$ (kaçış için $v_{\rm esc}$, dairesel için $v_c$) için çözüm:

$$
\boxed{\;v_{\rm rel}(A)=\sqrt{v_t^2-u^2\cos^2A}\;-\;u\sin A\;}
\tag{6.17}
$$

Sınır durumları:

| Fırlatma | $A$ | $v_{\rm rel}$ | Yorum |
|---|---|---|---|
| Doğuya teğetsel | $90°$ | $v_t-u$ | Tam (doğrusal) çıkar; $\mathbf u\parallel\mathbf v_{\rm rel}$ |
| Batıya teğetsel | $270°$ ($-90°$) | $v_t+u$ | Tam (doğrusal) eklenir |
| Kuzey/güney | $0°$/$180°$ | $\sqrt{v_t^2-u^2}$ | DİK vektörler; kazanç yalnız ikinci mertebe |
| Dikey (radyal) | — | $\sqrt{v_t^2-u^2}$ | $v_z$ ile $\mathbf u$ dik; aynı ifade |

Türetim: (6.16)'da $v_{\rm rel}^2+2u\sin A\,v_{\rm rel}+(u^2-v_t^2)=0$ → $v_{\rm rel}=-u\sin A+\sqrt{u^2\sin^2A-u^2+v_t^2}$
$=-u\sin A+\sqrt{v_t^2-u^2\cos^2A}$. Dikey bileşen $v_z$ varsa $v_{\rm rel}^2=v_h^2+v_z^2$, $v_h\sin A=v_e$;
aynı denklem $v_e$ üzerinden çalışır.

**Doğudan en iyi azimut:** $(6.17)$'de $\sin A=1$ hem kökü büyütür hem negatif terimi en büyük yapar; $A=90°$
maksimum yardım. Kutupta $u=0$ → tüm azimutlar eşdeğer.

### 5.5 "$\sqrt{v_{\rm esc}^2-u^2}-u$" ifadesi neden yanlış?

Sık rastlanan bu ifade iki farklı sınır durumunu karıştırır:

- Doğuya **teğetsel** fırlatmada $v_{\rm in}=u+v_{\rm rel}$ (skaler toplam) → $v_{\rm rel}=v_{\rm esc}-u$.
  Karesel enerji denkleminin çapraz terimi $2uv_{\rm rel}$ tam da doğrusallığı üretir; **hiçbir karekök yoktur**.
- **Dikey** fırlatmada $v_{\rm in}^2=u^2+v_z^2$ → $v_z=\sqrt{v_{\rm esc}^2-u^2}$.

İkisini birleştirmek ("kareköklü azaltma" + "doğrusal çıkarma") fiziksel bir duruma karşılık gelmez.
Ekvatorda sayısal olarak: doğru $11.1799-0.4651=$ **10.7148** km/s; yanlış ifade 10.7051 km/s (9.7 m/s
fark); dikey doğru ifade 11.1702 km/s. Fark küçük ama sınır durumları öğretici: örneğin dikey fırlatmada
dönme kazancı yalnız $u^2/(2v_{\rm esc})\approx9.7$ m/s iken doğuya teğetsel fırlatmada $u=465$ m/s'dir.
Wikipedia'nın 10.735 / 11.665 km/s değerleri de $11.2\mp0.465$ (doğrusal, doğru form) kullanır; $\mu/R$ ile
daha duyarlı hesap 10.7148 / 11.6450 km/s verir [18].

### 5.6 Yörünge hızı, "yüzeye göre hız" ve sayısal tablo

Yüzeyde dairesel yörünge için $v_c(R)=\sqrt{\mu/R}=7.90537$ km/s. 100 km irtifada $v_c(6478.137)=7.84411$ km/s.
Yüzeyde doğuya yatay fırlatma $v_{\rm rel}=v_c-u$ ise **inertial** hız $v_c$ olur: ekvatorda
$7.9054-0.4651=$ **7.4403** km/s (batıya 8.3705). Dikkat: bu "yüzeye göre 7.44 km/s" değeri 100 km yükseklikten
değil, **sıfır irtifadan** ve **yörünge düzlemi = ekvator** kabulüyle hesaplanmıştır (yüzeyi sıyıran yörünge;
gerçekte atmosfer/engebelik). Enlem $\varphi$'de yüzeyden doğuya yatay fırlatma, eğimi $\varphi$ olan bir yörünge verir
(düzlem merkez ve hız vektörünü içerir); $i=\varphi$ [32].

**Tablo 5.1 — Gereken yüzeye-göre yatay hızlar (km/s), küresel Dünya.**
$u=u(\varphi)$. "Dairesel/Kaçış doğu" $=v_{\rm in}-u$, "batı" $=v_{\rm in}+u$; "kuzey" sütunu $\sqrt{v_{\rm in}^2-u^2}$;
"Kaçış dikey" aynı dik kareköktür. Son satır $h=400$ km için $v_{\rm in}=v_c(6778.137)$ ve $v_{\rm esc}(6778.137)$.

| $\varphi$ | $u$ | $v_{\rm in}$ | Dairesel doğu | Dairesel batı | Dairesel kuzey | $v_{\rm esc}$ | Kaçış doğu | Kaçış batı | Kaçış dikey |
|---|---|---|---|---|---|---|---|---|---|
| $0°$ | 0.4651 | 7.9054 | **7.4403** | 8.3705 | 7.9190 | 11.1799 | **10.7148** | **11.6450** | 11.1702 |
| $28.5°$ | 0.4087 | 7.9054 | 7.4966 | 8.3141 | 7.9159 | 11.1799 | 10.7711 | 11.5886 | 11.1724 |
| $45°$ | 0.3289 | 7.9054 | 7.5765 | 8.2342 | 7.9122 | 11.1799 | 10.8510 | 11.5088 | 11.1750 |
| $51.6°$ | 0.2889 | 7.9054 | 7.6165 | 8.1943 | 7.9106 | 11.1799 | 10.8910 | 11.4688 | 11.1761 |
| $0°$, $h=400$ | 0.4651 | 7.6686 | 7.2035 | 8.1337 | 7.6826 | 10.8450 | 10.3799 | 11.3101 | 10.8350 |

Okuma notu: dönme kazancı doğuya kaçışta tam $u$ (=0.465 km/s, $v_{\rm esc}$'in %4.2'si); dikey/kuzey
fırlatmada aynı kazanç yalnız ~9.7 m/s (dönmenin enerjisine $\tfrac12u^2$/$\mu/R=0.17\%$). Kaçış enerjisi
açısından dönmenin payı $\tfrac12u^2=0.108$ MJ/kg'e karşı $\mu/R=62.49$ MJ/kg'dır [23].

### 5.7 "Dönen Dünya'da hareketsiz bırakılan cisim"

Yüzeyde durgun cisim: $\mathbf v_{\rm rel}=0$, $\mathbf v_{\rm in}=u\,\hat{\mathbf e}$ ($u=465.1$ m/s).
Bu hız $v_c(R)=7905$ m/s'in %5.88'idir [23]. Özgül enerji $\varepsilon=\tfrac12u^2-\mu/R=-62.387$ MJ/kg;
yarı-büyük eksen $a=-\mu/(2\varepsilon)=3194.6$ km $<R$ → **yörünge gezegenin içine girer** (suborbital).
Elips: $e=0.99654$, $r_a=R$, $r_p=2a-r_a=11.06$ km, periyot 1796.9 s (≈30 dk). Yani cisim, neredeyse radyal
bir "atış" yörüngesindedir; onu yüzeyde tutan şey **normal kuvvet**tir (ağırlığı $mg_{\rm eff}$).
Bu yüzden "dünyada duran bir taş yörüngede midir?" sorusunun dürüst cevabı: *teknik olarak evet, ama
merkezden 3195 km yarıçaplı, gezegenin içinden geçen bir elips üzerinde; destek kalkınca düşer.*
Aynı durum $h=100$ km'de durgun bırakılan cisim için: $a=3245.0$ km, $r_p=11.77$ km, düşüş 145.0 s,
doğu kayması 702 m (§7.2, §10).

### 5.8 Dönen gezegende "yüzeye göre hız" özeti (karar tablosu)

| Soru | Kullanılacak hız | Gerekçe |
|---|---|---|
| Yörüngeyi çöz (Kepler, vis-viva, kaçış) | $\mathbf v_{\rm in}$ | $\mu$ merkezli iki-cisim, inertial çerçeve |
| Fırlatıcının vermesi gereken $\Delta v$ | $\mathbf v_{\rm rel}$ | §5.4, (6.17) |
| Atmosfer sürüklemesi | $\mathbf v_{\rm rel}$ | Hava zeminle birlikte döner (`08`) |
| Yer istasyonundan görüş/ground track | $\mathbf v_{\rm rel}$, $\lambda_{\rm rot}$ | Dönen Dünya sabit (`03`, §8) |
| Jacobi/enerji denetimi | ikisi de (ilişki (6.11)) | $E_{\rm rot}$ |

---

## 6. Etkin yerçekimi, ayrılma hızı ve jeosonron yörünge

### 6.1 Yüzeyde etkin yerçekimi (küresel dönen model)

Yüzeyle birlikte dönen (durgun) cisim için $\mathbf a_{\rm rel}=0$; (6.4)'ten destek kuvveti:

$$
\mathbf g_{\rm eff}\equiv-\frac{\mathbf F_{\rm destek}}{m}
=\underbrace{-\frac{\mu}{R^2}\hat{\mathbf r}}_{\text{çekim}}
\;+\;\underbrace{\Omega^2R\cos\varphi\,\hat{\mathbf s}}_{\text{merkezkaç, dışa}}
\tag{6.18}
$$

Yerel ENU bileşenleri (radyal dışa $+$, $s$ boyunca):

$$
g_{\rm eff,r}=-\frac{\mu}{R^2}+\Omega^2R\cos^2\varphi,\qquad
g_{\rm eff,h}=+\Omega^2R\sin\varphi\cos\varphi\ \ (\text{ekvatora doğru}).
\tag{6.19}
$$

Büyüklük $g_{\rm eff}\approx\mu/R^2-\Omega^2R\cos^2\varphi$; yatay bileşen küçük olduğundan şakül
sapması $\alpha\approx\Omega^2R\sin\varphi\cos\varphi/(\mu/R^2)$, $\varphi=45°$'de maksimum
**0.099°** (0.001 73 rad) [4][34].

| $\varphi$ | $-\Omega^2R\cos^2\varphi$ (m/s²) | $g_{\rm eff,r}$ (m/s²) | yatay bileşen (m/s²) |
|---|---|---|---|
| $0°$ | $-0.033916$ | **9.76437** | 0 |
| $28.5°$ | $-0.02620$ | 9.77209 | 0.01419 |
| $45°$ | $-0.01696$ | 9.78133 | 0.01696 |
| $51.6°$ | $-0.01308$ | 9.78520 | 0.01649 |
| $90°$ | 0 | **9.79829** | 0 |

Gerçek Dünya (NASA): ekvator 9.780, kutup 9.832 m/s² [23]. Küresel model ekvatoru **9.764** verir; farside ders notu aynı ifadeyi $g'\simeq9.82-0.0338\cos^2\lambda$
olarak verir [9];
aradaki ~0.016 m/s² fark **basıklıktan** gelir (ekvator $\approx21$ km dışarıda; ayrıca kütle fazlası
ekvator kuşağında). Öğretici: "dönme düzeltmesi 0.034 m/s², gözlenen kutup–ekvator farkı 0.052 m/s²";
yani farkın ~2/3'ü dönme, ~1/3'ü şekil. Bu ayrımın tamamı `07-basiklik-j2.md`.

**Durgun yüzey koşulu.** (6.18)'de $\varphi=0$ için $g_{\rm eff}\ge0$ gerekir:
$\mu/R^2\ge\Omega^2R$ ⇔ $\Omega\le\sqrt{\mu/R^3}=\Omega_{\max}$ (§6.2). Bu sağlandıkça yüzeydeki her nokta
dengededir (normal kuvvet farkı sağlar); kutupta merkezkaç yoktur.

### 6.2 Ayrılma (breakup) açısal hızı

Ekvator yüzeyindeki cismin "ağırlıksız" olması: $\Omega^2R=\mu/R^2$:

$$
\boxed{\;\Omega_{\max}=\sqrt{\frac{\mu}{R^3}}=\sqrt{\frac{g}{R}}=\sqrt{\frac{4\pi G\rho}{3}}\;}
\qquad
\boxed{\;T_{\min}=\frac{2\pi}{\Omega_{\max}}=\sqrt{\frac{3\pi}{G\rho}}\;}
\tag{6.20}
$$

Türetim: $M=\tfrac43\pi R^3\rho$; $\Omega^2=\mu/R^3=G\cdot\tfrac43\pi\rho$. Dikkat: **$T_{\min}$ yalnız
yoğunluğa bağlıdır** ($R$'den bağımsız) — Kepler'in üçüncü yasasının doğrudan sonucudur; yüzeyi sıyıran
dairesel yörüngenin periyoduna eşittir [37][42][41].

Pratik biçim ($\rho$ g/cm³): $T_{\min}\,[\text{h}]=3.301/\sqrt{\rho\,[\text{g/cm}^3]}$.
Kontrol: $\rho=5.514$ → **1.4057 h = 84.49 dk**.

| Cisim | $\rho$ (kg/m³) | $T_{\min}$ (h) | Gözlenen dönme periyodu | Oran $T_{\rm göz}/T_{\min}$ |
|---|---|---|---|---|
| Dünya | 5514 | **1.406** | 23.9345 h | 17.0 |
| Mars | 3933 | 1.664 | 24.623 h | 14.8 |
| Ay | 3344 | 1.805 | 27.32 gün (kilitli) | 363 |
| Jüpiter | 1326 | 2.867 | 9.925 h | 3.46 |
| Ceres | 2162 | 2.245 | 9.07 h | 4.04 |
| $\rho=3$ g/cm³ (tipik kaya) | 3000 | 1.906 | — | — |

**Uyarı — model sınırı.** (6.20) **sert/rijit küre** varsayar: kütle dağılımı bozulmaz. Gerçekte büyük
cisimler akışkan gibi davranır; şekil basıklaşır (Maclaurin) ve kütle kaybı bu eşikten **daha düşük**
açısal hızda başlar. Weidenschilling (1981) akışkan "moloz yığını" cisimlerde sınırın Jacobi elipsoidi/
fisyon ile **yüzey yörünge frekansının yaklaşık yarısı** olduğunu, gözlenen ~4 saatlik sınırın
$\rho\approx3$ g/cm³'e karşılık geldiğini belirtir [36]. Küçük/kohezyonlu cisimler daha hızlı dönebilir;
ana kuşak asteroitlerinde gözlenen "2.2 saat spin bariyeri" yoğunluğu ~3 g/cm³ varsayımıyla
hesaplanmıştır [38]. Dünya'nın durumu: $\Omega/\Omega_{\max}=0.05883$; $\Omega^2R^3/\mu=3.46\times10^{-3}$
— rahatça kararlı.

### 6.3 Jeosonron (geostationary) yörünge

Dönen çerçevede **durgun** bir yörünge: $\mathbf v_{\rm rel}=0$, $\ddot{\mathbf r}=0$; (6.4) ⇔
$\Omega^2s\,\hat{\mathbf s}=\mu\mathbf r/r^3$. Bu, $\hat{\mathbf z}$'a dik bir düzlemde ($z=0$, ekvator) ve
$s=r$ için çözülür:

$$
\boxed{\;r_{\rm geo}=\left(\frac{\mu}{\Omega^2}\right)^{1/3},\qquad
T_{\rm geo}=\frac{2\pi}{\Omega}=T_{\rm sid},\qquad
v_{\rm geo}=\sqrt{\frac{\mu}{r_{\rm geo}}}=(\mu\Omega)^{1/3}\;}
\tag{6.21}
$$

Jeosonron ($r_{\rm geo}\approx6.61R_\oplus$, farside notunda 6.62 $R_\oplus$ [11] ve [35]) aynı zamanda $\Phi_{\rm eff}$'in ekvator düzlemindeki **durgun noktasıdır**:
$d\Phi_{\rm eff}/ds=0$ → $\mu/s^2=\Omega^2s$ → $s=r_{\rm geo}$. İkinci türev
$d^2\Phi_{\rm eff}/ds^2=-2\mu/s^3-\Omega^2<0$: $\Phi_{\rm eff}$ burada $s$ yönünde **maksimum**, $z$ yönünde
minimumdur → **eyer noktası**; dönen çerçevede radyal yönde **kararsız** (doğu–batı kayması büyür), dikey
yönde kararlıdır. CR3BP'deki $L_1,L_2$ eyerlerinin tek-kütleli analogudur [12][14]. (İnertial çerçevede
"kararsızlık" sadece komşu bir elipse geçiştir; itki olmadan sapma büyür.)

| | Dünya | Mars | Jüpiter |
|---|---|---|---|
| $\mu$ (km³/s²) | 398 600.4418 | 42 828.375 | 126 686 534 |
| Dönme periyodu | 86 164.09 s (23.9345 h) | 88 642.66 s (24.623 h) | 35 730 s (9.925 h) |
| $R_{\rm ekv}$ (km) | 6378.137 | 3396.2 | 71 492 |
| $r_{\rm geo}$ (km) | **42 164.17** | **20 427.68** | 160 009 |
| İrtifa (km) | **35 786.04** | **17 031.48** | 88 517 |
| $v_{\rm geo}$ (km/s) | 3.0747 | 1.4480 | 28.14 |
| $T_{\rm geo}$ | 1436.07 dk | 1477.38 dk | 595.5 dk |

Dünya değerleri [19][23]; Mars değerleri NASA areostationary raporunda 20 428 km / 17 031.5 km [26], bağımsız
araştırma tablosunda 20 427.7 km [27] ve Wikipedia maddesinde 20 428 km / 17 032 km [22]; Mars girdileri
(Mars $\mu$, $R$, dönme periyodu) NASA Mars föyünden [24]. Jüpiter satırı NASA Jüpiter föyü girdileriyle [25] **kendi hesabımızdır**
(satırdaki 88 517 km, halk arasında dolaşan 89 195 km'den farklıdır; fark muhtemelen kullanılan gün
uzunluğundan).

**Tekillik/koşullar.** Belirli bir $\Omega$ için jeosonron **tek bir yarıçapta** ve yalnız **ekvator
düzleminde** vardır. Eğik jeosenkron yörünge ground track'te **sekiz** çizer; elips olan jeosenkron
yörünge doğu–batı salınır [20]. Dairesel olmayan ya da eğik yörüngede "sabit" değildir; itki (station-keeping)
gerekir [19] (gerçek Dünya'da $J_2$, Güneş/Ay ve ekvator üç eksenliliği kaydırır; `07`).

---

## 7. Dönen çerçevede serbest bırakılan cisimler

### 7.1 "Doğuya giden cisim neden hafifler / yükselir?" — Eötvös etkisi

Dönen çerçevede doğuya $v_e$ hızıyla giden cismin Coriolis ivmesi $-2\boldsymbol\Omega\times\mathbf v_{\rm rel}$'in
**yukarı** bileşeni:

$$
a_{\rm E\ddot{o}tv\ddot{o}s}=2\Omega\,v_e\cos\varphi
\qquad(\text{doğuya }+,\ \text{batıya }-)
\tag{6.22}
$$

(Türetim: $\boldsymbol\Omega=\Omega(0,\cos\varphi,\sin\varphi)_{\rm ENU}$, $\mathbf v=v_e\hat{\mathbf e}$ →
$\boldsymbol\Omega\times\mathbf v=\Omega v_e(0,\sin\varphi,-\cos\varphi)$ → $-2\times$ = yukarı $+2\Omega v_e\cos\varphi$,
güneye $-2\Omega v_e\sin\varphi$.) Bu, ölçülen ağırlığı **azaltır**; batıya gidişte artırır [21][17].
İnertial açıklama: doğuya gitmek toplam çevresel hızı $u+v_e$'ye çıkarır, dairesel yörünge hızına yaklaşır,
gereken merkezcil kuvvetin daha büyük kısmı çekimden karşılanır → desteğin payı azalır [21].
Büyüklük: $v_e=100$ m/s, ekvatorda $2\Omega v_e=0.0146$ m/s² ($g$'nin %0.15'i); 250 m/s, $20°$'de ~0.49 kg'lık
70 kg yolcu farkı (kaynak örneği) [21]. **"Yükselir" ifadesinin doğru okunuşu:** aynı yerde kalacak şekilde
desteklenmesi gerekirse normal kuvvet azalır; serbest bırakılırsa cisim (yerel yörüngesinin apojesine yakın
olduğundan) yukarı doğru "kalkmaya" değil, **daha yavaş düşmeye** başlar; dairesel hıza ulaşana dek yükselir.
Uydu fırlatmasında doğuya fırlatmanın kazancı bu etkinin integral hâlidir [32].

### 7.2 Düşen cismin doğuya sapması

Yükseklik $h$'den durgun bırakılan cisim ($t\ll 1/\Omega$, sapma $\ll h$):

$$
a_{\rm doğu}=2\Omega\,v_z\cos\varphi=2\Omega g t\cos\varphi
\;\Rightarrow\;
v_{\rm doğu}=\Omega g t^2\cos\varphi,\quad
x_{\rm doğu}=\tfrac13\Omega g t^3\cos\varphi
=\tfrac13\Omega\cos\varphi\sqrt{\frac{8h^3}{g}} .
\tag{6.23}
$$

Kaynaklar bu standart sonucu aynı katsayıyla verir [28][29][10]; $t=\sqrt{2h/g}$ [5].
Sayılar (ekvator, $g=9.7644$): $h=100$ m → $t=4.53$ s, **2.2 cm** doğu (45°'de 1.6 cm; kutuplarda 0);
$h=100$ km → $t\approx143$ s (sabit-$g$), sapma ~0.70 km. Bizim RK4/DOP853 entegrasyonu 100 km için
$t=145.0$ s, **702 m** doğu, $E_{\rm rot}$ kayması $10^{-13}$ (§10). Fiziksel neden iki dilden aynı:
inertialde düşerken $h=uR=\Omega R^2$ sabit, açısal hız $\Omega R^2/r^2>\Omega$ → zeminden önde;
dönen çerçevede $v_z<0$ için Coriolis doğuya. (Kütlesel çekim merkezine doğru düşüşte hep doğuya;
güney yarımkürede de doğuya — $\cos\varphi>0$.) Dikey hız büyükse ($v_z$ ilk hız) ikinci derece terimler
ve $v_z$'nin kendi Coriolis'i işin içine girer. Sayısal duyarlılık uyarısı: NASA GRC sayfasındaki örnek
$\Omega$ için $7.27\times10^{-7}$ yazmış ve 0.16 mm bulmuştur; doğru $\Omega$ ile 100 m, 42° için ~1.6 cm'dir
[28] — **formülü al, sayısal örneği kullanma.**

### 7.3 Yatay harekette Coriolis sapması

Yatay hız $v$ için $f=2\Omega\sin\varphi$ (Coriolis parametresi); kuzey yarımkürede **sağa**, güneyde sola,
ekvatorda sıfır (parçacık ekvatorda kalırsa). Atalet çemberi yarıçapı $R_{\rm inerc}=v/f=v/(2\Omega\sin\varphi)$; dönüş periyodu
$T_{\rm i}=\pi/(\Omega\sin\varphi)$ (atalet çemberi). Hava/kasırga yönlenmesi bu terimle açıklanır [4][2].
Dönen gezegende "serbest" yatay hareket **eksenel simetrik değildir**: momentum korunumu cismi kendi
dairesel yörüngesine gönderir; bu, haritada eğri yollar demektir.

### 7.4 Dikey atış: neden batıya düşer?

Ekvatorda dikey $v_0$ ile atılan cisim yükselirken açısal momentumu $h_z=Ru$ sabittir; $r$ büyüdükçe
açısal hız $\Omega R^2/r^2$ **küçülür**, zemin ise $\Omega$'da kalır → cisim **geri kalır (batıya)**;
inişte de aynı fazla gerilik toplanır. Dönen çerçevede: yükselirken Coriolis **batı**, inerken doğru;
ancak yükselme süresince oluşan hız kaybı inişte tam kapanmaz. İkinci mertebeden sonuç (ekvator, küçük
$v_0$, $g$ sabit) [43][29]:

$$
x_{\rm batı}=\frac{4}{3}\frac{\Omega v_0^3}{g^2}\qquad(\text{doğuya }-, \text{ batıya }+)
\tag{6.24}
$$

Sayılar (bizim entegrasyon, ekvator): $v_0=0.1$ km/s → **1.03 m batı**, uçuş 20.5 s, tepe 0.51 km;
$v_0=1$ km/s → **1.03 km batı**, uçuş 207 s, tepe 51.6 km; $v_0=3$ km/s → 30 km batı, 679 s, tepe 497 km.
Ölçek kontrolü: bir $h$ yüksekliğine çıkıp dönen atışta sapma, aynı yükseklikten düşmeye göre **4 kat
büyük ve ters yöndedir** ($h=100$ m: düşme 2.2 cm doğu, atış 8.8 cm batı) [43].
(Atış $h$'tan yapılıp $h$'a değil yere göre kıyaslanırsa ara değerler; "$v_0=\sqrt{2gh/3}$" özel hâli eşitliği
sağlar [43] — proje için ilgi çekici değil.)

### 7.5 Foucault sarkacı (kısa)

Küçük salınım, $\hat{\mathbf z}$ dönme ekseninde enlem $\varphi$: düzlem dönen çerçevede
$\Omega_z=\Omega\sin\varphi$ açısal hızıyla döner

$$
T_{\rm F}=\frac{2\pi}{\Omega\sin\varphi}=\frac{23.9345}{\sin\varphi}\ \text{h}\quad(\text{yıldız günü}),
\tag{6.25}
$$

[7][6]. Kutupta düzlem inertial uzayda sabit (24 h'de bir tur); ekvatorda dönen çerçevede dönmez
(ama inertialde zeminle birlikte 24 h'de bir döner). $45°$'de 33.9 h. Proje için bu, "dönen çerçeve
gerçek midir?" sorusunun laboratuvar kanıtıdır; hesaplama aracında gösterge olarak kullanılmaz.

### 7.6 Dönen gezegende dikey atış yörüngesi (inertial görünüm)

Ekvator, dikey $v_z$: $\mathbf v_{\rm in}=(v_z\hat{\mathbf x})+u\hat{\mathbf y}$; hız vektörü ve merkez
ekvator düzlemindedir → **yörünge ekvator düzleminde bir elipstir**. $h_z=Ru\approx2.97\times10^3$ km²/s $=2.97\times10^6$ m²/s çok
küçük; dışmerkezlik ~1'e yakındır (neredeyse radyal). Fırlatma noktası ne perige ne apojedir; cisim
$r=R$'ye **batıya kaymış** bir noktada döner. Yukarıdaki $v_0=1$ km/s örneği: tepe 51.6 km, uçuş 207 s,
iniş 1.03 km batı. "Yörüngeye girmek" için $v_z$'nin yatay bileşenle değiştirilmesi gerekir; dikey atış
**asla** dönen gezegende tam geri dönmez.

---

## 8. Dönen çerçevede yörüngelerin görünümü ve ground track

### 8.1 Dairesel ekvatoral yörünge: $n-\Omega$

$r$ yarıçaplı dairesel ekvatoral yörüngenin inertial açısal hızı $n=\sqrt{\mu/r^3}$. Dönen çerçevede
görünen açısal hız

$$
\omega_{\rm app}=n-\Omega,\qquad
T_{\rm app}=\frac{2\pi}{n-\Omega}=\frac{T}{1-T/T_{\rm sid}},
\tag{6.26}
$$

işareti $r>r_{\rm geo}$'da negatiftir → prograde yörünge **batıya** gidiyormuş gibi görünür
("apparent retrograde") [20].

| İrtifa $h$ | $T$ (dk) | $\Delta\lambda$ / tur | $T_{\rm app}$ (dk) | Görünüm |
|---|---|---|---|---|
| 0 (yüzeyi sıyıran) | 84.49 | $-21.18°$ | 89.8 | prograde (doğu), hızlı |
| 100 km | 86.48 | $-21.68°$ | 92.0 | prograde |
| 400 km (ISS sınıfı) | 92.56 | $-23.20°$ | 98.9 | prograde |
| 20 200 km (GPS sınıfı) | 718.70 | $-180.17°$ | 1438.7 | yarı-hızlı; her tur karşı yarımküre |
| 35 786 km (GEO) | 1436.07 | $-360.00°$ | $\infty$ | **durgun** |
| 50 000 km | 2220.37 | $-556.61°$ | $-4065$ (ters yön) | **apparent retrograde** |

Son satırda $\Delta\lambda=-556.6°$ = batıya 196.6° net; işaret dönüşümü $n<\Omega$'dan. Bu tablo, "gezegen
dönerken yörünge düzlemi sabit" ilkesinin dönen çerçeve tercümesidir: her turda zemin $\Omega T$ kadar
doğuya gider, cisim aynı yerde kalır → çerçevede $\Omega T$ batıya kayma.

### 8.2 Elips: rozet (rosette)

Ekvatoral elipsin inertial uzayda apsis doğrultusu sabittir; dönen çerçevede doğrultu $-\Omega$ hızıyla
döner. Yani dönen çerçevede **yavaşça geri dönen bir elips** görülür; tam kapanma ancak her turda dönen
açı $2\pi$'nin rasyonel katıysa ($\Omega T=2\pi\,p/q$, yani $T/T_{\rm sid}=p/q$). Aksi hâlde yörünge bir
**rozet** çizer ve bir halka bölgesini doldurur. Örnek: $a=10\,000$ km, $e=0.2$ ekvatoral elips:
$T=165.87$ dk, $T/T_{\rm sid}=0.11550$, tur başına geri dönme $\Omega T=41.58°$ → yaklaşık 8.66 turda bir
tam tur; pratikte kapanmaz, rozet görünür. Bu, "Kepler elipsi dönen çerçevede rozet çizer" ifadesinin
tam anlamıdır. (Pertürbasyonlu gerçek yörüngelerde apsis kayması — `07` — inertial uzayda da rozet üretir;
iki etki eklenir.)

### 8.3 Eğik yörünge ve ground track

Eğim $i$ olan dairesel yörünge: dönen çerçevede (ve haritada) **sinüs dalgası/S eğrisi**; en yüksek enlem
$i$, her turda batıya $\Delta\lambda$ kayar. Eğik jeosenkron yörünge **sekiz** çizer [20]. Yörünge düzlemi
inertial uzayda "hareketsizdir"; zemin onun altında doğuya döner → sıradaki tur önceki izin **batısına**
düşer [30]. JAXA: 90 dk'lık ISS için kayma $360°\times90/1440=22.5°$/tur; 16 turda bir aynı yerin üzerinde
[31]. Bizim 400 km hesabı (yıldız günü ile) 23.2°/tur; fark yıldız günü/güneş günü ve $i$'ye bağlıdır.

### 8.4 Çok turlu tekrar (repeat ground track)

Saf Kepler'de tam tekrar koşulu rasyonellik:

$$
\frac{T}{T_{\rm sid}}=\frac{k}{D}\quad(k,D\ \text{aralarında asal})
\;\;\Longleftrightarrow\;\;
D\ \text{yıldız gününde}\ k\ \text{tur} .
\tag{6.27}
$$

Yörünge periyodu serbestçe seçilemediğinden yarıçap **kesikli** değerler alır: $T_{\rm node}=T_{\rm sid}\,D/k$
($J_2$ yokken düğüm periyodu $T$'dir). $J_2$ varsa düğüm gerilemesi eklenir [15][20]:

$$
\frac{\dot M+\dot\omega}{\omega_\oplus-\dot\Omega_{\rm node}}=\frac{k}{D}
\quad(\text{nodal periyotlu tekrar; }J_2\text{ düğüm presesyonu dahil})
\tag{6.28}
$$

Gerçek örnek: Landsat 16 günde bir tekrarlar (233 tur) [40][45]; GPS 12 saatlik yörüngede her turda karşı
yarımküreye geçer; jeostasyoner $T=T_{\rm sid}$ ($k=D=1$) tekrarın özel hâlidir. Proje için: "çok tur"
modunda ground track ve tekrar periyodu bu iki denklemle raporlanır; $J_2$ kapalıysa (6.27), açıksa (6.28).

---

## 9. Sayısal örnekler (derli toplu)

Aşağıdakilerin tamamı §0 sabitleriyle hesaplandı; dönen çerçeve entegrasyonu §10'daki Python iskeletiyle
doğrulandı. Gerçek gezegen değerleri değil, **küresel model** sonuçlarıdır (atmosfer yok, $J_2$ yok).

| # | Örnek | Sonuç |
|---|---|---|
| 1 | Ekvator yüzey hızı $u=\Omega R$ | 465.101 m/s (1674.4 km/h) |
| 2 | Yüzeyi sıyıran dairesel hız | 7.90537 km/s; doğuya yüzeye göre 7.44026; batıya 8.37047 |
| 3 | 100 km'de dairesel hız | 7.84411 km/s; doğuya 7.37172; batıya 8.31651 |
| 4 | Ekvatordan doğuya kaçış (rel) | **10.7148 km/s** (inertial 11.1799) |
| 5 | Ekvatordan batıya kaçış (rel) | **11.6450 km/s** |
| 6 | Ekvatordan dikey kaçış (rel) | 11.1702 km/s (kazanç 9.7 m/s) |
| 7 | Yanlış "$\sqrt{v_{\rm esc}^2-u^2}-u$" | 10.7051 km/s → 9.7 m/s eksik |
| 8 | Ekvatorda durgun cismin yörüngesi | $a=3194.6$ km, $e=0.99654$, $r_p=11.06$ km, $T=1796.9$ s |
| 9 | 100 km'de durgun bırakılan cisim | $a=3245.0$ km, $r_p=11.77$ km; düşüş 145.0 s; doğu 702 m |
| 10 | $g_{\rm eff}$ ekvator / kutup (model) | 9.76437 / 9.79829 m/s² (gerçek 9.780/9.832) |
| 11 | Dönme düzeltmesi $\Omega^2R$ | 0.033916 m/s²; yatay bileşen maks. 0.01696 (45°) |
| 12 | Ayrılma periyodu (Dünya) | 84.49 dk = 1.4057 h; $\Omega_{\max}=1.2394\times10^{-3}$ rad/s |
| 13 | Dünya'nın dönme payı | $\Omega/\Omega_{\max}=0.05883$; $\Omega^2R^3/\mu=3.46\times10^{-3}$ |
| 14 | Jeosonron | 42 164.17 km; irtifa 35 786.04 km; 3.07466 km/s; 1436.07 dk |
| 15 | Mars areostationary | 20 427.68 km; irtifa 17 031.48 km; 1.44796 km/s |
| 16 | 100 m'den düşme (ekvator) | 4.526 s; doğuya 2.20 cm |
| 17 | 100 m yüksekliğe dikey atış | batıya 8.8 cm (düşmenin 4 katı, ters yön) |
| 18 | 1 km/s dikey atış | 207.0 s uçuş; tepe 51.6 km; batıya 1.03 km |
| 19 | Eötvös, $v_e=100$ m/s ekvator | 0.0146 m/s² yukarı (%0.15 $g$) |
| 20 | Foucault periyodu | 23.9345 h / sin$\varphi$; kutup 23.93 h, 45° 33.85 h |
| 21 | 400 km yörünge | $T=92.56$ dk; ground-track kayması $-23.20°$/tur |
| 22 | 50 000 km dairesel | $T=2220.4$ dk; dönen çerçevede ters yönde $T_{\rm app}=-67.8$ h |

---

## 10. Python notları

### 10.1 Tasarım kararları

1. **Durumu inertial çerçevede sakla**, dönen çerçeveyi yalnız görüntüleme/atmosfer için türet. Bu, $E$ ve
   $\mathbf h$'ın yanında $E_{\rm rot}$'u da (6.11 ile) izlemeye izin verir ve dönüşüm hatası birikmesini
   önler. Dönen çerçevede entegre edilecekse (6.10) her adımda hesaplanıp sabitliği denetlenir; kısa
   testlerimizde her iki yolda da $|\Delta E_{\rm rot}|<10^{-12}$ km²/s² kaldı ama uzun yaylarda inertial
   tercih edilir.
2. **Integratör:** `DOP853`, `rtol=atol=1e-12`; olay (yüzeye çarpma) için `events` ve `max_step` (olay
   ıskalamasın). RK4 sabit adım eğitim/doğrulama için yeterlidir (sıra-doğruluk testi `11`).
3. **Mod seçimi:** tek bir `spin` çarpanı — 0 = sabit gezegen, 1 = dönen, 1 + $J_2$ potansiyeli = dönen+basıklık
   (`07`). Her modda **aynı** durum vektörü ve aynı çıktı şeması kullanılır; yalnız ivme fonksiyonu değişir:
   `acc += -2*cross(Om, v) - cross(Om, cross(Om, r))` (spin=0'da `Om=0` olduğundan otomatik kaybolur).
4. **Başlangıç durumu** ENU'dan azimutla kurulur (§5.1-5.4, (6.17) ile teşhis): `az` kuzeyden doğuya;
   doğu = 90°, batı = 270°, kuzey = 0°. Hızın yukarı bileşeni `v_up` ayrı parametredir; dikey atışta
   $v_{\rm rel}$'in tek bileşeni budur.
5. **Jacobi denetimi:** $E_{\rm rot}=\tfrac12|\mathbf v_{\rm rel}|^2-\mu/r-\tfrac12\Omega^2s^2$; ayrıca
   $E_{\rm in}-\Omega h_z$ ile karşılaştır (özdeşlik (6.11)) — iki formül aynı sayıyı vermeli.

### 10.2 Doğrulanmış iskelet

```python
# donen_cerceve.py  (numpy + scipy; çıktılar 2026-12-27'de bu makinede alındı)
import numpy as np
from scipy.integrate import solve_ivp

MU, R, OM = 398600.4418, 6378.137, 7.2921150e-5   # km^3/s^2, km, rad/s

def site_state(lat_deg, alt_km, az_deg, v_kms, v_up_kms=0.0, spin=1.0):
    """Yerel ENU hızından ECI durumu. az: kuzeyden doğuya (doğu = 90 deg)."""
    phi = np.radians(lat_deg)
    r = R + alt_km
    u_r = np.array([np.cos(phi), 0.0, np.sin(phi)])      # yukari (radyal)
    e_h = np.array([0.0, 1.0, 0.0])                      # dogu
    n_h = np.array([-np.sin(phi), 0.0, np.cos(phi)])     # kuzey
    A = np.radians(az_deg)
    v_rel = v_kms*(np.sin(A)*e_h + np.cos(A)*n_h) + v_up_kms*u_r
    Om = np.array([0.0, 0.0, spin*OM])                   # spin=0 -> sabit gezegen
    r_vec = r*u_r
    return r_vec, v_rel, v_rel + np.cross(Om, r_vec), Om  # r, v_rel, v_in, Om

def rhs_rot(Om, mu=MU):
    """Alttaki durum: [r, v_rel] (dönen çerçeve)."""
    def f(t, y):
        r, v = y[:3], y[3:]
        rn = np.linalg.norm(r)
        return np.concatenate([v, -mu*r/rn**3
                                  - 2.0*np.cross(Om, v)
                                  - np.cross(Om, np.cross(Om, r))])
    return f

def jacobi(y, Om, mu=MU):
    r, v = y[:3], y[3:]
    return 0.5*(v @ v) - mu/np.linalg.norm(r) - 0.5*(Om @ Om)*(r[0]**2 + r[1]**2)

if __name__ == "__main__":
    # 100 km'de dönen çerçevede durgun bırak, temas anına kadar entegre et
    r0, vrel, vin, Om = site_state(0.0, 100.0, 90.0, 0.0)
    y0 = np.concatenate([r0, vrel])                 # NOT: dönen çerçevede v_rel!
    sol = solve_ivp(rhs_rot(Om), (0.0, 400.0), y0, method="DOP853",
                    rtol=1e-12, atol=1e-12, max_step=0.5,
                    events=lambda t, y: np.linalg.norm(y[:3]) - R)
    J = np.array([jacobi(sol.y[:, i], Om) for i in range(sol.y.shape[1])])
    y_hit = sol.y_events[0][0]
    print("temas t = %.3f s" % sol.t_events[0][0])                                # 144.999 s
    print("dogu kaymasi = %.1f m" % (np.arctan2(y_hit[1], y_hit[0])*R*1000))      # 702.3 m
    print("Jacobi araligi = %.2e" % np.ptp(J))                                    # 1.14e-13
```

Çıktı: `temas t = 144.999 s`, `dogu kaymasi = 702.3 m`, `Jacobi araligi = 1.14e-13`.
Doğrulama: aynı başlangıç RK4 ($h=0.05$ s) ile de 145.0 s / 702 m verir. Sıfır hızlı 100 m düşüş
(DOP853, çok küçük adım): 4.526 s ve 2.20 cm (RK4 $h=0.05$ s ile 4.55 s ve 2.24 cm — adım hatası ~%0.5);
1 km/s dikey atış: 207 s, −1.03 km (batı) — hepsi tablo 9 ile uyumlu.

### 10.3 Yapılacaklar / entegrasyon notları

- **Dönüşüm yardımcıları:** `to_rot(r_in, v_in, t)` = $\mathbf Q(-\Omega t)$ uygular ve (6.8)'i hesaplar;
  ground track için $\lambda=\operatorname{atan2}(y,x)-\Omega t$ (ya da ECEF rotasyonu), $\delta=\arcsin(z/r)$.
- **Enerji teşhisi (birim testi):** inertial entegrasyonda $|E(t)-E_0|/|E_0|<10^{-10}$, $|\mathbf h(t)-\mathbf h_0|<10^{-8}$;
  dönen çerçevede $|E_{\rm rot}(t)-E_{\rm rot,0}|<10^{-10}$; hepsi tek bir `pytest` dosyasında (`arac/tests`).
  Jacobi'yi hem (6.10) hem (6.11) ile hesapla, eşitliği `allclose` ile doğrula.
- **Atmosfer (`08`) açıksa:** sürükleme $\mathbf v_{\rm rel}$ ile hesaplanmalı (hava zeminle döner); inertial
  entegrasyonda $\mathbf v_{\rm rel}=\mathbf v_{\rm in}-\boldsymbol\Omega\times\mathbf r$.
- **Çarpışma (`10`):** yüzey normali radyal; sekme için yüzey hızı $\mathbf u$ hesaba katılır
  ($\mathbf v_{\rm rel}^{\pm}=\mathbf v_{\rm in}^{\pm}-\mathbf u$). Dönen yüzeyde sürtünme işi $E_{\rm rot}$'u
  değiştirir — Jacobi artık sabit değildir, test kapatılır.
- **Gösterge:** "jeosonron hızı" göstergesi $v_{\rm geo}=( \mu\Omega)^{1/3}$; "yüzey hızı" $u=\Omega R\cos\varphi$;
  "dönen çerçevede periyot" $T_{\rm app}=T/(1-T/T_{\rm sid})$ (işaretli); "ayrılma oranı" $\Omega/\Omega_{\max}$.
- **Türetilmiş mod:** `spin=0` seçildiğinde $E_{\rm rot}=E_{\rm in}$ olur (Ω=0) ve tüm dönen-çerçeve
  göstergeleri "yok" olarak işaretlenir.

---

## 11. Sık yapılan hatalar (bu notun "tuzak" listesi)

1. **Yüzeye-göre hızı Kepler'e sokmak.** Hiçbir yörünge hesabı $\mathbf v_{\rm rel}$ ile yapılmamalı;
   $v_{\rm esc}$, $v_c$, vis-viva, yörünge elemanları $\mathbf v_{\rm in}$ ister [32][18].
2. **Yanlış kaçış formülü.** $\sqrt{v_{\rm esc}^2-u^2}-u$ yanlış; doğuya teğetsel $v_{\rm esc}-u$, dikey
   $\sqrt{v_{\rm esc}^2-u^2}$, genel (6.17).
3. **Coriolis işaretini ters çevirmek.** Dönen çerçevede $-2\boldsymbol\Omega\times\mathbf v_{\rm rel}$;
   doğuya giden cisim **yukarı** itilir (Eötvös) [21]. Batıya yazarsan düşen cisim batıya sapar (yanlış).
4. **Merkezkaç potansiyelinin işaretini karıştırmak.** $\Phi_{\rm cf}=-\tfrac12\Omega^2s^2$ (küçültür);
   $E_{\rm rot}$'ta eksi işaretli; $\Phi_{\rm eff}$ maksimum değil minimum sanılmamalı (jeosonron $s$ yönünde
   maksimumdur, eyerdir).
5. **Yıldız günü yerine güneş gününü kullanmak.** 86 400 s %0.27'lik hata; GEO yarıçapı 42 240 km (360 km
   yanlış) çıkar [19]. Doğru: 23.9345 h = 86 164.09 s.
6. **GEO'yu "genel" sanmak.** Yalnız ekvator düzleminde ve tek yarıçapta; eğik jeosenkron **sekiz** çizer [19].
7. **"Dönen çerçevede enerji korunmaz" genellemesi.** Burada $E_{\rm rot}$ korunur; korunmayan inertial $E$'dir
   ama o da bu problemde ayrıca sabittir (simetrik potansiyel) [12].
8. **Dengenin $r_{\rm geo}$'da kararlı olduğunu sanmak.** Eyer noktasıdır; doğu–batı kayması büyür [14].
9. **"Yüzeyde duran cisim yörüngede değildir" ya da "ağırlıksızdır" demek.** İnertialde $u=465$ m/s küçük
   bir hızdır; yörünge gezegenin içinden geçer; onu normal kuvvet tutar (§5.7).
10. **Dönen çerçevede hızı $\mathbf v_{\rm in}$ olarak integrale vermek.** (6.4) $\mathbf v_{\rm rel}$ ister;
    ilk hız olarak $\mathbf v_{\rm in}$ verilirse yörünge ~$\Omega r$ kadar "fazla doğuya" gider
    (bizim ilk testte 69 km yerine 0.7 km bekleniyordu — fark tam $\Omega r t$).
11. **Yüzey hızını her enlemde 465 m/s sanmak.** $u=\Omega R\cos\varphi$; $51.6°$'de %38 eksik [32].
12. **Dönmenin yerçekimi alanını değiştirdiğini sanmak.** Küresel/dış alan dönmeden bağımsız; değişen yalnız
    enerji bütçesi ve çerçeve. Gerçek Dünya'da *şekil* dönerken bozulur ($J_2$, `07`).
13. **$g=9.81$'i $\mu/R^2$ yerine koymak.** 9.81 ölçülmüş etkin değerdir (ekvator/kutup ortalaması + basıklık);
    modelde $\mu/R^2=9.7983$, $g_{\rm eff,eq}=9.7644$. Tablolarda hangisinin kullanıldığını yaz.
14. **Breakup'ı gerçek gezegen şekliyle karşılaştırmak.** (6.20) sert küre içindir; akışkan cisimler daha
    düşük $\Omega$'da kütle kaybeder [36].
15. **Dönen çerçeve görselinde "rozet"i her yörüngede beklemek.** Dairesel ekvatoral yörünge dönen çerçevede
    **dairedir**; rozet elips + apsis kayması/tam kapanmama hâlidir.

---

## 12. Formül tablosu (hızlı başvuru)

| # | Bağıntı | Koşul / not |
|---|---|---|
| (6.2) | $\mathbf v_{\rm in}=\mathbf v_{\rm rel}+\boldsymbol\Omega\times\mathbf r$ | $\Omega$ sabit; merkez sabit |
| (6.3) | $\mathbf a_{\rm in}=\mathbf a_{\rm rel}+2\boldsymbol\Omega\times\mathbf v_{\rm rel}+\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r)$ | $\dot{\boldsymbol\Omega}=0$ |
| (6.4) | $\ddot{\mathbf r}=-\mu\mathbf r/r^3-2\boldsymbol\Omega\times\dot{\mathbf r}-\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r)$ | dönen çerçeve |
| (6.6) | $\Phi_{\rm cf}=-\tfrac12\Omega^2s^2$, $s=r\cos\varphi$ | merkezkaç potansiyeli |
| (6.7) | $\Phi_{\rm eff}=-\mu/r-\tfrac12\Omega^2s^2$ | statik, eksenel simetrik |
| (6.10) | $E_{\rm rot}=\tfrac12v_{\rm rel}^2-\mu/r-\tfrac12\Omega^2s^2$ | Jacobi integrali |
| (6.11) | $E_{\rm rot}=E_{\rm in}-\Omega h_z$ | küresel/eksenel potansiyel |
| (6.13) | $\mathbf u=\boldsymbol\Omega\times\mathbf r_0$, $u=\Omega R\cos\varphi$ | yüzey hızı |
| (6.14) | $\mathbf v_{\rm in}=\mathbf v_{\rm rel}+\mathbf u$ | fırlatma çevirisi |
| (6.17) | $v_{\rm rel}(A)=\sqrt{v_t^2-u^2\cos^2A}-u\sin A$ | yatay, azimut $A$ kuzeyden |
| — | $v_{\rm rel,e}=v_{\rm esc}-u$, $v_{\rm rel,w}=v_{\rm esc}+u$, $v_{\rm rel,\perp}=\sqrt{v_{\rm esc}^2-u^2}$ | $A=90°,270°$, dikey |
| (6.18) | $\mathbf g_{\rm eff}=-\frac{\mu}{R^2}\hat{\mathbf r}+\Omega^2R\cos\varphi\,\hat{\mathbf s}$ | dönen küre yüzeyi |
| (6.19) | $g_{\rm eff,r}=-\mu/R^2+\Omega^2R\cos^2\varphi$ | radyal bileşen |
| (6.20) | $\Omega_{\max}=\sqrt{\mu/R^3}=\sqrt{g/R}=\sqrt{4\pi G\rho/3}$, $T_{\min}=\sqrt{3\pi/(G\rho)}$ | sert küre |
| (6.21) | $r_{\rm geo}=(\mu/\Omega^2)^{1/3}$, $T=2\pi/\Omega$, $v=(\mu\Omega)^{1/3}$ | ekvatoral dairesel |
| (6.22) | $a_{\rm E\ddot{o}t}=2\Omega v_e\cos\varphi$ | doğuya + (yukarı) |
| (6.23) | $x_{\rm doğu}=\tfrac13\Omega g t^3\cos\varphi$ | serbest düşme, $t\ll1/\Omega$ |
| (6.24) | $x_{\rm batı}=\tfrac43\Omega v_0^3/g^2$ | dikey atış, ekvator, küçük $v_0$ |
| (6.25) | $T_{\rm F}=2\pi/(\Omega\sin\varphi)$ | Foucault |
| (6.26) | $\omega_{\rm app}=n-\Omega$, $T_{\rm app}=T/(1-T/T_{\rm sid})$ | dairesel ekvatoral |
| (6.27) | $T/T_{\rm sid}=k/D$ | tekrar eden ground track (Kepler) |
| (6.28) | $(\dot M+\dot\omega)/(\omega_\oplus-\dot\Omega_{\rm node})=k/D$ | $J_2$'li tekrar koşulu |

---

## 13. Proje için öneriler (özet)

1. **Varsayılan mod "dönen"** (gerçekçi Dünya) olsun; "sabit" mod bir anahtar (spin=0) ile aynı kod
   yolundan geçsin; "dönen+basıklık" `07`'den eklensin. Hepsinde durum inertial saklanır, çıktı dönen
   çerçevede de raporlanır.
2. **Fırlatma girişi** enlem, azimut, yüzeye-göre hız, yükseklik; içeride (6.14) ile inertial hıza çevrilir.
   Kullanıcıya "yüzeye göre" ve "inertial" hız yan yana gösterilir (en sık karışan şey).
3. **Göstergeler:** $u(\varphi)$, $v_{\rm in}$, $v_{\rm rel}$, $E_{\rm in}$, $E_{\rm rot}$, $h_z$, $T_{\rm app}$,
   $\Delta\lambda$/tur, $r_{\rm geo}$, $T_{\min}$, $\Omega/\Omega_{\max}$, Eötvös terimi.
4. **Doğrulama testleri:** (i) spin=0'da $E_{\rm rot}=E_{\rm in}$, (ii) spin=1'de $E_{\rm rot}$ sabit (6.10)=(6.11),
   (iii) düşen 100 m → 2.2 cm doğu, (iv) dikey 1 km/s → −1.03 km, (v) GEO'da inertial hız $=$ yüzey hızı,
   (vi) $r=r_{\rm geo}$'da $\omega_{\rm app}=0$.
5. **Dil:** terim tablosu (`13` notu) ile birlikte: "yüzeye göre hız / ground-relative speed", "inertial hız /
   inertial velocity", "Jacobi integrali / Jacobi integral", "etkin potansiyel / effective potential",
   "jeosonron / geostationary", "areostasyoner / areostationary (Mars)", "ayrılma hızı / breakup angular velocity",
   "Eötvös etkisi / Eötvös effect", "apparent retrograde / görünür ters hareket".

---

## Kaynaklar

**Ders notları, açık ders siteleri, üniversite materyali**

1. J. R. Taylor, *Classical Mechanics*, Bölüm 9 "Mechanics in Noninertial Frames" (§9.4–9.10 başlık listesi). https://henry.pha.jhu.edu/chapters.html
2. MIT OpenCourseWare, *8.01SC S22 Chapter 31: Non-Inertial Linear and Rotating Reference Frames* (dönen çerçevede ivme, merkezkaç ve Coriolis kuvvetleri). https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter31.pdf
3. D. Tong, *Classical Dynamics*, Ch. 7 "Rotating Frames", University of Cambridge (dönen çerçevede hareket denklemi, hayali kuvvetler). https://www.damtp.cam.ac.uk/user/reh10/lectures/ia-dyn-chapter7.pdf
4. D. Cline, *Variational Principles in Classical Mechanics*, §12.10 "Effective gravitational force near the surface of the Earth" (LibreTexts; $\mathbf g_{\rm eff}$, enlem bağımlılığı, şakül sapması). https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Variational_Principles_in_Classical_Mechanics_(Cline)/12:_Non-inertial_Reference_Frames/12.10:_Effective_gravitational_force_near_the_surface_of_the_Earth
5. D. Cline, aynı kitap, §12.11 "Free Motion on the Earth" (düşen cisimde doğuya sapma $\tfrac13\omega gt^3\cos\lambda$). https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Variational_Principles_in_Classical_Mechanics_(Cline)/12:_Non-inertial_Reference_Frames/12.11:_Free_Motion_on_the_Earth
6. D. Cline, aynı kitap, §12.13 "Foucault pendulum" (presesyon $\Omega_z=\Omega\sin\lambda$). https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Variational_Principles_in_Classical_Mechanics_(Cline)/12:_Non-inertial_Reference_Frames/12.13:_Foucault_pendulum
7. R. Fitzpatrick, *Newtonian Dynamics*, "Foucault Pendulum" (preesyon periyodu $T=2\pi/(\Omega\sin\lambda)$, 24 h/sinλ). https://farside.ph.utexas.edu/teaching/336k/Newton/node59.html
8. R. Fitzpatrick, "Co-Rotating Frame" (Jacobi integrali, $C=-2U-v^2$). https://farside.ph.utexas.edu/teaching/336k/Newton/node123.html
9. R. Fitzpatrick, *Celestial Mechanics*, "Centrifugal acceleration" (merkezkaç $\Omega^2R\cos\lambda$, $g'\simeq g-\Omega^2R\cos^2\lambda\simeq9.82-0.0338\cos^2\lambda$). https://farside.ph.utexas.edu/teaching/celestial/Celestial/node50.html
10. R. Fitzpatrick, *Celestial Mechanics*, "Coriolis force" (düşen cisimde $\tfrac13\Omega gt^3\cos\lambda$ doğuya). https://farside.ph.utexas.edu/teaching/celestial/Celestial/node51.html
11. R. Fitzpatrick, *Celestial Mechanics*, "Satellite orbits" ($r_{\rm geo}=(\mu/\Omega^2)^{1/3}=4.22\times10^7$ m $=6.62R_\oplus$). https://farside.ph.utexas.edu/teaching/301/lectures/node154.html
12. E. Chiang, *The Orbits of Stars* (Classical Mechanics), §3.3: dönen çerçevede Lagrangian, $H_{\rm J}=H-\boldsymbol\Omega\cdot\mathbf L$, $\Phi_{\rm eff}=\Phi-\tfrac12|\boldsymbol\Omega\times\mathbf x|^2$. https://w.astro.berkeley.edu/~echiang/classmech/gd2_chapter3.pdf
13. *Jacobi integral: A real-world application of the Lagrangian formulation*, arXiv:2312.15800 (Jacobi sabiti $C_{\rm J}$, dönen çerçeve). https://arxiv.org/html/2312.15800v1
14. D. Ghate, *The Circular Restricted Three-Body Problem* (ders notları: $\ddot{\mathbf r}+2\boldsymbol\Omega\times\dot{\mathbf r}=-\nabla\Phi_{\rm eff}$; "Coriolis iş yapmaz"; $C=2\Omega-v^2$). https://devendra-ghate.github.io/courses/sfm/sfm-slides/cr3bp.pdf
15. D. Ghate, *Ground Tracks* (inertial sabit elips + Dünya rotasyonu; tekrar koşulu $(\dot M+\dot\omega)/(\omega_\oplus-\dot\Omega)=k/D$). https://devendra-ghate.github.io/courses/sfm/sfm-slides/ground-tracks.pdf
16. MIT OpenCourseWare, *8.902 Astrophysics II, Lecture 11* (eksenel simetrik potansiyelde $L_z$ bir izole edici integraldir). https://ocw.mit.edu/courses/8-902-astrophysics-ii-fall-2004/15bf4ed2d8b1247fc667162259f251d0_lec11.pdf
17. W. Lowrie, *A Student's Guide to Geophysical Equations*, Cambridge University Press, 2011, §5 (Eötvös: $a_{\rm E\ddot{o}}=2v_E\omega_N$; doğuya + yukarı). https://www.cambridge.org/9780521183772

**Ansiklopedik / referans maddeler**

18. Wikipedia, *Escape velocity* ("From a rotating body": doğuya ≈10.735, batıya ≈11.665 km/s; yüzeye göre). https://en.wikipedia.org/wiki/Escape_velocity
19. Wikipedia, *Geostationary orbit* (42 164 km yarıçap, 35 786 km irtifa, 86 164.0905 s, 3074.6 m/s). https://en.wikipedia.org/wiki/Geostationary_orbit
20. Wikipedia, *Ground track* (apparent retrograde; tekrar koşulu; sekiz şekli). https://en.wikipedia.org/wiki/Ground_track
21. Wikipedia, *Eötvös effect* ($a_r=2\Omega u\cos\varphi+(u^2+v^2)/R$; doğuya ağırlık azalır). https://en.wikipedia.org/wiki/E%C3%B6tv%C3%B6s_effect
22. Wikipedia, *Areostationary orbit* (20 428 km, irtifa 17 032 km). https://en.wikipedia.org/wiki/Areostationary_orbit

**NASA / ESA / resmî**

23. NASA NSSDCA, *Earth Fact Sheet* (GM, yarıçaplar, yoğunluk, $g$, yıldız günü, kaçış hızı, $J_2$). https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
24. NASA NSSDCA, *Mars Fact Sheet*. https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html
25. NASA NSSDCA, *Jupiter Fact Sheet*. https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html
26. NASA NTRS, *Areostationary White Paper* (areostationary: $a=20\,428$ km, irtifa 17 031.5 km, $P=88\,642.663$ s). https://ntrs.nasa.gov/api/citations/20205005976/downloads/Areostationary%20White%20Paper%20-%20final%20version%20-%20amended%20head.pdf
27. *High-Precision Relativistic Time Scales for Mars Surface and Orbital Clocks*, arXiv:2606.13726 (Mars $\Omega$, $r_{\rm ASO}=20\,427.7$ km tablosu). https://arxiv.org/html/2606.13726
28. NASA Glenn, *Falling Eastward* (doğuya sapmanın yönü ve $\tfrac13\omega gt^3\cos l$ formu; sayısal örneğinde $\Omega$ yazım hatası var). https://www.grc.nasa.gov/WWW/K-12/Numbers/Math/Mathematical_Thinking_ppc/falling_eastward.htm
29. UCSD PH110B, *Deflection of a Falling Object* ($x_{\rm east}=\tfrac13\omega g\cos\lambda\,t^3$, 100 m'de 1.9 cm, 32°). https://hepweb.ucsd.edu/ph110b/110b_notes/node14.html
30. FAA, *Describing Orbits* (yörünge düzlemi inertial uzayda hareketsiz; ground track her turda batıya kayar). https://www.faa.gov/sites/faa.gov/files/about/office_org/headquarters_offices/avs/III.4.1.4_Describing_Orbits.pdf
31. JAXA, *ISS ve uydu ground track'i neden dalgalı?* (90 dk'da 22.5° batı; 16 turda bir tekrar). https://humans-in-space.jaxa.jp/faq/detail/000492.html
32. OpenEngineering, *AERO 3002 Getting to Orbit, Lesson 4* ($v_E=\omega_ER_E\cos\phi$, 465 m/s; $\sin A_z=\cos i/\cos\phi$; $v_{\rm rel}=\sqrt{v^2-2vv_E\sin A_z+v_E^2}$). https://openengineering.ca/aero3002/15-space-vehicles/lessons/04-ascent.html
33. OpenStax, *University Physics Vol 1*, §13.3 (kaçış hızı; Dünya dönmesi ~460 m/s). https://openstax.org/books/university-physics-volume-1/pages/13-3-gravitational-potential-energy-and-total-energy
34. MIT OpenCourseWare, *12.201 Essentials of Geophysics, Ch. 2: The Earth's Gravitational Field* ($g_{\rm eff}=g-r\omega^2\cos^2\lambda$). https://ocw.mit.edu/courses/12-201-essentials-of-geophysics-fall-2004/7fa24d336366b74c52adb48ae6c8cf6f_ch2.pdf
35. Physics Stack Exchange, *What is geostationary orbit radius?* (42164 km hesabı; irtifa 35786 km). https://physics.stackexchange.com/questions/48698/what-is-geostationary-orbit-radius

**Makaleler**

36. S. J. Weidenschilling, "How fast can an asteroid spin?", *Icarus* 46, 124–126 (1981) (Jacobi elipsoidi/fisyon, yüzey yörünge frekansının ~yarısı; ~4 h sınırı $\rho\approx3$ g/cm³). https://www.sciencedirect.com/science/article/pii/0019103581900828
37. *On the Stability of Spinning Asteroids*, *Tribology Letters* (2022) ($\omega_0=\sqrt{4\pi G\rho_2/3}$; $\rho=2000$ kg/m³ → ~2.3 h). https://link.springer.com/article/10.1007/s11249-022-01570-x
38. *Asteroid spin-rate studies using large sky-field surveys*, *Geoscience Letters* (2017) (2.2 h spin bariyeri, $\rho=3$ g/cm³ varsayımı; $D<150$ m monolitler). https://link.springer.com/article/10.1186/s40562-017-0082-7
39. *Approximating Orbits in a Rotating Gravity Field with Oblateness and Ellipticity Perturbations*, arXiv:2108.09607 ($J=\tfrac12v^2-\mu/r-hc\cos i-\dots$ Jacobi formu; dönen potansiyelde $E$ korunmaz). https://arxiv.org/pdf/2108.09607
40. *Why Ground Tracks Look the Way They Do*, OrbiTracker (Landsat 16 günlük tekrar); https://orbitracker.com/guides/ground-tracks-explained.html

**Terimlerin eğitim/örnek kaynakları (yardımcı)**

41. Physics Stack Exchange, *How fast would the Earth need to spin for us to feel weightless?* ($\rho=5.5$ g/cm³ → 5070 s; $f^2=G\rho/(3\pi)$). https://physics.stackexchange.com/questions/136486/how-fast-would-the-earth-need-to-spin-for-us-to-feel-weightless
42. *A wall with no size in it*, Astronomy & Celestial Mechanics ($P_{\rm crit}=\sqrt{3\pi/(G\rho)}$ türetimi). https://www.astronomy-celestial-mechanics.com/essays/a-wall-with-no-size-in-it
43. *The ball thrown up that lands to the west*, Illustrated Physics (100 m atışta 8.8 cm batı; düşmede 2.2 cm doğu; oran 4). https://www.illustrated-physics.com/essays/the-ball-thrown-up-that-lands-to-the-west
44. TU Delft, *Introduction to particle and continuum physics*, §7 (merkezkaç, Coriolis, azimutal, öteleme hayali kuvvetleri; $\mathbf F_{\rm cf}=-m\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r)$). https://interactivetextbooks.tudelft.nl/nb1140/content/generalrotationalmotion.html
45. NASA SVS, *Landsat Data Continuity Mission (LDCM) Orbits* (705 km'de günde 13-14 tur; 16 günde 233 tur; 17. günde iz tekrarlanır). https://svs.gsfc.nasa.gov/3939

**Standart kitaplar (bu notta doğrudan okunmadı; atıf/ileri okuma içindir)**

- J. R. Taylor, *Classical Mechanics*, University Science Books, 2005 — Bölüm 9 (özellikle §9.8 serbest düşme ve Coriolis, §9.9 Foucault).
- H. D. Curtis, *Orbital Mechanics for Engineering Students*, 4. baskı, Elsevier, 2019 — fırlatma/rotating Earth düzeltmeleri.
- D. A. Vallado, *Fundamentals of Astrodynamics and Applications*, 4. baskı, Microcosm, 2013 — çerçeveler, yıldız günü, $J_2$ presesyonu.
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, Cambridge, 1999 — dönen cisim, gelgit, seküler evrim.
- R. R. Bate, D. D. Mueller, J. E. White, *Fundamentals of Astrodynamics*, Dover, 1971.
- J. Binney, S. Tremaine, *Galactic Dynamics*, 2. baskı, Princeton, 2008 — dönen çerçevede Jacobi integrali (Ch. 3).
- M. Pravec, A. W. Harris, "Fast and slow rotation of asteroids", *Icarus* 148, 12–20 (2000) — spin bariyeri (orijinal çalışma).

> **Not:** Kitaplardaki denklem numaraları baskıya göre değişir. Bu nottaki her önemli iddia, yukarıdaki
> erişilebilir açık kaynaklardan en az biriyle desteklenmiş ya da bu notta açıkça türetilmiştir. Sayısal
> tablolar §0'daki sabitlerle **kendi hesabımızdır**; kaynaklardan alınan örnek değerler ilgili satırda
> belirtilmiştir (ör. NASA GRC örneğindeki $\Omega$ tutarsızlığı §7.2'de işaretlenmiştir).
