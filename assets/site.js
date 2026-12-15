/* Flying Frames shared script: contact details live here. */
{
const WA = '916204722241';
/* YouTube Data API key (restricted to flyingframes.in). Powers the video grid and live subscriber count. */
window.FF_YT_KEY = 'AIzaSyDyNHyQyz3AsQ8FMThDeL8lgNMOihDwRaY';
/* Callback requests are emailed to Flying Frames via FormSubmit (first live submission sends a one-time activation email). */
const FORM_ENDPOINT = 'https://formsubmit.co/ajax/1a6d4156d6aa1c7b1f8c5a95147db2c1';
/* Google Analytics events (only fire when the GA tag is on the page) */
/* Own website stats (flyingframes.in/stats): page views and clicks, sent to /api/hit.php. Skipped on the owner's devices. */
const FF_ME = (() => { try { return localStorage.getItem('ff-me') === '1' || /(^|; )ff_me=1/.test(document.cookie); } catch (e) { return false; } })();
function hit(k, n, x) {
  if (FF_ME || location.protocol !== 'https:') return;
  try {
    const q = new URLSearchParams(location.search);
    const b = JSON.stringify({ k, n: n || '', x: (x || '').slice(0, 120), p: location.pathname, r: k === 'pv' ? document.referrer : '', u: q.get('utm_source') || '' });
    if (!(navigator.sendBeacon && navigator.sendBeacon('/api/hit.php', new Blob([b], { type: 'text/plain' })))) fetch('/api/hit.php', { method: 'POST', body: b, keepalive: true });
  } catch (e) {}
}
hit('pv', '', document.title);
function track(name, params) {
  try { if (window.gtag) window.gtag('event', name, params || {}); } catch (e) {}
  if (name !== 'theme_switch') { const p = params || {}; hit('ev', name, String(p.network || p.service || p.project || p.method || '')); }
}
const wa = t => 'https://wa.me/' + WA + '?text=' + encodeURIComponent(t);
window.ffWa = wa;
document.querySelectorAll('[data-wa]:not([data-quote])').forEach(a => { a.href = wa(a.dataset.wa); });
document.querySelectorAll('.wanum').forEach(s => { s.textContent = '+91 ' + WA.slice(2, 7) + ' ' + WA.slice(7); });
const toast = document.getElementById('toast'); let tt;
document.addEventListener('click', e => {
  const a = e.target.closest('[data-soon]');
  if (!a || !toast) return;
  e.preventDefault();
  toast.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('on'), 2200);
});
const fab = document.querySelector('.fab'), seen = new Set();
if (fab && 'IntersectionObserver' in window) {
  const fio = new IntersectionObserver(es => { es.forEach(e => e.isIntersecting ? seen.add(e.target) : seen.delete(e.target)); fab.classList.toggle('off', seen.size > 0); });
  [document.getElementById('contact'), document.querySelector('.foot')].forEach(el => el && fio.observe(el));
}
const menu = document.getElementById('menu'), mm = document.getElementById('mm');
if (menu && mm) {
  const setMM = o => { mm.hidden = !o; menu.setAttribute('aria-expanded', o); document.documentElement.classList.toggle('mmopen', o); if (o) { const x = document.getElementById('mmx'); x && x.focus(); } else menu.focus({ preventScroll: true }); };
  menu.addEventListener('click', () => setMM(mm.hidden));
  document.getElementById('mmx').addEventListener('click', () => setMM(false));
  mm.addEventListener('click', e => { if (e.target.closest('a')) setMM(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !mm.hidden) setMM(false); });
  addEventListener('resize', () => { if (innerWidth > 760 && !mm.hidden) setMM(false); });
}

