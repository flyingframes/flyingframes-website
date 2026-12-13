# Buy / Sell page (lead forms) and Polls page (ongoing + past polls, results in %). Loaded by build.py.
# Both start as hidden pages (noindex, not in the menu or sitemap) until approved.

HIDDEN_PAGES = {'polls.html'}

# Polls: status 'ongoing' takes votes; 'past' shows final results only. Add new polls at the top.
POLLS = [
    dict(id='grow-2027', status='ongoing', q='Which area will grow the fastest in 2027?',
         options=['Kokapet', 'Kollur', 'Tellapur', 'Neopolis']),
    dict(id='plan-next-year', status='ongoing', q='What are you planning in the next 12 months?',
         options=['Buy a flat', 'Buy a plot', 'Invest in property', 'Just exploring']),
]

def _noindex(page):
    return page.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)

FORM_ENDPOINT_JS = "'https://formsubmit.co/ajax/1a6d4156d6aa1c7b1f8c5a95147db2c1'"

EXTRA_CSS = '''<style>
.xwrap{max-width:720px}
.seg{display:inline-flex;gap:4px;padding:5px;border:1px solid var(--line);border-radius:14px;background:var(--panel);margin:26px 0 0}
.seg button{min-height:46px;padding:0 20px;border:0;border-radius:10px;background:none;color:var(--mute);font:600 16px Inter,sans-serif;cursor:pointer}
.seg button[aria-selected=true]{background:var(--yf,#ffc72c);color:#111}
.xcard{margin-top:22px;padding:clamp(20px,3vw,32px);border:1px solid var(--line);border-radius:18px;background:var(--panel)}
.xcard[hidden]{display:none}
.xf{display:grid;grid-template-columns:1fr 1fr;gap:16px 18px}
.xf .full{grid-column:1/-1}
.xf label{display:block;font-size:14px;color:var(--mute);margin:0 0 7px}
.xf label i{font-style:normal;opacity:.7}
.xf input,.xf select{width:100%;min-height:50px;padding:0 14px;border-radius:10px;border:1px solid #3a4048;background:var(--bg);color:var(--ink);font:16px Inter,sans-serif}
.xf select{appearance:none;background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(135deg,currentColor 50%,transparent 50%);background-position:calc(100% - 20px) 21px,calc(100% - 15px) 21px;background-size:5px 5px;background-repeat:no-repeat;padding-right:36px}
.xf input:focus,.xf select:focus{outline:2px solid var(--y);outline-offset:1px;border-color:transparent}
.xf .err{grid-column:1/-1;color:#ff8a80;font-size:14px;margin:0;min-height:0}
.xf .btn{grid-column:1/-1;min-height:54px;justify-content:center;font-size:17px;border:0;cursor:pointer}
.xok{text-align:center;padding:16px 0 6px}.xok[hidden]{display:none}
.xok .okic{width:64px;height:64px;margin:0 auto 16px;border-radius:50%;display:grid;place-items:center;background:var(--yf,#ffc72c);color:#111;box-shadow:0 0 0 10px rgba(255,199,44,.18)}
.xok .okic svg{width:30px;height:30px}.xok h2{margin:0 0 8px;font-size:24px}.xok p{color:var(--mute);margin:0 0 18px}
.xok button{background:none;border:0;color:var(--y);font:600 15px Inter,sans-serif;cursor:pointer;text-decoration:underline;text-underline-offset:4px}
html[data-theme=light] .xf input,html[data-theme=light] .xf select{border-color:#D3CDBF;background-color:#fff;color:#121417}
@media(max-width:620px){.xf{grid-template-columns:minmax(0,1fr)}.seg{display:flex}.seg button{flex:1;padding:0 10px}}
/* polls */
.plist{display:grid;gap:18px}
.pcard{padding:clamp(20px,3vw,28px);border:1px solid var(--line);border-radius:18px;background:var(--panel)}
.pcard h3{font:800 clamp(18px,2vw,21px)/1.3 Montserrat,sans-serif;margin:0 0 18px}
.popts{display:grid;gap:10px}
.popt{position:relative;display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:52px;padding:0 16px;border:1.5px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink);font:600 16px Inter,sans-serif;text-align:left;cursor:pointer;overflow:hidden;width:100%}
button.popt:hover{border-color:var(--y)}
.popt .bar{position:absolute;inset:0 auto 0 0;width:0;background:rgba(255,199,44,.16);transition:width .7s ease}
.popt.mine .bar{background:rgba(255,199,44,.32)}
.popt.mine{border-color:var(--y)}
.popt span{position:relative}
.popt .pct{font-weight:800}
.pmeta{margin:14px 0 0;color:var(--mute);font-size:14px}
.ptag{display:inline-block;margin:0 0 12px;padding:4px 10px;border-radius:99px;font:700 12px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase}
.ptag.live{background:rgba(31,163,92,.15);color:#3ccf7d}.ptag.done{background:rgba(167,172,180,.15);color:var(--mute)}
.pempty{padding:26px;border:1px dashed var(--line);border-radius:16px;color:var(--mute);text-align:center}
.psec{font:800 clamp(20px,2.2vw,26px) Montserrat,sans-serif;margin:0 0 18px}
html[data-theme=light] .popt{background:#fff}
html[data-theme=light] .popt .bar{background:#FFF3CC}html[data-theme=light] .popt.mine .bar{background:#FFE08A}
html[data-theme=light] .ptag.live{color:#13843F}
</style>'''

