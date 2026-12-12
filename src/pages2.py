# Our Content and Sponsor a Video pages. Loaded by build.py (shares its helpers).

SOC_CSS = '''<style>
.socials{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.sc{position:relative;display:flex;flex-direction:row;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:14px;padding:20px 22px;border-radius:16px;overflow:hidden}
.sc.yt{background:linear-gradient(135deg,#2a0b0e,#150a0c 70%);border:1px solid #4a1418}
.sc.ig{background:linear-gradient(135deg,#2b1430,#1a0f1d 55%,#2a1a0c);border:1px solid #47264d}
.sc .row{display:flex;align-items:center;gap:14px}
.sc .logo2{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;flex:none}
.sc h3{font-size:19px;font-weight:800}
.sc p{margin:0;color:#d0d3d8;max-width:44ch}
.sc .handle{color:var(--mute);font-size:15px;margin-top:2px}
.sc .btn{position:relative;z-index:1;min-height:42px}
.b-yt{background:var(--yt);color:#fff}.b-yt:hover{background:#ff1a2a}
.b-ig{background:linear-gradient(45deg,#f9a825,#e1306c 45%,#833ab4);color:#fff}.b-ig:hover{filter:brightness(1.1)}
.sc .big{position:absolute;right:120px;bottom:-34px;width:110px;height:110px;opacity:.07}
.topics{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:24px}
.topic{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px}
.topic h3{font-size:17px;font-weight:700;margin:12px 0 4px}.topic p{margin:0;color:var(--mute);font-size:15px}
.areas2{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}.areas2 span{background:var(--panel2);border:1px solid var(--line);border-radius:99px;padding:6px 14px;font-size:14px}
.spon{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:18px;padding:28px;border-radius:18px;border:1px solid rgba(255,199,44,.35);background:linear-gradient(120deg,#1f1a0c,#14171c 60%)}
.spon h2{font-size:clamp(22px,2.6vw,30px);font-weight:800;margin:0 0 6px}.spon p{margin:0;color:var(--mute)}
@media(max-width:900px){.topics{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:720px){.socials{grid-template-columns:minmax(0,1fr)}}
@media(max-width:460px){.topics{grid-template-columns:minmax(0,1fr)}}
</style>'''

TOPIC_ICONS = {
 'proj': '<path d="M4 21V9l8-5 8 5v12"/><path d="M9 21v-6h6v6"/>',
 'area': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'road': '<path d="M5 21L9 3M19 21L15 3M12 5v2M12 11v2M12 17v2"/>',
 'city': '<path d="M3 21h18M5 21V10h4v11M10 21V5h5v16M16 21v-8h3v8"/>',
}

