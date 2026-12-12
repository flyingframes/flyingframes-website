# About Us page
YT_CHANNEL = 'UCFKSbL6jD4T5p1h-60eXpig'

AB_CSS = """<style>
.ab{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:center}
.ab h1 span{color:var(--y)}
.ab .lead{color:#e6e8eb;font-size:19px;line-height:1.6;margin:18px 0 0}
.ab .story{color:var(--mute);font-size:16px;line-height:1.7;margin:16px 0 0}
.ab .story b{color:#fff;font-weight:600}
.stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.st{padding:22px 20px;border:1px solid var(--line);border-radius:16px;background:var(--panel)}
.st b{display:block;font:800 clamp(28px,3vw,38px) Montserrat,sans-serif;color:var(--y);line-height:1.1}
.st span{display:block;margin-top:6px;color:var(--mute);font-size:14px}
.st b span{display:inline;margin:0;color:inherit;font:inherit}
.st .pl{display:inline-flex;align-items:center;gap:8px;color:#e6e8eb}
.st .pl i{width:22px;height:22px;border-radius:6px;display:grid;place-items:center}
.st .live{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#25d366;margin-left:4px}
.wd{margin-top:clamp(48px,7vw,88px)}
.wd h2{margin:0;font-size:clamp(26px,3vw,36px)}.wd h2 span{color:var(--y)}
.wd p:not(.kick){color:var(--mute);margin:12px 0 0;max-width:720px;font-size:16px}
.sl{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin-top:24px}
.sl a{display:flex;align-items:center;gap:12px;padding:16px;border:1px solid var(--line);border-radius:14px;background:var(--panel);color:#fff;text-decoration:none;font-weight:600;font-size:15px;transition:border-color .2s,transform .2s}
.sl a:hover{border-color:var(--y);transform:translateY(-2px)}
.sl .ic{flex:none;width:40px;height:40px;border-radius:12px}.sl .ic svg{width:20px;height:20px}
.sl .ar{margin-left:auto;color:var(--y)}
@media(max-width:900px){.ab{grid-template-columns:minmax(0,1fr)}}
</style>"""

def build_about():
    YT = '<svg viewBox="0 0 24 24" width="12" height="12" fill="#fff"><path d="M8 6v12l10-6z"/></svg>'
    IG = '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="#fff" stroke-width="2.4"><rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.5"/></svg>'
    SH = '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="#111" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6z"/><path d="m9 12 2 2 4-4"/></svg>'
    svc = ''.join(f'<a href="{s["slug"]}.html">{ic(s)}<span>{esc(s["name"])}</span><span class="ar">{ARROW}</span></a>' for s in SERVICES)
    js = f"""<script>
// Live YouTube subscriber count. Add a YouTube Data API key (restricted to flyingframes.in) at launch.
const YT_KEY = window.FF_YT_KEY || '';
if (YT_KEY) {{
  fetch('https://www.googleapis.com/youtube/v3/channels?part=statistics&id={YT_CHANNEL}&key=' + YT_KEY)
    .then(r => r.json()).then(d => {{
      const n = +d.items[0].statistics.subscriberCount;
      if (!n) return;
      document.getElementById('ytsubs').textContent = n >= 1000 ? (Math.floor(n / 100) / 10).toFixed(1).replace(/\\.0$/, '') + 'K' : n;
      document.getElementById('ytlive').hidden = false;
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
<p class="story">Started in 2023 by an <b>IT professional who loved flying drones</b>, what began as a passion for capturing Hyderabad from above has grown into a platform showcasing the city's skyline, real estate developments and evolving landscape.</p>
<p class="story">Today, Flying Frames brings together drone cinematography, real estate content and an audience that follows Hyderabad's growth.</p>
</div>
<div class="stats">
<div class="st"><b><span id="ytsubs">17K</span>+</b><span class="pl"><i style="background:var(--yt)">{YT}</i>YouTube subscribers<em class="live" id="ytlive" hidden>Live</em></span></div>
<div class="st"><b>26K+</b><span class="pl"><i style="background:linear-gradient(45deg,#f9a825,#e1306c 50%,#833ab4)">{IG}</i>Instagram followers</span></div>
<div class="st"><b>2023</b><span>Started flying</span></div>
<div class="st"><b>DGCA</b><span class="pl"><i style="background:var(--y)">{SH}</i>Licensed drone pilot</span></div>
</div>
</div>
<div class="wd">
<p class="kick">What we do</p>
<h2>From aerial visuals to <span>stories that connect.</span></h2>
<p>We work with builders, developers, channel partners, businesses and property owners to create compelling aerial content for marketing, documentation and storytelling.</p>
<div class="sl">{svc}</div>
</div>
</div>
</section>
"""
    page = head('About Us | Flying Frames', "About Flying Frames, a Hyderabad drone videography and aerial content platform started in 2023 by an IT professional and DGCA-licensed drone pilot. Shows the story, audience numbers (17K+ YouTube subscribers, 26K+ Instagram followers) and links to every service.", AB_CSS)
    page += header('About Us') + body + contact("Hello Flying Frames, I'd like to know more about your work.", q="Have a question?", a="Let's talk.") + footer(js)
    (ROOT / 'about.html').write_text(page)
