# Blog list page and one page per post. Loaded by build.py (shares its helpers).
# To add a post: add a dict to POSTS (newest first) and run the build. Remove 'sample' once posts are real.

CATS = ['Areas', 'Projects', 'Infrastructure', 'Drone tips']
CAT_ICON = {
 'Areas': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'Projects': '<path d="M4 21V9l8-5 8 5v12"/><path d="M9 21v-6h6v6"/>',
 'Infrastructure': '<path d="M5 21L9 3M19 21L15 3M12 5v2M12 11v2M12 17v2"/>',
 'Drone tips': '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8 8l8 8M16 8l-8 8"/>',
}
CAT_TINT = {'Areas': '#2a2216', 'Projects': '#16222a', 'Infrastructure': '#221a2a', 'Drone tips': '#1a2a1f'}

POSTS = [
 dict(slug='why-construction-progress-videos-matter', sample=True, cat='Projects', date='10 Dec 2026', read='3 min',
  title='Why construction progress videos matter to buyers',
  excerpt='Regular aerial updates give buyers a clear view of progress without a site visit.',
  body=[('p', 'Buyers who have booked a home want to see it take shape. Regular aerial videos show progress clearly, without anyone needing to visit the site.'),
        ('h2', 'Same viewpoints, every visit'),
        ('p', 'Filming from the same positions each time makes it easy to compare one update with the last. Buyers can see floors rise and work move forward.'),
        ('h2', 'Easy to share'),
        ('p', 'A short video and a vertical reel can be shared on WhatsApp and social media, which keeps buyers informed and builds trust in the project.')]),
 dict(slug='planning-a-drone-shoot', sample=True, cat='Drone tips', date='5 Dec 2026', read='2 min',
  title='Planning a drone shoot: what to share before the day',
  excerpt='A few details up front help us plan the right shots and give you an accurate quote.',
  body=[('p', 'A good drone shoot starts with a few simple details. Sharing them early helps us plan the shots and give you an accurate quote.'),
        ('h2', 'What to share'),
        ('p', 'The site location, the purpose of the video, the dates that suit you, and where the video will be used, such as social media, a website or an ad.'),
        ('h2', 'Before the day'),
        ('p', 'We check whether the location can be flown and pick a time with good light. If the weather is not suitable, we move the shoot to another day.')]),
 dict(slug='property-tour-video-tips', sample=True, cat='Projects', date='1 Dec 2026', read='2 min',
  title='Getting a home ready for a property tour video',
  excerpt='Simple steps that make an apartment or villa look its best on camera.',
  body=[('p', 'A well-prepared home looks better on video and helps buyers or tenants picture themselves living there.'),
        ('h2', 'Simple preparation'),
        ('p', 'Open curtains for natural light, switch on all lights, clear counters and put personal items away.'),
        ('h2', 'Outside the home'),
        ('p', 'For exterior and amenity shots, check with your society in advance so the drone and common areas can be filmed.')]),
]

BLOG_CSS = '''<style>
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.filters button{min-height:40px;padding:0 16px;border-radius:99px;border:1px solid var(--line);background:var(--panel);color:#d4d7dc;font:500 15px Inter,sans-serif;cursor:pointer}
.filters button[aria-pressed=true]{background:var(--y);border-color:var(--y);color:#111}
.cover{position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden;border:1px solid var(--line);display:grid;place-items:center;color:var(--y)}
.cover svg{width:44px;height:44px;opacity:.9}
.tagc{display:inline-block;font-size:13px;font-weight:600;color:var(--y);margin:14px 0 6px}
.post{text-decoration:none;display:block}
.post h3{font-size:19px;font-weight:700;line-height:1.25}
.post:hover h3{color:var(--y)}
.meta{color:var(--mute);font-size:14px;margin-top:8px}
.feat{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:28px;align-items:center;padding:22px;background:var(--panel);border:1px solid var(--line);border-radius:18px;margin-top:28px}
.feat h2{font-size:clamp(24px,2.8vw,32px);font-weight:800;margin:4px 0 10px}
.feat p{color:var(--mute);margin:0}
.feat .cover svg{width:64px;height:64px}
.pgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:28px}
.samp{display:inline-block;font-size:12px;color:#7f858e;border:1px solid var(--line);border-radius:99px;padding:2px 8px;margin-left:8px;vertical-align:middle}
.empty{text-align:center;padding:48px 16px;color:var(--mute)}
@media(max-width:900px){.pgrid{grid-template-columns:repeat(2,minmax(0,1fr))}.feat{grid-template-columns:minmax(0,1fr)}}
@media(max-width:560px){.pgrid{grid-template-columns:minmax(0,1fr)}}
.art2{max-width:720px;margin:0 auto}
.art2 h1{font-size:clamp(30px,4.2vw,46px);font-weight:800;margin:6px 0 10px}
.art2 .cover{margin:24px 0 28px}
.art2 .cover svg{width:72px;height:72px}
.art2 p{font-size:17px;line-height:1.75;color:#dcdfe3;margin:0 0 18px}
.art2 h2{font-size:24px;font-weight:800;margin:30px 0 12px}
.endbox{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px;margin:36px 0 0;padding:22px;border-radius:16px;border:1px solid rgba(255,199,44,.35);background:linear-gradient(120deg,#1f1a0c,#14171c 60%)}
.endbox b{font-size:18px}
</style>'''

