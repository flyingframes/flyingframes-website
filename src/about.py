# About Us page
YT_CHANNEL = 'UCFKSbL6jD4T5p1h-60eXpig'

AB_CSS = """<style>
.ab{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(32px,5vw,72px);align-items:center}
.ab h1 span{color:var(--y)}
.ab .lead{color:#eef0f2;font-size:clamp(18px,1.6vw,20px);line-height:1.6;margin:18px 0 0;max-width:60ch}
.tl{list-style:none;margin:28px 0 0;padding:0;position:relative}
.tl:before{content:"";position:absolute;left:7px;top:10px;bottom:10px;width:2px;background:linear-gradient(var(--y),rgba(255,199,44,.15))}
.tl li{position:relative;padding-left:34px;margin:0 0 20px}
.tl li:last-child{margin-bottom:0}
.tl li:before{content:"";position:absolute;left:0;top:5px;width:16px;height:16px;border-radius:50%;background:var(--bg);border:3px solid var(--y)}
.tl b{display:block;font:800 14px Montserrat,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--y);margin-bottom:4px}
.tl p{margin:0;color:#c9ccd2;font-size:16px;line-height:1.65}
.tl p strong{color:#fff;font-weight:600}
.stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.st{position:relative;display:flex;flex-direction:column;gap:14px;padding:22px 20px;border:1px solid var(--line);border-radius:18px;background:var(--panel);overflow:hidden;transition:border-color .25s,transform .25s,box-shadow .25s}
.st:after{content:"";position:absolute;inset:auto -30% -60% auto;width:160px;height:160px;border-radius:50%;background:radial-gradient(rgba(255,199,44,.18),transparent 70%);opacity:0;transition:opacity .3s}
.st:hover{border-color:rgba(255,199,44,.55);transform:translateY(-3px);box-shadow:0 14px 34px rgba(0,0,0,.35)}
.st:hover:after{opacity:1}
.sti{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;background:rgba(255,199,44,.12);color:var(--y);transition:transform .25s}
.st:hover .sti{transform:scale(1.08)}
.sti svg{width:22px;height:22px}
.sti.yt{background:var(--yt)}.sti.ig{background:linear-gradient(45deg,#f9a825,#e1306c 50%,#833ab4)}
.st b{display:block;font:800 clamp(24px,2.2vw,30px)/1.1 Montserrat,sans-serif;color:#fff}
.st b span{font:inherit;color:inherit}
.st small{display:block;margin-top:4px;color:var(--mute);font-size:14px;white-space:nowrap}
.wf{margin-top:clamp(56px,8vw,96px)}
.wfh{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px 24px}
.wfh h2{margin:0;font-size:clamp(24px,2.6vw,30px)}.wfh h2 span{color:var(--y)}
.wfg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:24px}
.wfc{display:flex;flex-direction:column;align-items:flex-start;gap:16px;padding:22px 20px;border:1px solid var(--line);border-radius:18px;background:var(--panel);transition:border-color .25s,transform .25s,background .25s}
.wfc:hover{border-color:rgba(255,199,44,.55);transform:translateY(-3px);background:linear-gradient(160deg,rgba(255,199,44,.08),var(--panel) 60%)}
.wfc:hover .sti{transform:scale(1.08)}
.wfc h3{margin:0;font:700 17px/1.35 Montserrat,sans-serif;color:#fff}
.wmore{min-height:46px;padding:0 20px;gap:8px}
@media(max-width:960px){.ab{grid-template-columns:minmax(0,1fr)}.wfg{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:440px){.stats{grid-template-columns:minmax(0,1fr);gap:10px}.st{flex-direction:row;align-items:center;gap:16px;padding:16px}}
@media(max-width:420px){.st small{font-size:13px}.wfc{padding:18px 16px}.wfc h3{font-size:15.5px}}
</style>"""

def build_about():
    I = lambda d: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'
    YT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M9 7.5v9l7.5-4.5z"/></svg>'
    IG = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.6"/><circle cx="17" cy="7" r=".7" fill="#fff"/></svg>'
    stats = [('yt', YT, '<span id="ytsubs">17K</span>+', 'YouTube subscribers'),
             ('ig', IG, '26K+', 'Instagram followers'),
             ('', I('<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>'), '2023', 'Started Flying Frames'),
             ('', I('<path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6z"/><path d="m9 12 2 2 4-4"/>'), 'DGCA', 'Licensed drone pilot')]
    st = ''.join(f'<div class="st"><span class="sti {c}">{svg}</span><div><b>{v}</b><small>{l}</small></div></div>' for c, svg, v, l in stats)
    film = [(I('<path d="M3 21h18"/><path d="M5 21V9l4-2v14M9 21V5l6-2v18M15 21V10l4 2v9"/>'), 'Skyline and landmarks'),
            (I('<path d="M4 21V10l8-6 8 6v11"/><path d="M9 21v-6h6v6"/>'), 'Real estate projects'),
            (I('<path d="M4 20 9 4M20 20 15 4M12 6v2M12 11v2M12 16v2"/>'), 'Roads and infrastructure'),
            (I('<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>'), 'Growth corridors')]
    wf = ''.join(f'<div class="wfc"><span class="sti">{svg}</span><h3>{h}</h3></div>' for svg, h in film)
    js = f"""<script>
// Live YouTube subscriber count (key restricted to flyingframes.in)
const YT_KEY = window.FF_YT_KEY || '';
if (YT_KEY) {{
  fetch('https://www.googleapis.com/youtube/v3/channels?part=statistics&id={YT_CHANNEL}&key=' + YT_KEY)
    .then(r => r.json()).then(d => {{
      const n = +d.items[0].statistics.subscriberCount;
      if (n >= 1000) document.getElementById('ytsubs').textContent = (Math.floor(n / 100) / 10).toFixed(1).replace(/[.]0$/, '') + 'K';
    }}).catch(() => {{}});
}}
</script>"""
    body = f"""<section class="phead" style="padding-block:clamp(36px,6vw,80px)">
<div class="wrap">
<div class="ab">
<div>
<p class="kick">About Us</p>
<h1>Hyderabad, captured <span>from above</span></h1>
<p class="lead">Flying Frames is a Hyderabad-based drone videography and aerial content platform, capturing the city's changing skyline, real estate developments and landmarks from above.</p>
<ol class="tl">
<li><b>2023</b><p>It started with <strong>an IT professional who loved flying drones</strong>. What began as a passion for capturing Hyderabad from above has grown into a platform showcasing the city's skyline, real estate developments and evolving landscape.</p></li>
<li><b>Today</b><p>Flying Frames brings together <strong>drone cinematography, real estate content and an audience</strong> that follows Hyderabad's growth.</p></li>
</ol>
</div>
<div class="stats">{st}</div>
</div>
<div class="wf">
<div class="wfh">
<div><p class="kick">What we film</p><h2>Hyderabad's growth, <span>from the sky</span></h2></div>
<a class="more wmore" href="content.html">Watch our videos <svg class="i" viewBox="0 0 24 24" style="width:18px;height:18px"><path d="M9 6l6 6-6 6"/></svg></a>
</div>
<div class="wfg">{wf}</div>
</div>
</div>
</section>
"""
    page = head('About Us | Flying Frames', "About Flying Frames, a Hyderabad drone videography and aerial content platform started in 2023 by an IT professional and DGCA-licensed drone pilot.", AB_CSS)
    page += header('About Us') + body + contact("Hi Flying Frames, I visited your website and have a query.", q="Reach out", a="to us.") + footer(js)
    (ROOT / 'about.html').write_text(page)