# Add YouTube video IDs here (the part after watch?v=) to show them as a grid under the main player.
GRID_JS = """<script>
{
const KEY = window.FF_YT_KEY || '', CH = '__CH__';
const mod = document.getElementById('vmod'), vf = document.getElementById('vframe');
function openV(b) {
  const f = document.createElement('iframe');
  f.src = b.dataset.src; f.title = b.dataset.title || 'YouTube video';
  f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
  f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
  vf.replaceChildren(f);
  mod.classList.toggle('short', !!b.dataset.short);
  document.getElementById('vtitle').textContent = b.dataset.title || '';
  const yt = document.getElementById('vyt'); yt.href = b.dataset.yt || 'https://www.youtube.com/@flyingframeshyd'; 
  if (mod.showModal) mod.showModal(); else mod.setAttribute('open', '');
}
function closeV() { vf.replaceChildren(); mod.close ? mod.close() : mod.removeAttribute('open'); }
document.addEventListener('click', e => { const b = e.target.closest('.facade'); if (b) { e.preventDefault(); openV(b); } });
mod.querySelector('.vx').addEventListener('click', closeV);
mod.addEventListener('click', e => { if (e.target === mod) closeV(); });
mod.addEventListener('close', () => vf.replaceChildren());
const box = document.getElementById('allv'), grid = document.getElementById('vgrid'), pager = document.getElementById('vpager'), prevB = document.getElementById('vprev'), nextB = document.getElementById('vnext'), pgL = document.getElementById('vpage'), top = document.getElementById('vtop');
let pl = 'UULF', next = '', busy = false, tokens = [''], page = 0;
const per = () => matchMedia('(max-width:560px)').matches ? 6 : (pl === 'UUSH' ? 10 : 12);
const fmt = d => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
const escH = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
function card(it) {
  const s = it.snippet, id = s.resourceId.videoId, th = s.thumbnails || {};
  const img = (th.maxres || th.high || th.medium || th.default || {}).url || '';
  const short = pl === 'UUSH';
  return `<article class="vc${short ? ' sh' : ''}"><div class="player"><button class="facade" type="button" aria-label="Play ${escH(s.title)}" data-title="${escH(s.title)}" data-src="https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0" data-yt="https://www.youtube.com/${short ? 'shorts/' : 'watch?v='}${id}"${short ? ' data-short="1"' : ''}><img src="${img}" alt="" loading="lazy"><span class="pb"><svg viewBox="0 0 24 24"><path d="M7 5v14l12-7z"/></svg></span></button></div><h3>${escH(s.title)}</h3><small>${fmt(s.publishedAt)}</small></article>`;
}
async function load(p, scroll) {
  if (busy) return; busy = true;
  try {
    const tok = tokens[p] || '';
    const u = 'https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&maxResults=' + per() + '&playlistId=' + pl + CH + '&key=' + KEY + (tok ? '&pageToken=' + tok : '');
    const d = (!KEY && window.FF_SNAP) ? { items: window.FF_SNAP[pl] || [] } : await (await fetch(u)).json();
    if (!d.items) throw new Error('yt');
    const items = d.items.filter(i => i.snippet && i.snippet.resourceId && !/^(Private|Deleted) video$/.test(i.snippet.title));
    page = p; tokens[p + 1] = d.nextPageToken || '';
    grid.classList.toggle('shorts', pl === 'UUSH');
    grid.innerHTML = items.map(card).join('');
    prevB.disabled = page === 0; nextB.disabled = !tokens[page + 1];
    pager.hidden = page === 0 && !tokens[1]; pgL.textContent = 'Page ' + (page + 1);
    box.hidden = false; if (top) top.hidden = true;
    if (scroll) box.scrollIntoView({ behavior: 'smooth', block: 'start' });
  } catch (e) { if (!grid.children.length) box.hidden = true; }
  busy = false;
}
if ((KEY || window.FF_SNAP) && box) {
  prevB.addEventListener('click', () => page > 0 && load(page - 1, true));
  nextB.addEventListener('click', () => tokens[page + 1] && load(page + 1, true));
  document.querySelectorAll('#vtabs button').forEach(b => b.addEventListener('click', () => {
    if (b.classList.contains('on')) return;
    document.querySelectorAll('#vtabs button').forEach(x => x.classList.toggle('on', x === b));
    pl = b.dataset.pl; tokens = ['']; load(0, false);
  }));
  load(0, false);
}
}
</script>"""

MODAL_HTML = """<dialog class="vmod" id="vmod" aria-label="Video player">
<div class="vbox">
<button class="vx" type="button" aria-label="Close video"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
<div class="vframe" id="vframe"></div>
<div class="vinfo"><h3 id="vtitle"></h3><a id="vyt" href="#" target="_blank" rel="noopener">Watch on YouTube</a></div>
</div>
</dialog>"""

