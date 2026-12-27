// OrbitCAD — Doğrulama sayfası: tarayıcı içi JS hesap motoru kontrolleri
import { runJsValidation } from './validation-checks.js';

const $ = (id) => document.getElementById(id);
const escHtml = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function fmtMeasured(m) {
  if (m === null || m === undefined) return '—';
  if (typeof m !== 'object') return String(m);
  return JSON.stringify(m, null, 2);
}

function render(res, ms) {
  const checks = Array.isArray(res) ? res : (res.checks || []);
  const total = checks.length;
  const passed = checks.filter((c) => c.passed).length;
  const failed = checks.filter((c) => !c.passed);
  const allOk = passed === total && total > 0;
  $('valTime').textContent = `${ms.toFixed(1)} ms · ${new Date().toLocaleTimeString('tr-TR')}`;
  $('valBrowsBadge').textContent = allOk ? `✓ ${passed}/${total} kontrol geçti` : `✗ ${passed}/${total} geçti · ${failed.length} başarısız`;
  $('valBrowsBadge').className = 'badge ' + (allOk ? 'badge-green' : 'badge-red');
  $('valSummary').innerHTML =
    `<div class="kv-row"><span class="k">Geçen / toplam kontrol</span><span class="v" style="color:${allOk ? 'var(--green)' : 'var(--red)'};font-weight:700;">${passed} / ${total}</span></div>` +
    `<div class="kv-row"><span class="k">Sonuç</span><span class="v">${allOk ? 'TÜM KONTROLLER GEÇTİ' : `${failed.length} kontrol başarısız: ${failed.map((c) => escHtml(c.name)).join('; ')}`}</span></div>` +
    `<div class="kv-row"><span class="k">Çalışma süresi</span><span class="v">${ms.toFixed(1)} ms</span></div>` +
    `<div class="kv-row"><span class="k">Ortam</span><span class="v">${escHtml(navigator.userAgent.length > 90 ? navigator.userAgent.slice(0, 88) + '…' : navigator.userAgent)}</span></div>`;

  $('valGrid').innerHTML = checks.map((c, i) => `
    <article class="val-card ${c.passed ? 'pass' : 'fail'}" data-index="${i}">
      <div class="vc-head"><span class="vc-num">#${String(i + 1).padStart(2, '0')}</span><span class="vc-status">${c.passed ? 'GEÇTİ' : 'BAŞARISIZ'}</span></div>
      <div class="vc-name">${escHtml(c.name)}</div>
      <div class="vc-detail">${escHtml(c.detail || '')}</div>
      ${c.measured !== undefined ? `<pre>${escHtml(fmtMeasured(c.measured))}</pre>` : ''}
    </article>`).join('');
  window.__validation = { total, passed, failed: failed.length, ms, checks };
}

function run() {
  const t0 = performance.now();
  try {
    const res = runJsValidation();
    const ms = performance.now() - t0;
    render(res, ms);
  } catch (e) {
    console.error(e);
    $('valSummary').innerHTML = `<div class="msg">Doğrulama çalıştırılamadı: ${escHtml(e.message)}</div>`;
    $('valGrid').innerHTML = '';
    $('valBrowsBadge').textContent = 'Doğrulama hatası';
    $('valBrowsBadge').className = 'badge badge-red';
  }
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => { $('btnRerun').addEventListener('click', run); run(); });
else { $('btnRerun').addEventListener('click', run); run(); }
