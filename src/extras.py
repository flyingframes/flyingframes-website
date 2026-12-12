# Buy / Sell page (lead forms) and Polls page (ongoing + past polls, results in %). Loaded by build.py.
# Both start as hidden pages (noindex, not in the menu or sitemap) until approved.

HIDDEN_PAGES = {'buy-sell.html', 'polls.html'}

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

def build_buysell():
    types = ['Flat / apartment', 'Villa / independent house', 'Plot / land', 'Commercial']
    buy = ('<form class="xf" id="fbuy" novalidate data-kind="Buyer">'
           + _inp('b_name', 'Name', 'Your name', extra='autocomplete="name"')
           + _inp('b_phone', 'Mobile number', 'Your mobile number', 'tel', extra='inputmode="tel" autocomplete="tel"')
           + _inp('b_area', 'Preferred area(s)', 'e.g. Kokapet, Tellapur', full=True)
           + _sel('b_type', 'Property type', types)
           + _sel('b_budget', 'Budget', ['Under ₹50 L', '₹50 L – ₹1 Cr', '₹1 Cr – ₹2 Cr', '₹2 Cr – ₹5 Cr', 'Above ₹5 Cr'])
           + _sel('b_when', 'When are you planning to buy?', ['Within 3 months', '3–6 months', '6–12 months', 'Just exploring'], full=True)
           + '<p class="err" role="alert"></p><button class="btn b-y" type="submit">Submit</button></form>')
    sell = ('<form class="xf" id="fsell" novalidate data-kind="Seller">'
            + _inp('s_name', 'Name', 'Your name', extra='autocomplete="name"')
            + _inp('s_phone', 'Mobile number', 'Your mobile number', 'tel', extra='inputmode="tel" autocomplete="tel"')
            + _inp('s_loc', 'Property location', 'e.g. Narsingi, Hyderabad', full=True)
            + _sel('s_type', 'Property type', types)
            + _inp('s_size', 'Size', 'e.g. 1,850 sft or 200 sq yd')
            + _inp('s_price', 'Expected price <i>(optional)</i>', 'e.g. ₹1.2 Cr', full=True)
            + '<p class="err" role="alert"></p><button class="btn b-y" type="submit">Submit</button></form>')
    ok = lambda k: f'<div class="xok" id="ok{k}" hidden><div class="okic">{TICK_SVG}</div><h2>Request received!</h2><p>We\'ve got your details and will get in touch soon.</p><button type="button" data-again="{k}">Submit another</button></div>'
    body = f'''<section class="phead" style="padding-block:clamp(32px,5vw,64px)">
<div class="wrap xwrap">
<h1>Buy or sell property</h1>
<p class="lead">Share what you're looking for and we'll get in touch.</p>
<div class="seg" role="tablist" aria-label="Buy or sell"><button type="button" role="tab" aria-selected="true" data-tab="buy">I want to buy</button><button type="button" role="tab" aria-selected="false" data-tab="sell">I want to sell</button></div>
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
const LABELS = { b_name: 'Name', b_phone: 'Mobile', b_area: 'Preferred areas', b_type: 'Property type', b_budget: 'Budget', b_when: 'Timeline', s_name: 'Name', s_phone: 'Mobile', s_loc: 'Location', s_type: 'Property type', s_size: 'Size', s_price: 'Expected price' };
document.querySelectorAll('form.xf').forEach(f => f.addEventListener('submit', async e => {
  e.preventDefault();
  const kind = f.dataset.kind, err = f.querySelector('.err'), btn = f.querySelector('button[type=submit]');
  const phone = f.querySelector('input[type=tel]').value.replace(/[^\\d+]/g, '');
  if (phone.replace(/\\D/g, '').length < 10) { err.textContent = 'Enter a valid mobile number.'; f.querySelector('input[type=tel]').focus(); return; }
  err.textContent = ''; btn.disabled = true; btn.textContent = 'Sending…';
  const data = { _subject: 'New ' + kind.toLowerCase() + ' lead', _template: 'table', _captcha: 'false', type: kind };
  f.querySelectorAll('input,select').forEach(x => { data[LABELS[x.name] || x.name] = x.value.trim() || '(not given)'; });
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
document.querySelectorAll('[data-again]').forEach(b => b.addEventListener('click', () => { const k = b.dataset.again; document.getElementById('ok' + k).hidden = true; document.getElementById('f' + k).hidden = false; }));
}
</script>'''
    page = _noindex(head('Buy or sell property | Flying Frames', 'Share your property requirement to buy or sell in Hyderabad and Flying Frames will get in touch.', EXTRA_CSS))
    page += header() + body + footer(js)
    (ROOT / 'buy-sell.html').write_text(page)