HOME_VJS = """<script>
{
const KEY = window.FF_YT_KEY || '', CH = '__CH__', box = document.getElementById('hvids');
const mod = document.getElementById('vmod'), vf = document.getElementById('vframe');
const escH = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const fmt = d => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
function card(it) {
  const s = it.snippet, id = s.resourceId.videoId, th = s.thumbnails || {};
  const img = (th.maxres || th.high || th.medium || th.default || {}).url || '';
  return `<article class="vc"><div class="player"><button class="facade" type="button" aria-label="Play ${escH(s.title)}" data-title="${escH(s.title)}" data-src="https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0" data-yt="https://www.youtube.com/watch?v=${id}"><img src="${img}" alt="" loading="lazy"><span class="pb"><svg viewBox="0 0 24 24"><path d="M7 5v14l12-7z"/></svg></span></button></div><h3>${escH(s.title)}</h3><small>${fmt(s.publishedAt)}</small></article>`;
}
function openV(b) {
  const f = document.createElement('iframe');
  f.src = b.dataset.src; f.title = b.dataset.title || 'YouTube video';
  f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
  f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
  vf.replaceChildren(f);
  document.getElementById('vtitle').textContent = b.dataset.title || '';
  document.getElementById('vyt').href = b.dataset.yt;
  if (mod.showModal) mod.showModal(); else mod.setAttribute('open', '');
}
function closeV() { vf.replaceChildren(); mod.close ? mod.close() : mod.removeAttribute('open'); }
if (box && mod) {
  box.addEventListener('click', e => { const b = e.target.closest('.facade'); if (b) { e.preventDefault(); openV(b); } });
  mod.querySelector('.vx').addEventListener('click', closeV);
  mod.addEventListener('click', e => { if (e.target === mod) closeV(); });
  mod.addEventListener('close', () => vf.replaceChildren());
  const ys = document.getElementById('ytsubs2');
  if (ys && KEY) fetch('https://www.googleapis.com/youtube/v3/channels?part=statistics&id=UC' + CH + '&key=' + KEY).then(r => r.json()).then(d => { const n = +d.items[0].statistics.subscriberCount; if (n >= 1000) ys.textContent = (Math.floor(n / 100) / 10).toFixed(1).replace(/[.]0$/, '') + 'K'; }).catch(() => {});
  (async () => {
    try {
      const d = (!KEY && window.FF_SNAP) ? { items: (window.FF_SNAP.UULF || []).slice(0, 3) }
        : KEY ? await (await fetch('https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&maxResults=3&playlistId=UULF' + CH + '&key=' + KEY)).json() : {};
      const items = (d.items || []).filter(i => i.snippet && i.snippet.resourceId && !/^(Private|Deleted) video$/.test(i.snippet.title)).slice(0, 3);
      if (items.length) { box.innerHTML = items.map(card).join(''); box.hidden = false; }
    } catch (e) {}
  })();
}
}
</script>"""

VIDEOS = []  # e.g. ['dQw4w9WgXcQ', ...]
UPLOADS = 'UUFKSbL6jD4T5p1h-60eXpig'  # the channel's uploads playlist: always shows the latest videos

