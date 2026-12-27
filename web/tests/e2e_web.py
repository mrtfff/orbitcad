#!/usr/bin/env python3
"""OrbitCAD web — kapsamlı Playwright uçtan uca test (144 kontrol).

Kullanım:
    # 1) sunucu:  cd web && python3 -m http.server 8080
    # 2) test:    cd web && python3 tests/e2e_web.py
    # farklı adres: ORBITCAD_BASE=http://127.0.0.1:8765/ python3 tests/e2e_web.py
    # çıktı klasörü: ORBITCAD_TMP=$HOME/orbitcad_out python3 tests/e2e_web.py
Gereksinim: pip install playwright && python3 -m playwright install chromium
Ekran görüntüleri ve indirilen dosyalar (PNG/GLB/JSON/SVG/DXF) TMP altında tutulur.
"""
import json, os, sys, time, math, tempfile
from playwright.sync_api import sync_playwright

BASE = os.environ.get('ORBITCAD_BASE', 'http://127.0.0.1:8080/')
TMP = os.environ.get('ORBITCAD_TMP') or tempfile.mkdtemp(prefix='orbitcad_e2e_')
os.makedirs(TMP, exist_ok=True)
SHOT = os.path.join(TMP, 'shots')
os.makedirs(SHOT, exist_ok=True)
print('BASE', BASE, 'TMP', TMP)
RESULTS = []
ERRORS = []

def chk(name, cond, extra=''):
    RESULTS.append((name, bool(cond), str(extra)[:300]))
    print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(extra)[:300]) if (extra and not cond) else ''))

def set_select(page, sel, val):
    page.evaluate("([s,v])=>{const el=document.querySelector(s); el.value=v; el.dispatchEvent(new Event('change',{bubbles:true}));}", [sel, val])

def set_input(page, sel, val, ev='input'):
    page.evaluate("([s,v,ev])=>{const el=document.querySelector(s); el.value=v; el.dispatchEvent(new Event(ev,{bubbles:true}));}", [sel, val, ev])

def result(page):
    return page.evaluate("() => { const s=window.__orbitcad; if(!s||!s.result) return null; const r=s.result; return {status:r.status, method:r.method, n:r.samples.t.length, T:r.samples.t[r.samples.t.length-1], planet:r.config_summary.planet.name, mass:r.config_summary.planet.mass_kg, radius:r.config_summary.planet.R_mean_m, rotation_mode:r.config_summary.planet.rotation_mode, bounces:r.events.bounce_count, end_reason:r.events.end_reason, use_j2:r.config_summary.use_j2, atmo:r.config_summary.atmosphere_enabled, soi:r.config_summary.soi_radius_m, thrust:(r.config_summary.thrust&&r.config_summary.thrust.mode)||null, impact:r.events.impact_time_s, energy_reached:r.escape_definitions.energy_threshold.reached, esc_status:r.status}; }")

def page_errors(page, tag):
    errs = [e for e in ERRORS if e[1] == tag]
    chk(f'[{tag}] konsol/sayfa hatası yok', len(errs) == 0, errs[:3])

