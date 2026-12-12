# Makes a branded 16:9 cover (assets/blog/<slug>.jpg) for blog posts that have no photo.
# Usage: python3 make_cover.py <slug> "<category>" "<title>"
import sys, pathlib, html
from playwright.sync_api import sync_playwright
from PIL import Image
slug, cat, title = sys.argv[1], sys.argv[2], sys.argv[3]
R = pathlib.Path(__file__).resolve().parent
accent = {'News': '#7c5cff', 'Real Estate': '#2f9bff', 'Featured Projects': '#ffc72c'}.get(cat, '#ffc72c')
page = f'''<html><head><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@800&family=Inter:wght@600&display=swap" rel="stylesheet">
<style>body{{margin:0;width:1200px;height:675px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;
background:radial-gradient(900px 500px at 85% 110%,{accent}55,transparent 60%),radial-gradient(700px 400px at 0% 0%,#ffc72c22,transparent 60%),#0b0d10;position:relative}}
svg.p{{position:absolute;inset:0}}
.c{{position:absolute;left:80px;top:80px;display:inline-block;padding:10px 20px;border-radius:99px;border:2px solid {accent};color:{accent};font-size:24px;letter-spacing:.04em;text-transform:uppercase}}
h1{{position:absolute;left:80px;right:120px;top:170px;margin:0;font:800 64px/1.12 Montserrat,sans-serif}}
img{{position:absolute;left:80px;bottom:64px;width:190px}}
.u{{position:absolute;right:80px;bottom:76px;font-size:24px;color:#a7acb4}}</style></head>
<body><svg class="p" viewBox="0 0 1200 675"><path d="M-20 600 C 260 520, 420 300, 700 330 S 1050 560, 1230 200" fill="none" stroke="rgba(255,199,44,.35)" stroke-width="3" stroke-dasharray="3 14" stroke-linecap="round"/></svg>
<span class="c">{html.escape(cat)}</span><h1>{html.escape(title)}</h1>
<img src="file://{R}/assets/logo-white.png"><span class="u">flyingframes.in</span></body></html>'''
tmp = pathlib.Path('/tmp/cover.html'); tmp.write_text(page)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 675})
    pg.goto(tmp.as_uri()); pg.wait_for_timeout(900); pg.screenshot(path='/tmp/cover.png'); b.close()
out = R / 'assets/blog' / f'{slug}.jpg'
Image.open('/tmp/cover.png').convert('RGB').save(out, quality=82, optimize=True)
print(out, out.stat().st_size // 1024, 'KB')
