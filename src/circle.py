# "Explore all services" page: services arranged in a circle around the logo. Loaded by build.py.

SHORT = {
 'construction-progress-updates': 'Construction Updates',
 'promotional-videos': 'Promotional Videos',
 'property-tours': 'Property Tours',
 'land-and-plot-videos': 'Land & Plots',
 'stock-aerial-footage': 'Stock Footage',
}

CIRCLE_CSS = '''<style>
.hubwrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,420px);gap:clamp(28px,4vw,64px);align-items:center}
.hub{position:relative;width:min(100%,640px);aspect-ratio:1;margin-inline:auto}
.hub .ring{position:absolute;inset:11%;border-radius:50%;border:2px dashed #3a4048}
.hub .core{position:absolute;inset:34%;border-radius:50%;display:grid;place-items:center;align-content:center;gap:6px;text-align:center;background:radial-gradient(circle at 50% 40%,#22201a,#12151a 70%);border:2px solid var(--y);box-shadow:0 0 0 10px rgba(255,199,44,.06)}
.hub .core img{width:62%;height:auto}
.node{position:absolute;left:calc(50% + var(--px));top:calc(50% + var(--py));transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:8px;width:140px;padding:0;background:none;border:0;color:var(--ink);font:600 15px/1.25 Inter,sans-serif;text-align:center;cursor:pointer}
.node .dot{width:80px;height:80px;border-radius:50%;display:grid;place-items:center;background:var(--panel);border:2px solid var(--line);color:var(--y);transition:transform .2s,border-color .2s,background .2s}
.node .dot svg{width:30px;height:30px}
.node:hover .dot{transform:scale(1.06);border-color:#5a606a}
.node[aria-pressed=true] .dot{background:var(--y);border-color:var(--y);color:#111}
.node[aria-pressed=true] b{color:var(--y)}
.node b{font-weight:600}
.detail{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:28px}
.detail h2{font-size:clamp(24px,2.6vw,30px);font-weight:800;margin:14px 0 8px}
.detail .desc{color:#e6e8eb;margin:18px 0 0;padding:14px 0;border-top:1px solid var(--line);font-size:17px;line-height:1.55}
.detail .row{display:grid;gap:6px;padding:14px 0;border-top:1px solid var(--line)}.detail .row p{margin:0;color:#e6e8eb;font-size:15px}
.bf .lab{color:var(--y)}.bft{display:flex;flex-wrap:wrap;gap:8px}.bft span{padding:6px 14px;border-radius:99px;border:1px solid var(--line);background:var(--bg);color:#e6e8eb;font-size:14px}
.lab{font:700 12px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.why2{margin:4px 0 4px;padding:14px 16px;border-radius:12px;background:rgba(255,199,44,.08);border:1px solid rgba(255,199,44,.3)}.why2 .lab{color:var(--y)}.wl2{list-style:none;margin:10px 0 0;padding:0;display:grid;gap:9px}.wl2 li{display:flex;gap:10px;align-items:center;color:#fff;font-weight:600;font-size:15px}.wi2{color:var(--y);display:grid}.wi2 svg{width:20px;height:20px}
.wl3 li{align-items:flex-start;font-weight:400;color:#d4d7dc;line-height:1.45}.wl3 li b{color:#fff;font-weight:700}.wl3 .wi2{margin-top:1px;flex:none;width:20px;margin-right:2px}.wl3 .wi2 svg{width:20px;height:20px}
.why2 p{margin:6px 0 0;color:#e6e8eb;font-size:15px}
.why2+.row{border-top:0}
.detail .acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.dh{display:flex;align-items:center;gap:14px}.dh h2{margin:0}
.detail .for{margin:14px 0 10px;padding:10px 14px;border-radius:10px;background:rgba(255,199,44,.08);border:1px solid rgba(255,199,44,.25);color:#e6e8eb;font-size:15px}.detail .for b{color:var(--y)}
.detail h3{font:700 14px Inter,sans-serif;letter-spacing:0;color:var(--mute);margin:18px 0 10px}
.ochips{display:flex;flex-wrap:wrap;gap:8px}.ochips span{border-radius:99px}
.taph{text-align:center;font-size:clamp(18px,2vw,22px);font-weight:700;margin:0 0 24px;color:var(--ink)}.taph::before{content:"";display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--y);margin-right:10px;vertical-align:middle}
@media(max-width:900px){.hubwrap{grid-template-columns:minmax(0,1fr)}}
@media(max-width:520px){.node{width:96px;font-size:12px}.node .dot{width:56px;height:56px}.node .dot svg{width:22px;height:22px}}
</style>'''