VID_CSS = """<style>
.vpager{display:flex;align-items:center;justify-content:center;gap:18px;margin-top:28px;color:var(--mute);font-size:14px}.vpager .more{cursor:pointer;background:none;font:inherit;font-weight:600}.vpager .more:disabled{opacity:.35;pointer-events:none}
#allv{scroll-margin-top:96px}
.ctitle{display:flex;align-items:center;justify-content:space-between;gap:12px 22px;flex-wrap:wrap}.ctitle h1{margin:0}.spask{display:flex;align-items:center;gap:12px;padding:6px 6px 6px 16px;border-radius:99px;border:1px solid rgba(255,199,44,.35);background:rgba(255,199,44,.06)}.spask span{color:#e6e8eb;font-weight:600;font-size:14px}.spbtn{min-height:36px;padding:0 16px;font-size:14px;border-radius:99px}
.clead{max-width:none;margin-top:14px}
.spmini{margin-left:auto}
.spmini{display:inline-flex;align-items:center;gap:10px;padding:6px 14px 6px 6px;border-radius:99px;border:1px solid rgba(255,199,44,.4);color:#fff;text-decoration:none;font-weight:600;font-size:14px;transition:background .2s,border-color .2s}
.spmini:hover{border-color:var(--y);background:rgba(255,199,44,.08)}
.spmini .spi{width:30px;height:30px;border-radius:50%;background:var(--y);display:grid;place-items:center;flex:none}.spmini .spi svg{width:15px;height:15px}
.spmini .spa{color:var(--y)}
.vc .player{cursor:pointer}.vc .player:hover img{transform:scale(1.04)}.vc img{transition:transform .35s}
.endc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.ec{display:flex;flex-direction:column;align-items:flex-start;gap:10px;padding:28px;border-radius:18px;border:1px solid var(--line);background:var(--panel)}
.ec.yt{background:linear-gradient(135deg,#2a0b0e,#14171c 65%);border-color:#4a1418}
.ec.sp2{background:linear-gradient(135deg,#2a2310,#14171c 65%);border-color:rgba(255,199,44,.3)}
.ec h2{font-size:clamp(20px,2.2vw,26px);font-weight:800;margin:6px 0 0}.ec p{margin:0;color:var(--mute)}
.eic{width:46px;height:46px;border-radius:13px;display:grid;place-items:center}
.eacts{display:flex;flex-wrap:wrap;align-items:center;gap:14px 18px;margin-top:8px}
.iglink{color:#d6d8dc;font-size:14px;text-decoration:underline;text-underline-offset:3px}.iglink:hover{color:#fff}
.vmod{padding:0;border:0;background:transparent;max-width:none;max-height:none;width:100vw;height:100vh;margin:0;overflow:hidden}
.vmod::backdrop{background:rgba(5,6,8,.88);backdrop-filter:blur(4px)}
.vmod[open]{display:grid;place-items:center}
.vbox{position:relative;width:min(1100px,92vw)}
.vmod.short .vbox{width:min(400px,88vw,calc((100vh - 140px) * 9 / 16))}
.vframe{position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#000;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.vmod.short .vframe{aspect-ratio:9/16}
.vframe iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vinfo{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;margin-top:14px}
.vinfo h3{margin:0;font:600 16px/1.45 Inter,sans-serif;color:#fff}
.vinfo a{flex:none;color:var(--y);font-weight:600;font-size:14px;text-decoration:none;white-space:nowrap}
.vx{position:absolute;top:-48px;right:0;width:40px;height:40px;border-radius:50%;border:1px solid var(--line);background:var(--panel);color:#fff;display:grid;place-items:center;cursor:pointer}
@media(max-width:700px){.endc{grid-template-columns:minmax(0,1fr)}.vinfo{flex-direction:column;gap:6px}}
.vhead{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;margin:0 0 22px}.vhl{display:flex;align-items:center;gap:16px;flex-wrap:wrap}.rvbtn{min-height:42px;padding:0 16px;font-size:15px;gap:8px;border:0;cursor:pointer}
.vtabs{display:inline-flex;padding:4px;border:1px solid var(--line);border-radius:99px;background:var(--panel)}
.vtabs button{border:0;background:none;color:var(--mute);font:600 14px Inter,sans-serif;padding:8px 18px;border-radius:99px;cursor:pointer}
.vtabs button.on{background:var(--y);color:#111}
.vgrid2{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.vgrid2.shorts{grid-template-columns:repeat(5,minmax(0,1fr))}
.vgrid2.shorts .player{aspect-ratio:9/16}
.vc .player{border-radius:14px}
.vc .facade img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vc .facade .pb{position:relative;width:60px;height:42px;border-radius:12px;opacity:.92}
.vc h3{font:600 15px/1.45 Inter,sans-serif;color:#eceef1;margin:12px 0 4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vc small{color:var(--mute);font-size:13px}
@media(max-width:900px){.vgrid2{grid-template-columns:repeat(2,minmax(0,1fr))}.vgrid2.shorts{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:560px){.vgrid2{grid-template-columns:minmax(0,1fr)}.vgrid2.shorts{grid-template-columns:repeat(2,minmax(0,1fr))}}
.player{position:relative;aspect-ratio:16/9;border-radius:18px;overflow:hidden;border:1px solid var(--line);background:radial-gradient(120% 100% at 70% 100%,#3a0d12 0%,#15171c 55%,#0e1115 100%)}
.player iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.facade{position:absolute;inset:0;display:grid;place-items:center;align-content:center;gap:16px;width:100%;border:0;background:none;color:#fff;cursor:pointer;font:600 17px Inter,sans-serif;text-align:center;padding:20px}
.facade img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.75}
.facade .pb{position:relative;width:84px;height:60px;border-radius:16px;background:var(--yt);display:grid;place-items:center;transition:transform .2s}
.facade:hover .pb{transform:scale(1.08)}
.facade .pb svg{width:30px;height:30px;fill:#fff;margin-left:4px}
.facade span.t{position:relative}.facade small{position:relative;display:block;color:#c9ccd1;font:400 14px Inter,sans-serif;margin-top:4px}
.vgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:20px}
.vgrid .player{border-radius:12px}.vgrid .pb{width:60px;height:42px;border-radius:12px}.vgrid .pb svg{width:22px;height:22px}
.follow{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px;margin-top:18px}
.follow .cta{gap:10px}
.b-yt{background:var(--yt);color:#fff}.b-yt:hover{background:#ff1a2a}
.b-ig{background:linear-gradient(45deg,#f9a825,#e1306c 45%,#833ab4);color:#fff}.b-ig:hover{filter:brightness(1.1)}
.spon{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:18px;padding:28px;border-radius:18px;border:1px solid rgba(255,199,44,.35);background:linear-gradient(120deg,#1f1a0c,#14171c 60%)}
.spon h2{font-size:clamp(22px,2.6vw,30px);font-weight:800;margin:0 0 6px}.spon p{margin:0;color:var(--mute)}
@media(max-width:900px){.vgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.vgrid{grid-template-columns:minmax(0,1fr)}}
</style>"""