TICK_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg>'

def _sel(name, label, opts, full=False):
    o = '<option value="" selected disabled>Select</option>' + ''.join(f'<option>{esc(x)}</option>' for x in opts)
    return f'<div class="{"full" if full else ""}"><label for="{name}">{label}</label><select id="{name}" name="{name}">{o}</select></div>'

def _inp(name, label, ph='', typ='text', full=False, extra=''):
    return f'<div class="{"full" if full else ""}"><label for="{name}">{label}</label><input id="{name}" name="{name}" type="{typ}" placeholder="{esc(ph)}" {extra}></div>'

def _chips(name, label, opts, full=True):
    c = ''.join(f'<label class="chip"><input type="radio" name="{name}" value="{esc(x)}"><span>{esc(x)}</span></label>' for x in opts)
    return f'<fieldset class="{"full" if full else ""}"><legend>{label}</legend><div class="chips">{c}</div></fieldset>'

BS_CSS = """<style>
.bsh .badge2{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border:1px solid var(--line);border-radius:99px;font:700 12px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--y);margin:0 0 16px}
.bsh .badge2 i{width:6px;height:6px;border-radius:50%;background:var(--yf,#ffc72c)}
.seg.big{display:flex;width:100%;max-width:440px}
.seg.big button{flex:1;display:inline-flex;align-items:center;justify-content:center;gap:9px;min-height:52px}
.seg.big svg{width:19px;height:19px}
.xf fieldset{border:0;margin:0;padding:0;min-width:0}
.xf legend{padding:0;font-size:14px;color:var(--mute);margin:0 0 9px}
.xf .sec{grid-column:1/-1;display:flex;align-items:center;gap:12px;margin:6px 0 -2px;font:700 12px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.xf .sec:after{content:"";flex:1;height:1px;background:var(--line)}
.xf .sec:first-child{margin-top:0}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{position:relative;margin:0!important;cursor:pointer}
.chip input{position:absolute;opacity:0;pointer-events:none}
.chip span{display:inline-flex;align-items:center;min-height:42px;padding:0 15px;border:1.5px solid #3a4048;border-radius:99px;background:var(--bg);color:var(--ink);font:500 15px Inter,sans-serif;transition:border-color .15s,background .15s}
.chip:hover span{border-color:var(--y)}
.chip input:checked+span{background:var(--yf,#ffc72c);border-color:var(--yf,#ffc72c);color:#111;font-weight:700}
.chip input:focus-visible+span{outline:2px solid var(--y);outline-offset:2px}
.xf .unit{position:relative}.xf .unit input{padding-right:58px}
.xf .unit b{position:absolute;right:14px;bottom:15px;font:500 14px Inter,sans-serif;color:var(--mute);pointer-events:none}
.xf .unit.pre input{padding-left:32px;padding-right:14px}.xf .unit.pre b{left:14px;right:auto}
.xf .bswa{grid-column:1/-1;display:inline-flex;align-items:center;justify-content:center;gap:9px;min-height:50px;margin-top:-4px;border:1.5px solid #25D366;border-radius:12px;color:var(--ink);font:600 16px Inter,sans-serif;text-decoration:none;transition:background .15s}
.xf .bswa:hover{background:rgba(37,211,102,.1)}
.xf .bswa svg{width:20px;height:20px;color:#25D366}
html[data-theme=light] .xf .bswa{color:#121417;background:#fff}
@media(max-width:620px){.chips{gap:7px}.chip span{min-height:40px;padding:0 13px;font-size:14px}}
html[data-theme=light] .chip span{border-color:#D3CDBF;background:#fff;color:#121417}
html[data-theme=light] .chip input:checked+span{background:#FFC72C;border-color:#FFC72C;color:#111}
</style>"""