def cover(p):
    return f'<div class="cover" style="background:radial-gradient(120% 100% at 70% 100%,{CAT_TINT[p["cat"]]} 0%,#14171c 60%,#0e1115 100%)"><svg class="i" viewBox="0 0 24 24">{CAT_ICON[p["cat"]]}</svg></div>'

def samp(p):
    return '<span class="samp">Sample</span>' if p.get('sample') else ''

def build_blog():
    filters = ''.join(f'<button type="button" data-cat="{esc(c)}" aria-pressed="{"true" if c == "All" else "false"}">{esc(c)}</button>' for c in ['All'] + CATS)
    if POSTS:
        f = POSTS[0]
        feat = f'''<a class="feat post" href="blog-{f["slug"]}.html" data-cat="{esc(f["cat"])}">{cover(f)}<div><span class="tagc">{esc(f["cat"])}</span>{samp(f)}<h2>{esc(f["title"])}</h2><p>{esc(f["excerpt"])}</p><p class="meta">{f["date"]} · {f["read"]} read</p></div></a>'''
        cards = ''.join(f'''<a class="post" href="blog-{p["slug"]}.html" data-cat="{esc(p["cat"])}">{cover(p)}<span class="tagc">{esc(p["cat"])}</span>{samp(p)}<h3>{esc(p["title"])}</h3><p class="meta">{p["date"]} · {p["read"]} read</p></a>''' for p in POSTS[1:])
        listing = f'{feat}<div class="pgrid" id="pgrid">{cards}</div><p class="empty" id="none" hidden>No posts in this category yet.</p>'
    else:
        listing = '<div class="empty"><h2 style="color:var(--ink)">First posts coming soon</h2><div class="cta" style="justify-content:center;margin-top:18px"><a class="btn b-o" href="https://www.youtube.com/@flyingframeshyd">Subscribe on YouTube</a><a class="btn b-o" href="https://www.instagram.com/flyingframeshyd">Follow on Instagram</a></div></div>'
    js = '''<script>
{
const btns = [...document.querySelectorAll('.filters button')], items = [...document.querySelectorAll('[data-cat].post')], none = document.getElementById('none');
btns.forEach(b => b.addEventListener('click', () => {
  btns.forEach(x => x.setAttribute('aria-pressed', x === b));
  const c = b.dataset.cat; let n = 0;
  items.forEach(i => { const show = c === 'All' || i.dataset.cat === c; i.hidden = !show; if (show) n++; });
  if (none) none.hidden = n > 0;
}));
}
</script>'''
    body = f'''<section class="phead" style="padding-block:clamp(28px,4vw,48px)">
<div class="wrap">
<h1>Blog</h1>
<p class="lead">Hyderabad real estate, infrastructure and drone insights.</p>
<div class="filters" role="group" aria-label="Filter posts">{filters}</div>
</div>
</section>
<section class="band" style="padding-top:0">
<div class="wrap">
{listing}
</div>
</section>
'''
    page = head('Blog | Flying Frames', 'The Flying Frames blog: posts on Hyderabad areas, projects, infrastructure and drone tips, with category filters, a large featured post and a grid of post cards. Dark design with yellow accents.', BLOG_CSS)
    page += header('Blog') + body + footer(js)
    (ROOT / 'blog.html').write_text(page)
    for i, p in enumerate(POSTS):
        rel = [q for q in POSTS if q is not p][:3]
        relh = ''.join(f'<a class="post" href="blog-{q["slug"]}.html">{cover(q)}<span class="tagc">{esc(q["cat"])}</span><h3>{esc(q["title"])}</h3></a>' for q in rel)
        content = ''.join(f'<{t}>{esc(x)}</{t}>' for t, x in p['body'])
        b = f'''<section class="band" style="padding-top:clamp(28px,4vw,48px)">
<div class="wrap">
<article class="art2">
<a class="back" href="blog.html">← Blog</a>
<div><span class="tagc">{esc(p["cat"])}</span>{samp(p)}</div>
<h1>{esc(p["title"])}</h1>
<p class="meta" style="font-size:15px;margin:0">{p["date"]} · {p["read"]} read</p>
{cover(p)}
{content}
<div class="endbox"><b>Need aerial shots of your project?</b><a class="btn b-y" href="#contact" data-quote="Drone shoot" data-wa="Hello Flying Frames, I'd like to discuss a drone shoot.">Get a quote</a></div>
</article>
{f'<h2 class="h2" style="font-size:24px;margin-top:56px">More posts</h2><div class="pgrid">{relh}</div>' if rel else ''}
</div>
</section>
'''
        pg = head(f'{p["title"]} | Flying Frames', f'A Flying Frames blog post in the {p["cat"]} category: {p["excerpt"]} Includes the article, a get-a-quote box and links to more posts. Dark design with yellow accents.', BLOG_CSS)
        pg += header('Blog') + b + footer()
        (ROOT / f'blog-{p["slug"]}.html').write_text(pg)