/* Quote panel: Get Quote on WhatsApp, or a two-field callback request */
const WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5.1 5.1 0 0 0 1 2.7 11.6 11.6 0 0 0 4.5 3.9c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>';
const dlg = document.createElement('dialog');
dlg.className = 'qd';
dlg.setAttribute('aria-labelledby', 'qt');
dlg.innerHTML = `<div class="qbox">
<button class="qx" type="button" aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
<h2 id="qt">Get a quote</h2><p class="qs"><span id="qsub"></span></p>
<div id="qmain">
<div id="qpick" class="qpick" hidden><a class="btn qpkb" href="promotional-videos#packages">Choose from existing packages <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></a><div class="qor"><span>or</span></div></div>
<form class="qf" id="qform" novalidate>
<label for="qname">Name <i>(optional)</i></label><input id="qname" name="name" autocomplete="name" placeholder="Your name">
<label for="qphone">Mobile number</label><input id="qphone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="Your mobile number" required aria-required="true">
<p class="err" id="qerr" role="alert"></p>
<button class="btn b-y" type="submit">Request a callback</button>
<p class="qpriv">By requesting a callback you agree to our <a href="/privacy">Privacy Policy</a>.</p>
</form>
<div class="qor"><span>or</span></div>
<div id="qwa"></div>
</div>
<div class="qok" id="qok" hidden><div class="tick"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg></div><h2>Thank you!</h2><p>We'll call you back shortly.</p></div>
</div>`;
document.body.appendChild(dlg);
const $ = id => dlg.querySelector('#' + id);
let subject = '', link = '';
function setSubject(s, waText) {
  subject = s;
  link = wa(waText || ('Hello Flying Frames, I\'d like a quote for ' + subject + '. Please share the details.'));
  $('qwa').innerHTML = `<a class="btn qwa" href="${link}" target="_blank" rel="noopener">${WA_SVG}Get quote on WhatsApp</a>`;
}
function openQuote(t) {
  const book = t.hasAttribute('data-book');
  $('qpick').hidden = !book; dlg.classList.toggle('book', book); $('qt').textContent = book ? 'Book a shoot' : 'Get a quote';
  subject = book ? 'Drone shoot' : (t.dataset.quote || 'Drone shoot');
  link = wa(book ? 'Hi Flying Frames, I\'d like to book a drone shoot.' : (t.dataset.wa || ('Hello Flying Frames, I\'d like a quote for ' + subject + '. Please share the details.')));
  $('qsub').textContent = book ? '' : subject; $('qsub').parentElement.hidden = book;
  $('qmain').hidden = false; $('qok').hidden = true; $('qerr').textContent = '';
  $('qwa').innerHTML = `<a class="btn qwa" href="${link}" target="_blank" rel="noopener">${WA_SVG}Get quote on WhatsApp</a>`;
  if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  track('quote_open', { service: subject });
}
document.addEventListener('click', e => {
  const t = e.target.closest('[data-quote]');
  if (!t) return;
  e.preventDefault(); openQuote(t);
});
dlg.querySelector('.qx').addEventListener('click', () => dlg.close());
dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
['qname', 'qphone'].forEach(id => $(id).addEventListener('input', () => { $('qerr').textContent = ''; }));
$('qform').addEventListener('submit', async e => {
  e.preventDefault();
  const name = $('qname').value.trim(), phone = $('qphone').value.replace(/[^\d+]/g, '');
  const digits = phone.replace(/\D/g, '');
  if (digits.length < 10) { $('qerr').textContent = 'Enter a valid mobile number.'; $('qphone').focus(); return; }
  const btn = $('qform').querySelector('button'); btn.disabled = true; btn.textContent = 'Sending…';
  try {
    if (FORM_ENDPOINT) {
      /* FormSubmit can take 15s+ to reply even when the email is sent: wait up to 1s, then treat it as sent. */
      const send = fetch(FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify({ _subject: 'New callback request: ' + subject, _template: 'table', _captcha: 'false', name: name || '(not given)', phone, service: subject, page: location.href, time: new Date().toLocaleString('en-IN', { timeZone: 'Asia/Kolkata' }) }) })
        .then(async r => { const d = await r.json().catch(() => ({})); if (!r.ok || String(d.success) === 'false') throw new Error('send'); return 'ok'; });
      const res = await Promise.race([send, new Promise(ok => setTimeout(() => ok('slow'), 1000))]);
      if (res === 'slow') send.catch(() => {});
    }
    $('qmain').hidden = true; $('qok').hidden = false; $('qform').reset();
    track('generate_lead', { method: 'callback', service: subject });
  } catch (err) {
    $('qerr').textContent = "Couldn't send. Please try WhatsApp or call +91 " + WA.slice(2, 7) + ' ' + WA.slice(7) + '.';
  } finally { btn.disabled = false; btn.textContent = 'Request a callback'; }
});
}

/* Track contact and social clicks */
document.addEventListener('click', e => {
  const a = e.target.closest('a[href]'); if (!a) return;
  const h = a.getAttribute('href') || '';
  const inQuote = !!a.closest('dialog');
  if (h.startsWith('https://wa.me/')) track('whatsapp_click', { service: inQuote ? (document.querySelector('#qsub') || {}).textContent || '' : 'general' });
  else if (h.startsWith('tel:')) track('call_click');
  else if (h.startsWith('mailto:')) track('email_click');
  else if (/youtube\.com|instagram\.com|x\.com|whatsapp\.com\/channel/.test(h)) track('social_click', { network: (h.match(/(youtube|instagram|x|whatsapp)\./) || [])[1] || 'other' });
}, true);