ICON_BUY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>'
ICON_SELL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/></svg>'

def build_buysell():
    types = ['Flat', 'Villa', 'Plot', 'Commercial']
    you = lambda p: ('<div class="sec">Your details</div>'
                     + _inp(p + '_name', 'Name', 'Your name', extra='autocomplete="name"')
                     + _inp(p + '_phone', 'Mobile number', 'Your mobile number', 'tel', extra='inputmode="tel" autocomplete="tel"'))
    buy = ('<form class="xf" id="fbuy" novalidate data-kind="Buyer">' + you('b')
           + '<div class="sec">What you\'re looking for</div>'
           + _inp('b_project', 'Preferred project', 'e.g. My Home Apas')
           + _inp('b_area', 'Preferred area', 'e.g. Kokapet')
           + _chips('b_type', 'Property type', types)
           + _chips('b_budget', 'Budget', ['Under ₹1 Cr', '₹1 – 1.5 Cr', '₹1.5 – 2.5 Cr', '₹2.5 – 4 Cr', '₹4 – 6 Cr', 'Above ₹6 Cr'])
           + _chips('b_poss', 'Possession', ['0–3 months', '3 months – 1 year', '1–3 years', '3+ years'])
           + '<p class="err" role="alert"></p><button class="btn b-y" type="submit">Submit</button>'
           + '<a class="bswa" href="#" target="_blank" rel="noopener" data-bswa="buy"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5.1 5.1 0 0 0 1 2.7 11.6 11.6 0 0 0 4.5 3.9c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>Chat on WhatsApp</a></form>')
    sell = ('<form class="xf" id="fsell" novalidate data-kind="Seller">' + you('s')
            + '<div class="sec">Your property</div>'
            + _inp('s_prop', 'Property name', 'Project or community name', full=True)
            + _chips('s_type', 'Property type', types)
            + '<div class="unit"><label for="s_size">Size</label><input id="s_size" name="s_size" type="text" inputmode="numeric" placeholder="e.g. 1850"><b>sq ft</b></div>'
            + '<div class="unit pre"><label for="s_price">Expected price</label><input id="s_price" name="s_price" type="text" placeholder="e.g. 1.6 Cr"><b>₹</b></div>'
            + '<p class="err" role="alert"></p><button class="btn b-y" type="submit">Submit</button>'
            + '<a class="bswa" href="#" target="_blank" rel="noopener" data-bswa="sell"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5.1 5.1 0 0 0 1 2.7 11.6 11.6 0 0 0 4.5 3.9c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>Chat on WhatsApp</a></form>')
    ok = lambda k: f'<div class="xok" id="ok{k}" hidden><div class="okic">{TICK_SVG}</div><h2>Request received!</h2><p>We\'ve got your details and will get in touch soon.</p><button type="button" data-again="{k}">Submit another</button></div>'
    body = f'''<section class="phead bsh" style="padding-block:clamp(32px,5vw,64px)">
<div class="wrap xwrap">
<span class="badge2"><i></i>Buy &amp; Sell</span>
<h1>Buy or sell property</h1>
<p class="lead">Share a few details and we'll call you back.</p>
<div class="seg big" role="tablist" aria-label="Buy or sell"><button type="button" role="tab" aria-selected="true" data-tab="buy">{ICON_BUY}I want to buy</button><button type="button" role="tab" aria-selected="false" data-tab="sell">{ICON_SELL}I want to sell</button></div>
<div class="xcard" id="pbuy">{buy}{ok('buy')}</div>
<div class="xcard" id="psell" hidden>{sell}{ok('sell')}</div>
</div>
</section>
'''
    js = '''<script>
{
const EP = ''' + FORM_ENDPOINT_JS + ''';
const tabs = document.querySelectorAll('[data-tab]');
const show = t => { tabs.forEach(b => b.setAttribute('aria-selected', b.dataset.tab === t)); document.getElementById('pbuy').hidden = t !== 'buy'; document.getElementById('psell').hidden = t !== 'sell'; };
tabs.forEach(b => b.addEventListener('click', () => { show(b.dataset.tab); try { history.replaceState(null, '', '#' + b.dataset.tab); } catch (e) {} }));
if (location.hash === '#sell') show('sell');
const LABELS = { b_name: 'Name', b_phone: 'Mobile', b_project: 'Preferred project', b_area: 'Preferred area', b_type: 'Property type', b_budget: 'Budget', b_poss: 'Possession',
  s_name: 'Name', s_phone: 'Mobile', s_prop: 'Property name', s_type: 'Property type', s_size: 'Size (sq ft)', s_price: 'Expected price (Rs)' };
document.querySelectorAll('form.xf').forEach(f => f.addEventListener('submit', async e => {
  e.preventDefault();
  const kind = f.dataset.kind, err = f.querySelector('.err'), btn = f.querySelector('button[type=submit]');
  const tel = f.querySelector('input[type=tel]'), phone = tel.value.replace(/[^\\d+]/g, '');
  if (phone.replace(/\\D/g, '').length < 10) { err.textContent = 'Enter a valid mobile number.'; tel.focus(); return; }
  err.textContent = ''; btn.disabled = true; btn.textContent = 'Sending…';
  const data = { _subject: 'New ' + kind.toLowerCase() + ' lead', _template: 'table', _captcha: 'false', type: kind };
  const fd = new FormData(f);
  Object.keys(LABELS).filter(k => k[0] === (kind === 'Buyer' ? 'b' : 's')).forEach(k => { data[LABELS[k]] = String(fd.get(k) || '').trim() || '(not given)'; });
  data.Mobile = phone; data.page = location.href; data.time = new Date().toLocaleString('en-IN', { timeZone: 'Asia/Kolkata' });
  try {
    const send = fetch(EP, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(data) })
      .then(async r => { const x = await r.json().catch(() => ({})); if (!r.ok || String(x.success) === 'false') throw new Error('send'); return 'ok'; });
    const res = await Promise.race([send, new Promise(ok => setTimeout(() => ok('slow'), 1000))]);
    if (res === 'slow') send.catch(() => {});
    const k = f.id === 'fbuy' ? 'buy' : 'sell';
    f.hidden = true; document.getElementById('ok' + k).hidden = false; f.reset();
    if (typeof track === 'function') track('generate_lead', { method: kind.toLowerCase() + '_form' });
  } catch (x) { err.textContent = "Couldn't send. Please try again or WhatsApp us."; }
  finally { btn.disabled = false; btn.textContent = 'Submit'; }
}));
const WAMSG = { buy: "Hi Flying Frames, I'm looking to buy a property in Hyderabad.", sell: "Hi Flying Frames, I'd like to sell my property in Hyderabad." };
document.querySelectorAll('[data-bswa]').forEach(a => {
  const f = a.closest('form'), k = a.dataset.bswa;
  const upd = () => {
    const fd = new FormData(f), lines = [];
    Object.keys(LABELS).filter(n => n[0] === k[0] && !/_(name|phone)$/.test(n)).forEach(n => { const v = String(fd.get(n) || '').trim(); if (v) lines.push(LABELS[n].replace(' (Rs)', '') + ': ' + v); });
    a.href = window.ffWa ? window.ffWa(WAMSG[k] + (lines.length ? '\\n\\n' + lines.join('\\n') : '')) : '#';
  };
  upd(); f.addEventListener('input', upd); f.addEventListener('change', upd);
  a.addEventListener('click', () => { upd(); if (typeof track === 'function') track('whatsapp_click', { service: k + '_form' }); });
});
document.querySelectorAll('[data-again]').forEach(b => b.addEventListener('click', () => { const k = b.dataset.again; document.getElementById('ok' + k).hidden = true; document.getElementById('f' + k).hidden = false; }));
}
</script>'''
    page = head('Buy or sell property | Flying Frames', 'Share your property requirement to buy or sell in Hyderabad and Flying Frames will get in touch.', EXTRA_CSS + BS_CSS)
    page += header('Buy & Sell') + body + footer(js)
    (ROOT / 'buy-sell.html').write_text(page)