VID_JS = """<script>
{
document.querySelectorAll('.facade').forEach(b => b.addEventListener('click', () => {
  const f = document.createElement('iframe');
  f.src = b.dataset.src; f.title = b.dataset.title || 'YouTube video';
  f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
  f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
  b.replaceWith(f);
}));
}
</script>"""

PLAY = '<span class="pb"><svg viewBox="0 0 24 24"><path d="M7 5v14l12-7z"/></svg></span>'

def build_content():
    main = f'''<div class="player"><button class="facade" type="button" data-title="Latest Flying Frames videos" data-yt="https://www.youtube.com/@flyingframeshyd/videos" data-src="https://www.youtube-nocookie.com/embed/videoseries?list={UPLOADS}&autoplay=1&rel=0">{PLAY}<span class="t">Watch our latest videos</span></button></div>'''
    grid = '''<div id="allv" hidden>
<div class="vhead"><div class="vhl"><h2 class="h2" style="font-size:clamp(22px,2.4vw,28px);margin:0">Latest videos</h2><button type="button" class="btn b-y rvbtn" data-rv><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M12 9v6M9 12h6"/></svg>Request a video</button></div><div class="vtabs" id="vtabs" role="tablist"><button type="button" class="on" data-pl="UULF">Videos</button><button type="button" data-pl="UUSH">Shorts</button></div></div>
<div class="vgrid2" id="vgrid"></div>
<div class="vpager" id="vpager" hidden><button type="button" class="more" id="vprev">← Previous</button><span id="vpage">Page 1</span><button type="button" class="more" id="vnext">Next →</button></div>
</div>'''
    if VIDEOS:
        grid = '<h2 class="h2" style="margin-top:48px;font-size:26px">More videos</h2><div class="vgrid">' + ''.join(
            f'''<div class="player"><button class="facade" type="button" aria-label="Play video" data-src="https://www.youtube-nocookie.com/embed/{esc(v)}?autoplay=1&rel=0"><img src="https://i.ytimg.com/vi/{esc(v)}/hqdefault.jpg" alt="" loading="lazy">{PLAY}</button></div>''' for v in VIDEOS) + '</div>'
    hc = (SRC / 'home_content.html').read_text()
    SOC_BLOCK = hc[hc.index('<div class="socials">'):hc.index('<div class="spon2">')].strip()
    SPON_LINE = hc[hc.index('<div class="spon2">'):hc.index('</div>\n</section>')].strip().replace('class="spon2"', 'class="spon2" style="margin-top:0"')
    SPON_CSS = hc[hc.index('<style>'):hc.index('</style>') + 8]
    body = f'''<section class="phead" style="padding-block:clamp(32px,5vw,64px)">
<div class="wrap">
<h1>Videos</h1>
<p class="lead clead">Videos of Hyderabad's real estate, infrastructure and city growth, on our YouTube channel.</p>
</div>
</section>
<section class="band" style="padding-top:clamp(24px,3vw,40px)">
<div class="wrap">
<div id="vtop">{main}</div>
{grid}
</div>
</section>
<section class="band sm" style="padding-top:0">
<div class="wrap">
{SPON_LINE}
<div style="margin-top:clamp(28px,4vw,44px)">{SOC_BLOCK}</div>
</div>
</section>
<dialog class="vmod" id="vmod" aria-label="Video player">
<div class="vbox">
<button class="vx" type="button" aria-label="Close video"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
<div class="vframe" id="vframe"></div>
<div class="vinfo"><h3 id="vtitle"></h3><a id="vyt" href="#" target="_blank" rel="noopener">Watch on YouTube</a></div>
</div>
</dialog>
'''
    page = head('Videos | Flying Frames', 'The Flying Frames content page: a grid of the channel\'s YouTube videos and Shorts that open in a pop-up player, a sponsor strip and YouTube and Instagram cards. Dark design with yellow accents.', VID_CSS + SOC_CSS + SPON_CSS)
    page += header('Videos') + body + contact("Hi Flying Frames, I visited your website and have a query.", q="Have a question?", a="Let's talk.") + footer(GRID_JS.replace('__CH__', UPLOADS[2:]))
    (ROOT / 'content.html').write_text(page)

