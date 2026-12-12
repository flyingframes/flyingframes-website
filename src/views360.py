# 360° Views page: a grid of aerial 360° panoramas that open in a full-screen viewer (Pannellum, hosted in assets/vendor). Loaded by build.py.

VIEWS = [
    dict(slug='view-1', title='Towers rising, from above', place='Hyderabad',
         image='assets/360/view-1.pano', image_small='assets/360/view-1-4k.pano', thumb='assets/360/view-1-thumb.jpg'),
]

V360_CSS = '''<style>
.v3grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.v3card{position:relative;display:block;width:100%;padding:0;text-align:left;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:var(--panel);color:var(--ink);cursor:pointer;font:inherit;transition:transform .2s,border-color .2s}
.v3card:hover{transform:translateY(-3px);border-color:var(--y)}
.v3card .th{display:block;position:relative;aspect-ratio:16/9;overflow:hidden;background:#1a1f26}
.v3card img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .6s}
.v3card:hover img{transform:scale(1.05)}
.v3card .badge3{position:absolute;left:12px;top:12px;display:inline-flex;align-items:center;gap:6px;padding:5px 10px;border-radius:99px;background:rgba(11,13,16,.72);backdrop-filter:blur(4px);color:#fff;font:700 12px Inter,sans-serif;letter-spacing:.04em}
.v3card .badge3 svg{width:14px;height:14px}
.v3card .play3{position:absolute;inset:0;display:grid;place-items:center}
.v3card .play3 span{width:58px;height:58px;border-radius:50%;background:var(--yf,#ffc72c);color:#111;display:grid;place-items:center;box-shadow:0 0 0 8px rgba(255,199,44,.22)}
.v3card .play3 svg{width:26px;height:26px}
.v3card .tx{display:block;padding:16px 18px 18px}
.v3card .tx b{display:block;font:800 18px Montserrat,sans-serif;margin:0 0 4px}
.v3card .tx small{display:block;color:var(--mute);font-size:14px}
.v3how{display:flex;flex-wrap:wrap;gap:10px 22px;margin:18px 0 0;color:var(--mute);font-size:15px}
.v3how span{display:inline-flex;align-items:center;gap:8px}.v3how svg{width:18px;height:18px;color:var(--y)}
.v3view{position:fixed;inset:0;z-index:80;background:#000;display:flex;flex-direction:column}
.v3view[hidden]{display:none}
.v3bar{position:absolute;left:0;right:0;top:0;z-index:3;display:flex;align-items:center;gap:12px;padding:14px max(4vw,14px);background:linear-gradient(rgba(0,0,0,.7),transparent);color:#fff}
.v3bar b{font:800 17px Montserrat,sans-serif}.v3bar small{display:block;color:#c9ccd1;font-size:13px;font-weight:400}
.v3x{margin-left:auto;width:46px;height:46px;border-radius:12px;border:1px solid rgba(255,255,255,.25);background:rgba(0,0,0,.35);color:#fff;display:grid;place-items:center;cursor:pointer}
.v3x svg{width:22px;height:22px}
#v3pano{flex:1;width:100%;height:100%}
.v3hint{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);z-index:3;padding:8px 14px;border-radius:99px;background:rgba(0,0,0,.55);color:#fff;font-size:14px;pointer-events:none;transition:opacity .6s}
html.v3open{overflow:hidden}
.v3view .pnlm-controls-container{top:auto!important;bottom:20px;left:auto!important;right:max(4vw,14px)}
.v3view .pnlm-zoom-controls{border-radius:10px;overflow:hidden}
@media(max-width:900px){.v3grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.v3grid{grid-template-columns:minmax(0,1fr)}}
</style>'''