CIRCLE_JS = '''<script>
{
const nodes = [...document.querySelectorAll('.node')], cards = [...document.querySelectorAll('.detail')];
function pick(k) {
  nodes.forEach((n, i) => n.setAttribute('aria-pressed', i === k));
  cards.forEach((c, i) => c.hidden = i !== k);
}
nodes.forEach((n, k) => n.addEventListener('click', () => { pick(k); try { history.replaceState(null, '', '#' + n.dataset.id); } catch (e) {} if (innerWidth < 900) cards[k].scrollIntoView({behavior: 'smooth', block: 'start'}); }));
const s = nodes.findIndex(n => n.dataset.id === location.hash.slice(1));
pick(s >= 0 ? s : 0);
}
</script>'''

def build_services():
    import math
    n = len(SERVICES)
    nodes, cards = '', ''
    for k, s in enumerate(SERVICES):
        ang = -math.pi / 2 + k * 2 * math.pi / n
        x, y = 39 * math.cos(ang), 39 * math.sin(ang)
        nodes += f'<button class="node" type="button" data-id="{s["slug"]}" aria-pressed="false" style="--px:{x:.1f}%;--py:{y:.1f}%"><span class="dot"><svg class="i" viewBox="0 0 24 24">{ICON[s["icon"]]}</svg></span><b>{esc(SHORT[s["slug"]])}</b></button>'
        chips = ''.join(f'<span>{esc(n)}</span>' for n, _, _ in s['options'])
        if s.get("cadv"):
            why = '<div class="why2"><span class="lab">Why with us</span><ul class="wl2 wl3">' + ''.join(f'<li><span class="wi2">{why_svg(k)}</span><span><b>{esc(h)}</b> – {esc(d)}</span></li>' for h, d, k in s["cadv"]) + '</ul></div>'
        else:
            why = (f'<div class="why2"><span class="lab">Why with us</span><ul class="wl2">' + ''.join(f'<li><span class="wi2">{why_svg(k)}</span>{esc(h)}</li>' for h, d, k in why_items(s["adv"])) + '</ul></div>') if s.get("adv") else ''
        cards += f'''<article class="detail" id="d-{s["slug"]}" hidden>
<div class="dh">{ic(s)}<h2>{esc(s["name"])}</h2></div>
<p class="desc">{rich(s.get("cintro", s["intro"]))}</p>
<div class="row bf"><span class="lab">Best for</span><div class="bft">{''.join(f'<span>{esc(w)}</span>' for w in s["who"])}</div></div>
{'<div class="row bf"><span class="lab">Status</span><div class="bft"><span class="soonb">Coming soon</span></div></div>' if s.get("soon_box") else f'<div class="row bf"><span class="lab">{esc(s.get("opt_label", "Options"))}</span><div class="ochips bft">{chips}</div></div>'}
<div class="acts">{link(s["slug"] + ".html", "View details " + ARROW, "more")}<a class="btn {"b-wa" if s.get("soon") else "b-y"}" style="min-height:44px" {"" if s.get("soon") else f'data-quote="{esc(s["name"])}"'} data-wa="{('Hi Flying Frames, please notify me when ' + esc(s['name']) + ' is available.') if s.get('soon') else ("Hello Flying Frames, I'd like a quote for " + esc(s['name']) + '. Please share the details.')}" href="#">{'Get notified' if s.get('soon') else 'Get a quote'}</a></div>
</article>'''
    body = f'''<section class="phead" style="padding-block:clamp(32px,4vw,52px)">
<div class="wrap">
<a class="back" href="index.html">← Home</a>
<h1 style="margin-top:12px">Our services</h1>
<p class="lead">From aerial shoots to property walkthroughs, we cover it all for builders, businesses and homeowners.</p>
</div>
</section>
<section class="band" style="padding-top:clamp(32px,4vw,56px)">
<div class="wrap hubwrap">
<div>
<h2 class="taph">Tap on a service to see details</h2>
<div class="hub" role="group" aria-label="Services">
<div class="ring"></div>
<div class="core"><img src="assets/logo-white.png" alt="Flying Frames" width="392" height="194"></div>
{nodes}
</div>
</div>
<div>{cards}</div>
</div>
</section>
'''
    page = head('Flying Frames services', 'All five Flying Frames drone services arranged in a circle around the logo: construction progress updates, promotional videos, property tours, land and plot videos, and stock aerial footage. Tapping a service shows who it is for, why choose Flying Frames, its options and buttons for details and a WhatsApp quote. Dark design with yellow accents.', CIRCLE_CSS)
    page += header('Services') + body + contact() + footer(CIRCLE_JS)
    (ROOT / 'services.html').write_text(page)