SP_CSS = """<style>
.sp{max-width:980px;margin:0 auto;text-align:center}
.sp h1{font-size:clamp(30px,4.2vw,48px);font-weight:800}
.sp h1 span{color:var(--y)}
.sp .lead{margin:14px auto 0}
.plats{display:flex;justify-content:center;gap:10px;margin-top:22px}
.plat{display:inline-flex;align-items:center;gap:8px;padding:8px 16px 8px 10px;border-radius:99px;border:1px solid var(--line);background:var(--panel);font-size:14px;font-weight:500;color:var(--ink);text-decoration:none;transition:border-color .2s}.plat:hover{border-color:var(--y)}.plat b{font-weight:800;color:var(--y)}.plats{flex-wrap:wrap}
.plat i{width:24px;height:24px;border-radius:7px;display:grid;place-items:center}
.fmt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:40px 0 0;border:0;padding:0}
.fmt legend{font:800 clamp(20px,2.2vw,26px) Montserrat,sans-serif;color:var(--ink);margin:0 auto 16px}
.fc{position:relative;display:flex;flex-direction:column;align-items:center;gap:16px;padding:28px 20px 24px;border:2px solid var(--line);border-radius:20px;background:var(--panel);cursor:pointer;transition:border-color .2s,background .2s,transform .2s}
.fc:hover{border-color:#4a505a;transform:translateY(-2px)}
.fc input{position:absolute;opacity:0;pointer-events:none}
.fc:has(input:checked){border-color:var(--y);background:#1a1810}
.fc:has(input:focus-visible){outline:3px solid var(--y);outline-offset:3px}
.fc .chk{position:absolute;top:14px;right:14px;width:26px;height:26px;border-radius:50%;border:2px solid #4a505a;display:grid;place-items:center}
.fc:has(input:checked) .chk{background:var(--y);border-color:var(--y)}
.fc:has(input:checked) .chk::after{content:"";width:10px;height:6px;border-left:2px solid #111;border-bottom:2px solid #111;transform:rotate(-45deg) translate(1px,-1px)}
.scr{height:150px;display:grid;place-items:center}
.scr .land{width:200px;height:112px;border-radius:10px;background:linear-gradient(135deg,#1f242b,#12151a);border:2px solid #3a4048;display:grid;place-items:center;position:relative}
.scr .port{width:84px;height:150px;border-radius:14px;background:linear-gradient(160deg,#2b1430,#12151a);border:2px solid #3a4048;display:grid;place-items:center;position:relative}
.scr .pb{width:46px;height:32px;border-radius:9px;background:var(--yt);display:grid;place-items:center}
.scr .pb svg{width:18px;height:18px;fill:#fff;margin-left:2px}
.scr .brand{position:absolute;left:10px;bottom:10px;font:700 11px Inter,sans-serif;color:#111;background:var(--y);padding:3px 8px;border-radius:6px}
.scr .port.ig{background:linear-gradient(160deg,#833ab4 0%,#e1306c 50%,#f9a825 100%);border-color:transparent}
.scr .igl{display:grid;place-items:center;width:54px;height:54px;border-radius:16px;background:rgba(0,0,0,.18)}
.scr .port .brand{left:50%;transform:translateX(-50%);bottom:12px;white-space:nowrap}
.fc b{font:800 19px/1.25 Montserrat,sans-serif}
.fc small{color:var(--mute);font-size:14px}
.spgo{display:flex;flex-direction:column;align-items:center;gap:10px;margin-top:28px}
.spgo .price{font-size:15px;color:var(--mute)}.spgo .price b{color:var(--y);font:800 22px Montserrat,sans-serif;margin-left:6px}
.spgo .btn{min-width:280px;min-height:54px;font-size:17px}
.spgo .alt{color:var(--mute);font-size:15px;text-decoration:none}.spgo .alt:hover{color:var(--y)}
.why2{margin-top:44px}
.why2 h2{font-size:clamp(20px,2.2vw,26px);font-weight:800;margin:0 0 16px}
.bens{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;text-align:left}
.ben{display:flex;flex-direction:column;gap:8px;padding:20px;border:1px solid var(--line);border-radius:16px;background:var(--panel)}
.ben b{font:800 17px Montserrat,sans-serif;margin-top:4px}.ben span:last-child{color:var(--mute);font-size:15px}
.fmt{margin-top:48px!important}
@media(max-width:760px){.bens{grid-template-columns:minmax(0,1fr)}}
.reach2{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:56px;text-align:left}
.reach2 div{display:flex;gap:12px;align-items:center;padding:16px;border:1px solid var(--line);border-radius:14px;background:var(--panel);font-size:15px;color:#dcdfe3}
.reach2 h2{grid-column:1/-1;font-size:20px;font-weight:800;margin:0 0 2px;text-align:center}
@media(max-width:720px){.reach2{grid-template-columns:minmax(0,1fr)}}
@media(max-width:520px){.fmt{grid-template-columns:minmax(0,1fr)}.spgo .btn{min-width:0;width:100%}}
/* Sponsor page spacing */
.sp .lead{margin:18px auto 0;max-width:640px}
.plats{margin-top:28px;gap:12px}
.why2{margin-top:clamp(56px,7vw,88px)}
.why2 h2{margin:0 0 26px}
.bens{gap:20px}.ben{padding:26px 24px;gap:10px}
.fmt{margin-top:clamp(64px,8vw,104px)!important;gap:24px}
.fmt legend{margin:0 auto 28px}
.fc{padding:40px 28px 32px;gap:22px}
.scr{height:210px}
.scr .land{width:300px;height:170px;border-radius:14px}
.scr .pb{width:66px;height:46px;border-radius:12px}.scr .pb svg{width:24px;height:24px}
.scr .port{width:118px;height:210px;border-radius:20px}
.scr .igl{width:72px;height:72px;border-radius:20px}.scr .igl svg{width:44px;height:44px}
.scr .brand{font-size:13px;padding:4px 10px;left:14px;bottom:14px}
.scr .port .brand{bottom:16px}
.fc b{font-size:21px}.fc small{font-size:15px}
.spgo{margin-top:clamp(48px,6vw,72px)}
.sp{padding-bottom:clamp(24px,4vw,48px)}
@media(max-width:520px){.scr{height:180px}.scr .land{width:min(280px,72vw);height:158px}.scr .port{width:100px;height:180px}}
</style>"""