/* Light / dark switch (header button + mobile menu toggle) */
(function () {
  const root = document.documentElement, b = document.getElementById('tsw');
  const set = t => {
    root.setAttribute('data-theme', t);
    if (b) b.setAttribute('aria-pressed', t === 'light');
    document.querySelectorAll('[data-theme-set]').forEach(x => x.setAttribute('aria-pressed', x.dataset.themeSet === t));
    try { localStorage.setItem('ff-theme', t); } catch (e) {}
    track('theme_switch', { theme: t });
  };
  if (b) { b.setAttribute('aria-pressed', root.dataset.theme === 'light'); b.addEventListener('click', () => set(root.dataset.theme === 'light' ? 'dark' : 'light')); }
  document.querySelectorAll('[data-theme-set]').forEach(x => { x.setAttribute('aria-pressed', x.dataset.themeSet === root.dataset.theme); x.addEventListener('click', () => set(x.dataset.themeSet)); });
})();

/* Request a video (Videos page): viewers suggest a project or area to cover on YouTube */
(function () {
  const btns = document.querySelectorAll('[data-rv]'); if (!btns.length) return;
  const RV_ENDPOINT = 'https://formsubmit.co/ajax/1a6d4156d6aa1c7b1f8c5a95147db2c1';
  const d = document.createElement('dialog');
  d.className = 'qd'; d.setAttribute('aria-labelledby', 'rvt');
  d.innerHTML = `<div class="qbox">
<button class="qx" type="button" aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
<div id="rvmain"><h2 id="rvt">Request a video on YouTube</h2><p class="rvsub">Tell us a project, area or idea you'd like to see in our next video.</p>
<form class="qf" id="rvform" novalidate>
<label for="rvname">Name <i>(optional)</i></label><input id="rvname" autocomplete="name" placeholder="Your name">
<label for="rvphone">Mobile number</label><input id="rvphone" type="tel" inputmode="tel" autocomplete="tel" placeholder="Your mobile number" required>
<label for="rvproj">Which project or area should we cover?</label><textarea id="rvproj" rows="3" placeholder="e.g. My Home Apas, Kokapet or Neopolis"></textarea>
<p class="err" id="rverr" role="alert"></p>
<button class="btn b-y" type="submit">Submit request</button>
</form></div>
<div id="rvok" hidden><div class="okic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg></div><h2>Request received!</h2><p class="rvsub">We've got your request and will try our best to cover it in upcoming videos.</p></div>
</div>`;
  document.body.appendChild(d);
  const q = id => d.querySelector('#' + id);
  const close = () => d.close ? d.close() : d.removeAttribute('open');
  d.querySelector('.qx').addEventListener('click', close);
  d.addEventListener('click', e => { if (e.target === d) close(); });
  const openRV = () => {
    q('rvmain').hidden = false; q('rvok').hidden = true; q('rverr').textContent = '';
    if (d.showModal) d.showModal(); else d.setAttribute('open', '');
  };
  if (location.hash === '#request-video') { openRV(); track('video_request_open', { via: 'link' }); }
  addEventListener('hashchange', () => { if (location.hash === '#request-video') openRV(); });
  btns.forEach(b => b.addEventListener('click', () => {
    q('rvmain').hidden = false; q('rvok').hidden = true; q('rverr').textContent = '';
    if (d.showModal) d.showModal(); else d.setAttribute('open', '');
    track('video_request_open');
  }));
  q('rvform').addEventListener('submit', async e => {
    e.preventDefault();
    const name = q('rvname').value.trim(), phone = q('rvphone').value.replace(/[^\d+]/g, ''), proj = q('rvproj').value.trim();
    if (phone.replace(/\D/g, '').length < 10) { q('rverr').textContent = 'Enter a valid mobile number.'; q('rvphone').focus(); return; }
    const btn = q('rvform').querySelector('button'); btn.disabled = true; btn.textContent = 'Sending…';
    try {
      const send = fetch(RV_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify({ _subject: 'New video request', _template: 'table', _captcha: 'false', name: name || '(not given)', phone, project: proj || '(not given)', page: location.href, time: new Date().toLocaleString('en-IN', { timeZone: 'Asia/Kolkata' }) }) })
        .then(async r => { const x = await r.json().catch(() => ({})); if (!r.ok || String(x.success) === 'false') throw new Error('send'); return 'ok'; });
      const res = await Promise.race([send, new Promise(ok => setTimeout(() => ok('slow'), 1000))]);
      if (res === 'slow') send.catch(() => {});
      q('rvmain').hidden = true; q('rvok').hidden = false; q('rvform').reset();
      track('video_request', { project: proj.slice(0, 90) });
    } catch (err) {
      q('rverr').textContent = "Couldn't send. Please try again or WhatsApp us.";
    } finally { btn.disabled = false; btn.textContent = 'Submit request'; }
  });
})();