def build_polls():
    import json
    live = [p for p in POLLS if p['status'] == 'ongoing']
    past = [p for p in POLLS if p['status'] == 'past']
    live_html = ''.join(f'<article class="pcard" data-poll="{esc(p["id"])}"><h3>{esc(p["q"])}</h3><div class="popts">' + ''.join(f'<button type="button" class="popt" data-i="{n}"><span>{esc(o)}</span></button>' for n, o in enumerate(p['options'])) + '</div><p class="pmeta">Tap an option to vote.</p></article>' for p in live) or '<div class="pempty">No active polls right now. Check back soon.</div>'
    past_html = ''.join(f'<button type="button" class="prow" data-open="{esc(p["id"])}"><span>{esc(p["q"])}</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg></button>' for p in past) or '<div class="pempty">Results of closed polls will appear here.</div>'
    body = f"""<section class="phead" style="padding-block:clamp(32px,5vw,64px)">
<div class="wrap xwrap">
<h1>Polls</h1>
<p class="lead">Vote on what's happening in Hyderabad real estate.</p>
<div class="seg" role="tablist" aria-label="Polls"><button type="button" role="tab" aria-selected="true" data-ptab="active">Active</button><button type="button" role="tab" aria-selected="false" data-ptab="past">Past</button></div>
</div>
</section>
<section class="band" style="padding-top:clamp(24px,3vw,40px)">
<div class="wrap xwrap">
<div id="pactive"><div class="plist">{live_html}</div></div>
<div id="ppast" hidden><div class="plist" id="plistpast">{past_html}</div>
<div id="presult" hidden><button type="button" class="pback" id="pback"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg>All past polls</button><article class="pcard"><span class="ptag done">Final results</span><h3 id="prq"></h3><div class="popts" id="pro"></div><p class="pmeta" id="prm"></p></article></div>
</div>
</div>
</section>
<div class="pthanks" id="pthanks" hidden><div class="pth"><div class="okic">{TICK_SVG}</div><h2>Thanks for voting!</h2><p>Results will be shared once the poll closes.</p></div></div>
"""
    data = {p['id']: {'q': p['q'], 'options': p['options'], 'status': p['status']} for p in POLLS}
    (ROOT / 'api').mkdir(exist_ok=True)
    (ROOT / 'api' / 'polls.json').write_text(json.dumps(data, ensure_ascii=False))
    js = """<script>
{
const POLLS = """ + json.dumps(data, ensure_ascii=False) + """;
const API = '/api/poll.php';
const voted = id => { try { return localStorage.getItem('ffpoll:' + id); } catch (e) { return null; } };
const tabs = document.querySelectorAll('[data-ptab]');
function showTab(t) {
  tabs.forEach(b => b.setAttribute('aria-selected', b.dataset.ptab === t));
  document.getElementById('pactive').hidden = t !== 'active'; document.getElementById('ppast').hidden = t !== 'past';
  try { history.replaceState(null, '', t === 'past' ? '#past' : location.pathname); } catch (e) {}
}
tabs.forEach(b => b.addEventListener('click', () => { showTab(b.dataset.ptab); closeResult(); }));
// Active: mark polls already voted from this browser
function markVoted(card) {
  const box = card.querySelector('.popts'); box.innerHTML = '<div class="pdone">✓ You voted: ' + POLLS[card.dataset.poll].options[+voted(card.dataset.poll)].replace(/</g, '&lt;') + '</div>';
  card.querySelector('.pmeta').textContent = 'Results will be shared once the poll closes.';
}
document.querySelectorAll('#pactive [data-poll]').forEach(card => {
  if (voted(card.dataset.poll) !== null) markVoted(card);
  card.addEventListener('click', async e => {
    const b = e.target.closest('button.popt'); if (!b) return;
    const id = card.dataset.poll, i = +b.dataset.i;
    card.querySelectorAll('button.popt').forEach(x => x.disabled = true); b.classList.add('mine');
    let ok = false;
    try { const r = await fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ poll: id, option: i }) }); ok = r.ok || r.status === 429; } catch (x) {}
    if (!ok) { card.querySelector('.pmeta').textContent = "Couldn't record your vote. Please try again."; card.querySelectorAll('button.popt').forEach(x => x.disabled = false); b.classList.remove('mine'); return; }
    try { localStorage.setItem('ffpoll:' + id, String(i)); } catch (x) {}
    if (typeof track === 'function') track('poll_vote', { poll: id, option: POLLS[id].options[i] });
    const th = document.getElementById('pthanks'); th.hidden = false;
    setTimeout(() => { th.hidden = true; markVoted(card); document.getElementById('pactive').scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 1800);
  });
});
// Past: list of titles, tap to open final results
let results = null;
const getResults = () => results || (results = fetch(API, { cache: 'no-store' }).then(r => r.json()).catch(() => ({}))); 
function closeResult() { document.getElementById('presult').hidden = true; document.getElementById('plistpast').hidden = false; }
document.getElementById('pback').addEventListener('click', closeResult);
document.querySelectorAll('[data-open]').forEach(b => b.addEventListener('click', async () => {
  const id = b.dataset.open, p = POLLS[id];
  document.getElementById('plistpast').hidden = true; document.getElementById('presult').hidden = false;
  document.getElementById('prq').textContent = p.q;
  const box = document.getElementById('pro'), meta = document.getElementById('prm'); box.innerHTML = ''; meta.textContent = 'Loading results…';
  const res = (await getResults())[id];
  const total = res ? res.total : 0, max = res ? Math.max(...res.counts) : 0;
  // whole-number percentages that always add up to 100
  const pcts = (() => { if (!total) return p.options.map(() => 0); const raw = res.counts.map(c => c * 100 / total), fl = raw.map(Math.floor); let left = 100 - fl.reduce((a, b) => a + b, 0); raw.map((r, i) => [r - fl[i], i]).sort((a, b) => b[0] - a[0]).forEach(([, i]) => { if (left > 0) { fl[i]++; left--; } }); return fl; })();
  p.options.forEach((o, i) => {
    const pct = pcts[i];
    const el = document.createElement('div'); el.className = 'popt' + (total && res.counts[i] === max ? ' mine' : '');
    el.innerHTML = '<i class="bar"></i><span>' + o.replace(/</g, '&lt;') + '</span><span class="pct">' + pct + '%</span>';
    box.appendChild(el); requestAnimationFrame(() => requestAnimationFrame(() => { el.querySelector('.bar').style.width = pct + '%'; }));
  });
  meta.textContent = res ? total + (total === 1 ? ' vote' : ' votes') : 'Results unavailable right now.';
}));
if (location.hash === '#past') showTab('past');
}
</script>"""
    css = EXTRA_CSS.replace('</style>', """.prow{display:flex;align-items:center;justify-content:space-between;gap:14px;width:100%;min-height:64px;padding:16px 20px;border:1px solid var(--line);border-radius:14px;background:var(--panel);color:var(--ink);font:700 17px/1.35 Inter,sans-serif;text-align:left;cursor:pointer}
.prow:hover{border-color:var(--y)}.prow svg{width:20px;height:20px;flex:none;color:var(--y)}
.pback{display:inline-flex;align-items:center;gap:6px;margin:0 0 16px;padding:0;border:0;background:none;color:var(--mute);font:600 15px Inter,sans-serif;cursor:pointer}.pback svg{width:18px;height:18px}.pback:hover{color:var(--y)}
.pdone{padding:14px 16px;border-radius:12px;background:rgba(255,199,44,.1);border:1px solid rgba(255,199,44,.35);font-weight:600}
.pthanks{position:fixed;inset:0;z-index:70;display:grid;place-items:center;background:rgba(5,6,8,.55);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
.pthanks[hidden]{display:none}
.pth{width:min(380px,calc(100vw - 32px));padding:30px 26px;border-radius:20px;background:var(--panel);border:1px solid var(--line);text-align:center;animation:pin .25s ease}
.pth .okic{width:64px;height:64px;margin:0 auto 16px;border-radius:50%;display:grid;place-items:center;background:var(--yf,#ffc72c);color:#111;box-shadow:0 0 0 10px rgba(255,199,44,.18)}.pth .okic svg{width:30px;height:30px}
.pth h2{margin:0 0 6px;font-size:22px}.pth p{margin:0;color:var(--mute)}
@keyframes pin{from{transform:scale(.94);opacity:0}to{transform:none;opacity:1}}
html[data-theme=light] .prow{background:#fff}html[data-theme=light] .pdone{background:#FFF3CC;border-color:#F1D27A}
</style>""")
    page = _noindex(head('Polls | Flying Frames', 'Active and past polls on Hyderabad real estate by Flying Frames.', css))
    page += header() + body + footer(js)
    (ROOT / 'polls.html').write_text(page)