def build_sponsor():
    YT = '<svg viewBox="0 0 24 24" width="14" height="14" fill="#fff"><path d="M9 7v10l8-5z"/></svg>'
    IG = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="#fff" stroke-width="2.4"><rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.5"/></svg>'
    IGBIG = '<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#fff" stroke-width="2"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="#fff" stroke="none"/></svg>'
    play = '<span class="pb"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span>'
    js = """<script>
{
const go = document.getElementById('go');
function upd() {
  const r = document.querySelector('input[name=opt]:checked'), v = r.value;
  go.dataset.wa = "Hello Flying Frames, I'm interested in a brand mention in your " + v + ". Please share the details and pricing.";
  go.dataset.quote = 'Brand mention: ' + v;
}
document.querySelectorAll('input[name=opt]').forEach(r => r.addEventListener('change', upd));
upd();
const YK = window.FF_YT_KEY || '';
if (YK) fetch('https://www.googleapis.com/youtube/v3/channels?part=statistics&id=""" + YT_CHANNEL + """&key=' + YK)
  .then(r => r.json()).then(d => { const n = +d.items[0].statistics.subscriberCount; if (n >= 1000) document.getElementById('ytsubs3').textContent = (Math.floor(n / 100) / 10).toFixed(1).replace(/[.]0$/, '') + 'K'; }).catch(() => {});
}
</script>"""
    reach = ''.join(f'<div><span class="ic"><svg class="i" viewBox="0 0 24 24">{ic_}</svg></span>{esc(t)}</div>' for ic_, t in [
        ('<path d="M3 21h18M5 21V10h4v11M10 21V5h5v16M16 21v-8h3v8"/>', "People following Hyderabad's growth"),
        ('<path d="M4 21V9l8-5 8 5v12"/><path d="M9 21v-6h6v6"/>', 'Real estate and infrastructure viewers'),
        ('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>', 'Across Hyderabad and beyond')])
    ben = ''.join(f'<div class="ben"><span class="ic"><svg class="i" viewBox="0 0 24 24">{ic_}</svg></span><b>{esc(t)}</b><span>{esc(d)}</span></div>' for ic_, t, d in [
        ('<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 4.5a3 3 0 0 1 0 6M18 14.5c1.8.8 3 2.6 3 5.5"/>', 'The right audience', "People who follow Hyderabad's real estate."),
        ('<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>', 'Trusted content', 'Your brand appears in factual videos viewers trust.'),
        ('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', 'Lasting visibility', 'Videos stay live and keep getting views over time.')])
    steps = ''.join(f'<li><span>{esc(x)}</span></li>' for x in ['Pick a format', 'Share brand details', 'We feature your brand', 'Goes live'])
    why = f'<div class="why2"><h2>Why sponsor with Flying Frames</h2><div class="bens">{ben}</div></div>'
    body = f"""<section class="phead" style="padding-block:clamp(32px,5vw,64px)">
<div class="wrap sp">
<h1>Sponsor a <span>video</span></h1>
<p class="lead">Feature your brand in our Hyderabad aerial videos and reels, seen by people who follow the city's growth and real estate.</p>
<div class="plats"><a class="plat" href="https://www.youtube.com/@flyingframeshyd" target="_blank" rel="noopener"><i style="background:var(--yt)">{YT}</i><b><span id="ytsubs3">17K</span>+</b> YouTube subscribers</a><a class="plat" href="https://www.instagram.com/flyingframeshyd" target="_blank" rel="noopener"><i style="background:linear-gradient(45deg,#f9a825,#e1306c 50%,#833ab4)">{IG}</i><b>26K+</b> Instagram followers</a></div>
{why}
<form onsubmit="return false">
<fieldset class="fmt">
<legend>Choose where your brand appears</legend>
<label class="fc"><input type="radio" name="opt" value="YouTube long-form video" data-price="₹5,000" checked><span class="chk"></span><span class="scr"><span class="land">{play}<span class="brand">Your brand</span></span></span><b>YouTube long-form video</b><small>Mention plus on-screen logo in a full video</small></label>
<label class="fc"><input type="radio" name="opt" value="Instagram Reel" data-price="₹2,500"><span class="chk"></span><span class="scr"><span class="port ig"><span class="igl">{IGBIG}</span><span class="brand">Your brand</span></span></span><b>Instagram Reel</b><small>Mention in a reel, plus a tag in the caption</small></label>
</fieldset>
</form>
<div class="spgo">
<div class="gorow"><a class="btn b-wa" id="go" href="#contact" data-quote="Sponsorship">{WA_ICON}Get a Quote</a><a class="cbi" href="tel:+916204722241" aria-label="Call +91 62047 22241" title="Call +91 62047 22241"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></a></div>
</div>
</div>
</section>
"""
    page = head('Sponsor a video | Flying Frames', 'Page for brands, builders and channel partners who want to sponsor a Flying Frames video. Visitors pick a format, a brand mention in a YouTube long-form video or in an Instagram Reel, shown as two illustrated cards, see a starting price and get a quote on WhatsApp. It explains why to sponsor before the options. Dark design with yellow accents.', SP_CSS)
    endcta = ''
    page += header() + body + endcta + footer(js)
    (ROOT / 'sponsor.html').write_text(page)
