# Blog list page and one page per post. Loaded by build.py (shares its helpers).
# To add a post: add a dict to POSTS (newest first) and run the build. Remove 'sample' once posts are real.

CATS = ['News', 'Real Estate', 'Featured Projects']
CAT_ICON = {
 'News': '<path d="M4 5h13v14H6a2 2 0 0 1-2-2z"/><path d="M17 9h3v8a2 2 0 0 1-2 2"/><path d="M8 9h5M8 13h5M8 16h3"/>',
 'Real Estate': '<path d="M4 21V10l8-6 8 6v11"/><path d="M9 21v-6h6v6"/>',
 'Featured Projects': '<path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z"/>',
}
CAT_TINT = {'News': '#221a2a', 'Real Estate': '#16222a', 'Featured Projects': '#2a2216'}

# Each post: slug, cat, date, read, title, excerpt, body [(tag, text)], optional video (YouTube ID) and facts [(label, value)].
# 'sample': True marks placeholder posts used only to preview the design.
POSTS = [
 dict(slug='top-4-upcoming-tallest-towers-hyderabad', cat='Real Estate', date='13 Dec 2026', read='4 min', image='assets/blog/top-4-upcoming-tallest-towers-hyderabad.jpg', video='Qib9hvifpfk',
  title='Top 4 upcoming tallest towers in Hyderabad (by floor count)',
  excerpt="From 60 to 65 floors: the four residential towers set to rise above SAS Crown, all within a few kilometres of Kokapet.",
  facts=[('Tallest today', 'SAS Crown, 58 floors'), ('Tallest upcoming', 'Trump Towers, 65 floors'), ('Areas', 'Kokapet, Neopolis, Puppalaguda')],
  body=[('p', "Right now, SAS Crown in Kokapet is Hyderabad's tallest residential tower, with 58 floors and a height of about 235 m. That record won't last long. Four projects have already launched that go higher, at 60, 63 and 65 floors, and all of them sit within a few kilometres of each other around Kokapet, Neopolis and Puppalaguda."),
        ('p', "Here they are, ranked by floor count, from #4 to #1."),
        ('h2', '#4 Lansum Encanto, Puppalaguda: 60 floors'),
        ('p', "First on the list is Lansum Encanto, beside the ORR service road in Puppalaguda. Lansum and MK Realty are building three towers of 60 floors each on a 5.7-acre site, with large 3 and 4 BHK homes."),
        ('ul', ['Developer: Lansum and MK Realty',
                'Towers: 3, each with 60 floors',
                'Homes: about 689 (3 and 4 BHK)',
                'Land: 5.7 acres',
                'Possession (as per RERA): December 2029',
                'TS RERA: P02400009251']),
        ('h2', '#3 The Cascades Neopolis: 63 floors'),
        ('p', "The Cascades has five towers of 63 floors each, about 217 m tall, in the Neopolis layout. The design takes its idea from waterfalls running down a rock face, and the five towers are linked at the top by a shared sky deck. The developer puts the project cost at ₹3,169 crore."),
        ('ul', ['Developer: GHR Lakshmi Urbanblocks Infra LLP',
                'Towers: 5, each with 63 floors (about 217 m)',
                'Homes: about 1,190, including 10 penthouses',
                'Land: 7.34 acres',
                'Handover: targeted for March 2030',
                'TS RERA: P02400009538']),
        ('h2', '#2 Skyven, Kokapet: 63 floors'),
        ('p', "Skyven also has 63 floors, but it's a single tower of about 755 ft with only around 210 homes on roughly 2 acres, so it's far less crowded than the others. Every home is a large 4 BHK, and the developers promote it as South India's first 63-floor residential tower."),
        ('ul', ['Developer: E-Infra and Pingle Ventures & Realty (PVR)',
                'Tower: 1, with 63 floors (about 755 ft)',
                'Homes: about 210 (4 BHK, about 5,660 to 6,280 sq ft)',
                'Land: about 2 acres',
                'Possession: around early 2030, as per listings',
                'TS RERA: P02400009501']),
        ('h2', '#1 Trump Towers Hyderabad, Kokapet: 65 floors'),
        ('p', "The tallest of the four: two 65-floor glass towers of about 800 ft (around 240 m) on Golden Mile Road. The towers are joined by a sky bridge on the 28th floor, which holds the Trump Club. It's the first Trump-branded project in South India, developed by Tribeca Developers with Ira Realty."),
        ('ul', ['Developers: Tribeca Developers and Ira Realty',
                'Towers: 2, each with 65 floors (about 800 ft)',
                'Homes: about 450, including 16 penthouses',
                'Land: about 4 acres',
                'Sky bridge: on the 28th floor, with the Trump Club',
                'Completion: expected in about 4 to 5 years, as per the developer']),
        ('h2', 'At a glance'),
        ('ul', ['Trump Towers, Kokapet: 65 floors',
                'Skyven, Kokapet: 63 floors',
                'The Cascades Neopolis: 63 floors',
                'Lansum Encanto, Puppalaguda: 60 floors',
                'SAS Crown, Kokapet (tallest today): 58 floors']),
        ('p', "All four are within a few kilometres of each other, between Kokapet, Neopolis and the Financial District. Once they're complete, from around 2030, this part of West Hyderabad will look very different from today."),
        ('src', 'Floor counts, heights and dates are from developer announcements, news reports (Business Today, Telangana Today, The Hans India) and property listings as of December 2026, and may change. Please check the latest details with the developer and the Telangana RERA portal before you invest.')]),
 dict(slug='apple-kukatpally-first-apple-store-hyderabad', cat='News', date='12 Dec 2026', read='2 min', image='assets/blog/apple-kukatpally-first-apple-store-hyderabad.jpg',
  title='Apple Kukatpally: Hyderabad gets its first Apple Store',
  excerpt="Apple's seventh store in India is now open at Lake Shore-Y Junction Mall in Kukatpally, its first in Hyderabad.",
  body=[('p', "Hyderabad now has an official Apple Store. Apple Kukatpally opened to customers on Thursday, 10 December 2026, at 5 pm, inside Lake Shore-Y Junction Mall in Kukatpally."),
        ('h2', 'Quick facts'),
        ('ul', ['Name: Apple Kukatpally',
                'Location: Lake Shore-Y Junction Mall, Kukatpally',
                'Opened: 10 December 2026, 5 pm',
                "Apple's 7th store in India and its first in Hyderabad",
                'Other Apple Stores in India: Mumbai (BKC, Borivali), Delhi NCR (Saket, Noida), Bengaluru (Hebbal) and Pune (Koregaon Park)']),
        ('h2', 'What you can do there'),
        ('p', "The store carries Apple's full product range and offers Genius support, free Today at Apple sessions and help for businesses. Before opening, Apple also released Kukatpally-themed wallpapers, stickers and a Hyderabad playlist on Apple Music."),
        ('h2', 'Why it matters for the area'),
        ('p', "Until now, people in Hyderabad had to travel to another city to visit an Apple Store. The new store adds another big-brand draw to the Kukatpally and KPHB stretch, which is already one of the busiest retail and residential areas in the west of the city. Hyderabad is also home to Apple's research and development team and its retail customer care operations."),
        ('src', 'Sources: Apple announcement, as reported by Business Today, Deccan Herald and Digit.')]),
 dict(slug='my-home-sayuk-tellapur-project-overview', cat='Featured Projects', date='12 Dec 2026', read='2 min', image='assets/blog/my-home-sayuk-tellapur-project-overview.jpg',
  title='My Home Sayuk, Tellapur: project overview',
  excerpt='12 towers, G+39 floors and 3,780 homes on 25.37 acres along the Gopanpally to Tellapur road.',
  facts=[('Location', 'Tellapur'), ('Land area', '25.37 acres'), ('Towers', '12'), ('Floors', 'G+39'), ('Units', '3,780'), ('Configurations', '2, 2.5, 3 BHK')],
  body=[('p', 'My Home Sayuk is one of the largest high-rise communities in Tellapur, built by My Home Group on the road from Gopanpally to Tellapur in west Hyderabad.'),
        ('h2', 'The project'),
        ('ul', ['12 towers, each ground plus 39 floors',
                '3,780 apartments in 2, 2.5 and 3 BHK layouts',
                'Apartment sizes from about 1,355 to 2,262 sq ft',
                'A central landscaped courtyard of about 7.5 acres',
                'A clubhouse of about 1 lakh sq ft']),
        ('h2', 'Location'),
        ('p', 'The project sits in the Gopanpally to Tellapur corridor, close to Gachibowli, the Financial District and the ORR. It is part of a larger integrated township in Tellapur that My Home Group is developing with a partner.'),
        ('src', 'Details are from the developer and public property listings. Please confirm current status, pricing and approvals with the developer before buying.')]),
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
.pgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:28px;align-items:start}
.bcard{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:16px;background:var(--panel);overflow:hidden;transition:border-color .25s,transform .25s}
.bcard:hover{border-color:rgba(255,199,44,.5);transform:translateY(-2px)}
.bcard .cover{border:0;border-radius:0}
.bc{padding:18px 20px 20px}
.bc .tagc{margin:0}.bc .ct{margin:8px 0 0}.bc .ct+.ex{margin-top:8px}
.bcard h3{font-size:18px;line-height:1.35;margin:0}
.bcard .ex{margin:10px 0 0;color:var(--mute);font-size:15px;line-height:1.55;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.bcard .meta{margin-top:14px;font-size:13px}
.cover.img{background:#111}.cover.img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .35s}
.bcard:hover .cover.img img{transform:scale(1.04)}
.cover.hero{margin:24px 0 28px;border-radius:16px}
.pager{display:flex;justify-content:center;gap:8px;margin-top:32px}
.pager button{min-width:42px;height:42px;border-radius:12px;border:1px solid var(--line);background:var(--panel);color:#d4d7dc;font:600 15px Inter,sans-serif;cursor:pointer}
.pager button[aria-current=page]{background:var(--y);border-color:var(--y);color:#111}
.samp{display:inline-block;font-size:12px;color:#7f858e;border:1px solid var(--line);border-radius:99px;padding:2px 8px;margin-left:8px;vertical-align:middle}
.empty{text-align:center;padding:48px 16px;color:var(--mute)}
.btools{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;margin-top:24px}
.btools .filters{margin-top:0}
.bsearch{display:flex;align-items:center;gap:8px;min-height:42px;padding:0 14px;border:1px solid var(--line);border-radius:99px;background:var(--panel);color:var(--mute);width:min(280px,100%)}
.bsearch input{flex:1;min-width:0;border:0;background:none;color:#fff;font:500 15px Inter,sans-serif;outline:none}
.cover.vid{background:#000;border-color:var(--line)}
.cover.vid img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .35s}
.post:hover .cover.vid img{transform:scale(1.04)}
.pb2{position:relative;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:rgba(0,0,0,.55);border:1.5px solid rgba(255,255,255,.8);transition:background .2s}
.pb2 svg{width:22px!important;height:22px!important;fill:#fff;margin-left:3px;opacity:1!important}
.post:hover .pb2,.vplay:hover .pb2{background:var(--yt);border-color:var(--yt)}
.pb2.big{width:72px;height:72px}.pb2.big svg{width:30px!important;height:30px!important}
.vplay{position:absolute;inset:0;border:0;padding:0;background:none;cursor:pointer;display:grid;place-items:center}
.vplay img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.art-v iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.kf{margin:0 0 28px;padding:20px 22px;border:1px solid var(--line);border-left:3px solid var(--y);border-radius:14px;background:var(--panel)}
.kf>b{display:block;font:700 13px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--y);margin-bottom:12px}
.kf dl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px 20px;margin:0}
.kf dt{color:var(--mute);font-size:13px}.kf dd{margin:2px 0 0;color:#fff;font-weight:700;font-size:16px}
@media(max-width:560px){.kf dl{grid-template-columns:repeat(2,minmax(0,1fr))}.bsearch{width:100%}}
@media(max-width:900px){.pgrid{grid-template-columns:repeat(2,minmax(0,1fr))}.feat{grid-template-columns:minmax(0,1fr)}}
@media(max-width:560px){.pgrid{grid-template-columns:minmax(0,1fr)}}
.art2{max-width:720px;margin:0 auto}
.art2 h1{font-size:clamp(28px,3.4vw,38px);font-weight:800;margin:6px 0 10px}
.art2 .cover{margin:24px 0 28px}
.art2 .cover svg{width:72px;height:72px}
.art2 p{font-size:17px;line-height:1.75;color:#dcdfe3;margin:0 0 18px}
.art2 h2{font-size:24px;font-weight:800;margin:30px 0 12px}\n.art2 ul{margin:0 0 18px;padding-left:22px}.art2 li{font-size:17px;line-height:1.7;color:#dcdfe3;margin:4px 0}.art2 li::marker{color:var(--y)}\n.art2 .src{font-size:14px;color:var(--mute);border-top:1px solid var(--line);padding-top:16px;margin-top:28px}
.endbox{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px;margin:36px 0 0;padding:22px;border-radius:16px;border:1px solid rgba(255,199,44,.35);background:linear-gradient(120deg,#1f1a0c,#14171c 60%)}
.endbox b{font-size:18px}
</style>'''

def cover(p, big=False):
    if p.get('image'):
        return f'<div class="cover img"><img src="{esc(imgv(p))}" alt="" loading="lazy"></div>'
    if p.get('video'):
        return f'<div class="cover vid"><img src="https://i.ytimg.com/vi/{p["video"]}/hqdefault.jpg" alt="" loading="lazy"><span class="pb2"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span></div>'
    return ''

def player(p):
    v = p['video']
    return f'<div class="cover vid art-v"><button class="vplay" type="button" aria-label="Play video" data-src="https://www.youtube-nocookie.com/embed/{v}?autoplay=1&rel=0"><img src="https://i.ytimg.com/vi/{v}/maxresdefault.jpg" onerror="this.src=\'https://i.ytimg.com/vi/{v}/hqdefault.jpg\'" alt=""><span class="pb2 big"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span></button></div>'

def facts(p):
    if not p.get('facts'): return ''
    return '<div class="kf"><b>Key facts</b><dl>' + ''.join(f'<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in p['facts']) + '</dl></div>'

def imgv(p):
    import hashlib, os
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', p['image'])
    try: return p['image'] + '?v=' + hashlib.md5(open(f, 'rb').read()).hexdigest()[:8]
    except OSError: return p['image']

def samp(p):
    return '<span class="samp">Sample</span>' if p.get('sample') else ''

def build_blog():
    filters = ''.join(f'<button type="button" data-cat="{esc(c)}" aria-pressed="{"true" if c == "All" else "false"}">{esc(c)}</button>' for c in ['All'] + CATS)
    if POSTS:
        cards = ''.join(f'''<a class="post bcard{' has-c' if cover(p) else ''}" href="blog-{p["slug"]}.html" data-cat="{esc(p["cat"])}">{cover(p)}<div class="bc"><h3>{esc(p["title"])}</h3><div class="ct"><span class="tagc">{esc(p["cat"])}</span>{samp(p)}</div><p class="ex">{esc(p["excerpt"])}</p><p class="meta">{p["date"]} · {p["read"]} read</p></div></a>''' for p in POSTS)
        listing = f'<div class="pgrid" id="pgrid">{cards}</div><p class="empty" id="none" hidden>No posts found.</p><nav class="pager" id="pager" aria-label="Pages"></nav>'
    else:
        listing = '<div class="empty"><h2 style="color:var(--ink)">First posts coming soon</h2></div>'
    js = '''<script>
{
const PER = 9;
const btns = [...document.querySelectorAll('.filters button')], items = [...document.querySelectorAll('#pgrid .post')], none = document.getElementById('none'), q = document.getElementById('bq'), pager = document.getElementById('pager');
let cat = 'All', page = 1;
function apply(reset) {
  if (reset) page = 1;
  const s = (q && q.value || '').trim().toLowerCase();
  const match = items.filter(i => (cat === 'All' || i.dataset.cat === cat) && (!s || i.textContent.toLowerCase().includes(s)));
  const pages = Math.max(1, Math.ceil(match.length / PER)); page = Math.min(page, pages);
  items.forEach(i => i.hidden = true);
  match.slice((page - 1) * PER, page * PER).forEach(i => i.hidden = false);
  if (none) none.hidden = match.length > 0;
  if (pager) {
    pager.innerHTML = pages > 1 ? Array.from({ length: pages }, (_, k) => `<button type="button" data-p="${k + 1}"${k + 1 === page ? ' aria-current="page"' : ''}>${k + 1}</button>`).join('') : '';
  }
}
btns.forEach(b => b.addEventListener('click', () => { btns.forEach(x => x.setAttribute('aria-pressed', x === b)); cat = b.dataset.cat; apply(true); }));
if (q) q.addEventListener('input', () => apply(true));
if (pager) pager.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; page = +b.dataset.p; apply(); document.querySelector('.btools').scrollIntoView({ behavior: 'smooth' }); });
apply();
}
</script>'''
    body = f'''<section class="phead" style="padding-block:clamp(28px,4vw,48px)">
<div class="wrap">
<h1>Blog</h1>
<p class="lead">News, real estate and stories from Hyderabad.</p>
<div class="btools"><div class="filters" role="group" aria-label="Filter posts">{filters}</div><label class="bsearch"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="bq" type="search" placeholder="Search posts" aria-label="Search posts"></label></div>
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
        relh = ''.join(f'<a class="post bcard{" has-c" if cover(q) else ""}" href="blog-{q["slug"]}.html">{cover(q)}<div class="bc"><h3>{esc(q["title"])}</h3><div class="ct"><span class="tagc">{esc(q["cat"])}</span></div><p class="meta">{q["date"]}</p></div></a>' for q in rel)
        def _blk(tg, x):
            if tg == 'ul': return '<ul>' + ''.join(f'<li>{esc(i)}</li>' for i in x) + '</ul>'
            if tg == 'src': return f'<p class="src">{esc(x)}</p>'
            return f'<{tg}>{esc(x)}</{tg}>'
        content = ''.join(_blk(tg, x) for tg, x in p['body'])
        b = f'''<section class="band" style="padding-top:clamp(28px,4vw,48px)">
<div class="wrap">
<article class="art2">
<a class="back" href="blog.html">← Blog</a>
<div><span class="tagc">{esc(p["cat"])}</span>{samp(p)}</div>
<h1>{esc(p["title"])}</h1>
<p class="meta" style="font-size:15px;margin:0">{p["date"]} · {p["read"]} read</p>
{player(p) if p.get('video') else (f'<div class="cover img hero"><img src="{esc(imgv(p))}" alt=""></div>' if p.get('image') else '<div style="height:24px"></div>')}
{facts(p)}
{content}
<div class="endbox"><b>Need aerial shots of your project?</b><a class="btn b-y" href="#contact" data-quote="Drone shoot" data-wa="Hi Flying Frames, I visited your website and have a query.">Get a quote</a></div>
</article>
{f'<h2 class="h2" style="font-size:24px;margin-top:56px">More posts</h2><div class="pgrid">{relh}</div>' if rel else ''}
</div>
</section>
'''
        pg = head(f'{p["title"]} | Flying Frames', f'A Flying Frames blog post in the {p["cat"]} category: {p["excerpt"]} Includes the article, a get-a-quote box and links to more posts. Dark design with yellow accents.', BLOG_CSS)
        pjs = '<script>document.querySelectorAll(".vplay").forEach(b=>b.addEventListener("click",()=>{const f=document.createElement("iframe");f.src=b.dataset.src;f.allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; web-share";f.allowFullscreen=true;b.replaceWith(f)}))</script>'
        pg += header('Blog') + b + footer(pjs)
        (ROOT / f'blog-{p["slug"]}.html').write_text(pg)