V360_JS = '''<script>
{
const VIEWS = __VIEWS__;
const box = document.getElementById('v3view'), hint = document.getElementById('v3hint');
let viewer = null, loading = null;
const MAXTEX = (() => { try { const g = document.createElement('canvas').getContext('webgl'); return g ? g.getParameter(g.MAX_TEXTURE_SIZE) : 4096; } catch (e) { return 4096; } })();
function loadLib() {
  if (window.pannellum) return Promise.resolve();
  if (loading) return loading;
  loading = new Promise((ok, no) => {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'assets/vendor/pannellum/pannellum.css'; document.head.appendChild(l);
    const s = document.createElement('script'); s.src = 'assets/vendor/pannellum/pannellum.js'; s.onload = ok; s.onerror = no; document.head.appendChild(s);
  });
  return loading;
}
async function open(slug, push) {
  const v = VIEWS.find(x => x.slug === slug); if (!v) return;
  document.getElementById('v3t').textContent = v.title;
  document.getElementById('v3p').textContent = v.place;
  box.hidden = false; document.documentElement.classList.add('v3open');
  if (push) try { history.replaceState(null, '', '#' + slug); } catch (e) {}
  hint.textContent = 'Loading full-resolution view…'; hint.style.opacity = 1;
  const src = (MAXTEX >= 8192 && v.image_small) || !v.image_small ? v.image : v.image_small;
  const [, blob] = await Promise.all([loadLib(), fetch(src).then(r => r.blob())]);
  const url = URL.createObjectURL(new Blob([blob], { type: 'image/jpeg' }));
  hint.textContent = 'Drag to look around'; setTimeout(() => hint.style.opacity = 0, 3500);
  if (viewer) { viewer.destroy(); viewer = null; }
  viewer = pannellum.viewer('v3pano', { type: 'equirectangular', panorama: url, autoLoad: true, autoRotate: -2, autoRotateInactivityDelay: 4000, hfov: innerWidth < innerHeight ? 65 : 110, minHfov: 60, maxHfov: 120, pitch: -8, showZoomCtrl: true, showFullscreenCtrl: false, compass: false, keyboardZoom: true, mouseZoom: true });
  if (typeof track === 'function') track('view_360', { view: slug });
}
function close() {
  box.hidden = true; document.documentElement.classList.remove('v3open');
  if (viewer) { viewer.destroy(); viewer = null; }
  try { history.replaceState(null, '', location.pathname); } catch (e) {}
}
document.querySelectorAll('[data-v3]').forEach(b => b.addEventListener('click', () => open(b.dataset.v3, true)));
document.getElementById('v3x').addEventListener('click', close);
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !box.hidden) close(); });
if (location.hash.length > 1) open(location.hash.slice(1), false);
}
</script>'''

def build_360():
    import json
    I360 = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="12" rx="9" ry="4"/><path d="M12 3a9 9 0 0 1 0 18"/><path d="M16 15l2 2-2 2"/></svg>'
    EYE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/></svg>'
    cards = ''.join(f'''<button class="v3card" type="button" data-v3="{esc(v["slug"])}" aria-label="Open 360° view: {esc(v["title"])}">
<span class="th"><img src="{esc(v["thumb"])}" alt="" loading="lazy"><span class="badge3">{I360}360°</span><span class="play3"><span>{EYE}</span></span></span>
<span class="tx"><b>{esc(v["title"])}</b><small>{esc(v["place"])}</small></span></button>''' for v in VIEWS)
    how = ('<div class="v3how">'
           '<span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 11V5a2 2 0 0 1 4 0v6M13 10a2 2 0 0 1 4 0v2M17 11a2 2 0 0 1 4 0v4a7 7 0 0 1-7 7h-1a7 7 0 0 1-6-3l-3-5a2 2 0 0 1 3-2l2 2"/></svg>Drag to look around</span>'
           '<span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5M11 8v6M8 11h6"/></svg>Pinch or scroll to zoom</span>'
           '</div>')
    body = f'''<section class="phead" style="padding-block:clamp(32px,5vw,64px)">
<div class="wrap">
<h1>360° Views</h1>
<p class="lead">Look around Hyderabad from above. Tap a view to explore it in 360°.</p>
{how}
</div>
</section>
<section class="band" style="padding-top:clamp(24px,3vw,40px)">
<div class="wrap"><div class="v3grid">{cards}</div></div>
</section>
<div class="v3view" id="v3view" hidden role="dialog" aria-modal="true" aria-labelledby="v3t">
<div class="v3bar"><div><b id="v3t"></b><small id="v3p"></small></div><button class="v3x" id="v3x" type="button" aria-label="Close 360° view"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
<div id="v3pano"></div>
<div class="v3hint" id="v3hint">Drag to look around</div>
</div>
'''
    js = V360_JS.replace('__VIEWS__', json.dumps([{k: v[k] for k in ('slug', 'title', 'place', 'image', 'image_small')} for v in VIEWS]))
    page = head('360° Views of Hyderabad | Flying Frames', "Aerial 360° panoramas of Hyderabad by Flying Frames. Tap a view to look around from above.", V360_CSS)
    page = page.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    page += header() + body + contact("Hi Flying Frames, I visited your website and have a query.", q="Want a 360° view of your project?", a="Let's talk.") + footer(js)
    (ROOT / '360-views.html').write_text(page)