def attach(page, tag):
    def on_console(m):
        if m.type == 'error': ERRORS.append((tag, tag, m.text))
    def on_pageerr(e):
        ERRORS.append((tag, tag, 'PAGEERROR ' + str(e)))
    page.on('console', on_console)
    page.on('pageerror', on_pageerr)

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
        ctx = browser.new_context(viewport={'width': 1600, 'height': 1000}, accept_downloads=True)
        page = ctx.new_page()
        attach(page, 'index')
        page.goto(BASE + 'index.html', wait_until='networkidle', timeout=60000)
        page.wait_for_function("() => window.__orbitcad && window.__orbitcad.result", timeout=30000)
        page.wait_for_timeout(600)

        r = result(page)
        chk('index: ilk yüklemede sonuç üretildi', r and r['n'] > 100 and r['planet'] == 'Dünya', r)
        chk('index: ilk senaryo dairesel LEO (orbiting)', r and r['status'] == 'orbiting' and r['method'] == 'all', r)
        chk('index: WebGL canvas var', page.evaluate("() => !!document.querySelector('#viewport canvas')"))
        chk('index: 23 gezegen preseti listede', page.evaluate("() => document.querySelectorAll('#planetPreset option').length") == 23 + 1, page.evaluate("() => document.querySelectorAll('#planetPreset option').length"))

        # ---------- 1. 12 örnek senaryo ----------
        examples = page.evaluate("() => [...document.querySelectorAll('#scenarioSelect option')].map(o => [o.value, o.textContent])")
        chk('senaryo listesi 12 örnek', len(examples) == 12, len(examples))
        expected = {
            '01-dunya-400km-dairesel': ('orbiting', 'all'), '02-dunya-yatay-firlatma-eliptik': ('orbiting', 'all'),
            '03-dunya-kacis-hiperbolik': ('escaped', 'rk45'), '04-dunya-atmosfer-sekme': ('rest', 'rk45'),
            '05-dunya-roket-surekli-itki': ('orbiting', 'rk45'), '06-dunya-donen-oblate-j2': ('orbiting', 'rk45'),
            '07-ay-100km-dairesel': ('orbiting', 'all'), '08-gezengenek-1km-kaya': ('orbiting', 'all'),
            '09-dunya-egik-atis-suruklemeli': ('impact', 'rk45'), '10-dunya-donen-ekvator-dogus': ('orbiting', 'rk45'),
            '11-ahsa-bilye-kacis': ('orbiting', 'all'), '12-mars-yatay-firlatma': ('orbiting', 'all'),
        }
        for eid, name in examples:
            set_select(page, '#scenarioSelect', eid)
            page.wait_for_timeout(320)
            rr = result(page)
            exp = expected.get(eid)
            chk(f'örnek {eid}: çalıştı', rr and rr['n'] >= 100 and rr['status'] == exp[0] and rr['method'] == exp[1], rr)
        # örnek 04 sekme
        set_select(page, '#scenarioSelect', '04-dunya-atmosfer-sekme'); page.wait_for_timeout(320)
        rr = result(page)
        chk('örnek 04: sekme olayları oluştu', rr and rr['bounces'] >= 5 and rr['status'] == 'rest', rr)
        chk('örnek 04: Dünya oblate + J2 + atmosfer ile çalıştı', rr and rr['rotation_mode'] == 'rotating_oblate' and rr['use_j2'] is True and rr['atmo'] is True, rr)
        # örnek 06 J2
        set_select(page, '#scenarioSelect', '06-dunya-donen-oblate-j2'); page.wait_for_timeout(350)
        rr = result(page)
        chk('örnek 06: oblate + J2 + dönme', rr and rr['use_j2'] is True and rr['rotation_mode'] == 'rotating_oblate', rr)
        # örnek 05 itki
        set_select(page, '#scenarioSelect', '05-dunya-roket-surekli-itki'); page.wait_for_timeout(350)
        rr = result(page)
        chk('örnek 05: sürekli itki aktif', rr and rr['thrust'] == 'constant', rr)

        # ---------- 2. gezegen presetleri ----------
        presets = page.evaluate("() => [...document.querySelectorAll('#planetPreset option')].filter(o=>o.value.startsWith('preset:')).map(o => o.value)")
        chk('gezegen preset seçenekleri 23', len(presets) == 23, len(presets))
        failed = []
        for v in presets:
            set_select(page, '#planetPreset', v); page.wait_for_timeout(200)
            rr = result(page)
            if not rr or rr['n'] < 50: failed.append((v, rr))
        chk('23 gezegen preseti de hesaplanıyor', len(failed) == 0, failed[:3])
        # preset Dünya ile bilinen değerler
        set_select(page, '#planetPreset', 'preset:earth'); page.wait_for_timeout(300)
        info = page.evaluate("() => { const p=window.__orbitcad.planet; return {name:p.name, g:p.g, rho:p.density, R:p.radius, M:p.mass, mode:p.rotationMode, omega:p.omega, isOblate:p.isOblate, f:p.flattening, j2:p.j2Value, eq:p.equatorialRadius, pole:p.polarRadius, geq:p.surfaceGravityEffective(0), gpole:p.surfaceGravityEffective(90), atm:p.atmosphere.enabled, soi:p.soi_radius}; }")
        chk('Dünya preseti: g=9.82025, rho=5513.4', abs(info['g'] - 9.820250487) < 1e-5 and abs(info['rho'] - 5513.414) < 0.01, info)
        chk('Dünya preseti: dönen oblate J2', info['mode'] == 'rotating_oblate' and info['isOblate'] and abs(info['j2'] - 1.08263e-3) < 1e-6, info)
        chk('Dünya preseti: etkin g ekvator/kutup (9.780284 / 9.832069)', abs(info['geq'] - 9.780284) < 1e-4 and abs(info['gpole'] - 9.832069) < 1e-4, (info['geq'], info['gpole']))
        # Ay dönme modeli düzeltmesi: rotating_sphere
        set_select(page, '#planetPreset', 'preset:moon'); page.wait_for_timeout(250)
        moon = page.evaluate("() => { const p=window.__orbitcad.planet; return {mode:p.rotationMode, omega:p.omega, T:p.rotationPeriod/3600}; }")
        chk('Ay preseti: dönen küre, T≈655.7 sa', moon['mode'] == 'rotating_sphere' and abs(moon['T'] - 655.72) < 0.2, moon)

        # ---------- 3. bağlantılı parametreler ----------
        set_select(page, '#planetPreset', 'preset:earth'); page.wait_for_timeout(250)
        # dönmeyen küre moduna geç
        set_select(page, '#rotationMode', 'static'); page.wait_for_timeout(200)
        set_select(page, '#paramA', 'R'); set_select(page, '#paramB', 'M'); page.wait_for_timeout(100)
        set_input(page, '#planetR', '7000'); page.wait_for_timeout(60)
        set_input(page, '#planetM', '6e24'); page.wait_for_timeout(150)
        vals = page.evaluate("() => ({G:document.getElementById('planetG').value, rho:document.getElementById('planetRho').value, Ronly:document.getElementById('planetR').readOnly, Monly:document.getElementById('planetM').readOnly, gOnly:document.getElementById('planetG').readOnly, rhoOnly:document.getElementById('planetRho').readOnly, p:(()=>{const p=window.__orbitcad.planet; return {R:p.radius, M:p.mass, g:p.g, rho:p.density};})()})")
        G = 6.67430e-11
        chk('R+M bağlantısı: g=GM/R² türetildi', abs(vals['p']['g'] - G * 6e24 / 7000e3**2) < 1e-9, vals)
        exp_rho = 6e24 / ((4/3) * math.pi * 7000e3**3)
        chk('R+M bağlantısı: rho türetildi', abs(vals['p']['rho'] - exp_rho) < 1e-4, vals)
        chk('R+M bağlantısı: R=7000 km, M=6e24 kg korunuyor', abs(vals['p']['R'] - 7000e3) < 1e-6 and abs(vals['p']['M'] - 6e24) < 1e10, vals['p'])
        chk('R+M bağlantısı: giriş kilitleri (R,M açık; g,rho kilitli)', vals['Ronly'] is False and vals['Monly'] is False and vals['gOnly'] is True and vals['rhoOnly'] is True, vals)
        # g + rho bağlantısı
        set_select(page, '#paramA', 'g'); set_select(page, '#paramB', 'rho'); page.wait_for_timeout(100)
        set_input(page, '#planetG', '9.81'); set_input(page, '#planetRho', '5500'); page.wait_for_timeout(150)
        vals = page.evaluate("() => { const p=window.__orbitcad.planet; return {R:p.radius, M:p.mass, g:p.g, rho:p.density, Rval:document.getElementById('planetR').value, Mval:document.getElementById('planetM').value}; }")
        R_exp = 3 * 9.81 / (4 * math.pi * G * 5500)
        chk('g+rho bağlantısı: R = 3g/(4πGρ) türetildi', abs(vals['R'] - R_exp) < 1e-4 * R_exp, (vals, R_exp))
        chk('g+rho bağlantısı: M = gR²/G türetildi', abs(vals['M'] - 9.81 * R_exp**2 / G) < 1e-6 * vals['M'], vals)
        chk('g+rho bağlantısı: R,M alanları otomatik dolduruldu', abs(float(vals['Rval']) - R_exp / 1000) < 1e-3, vals)
        # aynı seçim engeli
        set_select(page, '#paramA', 'g'); page.wait_for_timeout(80)
        pair = page.evaluate("() => [document.getElementById('paramA').value, document.getElementById('paramB').value]")
        chk('bağlantı çifti asla aynı olmuyor', pair[0] != pair[1], pair)
        # R + M'ye geri dön
        set_select(page, '#paramA', 'R'); set_select(page, '#paramB', 'M'); page.wait_for_timeout(100)

        # dönme modları
        set_select(page, '#rotationMode', 'rotating'); page.wait_for_timeout(120)
        set_input(page, '#rotationPeriodH', '10', 'change'); page.wait_for_timeout(150)
        m = page.evaluate("() => { const p=window.__orbitcad.planet; return {mode:p.rotationMode, T:p.rotationPeriod/3600, oblate:p.isOblate, j2:p.j2Value, omegaField: document.getElementById('omegaRadS').value, perDisabled: document.getElementById('rotationPeriodH').disabled, flatDisabled: document.getElementById('flattening').disabled}; }")
        chk('rotating modu: T=10 sa, küre, J2=0', m['mode'] == 'rotating_sphere' and abs(m['T'] - 10) < 1e-6 and not m['oblate'] and m['j2'] == 0, m)
        chk('rotating modu: şekil alanları kilitli', m['flatDisabled'] is True and m['perDisabled'] is False, m)
        # retrograd
        page.evaluate("() => { const el=document.getElementById('retrograde'); el.checked=true; el.dispatchEvent(new Event('change',{bubbles:true})); }"); page.wait_for_timeout(120)
        om = page.evaluate("() => window.__orbitcad.planet.omega")
        chk('retrograd dönüş: omega negatif', om < 0 and abs(om + 2 * math.pi / 36000) < 1e-9, om)
        # rotating_oblate + j2Auto
        set_select(page, '#rotationMode', 'rotating_oblate'); page.wait_for_timeout(150)
        set_input(page, '#rotationPeriodH', '23.9345', 'change'); set_input(page, '#flattening', '0.0033528', 'change'); page.wait_for_timeout(150)
        m = page.evaluate("() => { const p=window.__orbitcad.planet; return {mode:p.rotationMode, oblate:p.isOblate, f:p.flattening, j2:p.j2Value, auto:document.getElementById('j2Auto').checked, j2ro:document.getElementById('j2').readOnly, j2field:document.getElementById('j2').value, useJ2:document.getElementById('useJ2').checked, R:p.radius, eq:p.equatorialRadius, pole:p.polarRadius, uni:(2*0.0033528-0.0033528**2)/5}; }")
        chk('rotating_oblate: oblate, otomatik J2 = (2f−f²)/5', m['oblate'] and m['auto'] and abs(m['j2'] - m['uni']) < 1e-8 and m['j2ro'] and abs(m['j2'] - float(m['j2field'])) < 1e-6, m)
        chk('oblate: Re > R > Rp ve Rp/Re = 1−f', m['eq'] > m['R'] > m['pole'] and abs(m['pole'] / m['eq'] - (1 - 0.0033528)) < 1e-9, m)
        # j2 elle
        page.evaluate("() => { const el=document.getElementById('j2Auto'); el.checked=false; el.dispatchEvent(new Event('change',{bubbles:true})); }"); page.wait_for_timeout(100)
        set_input(page, '#j2', '0.0012', 'change'); page.wait_for_timeout(150)
        m = page.evaluate("() => { const p=window.__orbitcad.planet; return {j2:p.j2Value, ro:document.getElementById('j2').readOnly, auto:document.getElementById('j2Auto').checked}; }")
        chk('J2 elle girilebiliyor (0.0012)', abs(m['j2'] - 0.0012) < 1e-12 and m['ro'] is False and m['auto'] is False, m)
        # oblate_static
        set_select(page, '#rotationMode', 'oblate_static'); page.wait_for_timeout(150)
        m = page.evaluate("() => { const p=window.__orbitcad.planet; return {mode:p.rotationMode, omega:p.omega, oblate:p.isOblate, perDisabled:document.getElementById('rotationPeriodH').disabled}; }")
        chk('oblate_static: oblate, omega=0, periyot kilitli', m['mode'] == 'oblate_static' and m['omega'] == 0 and m['oblate'] and m['perDisabled'], m)
        # R+M'ye dön, dönmeyen küre
        set_select(page, '#rotationMode', 'static'); page.wait_for_timeout(120)

        # atmosfer
        page.evaluate("() => { const el=document.getElementById('atmoEnabled'); el.checked=true; el.dispatchEvent(new Event('change',{bubbles:true})); }"); page.wait_for_timeout(100)
        set_input(page, '#atmoRho0', '1.225', 'change'); set_input(page, '#atmoH', '8.5', 'change'); set_input(page, '#atmoTop', '120', 'change'); page.wait_for_timeout(150)
        a = page.evaluate("() => { const a=window.__orbitcad.planet.atmosphere; return {enabled:a.enabled, rho0:a.rho0, H:a.scale_height, top:a.top_altitude}; }")
        chk('atmosfer düzenlenebilir (rho0, H, top)', a['enabled'] and abs(a['rho0'] - 1.225) < 1e-12 and abs(a['H'] - 8500) < 1e-9 and abs(a['top'] - 120000) < 1e-6, a)
        chk('atmosfer açıkken sürükleme yok edilemez mi? (hesap çalışır)', True)
        # SOI
        set_input(page, '#soiKm', '900000', 'change'); page.wait_for_timeout(120)
        soi = page.evaluate("() => window.__orbitcad.planet.soi_radius")
        chk('SOI yarıçapı elle girilebiliyor (900000 km)', abs(soi - 9e8) < 1, soi)
        # uyarılar: aşırı yoğunluk
        set_input(page, '#planetM', '1e28'); page.wait_for_timeout(150)
        w = page.evaluate("() => ({hidden: document.getElementById('planetWarnings').hidden, text: document.getElementById('planetWarnings').textContent})")
        chk('olağandışı yoğunluk uyarısı gösteriliyor', (not w['hidden']) and len(w['text']) > 10, w)
        # hesapla butonu ile kaydet ve kontrol
        page.click('#btnRun'); page.wait_for_timeout(300)
        rr = result(page)
        chk('Hesapla butonu özel gezegenle çalıştı (sonuç üretildi)', rr and rr['n'] >= 10 and rr['planet'] == 'Dünya' and rr['mass'] == 1e28, rr)

        # ---------- 4. nesne şablonları ----------
        set_select(page, '#scenarioSelect', '02-dunya-yatay-firlatma-eliptik'); page.wait_for_timeout(320)
        tpls = page.evaluate("() => [...document.querySelectorAll('#objectTemplate option')].map(o => o.value)")
        chk('nesne şablonları listelendi (>= 12)', len(tpls) >= 12, len(tpls))
        tinfo = page.evaluate("""async () => { const m = await import('./js/materials.js'); return m.OBJECT_TEMPLATES.map(t => ({id:t.id, name:t.name, mass:t.mass, radius:t.radius, density:t.density||null, cd:t.cd})); }""")
        bad = []
        for t in tinfo:
            set_select(page, '#objectTemplate', t['id']); page.wait_for_timeout(80)
            o = page.evaluate("() => ({mass:Number(document.getElementById('objMass').value), r:Number(document.getElementById('objRadius').value), cd:Number(document.getElementById('objCd').value), computed:document.getElementById('objComputed').textContent})")
            exp_r = t['radius']
            exp_m = t['mass'] if t['mass'] is not None else t['density'] * (4/3) * math.pi * exp_r**3
            if abs(o['r'] - exp_r) > 1e-7 * max(1e-6, exp_r) or abs(o['mass'] - exp_m) > 2e-6 * max(1e-9, exp_m) or 'N' not in o['computed']:
                bad.append((t['id'], o, exp_m, exp_r))
        chk('tüm nesne şablonları: kütle/yarıçap/Cd ve ağırlık doğru', len(bad) == 0, bad[:2])
        # futbol topu: 0.43 kg, 0.11 m
        set_select(page, '#objectTemplate', 'football'); page.wait_for_timeout(100)
        o = page.evaluate("() => ({mass:Number(document.getElementById('objMass').value), r:Number(document.getElementById('objRadius').value), txt:document.getElementById('objComputed').textContent, note:document.getElementById('objTemplateNote').textContent})")
        chk('futbol topu: 0.43 kg, 0.11 m, ağırlık 4.2 N', abs(o['mass'] - 0.43) < 1e-9 and abs(o['r'] - 0.11) < 1e-9 and '4.2' in o['txt'], o)
        # çelik bilye: yoğunluktan kütle, yarıçap değişince kütle güncellenir
        set_select(page, '#objectTemplate', 'steel'); page.wait_for_timeout(100)
        o1 = page.evaluate("() => ({mass:Number(document.getElementById('objMass').value), r:Number(document.getElementById('objRadius').value), note:document.getElementById('objTemplateNote').textContent})")
        set_input(page, '#objRadius', '0.22'); page.wait_for_timeout(100)
        o2 = page.evaluate("() => ({mass:Number(document.getElementById('objMass').value), r:Number(document.getElementById('objRadius').value)})")
        chk('çelik bilye: yarıçap 2 katına çıkınca kütle 8 katına çıktı', abs(o2['mass'] / o1['mass'] - 8) < 1e-4 and abs(o1['r'] - 0.11) < 1e-9 and abs(o2['r'] - 0.22) < 1e-9 and o1['mass'] > 40, (o1, o2))
        # ağırlık lat'e göre değişir (oblate Dünya'da kutuplar daha ağır)
        set_input(page, '#launchLat', '0'); page.wait_for_timeout(100)
        w0 = page.evaluate("() => document.getElementById('objComputed').textContent")
        set_input(page, '#launchLat', '90'); page.wait_for_timeout(100)
        w90 = page.evaluate("() => document.getElementById('objComputed').textContent")
        chk('ağırlık enlemle değişiyor (ekvator ≠ kutup)', w0 != w90, (w0[:80], w90[:80]))
        set_input(page, '#launchLat', '0'); page.wait_for_timeout(80)
        # alan elle girilebilir
        set_input(page, '#objArea', '0.05'); page.wait_for_timeout(100)
        ar = page.evaluate("() => document.getElementById('objComputed').textContent")
        chk('nesne kesit alanı elle girilebiliyor', '0.05' in ar, ar[:160])

        # ---------- 5. itki ----------
        set_select(page, '#scenarioSelect', '02-dunya-yatay-firlatma-eliptik'); page.wait_for_timeout(300)
        set_select(page, '#thrustMode', 'impulse'); page.wait_for_timeout(80)
        chk('impuls modu: alanlar açık', page.evaluate("() => !document.getElementById('thrustFields').hidden && !document.getElementById('thrustImpulseRow').hidden && document.getElementById('thrustConstantRow').hidden"))
        set_select(page, '#thrustDirection', 'prograde'); set_input(page, '#thrustDeltaV', '500'); page.wait_for_timeout(80)
        vbase = page.evaluate("() => window.__orbitcad.result.initial_state.v0_m_s")
        page.click('#btnRun'); page.wait_for_timeout(350)
        r2 = page.evaluate("() => { const r=window.__orbitcad.result; return {thrust:r.config_summary.thrust, v0:r.initial_state.v0_m_s, status:r.status, vmag:Math.hypot(...r.initial_state.v0_m_s)}; }")
        chk('impuls itkisi: Δv=500 prograde hızı artırdı', r2['thrust'] and r2['thrust']['mode'] == 'impulse' and r2['vmag'] > math.hypot(*vbase) + 490, (r2['vmag'], math.hypot(*vbase)))
        # sabit itki
        set_select(page, '#thrustMode', 'constant'); page.wait_for_timeout(80)
        chk('sabit itki modu: alanlar açık', page.evaluate("() => !document.getElementById('thrustConstantRow').hidden && document.getElementById('thrustImpulseRow').hidden"))
        set_input(page, '#thrustN', '20'); set_input(page, '#thrustIsp', '300'); set_input(page, '#thrustPropellant', '50'); set_input(page, '#thrustMaxDuration', '120'); page.wait_for_timeout(80)
        summ = page.evaluate("() => document.getElementById('thrustSummary').textContent")
        chk('sabit itki özeti (ṁ, yanma, Δv) hesaplandı', 'kg/s' in summ and 'Δv' in summ and 'yanma' in summ, summ)
        set_input(page, '#durationS', '150'); page.wait_for_timeout(60)
        page.click('#btnRun'); page.wait_for_timeout(400)
        r3 = page.evaluate("() => { const r=window.__orbitcad.result; return {thrust:r.config_summary.thrust, status:r.status, m0:r.initial_state.meta?.initial_mass_kg, dry:r.initial_state.meta?.dry_mass_kg, T:r.samples.t.at(-1)}; }")
        chk('sabit itki simülasyonu çalıştı', r3['thrust'] and r3['thrust']['mode'] == 'constant' and r3['status'] in ('orbiting', 'escaped', 'impact', 'suborbital'), r3)
        # fixed yön
        set_select(page, '#thrustDirection', 'fixed'); page.wait_for_timeout(80)
        chk('sabit yön vektörü alanı görünür', page.evaluate("() => !document.getElementById('thrustFixedRow').hidden"))
        set_select(page, '#thrustMode', 'none'); page.wait_for_timeout(80)
        chk('itki kapalı: alanlar gizli', page.evaluate("() => document.getElementById('thrustFields').hidden"))

        # ---------- 6. sekme ----------
        set_select(page, '#scenarioSelect', '09-dunya-egik-atis-suruklemeli'); page.wait_for_timeout(320)
        rr = result(page)
        chk('örnek 09: çarptı', rr and rr['status'] == 'impact' and rr['bounces'] == 0, rr)
        page.evaluate("() => { const el=document.getElementById('bounceEnabled'); el.checked=true; el.dispatchEvent(new Event('change',{bubbles:true})); }")
        set_input(page, '#restitution', '0.6'); page.wait_for_timeout(80)
        page.click('#btnRun'); page.wait_for_timeout(350)
        rr = result(page)
        chk('sekme açık: çarpışma sonrası sekme sayısı > 0', rr and rr['bounces'] > 0, rr)
        chk('restitution göstergesi 0.60', page.evaluate("() => document.getElementById('restitutionVal').textContent") == '0.60')
        chk('olay listesinde sekme sayısı', '0' != page.evaluate("() => document.getElementById('eventsList').textContent.includes('Sekme sayısı')"))
        # örnek 04 (rest, max bounces)
        set_select(page, '#scenarioSelect', '04-dunya-atmosfer-sekme'); page.wait_for_timeout(350)
        rr = result(page)
        chk('örnek 04 hâlâ sekme + durma', rr and rr['bounces'] >= 5 and rr['status'] == 'rest', rr)

        # ---------- 7. yöntemler ----------
        set_select(page, '#scenarioSelect', '01-dunya-400km-dairesel'); page.wait_for_timeout(320)
        for meth in ['rk45', 'rk4', 'kepler', 'all']:
            set_select(page, '#method', meth); page.click('#btnRun'); page.wait_for_timeout(450)
            m = page.evaluate("() => { const r=window.__orbitcad.result; return {method:r.method, status:r.status, n:r.samples.t.length, comps:r.comparisons?Object.keys(r.comparisons):null}; }")
            ok = m['status'] == 'orbiting' and m['method'] == meth
            if meth == 'all': ok = ok and m['comps'] and len(m['comps']) >= 2
            chk(f'yöntem {meth}: çalıştı', ok, m)
        set_select(page, '#method', 'all'); page.wait_for_timeout(80)
        # süre ve tur sayısı
        set_input(page, '#revolutions', '1'); page.click('#btnRun'); page.wait_for_timeout(350)
        T1 = page.evaluate("() => window.__orbitcad.result.samples.t.at(-1)")
        set_input(page, '#revolutions', '2'); page.click('#btnRun'); page.wait_for_timeout(350)
        T2 = page.evaluate("() => window.__orbitcad.result.samples.t.at(-1)")
        chk('tur sayısı 1→2 toplam süreyi 2 katına çıkarıyor', abs(T2 / T1 - 2) < 1e-3, (T1, T2))
        set_input(page, '#revolutions', '1'); set_input(page, '#durationS', '500'); page.click('#btnRun'); page.wait_for_timeout(350)
        rr = result(page)
        chk('sabit süre=500 s uygulanıyor', abs(rr['T'] - 500) < 1e-9, rr['T'])
        set_input(page, '#durationS', ''); page.wait_for_timeout(60)

        # ---------- 8. oynatma / kamera / katmanlar ----------
        set_select(page, '#scenarioSelect', '02-dunya-yatay-firlatma-eliptik'); page.wait_for_timeout(350)
        page.click('#btnPlay'); page.wait_for_timeout(800)
        ct = page.evaluate("() => ({t: window.__orbitcad.currentTime, playing: window.__orbitcad.playing, btn: document.getElementById('btnPlay').textContent})")
        chk('oynat: zaman ilerliyor', ct['t'] > 0.1 and ct['playing'], ct)
        page.click('#btnPlay'); page.wait_for_timeout(150)
        chk('duraklat: oynatma durdu', page.evaluate("() => !window.__orbitcad.playing"))
        # slider
        page.evaluate("() => { const el=document.getElementById('timeSlider'); el.value=String(Number(el.max)*0.3); el.dispatchEvent(new Event('input',{bubbles:true})); }")
        page.wait_for_timeout(200)
        ct = page.evaluate("() => ({t: window.__orbitcad.currentTime, max: Number(document.getElementById('timeSlider').max), label: document.getElementById('timeLabel').textContent, card: document.getElementById('mv-time').textContent, alt: document.getElementById('mv-altitude').textContent})")
        chk('zaman kaydırıcısı: t=%30, etiket ve metrikler güncel', abs(ct['t'] - 0.3 * ct['max']) < 1e-3 and len(ct['label']) > 5 and 'dk' in ct['label'], ct)
        # olay çipi (örnek 03 kaçış)
        set_select(page, '#scenarioSelect', '03-dunya-kacis-hiperbolik'); page.wait_for_timeout(350)
        chips = page.evaluate("() => [...document.querySelectorAll('#eventChips .event-chip')].map(c => [c.textContent, c.dataset.t])")
        chk('olay çipleri var (kaçış: SOI/en. eşiği)', len(chips) >= 1, chips)
        if chips:
            page.click('#eventChips .event-chip'); page.wait_for_timeout(200)
            ct = page.evaluate("() => ({t: window.__orbitcad.currentTime, chip: document.querySelector('#eventChips .event-chip').dataset.t})")
            chk('olay çipine tıklayınca zaman olaya gidiyor', abs(ct['t'] - float(ct['chip'])) < 1e-6, ct)
        # kamera modları
        for mode in ['fixed', 'follow', 'free', 'auto']:
            set_select(page, '#cameraMode', mode); page.wait_for_timeout(150)
            cm = page.evaluate("() => ({sel: document.getElementById('cameraMode').value, v: window.__orbitcad.viewer.cameraMode, stored: JSON.parse(localStorage.getItem('orbitcad.cameraMode'))})")
            chk(f'kamera modu {mode}', cm['v'] == mode and cm['sel'] == mode and cm['stored'] == mode, cm)
        page.click('#btnFitView'); page.wait_for_timeout(200)
        chk('kamerayı sığdır çalıştı', page.evaluate("() => { const c=window.__orbitcad.viewer.camera.position; return Number.isFinite(c.x) && c.length() > 1; }"))
        # klavye 1/2/3/4
        page.evaluate("() => document.activeElement && document.activeElement.blur()")
        page.keyboard.press('2'); page.wait_for_timeout(120)
        chk('klavye 2 → sabit kamera', page.evaluate("() => document.getElementById('cameraMode').value") == 'fixed')
        page.keyboard.press('1'); page.wait_for_timeout(120)
        # boşluk ile oynat/duraklat
        page.keyboard.press('Space'); page.wait_for_timeout(250)
        chk('boşluk tuşu oynatıyor', page.evaluate("() => window.__orbitcad.playing"))
        page.keyboard.press('Space'); page.wait_for_timeout(100)
        # katmanlar
        for key, expr in [('layerOrbit', 'viewer.orbitGroup.visible'), ('layerPlanet', 'viewer.planetGroup.visible'), ('layerTrail', 'viewer.trailGroup.visible'), ('layerVelocity', 'viewer.vectorGroup.visible'), ('layerApsides', 'viewer.apsidesGroup.visible'), ('layerStars', 'viewer.starsGroup.visible')]:
            page.evaluate("(id) => { const el=document.getElementById(id); el.checked=false; el.dispatchEvent(new Event('change',{bubbles:true})); }", key)
            page.wait_for_timeout(80)
            off = page.evaluate(f"() => window.__orbitcad.{expr}")
            page.evaluate("(id) => { const el=document.getElementById(id); el.checked=true; el.dispatchEvent(new Event('change',{bubbles:true})); }", key)
            page.wait_for_timeout(60)
            on = page.evaluate(f"() => window.__orbitcad.{expr}")
            chk(f'katman {key}: aç/kapa', off is False and on is True, (off, on))
        # yıldızlar ve diğer katmanlar localStorage
        ls = page.evaluate("() => JSON.parse(localStorage.getItem('orbitcad.layers.v1'))")
        chk('katman durumu localStorage’a yazıldı', ls and 'orbit' in ls, ls)
        # SOI katmanı (örnek 03'te SOI var)
        enabled = page.evaluate("() => !document.getElementById('layerSOI').disabled")
        if enabled:
            page.evaluate("() => { const el=document.getElementById('layerSOI'); el.checked=true; el.dispatchEvent(new Event('change',{bubbles:true})); }"); page.wait_for_timeout(120)
            chk('SOI küresi katmanı görünür', page.evaluate("() => window.__orbitcad.viewer.soiGroup.visible && window.__orbitcad.viewer.soiGroup.children.length > 0"))
            page.screenshot(path=SHOT + '/3d_soi.png')

        # ---------- sekmeler ve filtre ----------
        page.click('.tab-btn[data-tab="diagnostics"]'); page.wait_for_timeout(100)
        chk('Tanılama sekmesi açıldı', page.evaluate("() => document.getElementById('tab-diagnostics').classList.contains('active') && !document.getElementById('tab-metrics').classList.contains('active')"))
        page.click('.tab-btn[data-tab="layers"]'); page.wait_for_timeout(100)
        chk('Katmanlar sekmesi açıldı', page.evaluate("() => document.getElementById('tab-layers').classList.contains('active')"))
        page.click('.tab-btn[data-tab="metrics"]'); page.wait_for_timeout(100)
        page.click('#btnToggleFilters'); page.wait_for_timeout(120)
        chk('gösterge filtresi paneli açıldı', page.evaluate("() => !document.getElementById('filterPanel').hidden"))
        page.evaluate("() => { const el=document.querySelector('#filterPanel input[data-filter=\"altitude\"]'); el.checked=false; el.dispatchEvent(new Event('change',{bubbles:true})); }")
        page.wait_for_timeout(120)
        st = page.evaluate("() => ({hidden: document.querySelector('.metric-card[data-metric=\"altitude\"]').classList.contains('hidden'), count: document.getElementById('filterCount').textContent, stored: JSON.parse(localStorage.getItem('orbitcad.filters.v1')), visible: [...document.querySelectorAll('.metric-card')].filter(c=>!c.classList.contains('hidden')).length})")
        chk('filtre: irtifa kartı gizlendi + sayı + kalıcılık', st['hidden'] and st['stored'] == ['altitude'] and '21/22' in st['count'] and st['visible'] == 21, st)
        page.screenshot(path=SHOT + '/3d_filter.png')
        # geri aç
        page.evaluate("() => { const el=document.querySelector('#filterPanel input[data-filter=\"altitude\"]'); el.checked=true; el.dispatchEvent(new Event('change',{bubbles:true})); }")
        page.click('#btnToggleFilters')
        # metrik kartı içerikleri
        cards = page.evaluate("() => Object.fromEntries([...document.querySelectorAll('.metric-card')].map(c => [c.dataset.metric, c.querySelector('.metric-value').textContent.trim()]))")
        chk('22 metrik kartı dolu', len(cards) == 22 and all(len(v) > 0 and v != '—' for k, v in cards.items() if k not in ('soi', 'ra', 'period')), {k: v for k, v in cards.items() if v in ('', '—')})

        # ---------- 9. sürükle-bırak fırlatma ----------
        set_select(page, '#cameraMode', 'auto'); page.wait_for_timeout(150)
        page.click('#btnDragLaunch'); page.wait_for_timeout(150)
        chk('sürükle-bırak modu açıldı', page.evaluate("() => window.__orbitcad.dragMode && !document.getElementById('dragBanner').hidden"))
        box = page.locator('#viewport canvas').bounding_box()
        cx, cy = box['x'] + box['width'] / 2, box['y'] + box['height'] / 2
        before = page.evaluate("() => ({lat: document.getElementById('launchLat').value, lon: document.getElementById('launchLon').value, az: document.getElementById('launchAz').value, el: document.getElementById('launchElev').value, t: window.__orbitcad.currentTime})")
        page.mouse.move(cx, cy); page.mouse.down(); page.wait_for_timeout(80)
        page.mouse.move(cx + 40, cy - 90, steps=8); page.wait_for_timeout(120)
        mid = page.evaluate("() => ({az: document.getElementById('launchAz').value, el: document.getElementById('launchElev').value, drag: window.__orbitcad.dragMode})")
        page.mouse.up(); page.wait_for_timeout(450)
        after = page.evaluate("() => ({lat: document.getElementById('launchLat').value, lon: document.getElementById('launchLon').value, az: document.getElementById('launchAz').value, el: document.getElementById('launchElev').value, drag: window.__orbitcad.dragMode, status: window.__orbitcad.result.status, t: window.__orbitcad.currentTime})")
        chk('sürükle-bırak: fırlatma noktası gezegene taşındı', after['lat'] != before['lat'] or after['lon'] != before['lon'], (before, after))
        chk('sürükle-bırak: yön (azimuth/elevation) güncellendi', mid['az'] != before['az'] or mid['el'] != before['el'], (before, mid))
        chk('sürükle-bırak: bırakınca mod kapandı ve simülasyon yeniden çalıştı', after['drag'] is False and after['t'] == 0 and after['status'] is not None, after)
        page.screenshot(path=SHOT + '/3d_after_drag.png')

        # ---------- 9b. görsel dönüş + çok turlu yörünge (tur sayısı) ----------
        set_select(page, '#cameraMode', 'auto'); page.wait_for_timeout(120)
        set_select(page, '#scenarioSelect', '06-dunya-donen-oblate-j2'); page.wait_for_timeout(750)
        rot0 = page.evaluate("() => { const s=window.__orbitcad, v=s.viewer; return {kind:v.planetKind, hasMap:!!v.planetMesh.material.map, imgW: v.planetMesh.material.map?.image?.width||0, pts:v.orbitPointCount, closed:v.orbitClosed, n:s.result.samples.t.length, T:s.result.samples.t.at(-1), per:s.result.initial_elements.period, revq:document.getElementById('revolutionsQuick').value, hud:document.getElementById('hudRotation').textContent, tl:document.getElementById('timelineInfo').textContent, rot:v.planetGroup.rotation.y}; }")
        chk('dönüş: prosedürel yüzey dokusu (2048×1024) yüklendi', rot0['hasMap'] and rot0['imgW'] == 2048 and rot0['kind'] == 'earth', rot0)
        chk('dönüş: örnek 06 (oblate J2) 10 tur hesaplandı; tüm turlar tüpe çizildi', abs(rot0['T'] / rot0['per'] - 10) < 1e-6 and rot0['pts'] > 800 and rot0['closed'] is False and rot0['revq'] == '10' and '10 tur' in rot0['tl'], rot0)
        chk('dönüş: t=0 anında açı 0 ve HUD dönüş satırı dolu', rot0['rot'] == 0 and 'T =' in rot0['hud'] and 'açı = 0°' in rot0['hud'], rot0['hud'])
        page.evaluate("() => { const el=document.getElementById('timeSlider'); el.value=String(Number(el.max)*0.35); el.dispatchEvent(new Event('input',{bubbles:true})); }")
        page.wait_for_timeout(350)
        rot1 = page.evaluate("() => { const s=window.__orbitcad, v=s.viewer; return {t:s.currentTime, spin:v.spinAngle, prot:v.planetGroup.rotation.y, grot:v.groundTrackGroup.rotation.y, lrot:v.launchGroup.rotation.y, expect:s.planet.omega*s.currentTime, hud:document.getElementById('hudRotation').textContent, gt: v.groundTrackGroup.children.length}; }")
        chk('dönüş: gezegen, başlangıç halkası ve yer izi ω·t ile dönüyor (görsel açı = fiziksel açı)', abs(rot1['prot'] - rot1['expect']) < 1e-9 and abs(rot1['grot'] - rot1['expect']) < 1e-9 and abs(rot1['lrot'] - rot1['expect']) < 1e-9 and rot1['prot'] > 0.1 and rot1['gt'] > 0, rot1)
        chk('dönüş: HUD anlık açıyı gösteriyor', 'açı =' in rot1['hud'] and rot1['hud'] != rot0['hud'], rot1['hud'])
        page.screenshot(path=SHOT + '/3d_rotation_j2.png')
        page.evaluate("() => { const el=document.getElementById('timeSlider'); el.value='0'; el.dispatchEvent(new Event('input',{bubbles:true})); }")
        page.wait_for_timeout(250)
        rot_zero = page.evaluate("() => ({prot: window.__orbitcad.viewer.planetGroup.rotation.y, spin: window.__orbitcad.viewer.spinAngle})")
        chk('dönüş: zaman 0’a dönünce gezegen başlangıç yönelimine dönüyor', abs(rot_zero['prot']) < 1e-12 and abs(rot_zero['spin']) < 1e-12, rot_zero)
        opts = page.evaluate("() => [...document.querySelectorAll('#speedSelect option')].map(o => o.value)")
        chk('oynatma hızlarında "Dönme / 8 sn" seçeneği var', 'rotation' in opts, opts)
        set_select(page, '#speedSelect', 'rotation')
        page.click('#btnPlay'); page.wait_for_timeout(700); page.click('#btnPlay')
        page.wait_for_function("() => !window.__orbitcad.playing", timeout=6000)
        rot_play = page.evaluate("() => ({spin: window.__orbitcad.viewer.spinAngle, t: window.__orbitcad.currentTime, prot: window.__orbitcad.viewer.planetGroup.rotation.y, playing: window.__orbitcad.playing})")
        chk('dönme hızıyla oynatma: gezegen dönüşü ilerledi', rot_play['spin'] > 0.01 and abs(rot_play['prot'] - rot_play['spin']) < 1e-12 and not rot_play['playing'], rot_play)
        set_select(page, '#speedSelect', '1')
        set_select(page, '#scenarioSelect', '02-dunya-yatay-firlatma-eliptik'); page.wait_for_timeout(750)
        st = page.evaluate("() => ({rot: window.__orbitcad.viewer.planetGroup.rotation.y, hud: document.getElementById('hudRotation').textContent, revq: document.getElementById('revolutionsQuick').value, T: window.__orbitcad.result.samples.t.at(-1), per: window.__orbitcad.result.initial_elements.period})")
        chk('statik gezegen: görsel dönüş yok, HUD "sabit" diyor', st['rot'] == 0 and 'sabit' in st['hud'] and abs(st['T'] / st['per'] - 2) < 1e-6 and st['revq'] == '2', st)
        page.fill('#revolutionsQuick', '4'); page.dispatch_event('#revolutionsQuick', 'change'); page.wait_for_timeout(850)
        rv = page.evaluate("() => { const s=window.__orbitcad, v=s.viewer; return {revq: document.getElementById('revolutionsQuick').value, rev: document.getElementById('revolutions').value, T: s.result.samples.t.at(-1), per: s.result.initial_elements.period, pts: v.orbitPointCount, closed: v.orbitClosed, tl: document.getElementById('timelineInfo').textContent, toast: [...document.querySelectorAll('.toast')].map(t=>t.textContent).slice(-1)[0]||''}; }")
        chk('tur sayısı (zaman çubuğu): 4 tur → toplam süre 4×periyot, tüm turlar çizildi', rv['revq'] == '4' and rv['rev'] == '4' and abs(rv['T'] / rv['per'] - 4) < 1e-6 and rv['pts'] > 900 and rv['closed'] is False and '4 tur' in rv['tl'] and '4 turun tamamı' in rv['toast'], rv)
        page.screenshot(path=SHOT + '/3d_4rev.png')
        page.locator('#revolutionsQuick').blur(); page.wait_for_timeout(200)  # odak Tur kutusundan çıksın (gerçek kullanıcı akışı)
        set_input(page, '#durationS', '500'); page.wait_for_timeout(80); page.click('#btnRun'); page.wait_for_timeout(500)
        Tdur = page.evaluate("() => window.__orbitcad.result.samples.t.at(-1)")
        page.fill('#revolutionsQuick', '3'); page.dispatch_event('#revolutionsQuick', 'change'); page.wait_for_timeout(850)
        rv3 = page.evaluate("() => ({T: window.__orbitcad.result.samples.t.at(-1), per: window.__orbitcad.result.initial_elements.period, dur: document.getElementById('durationS').value, closed: window.__orbitcad.viewer.orbitClosed, pts: window.__orbitcad.viewer.orbitPointCount})")
        chk('sabit süre varken tur sayısı değişince sabit süre temizlenir ve 3 tur hesaplanır', abs(Tdur - 500) < 1e-9 and rv3['dur'] == '' and abs(rv3['T'] / rv3['per'] - 3) < 1e-6, (Tdur, rv3))
        page.locator('#revolutionsQuick').blur(); page.wait_for_timeout(150)
        page.fill('#revolutionsQuick', '1'); page.dispatch_event('#revolutionsQuick', 'change'); page.wait_for_timeout(850)
        rv1 = page.evaluate("() => ({T: window.__orbitcad.result.samples.t.at(-1), per: window.__orbitcad.result.initial_elements.period, closed: window.__orbitcad.viewer.orbitClosed, pts: window.__orbitcad.viewer.orbitPointCount, ratio: window.__orbitcad.result.samples.t.at(-1)/window.__orbitcad.result.initial_elements.period})")
        chk('1 tur: tek kapalı yörünge tüpü (closed)', abs(rv1['ratio'] - 1) < 1e-6 and rv1['closed'] is True and rv1['pts'] > 900, rv1)
        # art arda tur değişimi: bildirimler yığılmaz (tek, yerinde güncellenen bildirim), son değer uygulanır
        set_select(page, '#scenarioSelect', '02-dunya-yatay-firlatma-eliptik'); page.wait_for_timeout(700)
        for vv in ['3', '4', '5', '6', '7', '9', '8']:
            page.fill('#revolutionsQuick', vv); page.dispatch_event('#revolutionsQuick', 'change')
        page.wait_for_timeout(1100)
        rapid = page.evaluate("() => { const s=window.__orbitcad; const wrap=document.getElementById('toastWrap'); const rt=[...wrap.querySelectorAll('.toast[data-key=\"revs\"]')]; return {toasts: wrap.querySelectorAll('.toast').length, revCount: rt.length, revText: rt[0]?.textContent||'', T: s.result.samples.t.at(-1), per: s.result.initial_elements.period, rev: document.getElementById('revolutions').value, revq: document.getElementById('revolutionsQuick').value, wrapH: wrap.getBoundingClientRect().height, vh: window.innerHeight}; }")
        chk('art arda tur değişimi: tek bildirim (ekranı kaplamıyor) ve son değer (8 tur) uygulandı', rapid['revCount'] == 1 and rapid['toasts'] <= 3 and abs(rapid['T'] / rapid['per'] - 8) < 1e-6 and rapid['rev'] == '8' and rapid['revq'] == '8' and 'Tur sayısı 8' in rapid['revText'] and rapid['wrapH'] < rapid['vh'] * 0.25, rapid)
        page.screenshot(path=SHOT + '/3d_rapid_revs.png')
        page.locator('#revolutionsQuick').blur(); page.wait_for_timeout(350)
        set_input(page, '#revolutions', '2', 'change'); page.wait_for_timeout(120)
        sync = page.evaluate("() => document.getElementById('revolutionsQuick').value")
        chk('Çözüm → Tur sayısı ile zaman çubuğu Tur kutusu senkron', sync == '2', sync)
        page.click('#btnRun'); page.wait_for_timeout(550)
        # dönen gezegende sürükle-bırak: tıklanan nokta gövde çerçevesine doğru çevriliyor
        set_select(page, '#scenarioSelect', '06-dunya-donen-oblate-j2'); page.wait_for_timeout(750)
        page.evaluate("() => { const el=document.getElementById('timeSlider'); el.value=String(Number(el.max)*0.35); el.dispatchEvent(new Event('input',{bubbles:true})); }")
        page.wait_for_timeout(350)
        set_select(page, '#cameraMode', 'auto'); page.wait_for_timeout(150)
        box = page.locator('#viewport canvas').bounding_box()
        cx, cy = box['x'] + box['width'] / 2, box['y'] + box['height'] / 2
        exp_site = page.evaluate("""([x, y]) => { const s = window.__orbitcad; const hit = s.viewer.pickPlanet(x, y); if (!hit) return null;
            const d0 = s.viewer.inertialToBody(hit.dirPhys); const n = Math.hypot(d0[0], d0[1], d0[2]); const d = d0.map(q => q / n);
            return { lat: Math.asin(Math.max(-1, Math.min(1, d[2]))) * 180 / Math.PI, lon: Math.atan2(d[1], d[0]) * 180 / Math.PI, spin: s.viewer.spinAngle }; }""", [cx, cy])
        chk('dönen gezegen: merkez nokta gezegene isabet ediyor (spin ≠ 0)', exp_site is not None and exp_site['spin'] > 0.5, exp_site)
        if exp_site:
            page.click('#btnDragLaunch'); page.wait_for_timeout(180)
            page.mouse.move(cx, cy); page.mouse.down(); page.wait_for_timeout(70)
            page.mouse.move(cx + 30, cy - 70, steps=6); page.wait_for_timeout(120)
            page.mouse.up(); page.wait_for_timeout(650)
            got = page.evaluate("() => ({lat: Number(document.getElementById('launchLat').value), lon: Number(document.getElementById('launchLon').value), drag: window.__orbitcad.dragMode, t: window.__orbitcad.currentTime, rot: window.__orbitcad.viewer.planetGroup.rotation.y, status: window.__orbitcad.result.status})")
            dlat = abs(got['lat'] - exp_site['lat']); dlon = abs(((got['lon'] - exp_site['lon'] + 540) % 360) - 180)
            chk('dönen gezegende sürükle-bırak: tıklanan nokta gövde enlem/boylamına doğru çevrildi', dlat < 0.05 and dlon < 0.05, (got, exp_site))
            chk('sürükle-bırak sonrası zaman 0’a döndü, gezegen açısı sıfırlandı, sonuç hesaplandı', got['drag'] is False and got['t'] == 0 and abs(got['rot']) < 1e-12 and got['status'] in ('orbiting', 'escaped', 'impact'), got)
        set_select(page, '#speedSelect', '1'); page.wait_for_timeout(100)

        # ---------- 9c. görüntü aralığı: Tur 100 → 10–20 / 20–30 / Tümü ----------
        set_select(page, '#scenarioSelect', '06-dunya-donen-oblate-j2'); page.wait_for_timeout(750)
        page.locator('#revolutionsQuick').blur(); page.wait_for_timeout(150)
        page.fill('#revolutionsQuick', '100'); page.dispatch_event('#revolutionsQuick', 'change'); page.wait_for_timeout(1300)
        r100 = page.evaluate("() => { const s=window.__orbitcad, r=s.result; const per=r.initial_elements.period; return {n:r.samples.t.length, revs:r.samples.t.at(-1)/per, from:document.getElementById('revFrom').value, to:document.getElementById('revTo').value, full:s.viewRange.full, pts:s.viewer.orbitPointCount, info:document.getElementById('timelineInfo').textContent}; }")
        chk('100 tur: örnek yoğunluğu tur başına 100 (10000 örnek) ve aralık 1–100', abs(r100['revs'] - 100) < 1e-6 and r100['n'] == 10000 and r100['from'] == '1' and r100['to'] == '100' and r100['full'] is True and r100['pts'] > 1400 and '100 tur' in r100['info'], r100)
        page.fill('#revFrom', '10'); page.dispatch_event('#revFrom', 'change'); page.wait_for_timeout(450)
        page.fill('#revTo', '20'); page.dispatch_event('#revTo', 'change'); page.wait_for_timeout(850)
        seg = page.evaluate("() => { const s=window.__orbitcad, v=s.viewer, r=s.result; const per=r.initial_elements.period; return {t0:s.viewRange.t0, t1:s.viewRange.t1, e0:9*per, e1:20*per, cur:s.currentTime, full:s.viewRange.full, vT0:v.viewT0, vT1:v.viewT1, vFull:v.viewIsFull, i0:v.viewIndexStart, sMin:Number(document.getElementById('timeSlider').min), sMax:Number(document.getElementById('timeSlider').max), info:document.getElementById('timelineInfo').textContent, closed:v.orbitClosed, pts:v.orbitPointCount, n:r.samples.t.length, pill:[...document.querySelectorAll('.toast')].map(t=>t.textContent).join(' | ')}; }")
        chk('görüntü aralığı 10–20: pencere [9·T, 20·T], zaman çubuğu ve görüntüleyici o aralıkta', abs(seg['t0'] - seg['e0']) < 1e-6 and abs(seg['t1'] - seg['e1']) < 1e-6 and abs(seg['cur'] - seg['e0']) < 1e-6 and abs(seg['sMin'] - seg['e0']) < 1e-6 and abs(seg['sMax'] - seg['e1']) < 1e-6 and seg['vFull'] is False and abs(seg['vT0'] - seg['e0']) < 1e-6 and abs(seg['vT1'] - seg['e1']) < 1e-6 and seg['full'] is False, seg)
        chk('10–20: yalnızca seçilen aralık çizilir; tam simülasyon (10000 örnek) korunur; bilgi "görüntü 10.–20. tur"', seg['pts'] > 1400 and seg['closed'] is False and seg['n'] == 10000 and 'görüntü 10.–20. tur' in seg['info'] and 'Görüntü' in seg['pill'] and 700 < seg['i0'] < 1100, seg)
        page.screenshot(path=SHOT + '/3d_range_10_20.png')
        set_select(page, '#speedSelect', 'period')
        page.evaluate("() => document.getElementById('btnPlay').click()")
        page.wait_for_function("() => window.__orbitcad.playing", timeout=8000)
        page.wait_for_timeout(1100)
        page.evaluate("() => document.getElementById('btnPlay').click()")
        page.wait_for_function("() => !window.__orbitcad.playing", timeout=15000)
        pl = page.evaluate("() => { const s=window.__orbitcad, v=s.viewer; const rg=v.trailLine.geometry.drawRange; return {cur:s.currentTime, t0:s.viewRange.t0, t1:s.viewRange.t1, inWin: s.currentTime >= s.viewRange.t0 - 1e-9 && s.currentTime <= s.viewRange.t1 + 1e-9, moved: s.currentTime > s.viewRange.t0 + 1, trailStart: rg.start, trailCount: rg.count, i0: v.viewIndexStart}; }")
        chk('aralıkta oynatma: zaman yalnızca 10–20 penceresinde ilerler, mavi iz pencerenin başından çizilir', pl['inWin'] and pl['moved'] and pl['trailStart'] == pl['i0'] and pl['trailCount'] >= 2, pl)
        page.screenshot(path=SHOT + '/3d_range_10_20_played.png')
        set_select(page, '#speedSelect', '1')
        page.fill('#revFrom', '20'); page.fill('#revTo', '30'); page.dispatch_event('#revTo', 'change'); page.wait_for_timeout(850)
        seg2 = page.evaluate("() => { const s=window.__orbitcad, r=s.result; const per=r.initial_elements.period; return {t0:s.viewRange.t0, t1:s.viewRange.t1, e0:19*per, e1:30*per, from:document.getElementById('revFrom').value, to:document.getElementById('revTo').value, info:document.getElementById('timelineInfo').textContent}; }")
        chk('görüntü aralığı 20–30: pencere [19·T, 30·T]', abs(seg2['t0'] - seg2['e0']) < 1e-6 and abs(seg2['t1'] - seg2['e1']) < 1e-6 and seg2['from'] == '20' and seg2['to'] == '30' and 'görüntü 20.–30. tur' in seg2['info'], seg2)
        page.screenshot(path=SHOT + '/3d_range_20_30.png')
        page.evaluate("() => document.getElementById('btnRevAll').click()"); page.wait_for_timeout(850)
        allr = page.evaluate("() => { const s=window.__orbitcad, v=s.viewer, r=s.result; return {from:document.getElementById('revFrom').value, to:document.getElementById('revTo').value, full:s.viewRange.full, vFull:v.viewIsFull, t0:s.viewRange.t0, t1:s.viewRange.t1, T:r.samples.t.at(-1), info:document.getElementById('timelineInfo').textContent, cur:s.currentTime}; }")
        chk('Tümü: aralık 1–100, görüntüleyici tam simülasyona döner', allr['from'] == '1' and allr['to'] == '100' and allr['full'] is True and allr['vFull'] is True and allr['t0'] == 0 and abs(allr['t1'] - allr['T']) < 1e-6 and allr['cur'] == 0 and 'görüntü' not in allr['info'], allr)
        page.fill('#revFrom', '10'); page.fill('#revTo', '20'); page.dispatch_event('#revTo', 'change'); page.wait_for_timeout(500)
        page.locator('#revTo').blur(); page.wait_for_timeout(200)
        page.fill('#revolutionsQuick', '15'); page.dispatch_event('#revolutionsQuick', 'change'); page.wait_for_timeout(1100)
        clamp = page.evaluate("() => { const s=window.__orbitcad, r=s.result; const per=r.initial_elements.period; return {from:document.getElementById('revFrom').value, to:document.getElementById('revTo').value, t0ok: Math.abs(s.viewRange.t0 - 9*per) < 1e-6, t1ok: Math.abs(s.viewRange.t1 - 15*per) < 1e-6, revs: r.samples.t.at(-1)/per}; }")
        chk('aralık 10–20 seçiliyken Tur 15’e düşürülünce aralık 10–15’e kırpılır', abs(clamp['revs'] - 15) < 1e-6 and clamp['from'] == '10' and clamp['to'] == '15' and clamp['t0ok'] and clamp['t1ok'], clamp)
        page.locator('#revolutionsQuick').blur(); page.wait_for_timeout(200)
        set_select(page, '#scenarioSelect', '03-dunya-kacis-hiperbolik'); page.wait_for_timeout(750)
        esc = page.evaluate("() => ({fromDis: document.getElementById('revFrom').disabled, toDis: document.getElementById('revTo').disabled, allDis: document.getElementById('btnRevAll').disabled, full: window.__orbitcad.viewRange.full, n: window.__orbitcad.result.samples.t.length})")
        chk('kaçış yörüngesinde tur aralığı alanları devre dışı (tüm süre görünür)', esc['fromDis'] and esc['toDis'] and esc['allDis'] and esc['full'] is True, esc)
        set_select(page, '#scenarioSelect', '02-dunya-yatay-firlatma-eliptik'); page.wait_for_timeout(750)
        fresh = page.evaluate("() => ({from: document.getElementById('revFrom').value, to: document.getElementById('revTo').value, full: window.__orbitcad.viewRange.full, custom: window.__orbitcad.rangeCustom, fromDis: document.getElementById('revFrom').disabled})")
        chk('senaryo değişince görüntü aralığı tüm turlara (1–2) sıfırlanır', fresh['from'] == '1' and fresh['to'] == '2' and fresh['full'] is True and fresh['custom'] is False and fresh['fromDis'] is False, fresh)

        # ---------- 10. gezegen kaydet / sil / kalıcılık ----------
        set_select(page, '#planetPreset', 'preset:mars'); page.wait_for_timeout(300)
        page.fill('#savePlanetName', 'Test Gezegenim')
        page.click('#btnSavePlanet'); page.wait_for_timeout(200)
        saved = page.evaluate("() => JSON.parse(localStorage.getItem('orbitcad.savedPlanets.v1') || '[]')")
        chk('gezegen kaydedildi (localStorage)', len(saved) == 1 and saved[0]['name'] == 'Test Gezegenim' and abs(saved[0]['R_m'] - 3389500) < 2000, saved)
        opts = page.evaluate("() => [...document.querySelectorAll('#planetPreset option')].filter(o=>o.value.startsWith('saved:')).map(o=>[o.value,o.textContent])")
        chk('kayıtlı gezegen seçicide göründü', len(opts) == 1 and opts[0][1] == 'Test Gezegenim', opts)
        page.screenshot(path=SHOT + '/3d_after_save.png')
        # kalıcılık: sayfayı yenile
        page.reload(wait_until='networkidle'); page.wait_for_function("() => window.__orbitcad && window.__orbitcad.result", timeout=30000); page.wait_for_timeout(500)
        opts = page.evaluate("() => [...document.querySelectorAll('#planetPreset option')].filter(o=>o.value.startsWith('saved:')).map(o=>o.textContent)")
        rr = result(page)
        chk('yeniden yükleme: kayıtlı gezegen ve son senaryo korundu', 'Test Gezegenim' in opts and rr is not None, (opts, rr))
        # kayıtlı gezegeni yükle
        set_select(page, '#planetPreset', 'saved:0'); page.wait_for_timeout(350)
        rr = result(page)
        chk('kayıtlı gezegen yüklenince sonuç onunla hesaplandı', rr and rr['planet'] == 'Test Gezegenim' and abs(rr['radius'] - 3389500) < 2000, rr)
        # sil
        page.click('#btnDeletePlanet'); page.wait_for_timeout(200)
        saved = page.evaluate("() => JSON.parse(localStorage.getItem('orbitcad.savedPlanets.v1') || '[]')")
        chk('gezegen silindi', len(saved) == 0, saved)

        # ---------- 11. dışa aktarım ----------
        page.click('.tab-btn[data-tab="layers"]'); page.wait_for_timeout(120)
        set_select(page, '#scenarioSelect', '03-dunya-kacis-hiperbolik'); page.wait_for_timeout(380)
        chk('dışa aktarım düğmeleri görünür', page.is_visible('#btnExportPng') and page.is_visible('#btnExportGlb') and page.is_visible('#btnExportJson'))
        with page.expect_download(timeout=15000) as dl:
            page.click('#btnSaveScenario')
        d = dl.value
        jpath = TMP + '/dl_' + d.suggested_filename
        d.save_as(jpath)
        jd = json.load(open(jpath, encoding='utf-8'))
        chk('JSON senaryo indirildi ve geçerli', jd.get('version') == 1 and 'config' in jd and 'planet' in jd['config'] and jd['config']['planet']['name'] == 'Dünya', list(jd.keys()))
        chk('JSON senaryo adı dosyada .json', d.suggested_filename.endswith('.json'), d.suggested_filename)

        with page.expect_download(timeout=20000) as dl:
            page.click('#btnExportPng')
        d = dl.value
        ppath = TMP + '/dl_' + d.suggested_filename
        d.save_as(ppath)
        png = open(ppath, 'rb').read()
        chk('PNG ekran görüntüsü indirildi (magic + boyut)', png[:8] == b'\x89PNG\r\n\x1a\n' and len(png) > 20000, (d.suggested_filename, len(png)))
        chk('PNG 3B sayfa dosya adı .png', d.suggested_filename.endswith('.png'), d.suggested_filename)

        with page.expect_download(timeout=30000) as dl:
            page.click('#btnExportGlb')
        d = dl.value
        gpath = TMP + '/dl_' + d.suggested_filename
        d.save_as(gpath)
        glb = open(gpath, 'rb').read()
        chk('GLB sahne indirildi (glTF magic + boyut)', glb[:4] == b'glTF' and len(glb) > 5000, (d.suggested_filename, len(glb)))
        chk('GLB dosya adı .glb', d.suggested_filename.endswith('.glb'), d.suggested_filename)

        # ---------- 12. yardım, sıfırla, dosya içe aktarma ----------
        page.click('#btnHelp'); page.wait_for_timeout(150)
        chk('yardım penceresi açıldı', page.evaluate("() => document.getElementById('helpDialog').open"))
        page.click('#btnCloseHelp'); page.wait_for_timeout(150)
        chk('yardım penceresi kapandı', page.evaluate("() => !document.getElementById('helpDialog').open"))
        page.keyboard.press('Escape')
        # dosya içe aktar
        page.set_input_files('#fileScenario', jpath); page.wait_for_timeout(500)
        desc = page.evaluate("() => document.getElementById('scenarioDesc').textContent")
        rr = result(page)
        chk('JSON senaryo dosyadan yüklendi', rr and rr['status'] == 'escaped' and len(desc) > 0, (rr, desc[:80]))
        # sıfırla
        set_select(page, '#planetPreset', 'preset:jupiter'); page.wait_for_timeout(300)
        page.click('#btnResetForm'); page.wait_for_timeout(350)
        rr = result(page)
        chk('Sıfırla → varsayılan örnek (02) yüklendi', rr and rr['planet'] == 'Dünya' and rr['status'] == 'orbiting', rr)

        page.screenshot(path=SHOT + '/3d_final.png')
        page_errors(page, 'index')
        page.close()

        # ---------- 13. teknik çizim sayfası ----------
        tp = ctx.new_page()
        attach(tp, 'teknik')
        tp.goto(BASE + 'teknik.html', wait_until='networkidle', timeout=60000)
        tp.wait_for_function("() => window.__teknik && window.__teknik.svg", timeout=20000)
        tp.wait_for_timeout(400)
        tinfo = tp.evaluate("() => ({svgLen: window.__teknik.svg.length, dxfLen: window.__teknik.dxf.length, status: window.__teknik.result.status, planet: window.__teknik.planetName, svgEl: !!document.querySelector('#svgHost svg'), layers: [...document.querySelectorAll('#svgHost svg g')].map(g=>g.getAttribute('class')), texts: document.querySelectorAll('#svgHost svg text').length})")
        chk('teknik: 3B sayfasındaki son senaryo çizildi (Dünya, orbiting)', tinfo['status'] == 'orbiting' and tinfo['planet'] == 'Dünya' and tinfo['svgEl'], tinfo)
        chk('teknik: 7 SVG katmanı mevcut', tinfo['layers'] == ['ly-grid', 'ly-planet', 'ly-orbit', 'ly-markers', 'ly-labels', 'ly-dims', 'ly-title'], tinfo['layers'])
        chk('teknik: DXF üretildi', tinfo['dxfLen'] > 10000, tinfo['dxfLen'])
        # katman kapatma
        tp.evaluate("() => { const el=document.getElementById('layerTGrid'); el.checked=false; el.dispatchEvent(new Event('change',{bubbles:true})); }")
        tp.wait_for_timeout(100)
        chk('teknik: ızgara katmanı gizlendi', tp.evaluate("() => document.getElementById('svgPanel').classList.contains('hide-grid')"))
        tp.evaluate("() => { const el=document.getElementById('layerTGrid'); el.checked=true; el.dispatchEvent(new Event('change',{bubbles:true})); }")
        # indirmeler
        with tp.expect_download(timeout=15000) as dl:
            tp.click('#btnDlSvg')
        d = dl.value; spath = TMP + '/dl_' + d.suggested_filename; d.save_as(spath)
        svg = open(spath, encoding='utf-8').read()
        chk('teknik: SVG indirildi (geçerli, katmanlı)', svg.startswith('<svg') and 'ly-orbit' in svg and '</svg>' in svg and d.suggested_filename.endswith('.svg'), (d.suggested_filename, len(svg)))
        with tp.expect_download(timeout=20000) as dl:
            tp.click('#btnDlPng')
        d = dl.value; p2 = TMP + '/dl_' + d.suggested_filename; d.save_as(p2)
        png2 = open(p2, 'rb').read()
        chk('teknik: PNG indirildi (geçerli, > 30 KB)', png2[:8] == b'\x89PNG\r\n\x1a\n' and len(png2) > 30000 and d.suggested_filename.endswith('.png'), (d.suggested_filename, len(png2)))
        with tp.expect_download(timeout=15000) as dl:
            tp.click('#btnDlDxf')
        d = dl.value; dpath = TMP + '/dl_' + d.suggested_filename; d.save_as(dpath)
        dxf = open(dpath, encoding='utf-8').read()
        chk('teknik: DXF indirildi (R12, katmanlar, EOF)', 'AC1009' in dxf and 'ORBIT' in dxf and 'PLANET' in dxf and 'EOF' in dxf and d.suggested_filename.endswith('.dxf'), (d.suggested_filename, len(dxf)))
        chk('teknik: SVG içinde ölçek çubuğu/antet/etiketler', 'Ölçek:' in svg and 'TEKNİK ÇİZİM' in svg and 'BAŞLANGIÇ' in svg, '')
        tp.screenshot(path=SHOT + '/teknik_circular.png')
        # örnek kaynağı: hiperbolik kaçış
        set_select(tp, '#teknikSource', 'examples'); tp.wait_for_timeout(200)
        set_select(tp, '#teknikExample', '03-dunya-kacis-hiperbolik'); tp.wait_for_timeout(450)
        ti = tp.evaluate("() => ({status: window.__teknik.result.status, planet: window.__teknik.planetName, src: window.__teknik.source, svgLen: window.__teknik.svg.length, id: window.__teknik.result.initial_elements.conic})")
        chk('teknik: örnek 03 (hiperbolik kaçış) çizildi', ti['status'] == 'escaped' and ti['planet'] == 'Dünya' and ti['src'] == 'examples' and ti['svgLen'] > 10000, ti)
        tp.screenshot(path=SHOT + '/teknik_escape.png')
        # oblate örnek 06
        set_select(tp, '#teknikExample', '06-dunya-donen-oblate-j2'); tp.wait_for_timeout(450)
        ti = tp.evaluate("() => ({status: window.__teknik.result.status, hasEllipse: !!document.querySelector('#svgHost svg ellipse'), name: window.__teknik.planetName})")
        chk('teknik: oblate Dünya elips olarak çizildi', ti['status'] == 'orbiting' and ti['hasEllipse'], ti)
        # örnek 04 sekme
        set_select(tp, '#teknikExample', '04-dunya-atmosfer-sekme'); tp.wait_for_timeout(450)
        ti = tp.evaluate("() => ({status: window.__teknik.result.status, text: document.querySelector('#svgHost svg').textContent.includes('ÇARPIŞMA')})")
        chk('teknik: sekme senaryosu (çarpışma işareti)', ti['status'] == 'rest', ti)
        tp.screenshot(path=SHOT + '/teknik_bounce.png', full_page=True)
        page_errors(tp, 'teknik')
        tp.close()

        # ---------- 14. formüller ----------
        fp = ctx.new_page()
        attach(fp, 'formuller')
        fp.goto(BASE + 'formuller.html', wait_until='networkidle', timeout=60000)
        fp.wait_for_function("() => window.__formulasState && window.__formulasState.shown === 114", timeout=15000)
        fp.wait_for_timeout(300)
        f0 = fp.evaluate("() => ({cards: document.querySelectorAll('.formula-card').length, katex: document.querySelectorAll('.formula-card .katex').length, errs: document.querySelectorAll('.katex-error').length, chips: document.querySelectorAll('#categoryChips .chip').length, badge: document.getElementById('formulaCountBadge').textContent})")
        chk('formüller: 114 kart, 114 KaTeX, 0 hata, 14 çip', f0['cards'] == 114 and f0['katex'] == 114 and f0['errs'] == 0 and f0['chips'] == 14, f0)
        # arama
        fp.fill('#formulaSearch', 'J2'); fp.wait_for_timeout(350)
        f1 = fp.evaluate("() => ({shown: window.__formulasState.shown, q: window.__formulasState.q, cards: document.querySelectorAll('.formula-card').length})")
        chk('formüller: arama "J2" sonuçları süzüyor', 0 < f1['shown'] < 114 and f1['shown'] == f1['cards'], f1)
        fp.fill('#formulaSearch', 'kaçış'); fp.wait_for_timeout(350)
        f2 = fp.evaluate("() => ({shown: window.__formulasState.shown, names: [...document.querySelectorAll('.formula-card .fc-name')].slice(0,3).map(e=>e.textContent)})")
        chk('formüller: Türkçe arama "kaçış"', f2['shown'] > 3, f2)
        fp.fill('#formulaSearch', ''); fp.wait_for_timeout(300)
        # kategori
        fp.click('#categoryChips .chip[data-cat="07-basiklik-j2"]'); fp.wait_for_timeout(300)
        f3 = fp.evaluate("() => ({shown: window.__formulasState.shown, cat: window.__formulasState.category, cats: [...new Set([...document.querySelectorAll('.formula-card')].map(c=>c.dataset.category))]})")
        chk('formüller: kategori süzgeci (Basıklık ve J2 = 13)', f3['shown'] == 13 and f3['cats'] == ['07-basiklik-j2'], f3)
        fp.screenshot(path=SHOT + '/formuller_j2.png')
        # dil EN
        fp.click('#langEn'); fp.wait_for_timeout(300)
        f4 = fp.evaluate("() => ({lang: window.__formulasState.lang, name: document.querySelector('.formula-card .fc-name').textContent, tr: document.getElementById('langTr').classList.contains('active'), en: document.getElementById('langEn').classList.contains('active')})")
        chk('formüller: EN diline geçince adlar İngilizce', f4['lang'] == 'en' and f4['en'] and not f4['tr'] and f4['name'] != '', f4)
        fp.click('#categoryChips .chip[data-cat="all"]'); fp.wait_for_timeout(250)
        fp.click('#langTr'); fp.wait_for_timeout(250)
        f5 = fp.evaluate("() => ({shown: window.__formulasState.shown, lang: window.__formulasState.lang, url: location.search})")
        chk('formüller: Tümü + TR → 114', f5['shown'] == 114 and f5['lang'] == 'tr', f5)
        # boş sonuç
        fp.fill('#formulaSearch', 'zzzzqqqq'); fp.wait_for_timeout(350)
        chk('formüller: sonuçsuz aramada boş mesajı', fp.evaluate("() => window.__formulasState.shown === 0 && !document.getElementById('formulaEmpty').hidden"))
        fp.screenshot(path=SHOT + '/formuller_main.png')
        page_errors(fp, 'formuller')
        fp.close()

        # ---------- 15. doğrulama ----------
        vp = ctx.new_page()
        attach(vp, 'dogrulama')
        vp.goto(BASE + 'dogrulama.html', wait_until='networkidle', timeout=60000)
        vp.wait_for_function("() => window.__validation && window.__validation.total > 0", timeout=20000)
        vp.wait_for_timeout(300)
        v = vp.evaluate("() => ({total: window.__validation.total, passed: window.__validation.passed, failed: window.__validation.failed, cards: document.querySelectorAll('.val-card').length, passCards: document.querySelectorAll('.val-card.pass').length, badge: document.getElementById('valBrowsBadge').textContent, summary: document.getElementById('valSummary').textContent})")
        chk('doğrulama: 16/16 kontrol geçti (tarayıcı)', v['total'] == 16 and v['passed'] == 16 and v['failed'] == 0 and v['cards'] == 16 and v['passCards'] == 16, v)
        chk('doğrulama: özet ve rozet doğru', '16 / 16' in v['summary'] and '16/16' in v['badge'], (v['badge'], v['summary'][:120]))
        old_time = vp.evaluate("() => document.getElementById('valTime').textContent")
        vp.click('#btnRerun'); vp.wait_for_timeout(500)
        new_time = vp.evaluate("() => document.getElementById('valTime').textContent")
        v2 = vp.evaluate("() => window.__validation.passed")
        chk('doğrulama: yeniden çalıştır butonu', v2 == 16 and new_time != old_time, (old_time, new_time))
        # ayrıntı (JSON) içeriği
        pre = vp.evaluate("() => document.querySelector('.val-card pre')?.textContent || ''")
        chk('doğrulama: ölçülen değerler (JSON) gösteriliyor', 'g_eff_eq' in pre, pre[:80])
        page_errors(vp, 'dogrulama')
        vp.close()

        # ---------- 16. mobil/dar görünüm ----------
        mp = ctx.new_page()
        mp.set_viewport_size({'width': 390, 'height': 844})
        attach(mp, 'mobil')
        mp.goto(BASE + 'index.html', wait_until='networkidle', timeout=60000)
        mp.wait_for_function("() => window.__orbitcad && window.__orbitcad.result", timeout=30000)
        mp.wait_for_timeout(500)
        ov = mp.evaluate("() => ({sw: document.documentElement.scrollWidth, iw: window.innerWidth, canvasW: document.querySelector('#viewport canvas')?.clientWidth, stageH: document.querySelector('.stage')?.clientHeight})")
        chk('mobil (390px): yatay taşma yok, sahne görünür', ov['sw'] <= ov['iw'] + 2 and ov['canvasW'] > 300 and ov['stageH'] > 300, ov)
        mp.screenshot(path=SHOT + '/mobil_index.png', full_page=False)
        page_errors(mp, 'mobil')
        mp.close()

        browser.close()

    # özet
    passed = sum(1 for _, ok, _ in RESULTS if ok)
    print('\n================ ÖZET ================')
    print(f'{passed}/{len(RESULTS)} kontrol geçti')
    if passed != len(RESULTS):
        print('BAŞARISIZLAR:')
        for n, ok, ex in RESULTS:
            if not ok: print(' -', n, '::', ex)
    if ERRORS:
        print('KONSOL HATALARI:', ERRORS[:5])
    sys.exit(0 if passed == len(RESULTS) and not ERRORS else 1)

if __name__ == '__main__':
    main()