def build_polls():
    import json
    live = [p for p in POLLS if p['status'] == 'ongoing']
    past = [p for p in POLLS if p['status'] == 'past']
    def card(p):
        tag = '<span class="ptag live">Live</span>' if p['status'] == 'ongoing' else '<span class="ptag done">Closed</span>'
        return f'<article class="pcard" data-poll="{esc(p["id"])}" data-status="{p["status"]}">{tag}<h3>{esc(p["q"])}</h3><div class="popts"></div><p class="pmeta"></p></article>'
    live_html = ''.join(card(p) for p in live) or '<div class="pempty">No live polls right now. Check back soon.</div>'
    past_html = ''.join(card(p) for p in past) or '<div class="pempty">Results of closed polls will appear here.</div>'
    body = f'''<section class="phead" style="padding-block:clamp(32px,5vw,64px)">
<div class="wrap xwrap">
<h1>Polls</h1>
<p class="lead">Vote on what's happening in Hyderabad real estate and see what others think.</p>
</div>
</section>
<section class="band" style="padding-top:clamp(24px,3vw,40px)">
<div class="wrap xwrap">
<h2 class="psec">Live polls</h2>
<div class="plist">{live_html}</div>
<h2 class="psec" style="margin-top:clamp(40px,6vw,64px)">Past polls</h2>
<div class="plist">{past_html}</div>
</div>
</section>
'''
    data = {p['id']: {'q': p['q'], 'options': p['options'], 'status': p['status']} for p in POLLS}
    (ROOT / 'api').mkdir(exist_ok=True)
    (ROOT / 'api' / 'polls.json').write_text(json.dumps(data, ensure_ascii=False))
    js = '''<script>
{
const POLLS = ''' + json.dumps(data, ensure_ascii=False) + ''';
const API = '/api/poll.php';
const voted = id => { try { return localStorage.getItem('ffpoll:' + id); } catch (e) { return null; } };
function render(card, res) {
  const id = card.dataset.poll, p = POLLS[id], box = card.querySelector('.popts'), meta = card.querySelector('.pmeta');
  const mine = voted(id), showRes = res && (card.dataset.status === 'past' || mine !== null);
  box.innerHTML = '';
  p.options.forEach((o, i) => {
    const fixed = showRes || card.dataset.status === 'past';
    const el = document.createElement(fixed ? 'div' : 'button');
    el.className = 'popt' + (showRes && String(i) === mine ? ' mine' : '');
    if (!fixed) { el.type = 'button'; el.addEventListener('click', () => vote(card, i)); }
    const pct = showRes && res.total ? Math.round(res.counts[i] * 100 / res.total) : 0;
    el.innerHTML = '<i class="bar"></i><span>' + o.replace(/</g, '&lt;') + (showRes && String(i) === mine ? ' ✓' : '') + '</span>' + (showRes ? '<span class="pct">' + pct + '%</span>' : '');
    box.appendChild(el);
    if (showRes) requestAnimationFrame(() => requestAnimationFrame(() => { el.querySelector('.bar').style.width = pct + '%'; }));
  });
  meta.textContent = showRes ? (res.total + (res.total === 1 ? ' vote' : ' votes')) + (card.dataset.status === 'past' ? ' · Final results' : '') : (res === null ? 'Results unavailable right now. You can still vote.' : 'Tap an option to vote and see results.');
}
async function vote(card, i) {
  const id = card.dataset.poll;
  card.querySelectorAll('button.popt').forEach(b => b.disabled = true);
  try {
    const r = await fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ poll: id, option: i }) });
    const d = await r.json();
    try { localStorage.setItem('ffpoll:' + id, String(i)); } catch (e) {}
    render(card, d.result || null);
    if (typeof track === 'function') track('poll_vote', { poll: id, option: POLLS[id].options[i] });
  } catch (e) { card.querySelector('.pmeta').textContent = "Couldn't record your vote. Please try again."; card.querySelectorAll('button.popt').forEach(b => b.disabled = false); }
}
const cards = [...document.querySelectorAll('[data-poll]')];
cards.forEach(c => render(c, undefined));
fetch(API + '?ids=' + cards.map(c => c.dataset.poll).join(','), { cache: 'no-store' }).then(r => r.json()).then(d => cards.forEach(c => render(c, d[c.dataset.poll] || null))).catch(() => cards.forEach(c => render(c, null)));
}
</script>'''
    page = _noindex(head('Polls | Flying Frames', 'Live and past polls on Hyderabad real estate by Flying Frames, with results in percent.', EXTRA_CSS))
    page += header() + body + footer(js)
    (ROOT / 'polls.html').write_text(page)
