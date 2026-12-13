"""Builds every page of the Flying Frames site.

Edit the SERVICES list (names, text, options, FAQs, prices) or the shared
HEADER / CONTACT / FOOTER here, then run:  python3 src/build.py
"""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'src'
PRICE = '₹10,000'
BUILT = {'360-views.html', 'buy-sell.html', 'index.html', 'services.html', 'content.html', 'sponsor.html', 'about.html', 'privacy.html', 'blog.html'}  # pages that exist; links to others show "coming next"

ICON = {
 'crane': '<path d="M4 21V8h4v13M2 21h20M8 6h12l-3 3M8 4v4M17 9v5"/><rect x="15" y="14" width="4" height="3"/>',
 'film': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 5v14M17 5v14M3 9h4M3 15h4M17 9h4M17 15h4"/>',
 'home': '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
 'plot': '<path d="M3 7l6-3 6 3 6-3v13l-6 3-6-3-6 3z"/><path d="M9 4v13M15 7v13"/>',
 'stock': '<path d="M4 18l5-6 4 4 3-3 4 5z"/><rect x="3" y="4" width="18" height="16" rx="2"/>',
}
TICK = '<svg class="i" viewBox="0 0 24 24"><path d="M5 12l5 5L20 7"/></svg>'
ARROW = '<svg class="i" viewBox="0 0 24 24" style="width:18px;height:18px"><path d="M9 6l6 6-6 6"/></svg>'
WA_ICON = '<svg class="i" viewBox="0 0 24 24"><path d="M4 20l1.3-4A8 8 0 1 1 8.2 19z"/><path d="M9 9.5c.4 2 1.9 3.8 4 4.5l1.2-1.2 2 1-.4 1.6c-3.4.4-7.4-3.3-7.1-6.8L10.4 8l1 2z"/></svg>'
PHONE_ICON = '<svg class="i" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'

SERVICES = [
 dict(slug='construction-progress-updates', name='Construction Progress Updates', card_name='Construction Updates', icon='crane', price='₹20,000',
  cintro="Regular aerial updates that capture your project's progress at every stage. Share them with buyers, investors and your team, and get your project featured on our channels.",
  short='Regular aerial updates of your project\'s real progress.',
  points=['Monthly, quarterly or half-yearly', 'Shared on our channels for wider reach'],
  intro="Regular aerial updates that capture your project's progress at every stage, straight from the sky.",
  cadv=[('Wider reach', 'Get your project featured on our channels.', 'play'), ('Great visuals', 'Clear, cinematic aerial views of your project.', 'spark'), ('Targeted audience', 'Reach people interested in Hyderabad real estate.', 'users')],
  adv=[('Wider Reach', 'Your project updates get featured on Flying Frames channels, reaching an audience beyond your own.', 'play'), ('Great Visuals', 'Cinematic aerial footage, professionally edited into polished progress updates.', 'spark'), ('Relevant Audience', 'Reach an audience interested in Hyderabad real estate and new developments.', 'users')],
  capture=['Overall construction progress and site development.', 'Tower-wise construction status.', 'Building structures, amenities and project infrastructure.'],
  receive=['Professionally edited construction progress videos.', 'Aerial footage showcasing key project developments.', 'Ready-to-share videos for WhatsApp and social media.'],
  hint="Pick a schedule that works for your project. We'll send you a quote.",
  cta=("Ready to showcase your project's progress?", 'Get in touch with us for a quote.'),
  who=['Builders and developers'],
  inc_title="How it helps you",
  includes=['Buyer trust: buyers see real progress, not renders', 'New buyers: reach people beyond your own followers', 'Easy to share: send to buyers and channel partners on WhatsApp'],
  options=[('Monthly', 'An update every month.', None),
           ('Quarterly', 'An update every 3 months.', None),
           ('Half-yearly', 'An update every 6 months.', None)],
  steps=['Share project and frequency', 'Site check', 'First visit and viewpoints fixed', 'Visits on schedule', 'Update delivered every visit'],
  faq=[]),
 dict(slug='promotional-videos', name='Promotional Videos', icon='film', price='₹15,000',
  cintro='Videos for project launches, walkthroughs, advertisements and social media, combining aerial and ground footage. Edited and delivered ready to use across your marketing platforms.',
  cadv=[('More than aerials', 'Combine drone shots, ground footage and creative editing.', 'play'), ('Made for marketing', 'Videos suited for launches, promotions and advertising.', 'spark'), ('Flexible content', 'Create different videos and formats for multiple platforms.', 'grid')],
  short='Videos for project launches, walkthroughs, advertisements and social media.',
  points=['Single video or multiple video packages', 'Aerial and ground footage for YouTube, Instagram and WhatsApp'],
  intro='Videos that showcase your project, property or business at its best, made for launches, promotions, advertisements and social media.',
  adv=[('Great Visuals', 'Cinematic aerial and ground footage, professionally edited to create engaging videos.', 'spark'), ('Social Media Reach', "Opportunities to feature your video on Flying Frames' YouTube and Instagram channels.", 'play'), ('Relevant Audience', 'Reach an audience interested in Hyderabad real estate, projects and businesses.', 'users')],
  cap_title='What we cover',
  capture=['Project launches and promotional videos.', 'Residential and commercial property showcases.', 'Location, connectivity and surrounding developments.', 'Business promotions, brand videos and advertisements.'],
  receive=['Professionally edited promotional video.', 'Aerial and ground footage, depending on the project.', 'Video formatted for your intended platforms.', 'Content ready to share across YouTube, Instagram and WhatsApp.'],
  hint="Choose the option that suits your requirements. We'll send you a quote.",
  cta=('Ready to showcase your project?', 'Get in touch with us for a quote.'),
  who=['Builders and developers', 'Channel partners (CPs)', 'Businesses and brands'],
  inc_title="How it helps you",
  includes=['More enquiries: a premium video makes people call', 'The full picture: project, location and surroundings in one view', 'Use it everywhere: ads, YouTube, Instagram and WhatsApp'],
  opt_art={'Single Video': 1, 'Video Package': 3},
  options=[('Single Video', 'One-time shoot and one professionally edited video.', 'One-time'),
           ('Video Package', 'Multiple videos or projects at a better package price.', 'Best value')],
  steps=['Share project details', 'Plan the shots', 'Shoot day', 'Edit and review', 'Delivery'],
  faq=[("What's the difference between a single video and a package?", 'A single video covers one project once. A package bundles several videos, across projects or months, planned together and priced lower per video.'),
       ('Can you add our logo, project details and contact number?', 'Yes. Titles, logo and details can be added to the edit.'),
       ('Can the video have a voice-over?', "Yes, on request. Tell us when you share your requirements and we'll include it in the quote."),
       ('How many changes can we ask for?', 'The number of revision rounds is confirmed in your quote before the shoot.')]),
 dict(slug='property-tours', name='Property Tours', icon='home',
  cintro='Walkthrough videos and 360° virtual tours that showcase a property inside and out. Buyers can explore the layout, features and amenities before visiting in person.',
  short='Showcase homes with a look at both the interiors and surroundings.',
  points=['Walkthrough videos or 360° virtual tours', 'Interior shots, amenities with aerial view'],
  intro='Showcase a property inside and out, so buyers can explore it before they visit.',
  adv=[('Professional Presentation', 'Smooth camera movements, carefully framed shots and polished editing.', 'spark'), ('A Complete View', 'Showcase the property, building exteriors, amenities and aerial views together.', 'home'), ('Easy to Explore & Share', 'Give buyers a link they can view from anywhere, including overseas.', 'share')],
  capture=['Property Interiors — Living areas, bedrooms, kitchens and other spaces.', 'Building & Amenities — Entrance, lobby, clubhouse and common facilities.', 'Exterior Views — Building elevation, landscaping and outdoor spaces.', 'Aerial Views — Society layout, surrounding developments and location.'],
  receive=['Professionally filmed and edited property walkthrough video.', 'Interactive 360° virtual tour (with the 360° option).', 'Shareable links for WhatsApp and property listings.', 'Videos suitable for social media and online promotions.'],
  hint="Choose the format that suits your property. We'll send you a quote.",
  cta=('Ready to showcase your property?', 'Get in touch with us for a quote.'),
  who=['Homeowners', 'Brokers and agents', 'Builders and developers'],
  inc_title="How it helps you",
  includes=['Fewer wasted visits: buyers know the home before they come', 'Reach NRI buyers: they can see it from anywhere', 'Sell or rent faster: a good tour gets more serious enquiries'],
  opt_art={'Walkthrough Video': 'play', '360° Virtual Tour': '360'},
  options=[('Walkthrough Video', 'A professionally filmed and edited tour showcasing the property.', None),
           ('360° Virtual Tour', 'An interactive experience that lets buyers look around and explore the property at their own pace.', 'Interactive')],
  steps=[], faq=[]),
 dict(slug='land-and-plot-videos', name='Land & Plot Videos', icon='plot',
  cintro="Aerial videos that clearly showcase a plot's size, boundaries and surroundings. Includes plot numbers, boundary markings, nearby roads and important landmarks.",
  short='Aerial videos that clearly showcase plots and layouts.',
  points=['Single plots or complete layouts', 'Boundary marking, plot numbers and location views'],
  intro="Aerial videos that clearly show a plot's size, boundaries and surroundings.",
  adv=[('Clear Markings', 'Plot boundaries and numbers clearly marked in the video.', 'pin'), ('Great Visuals', 'Sharp aerial footage showcasing the land and its surroundings.', 'spark'), ('Wider Reach', 'Opportunities to feature your listing on Flying Frames channels.', 'play')],
  capture=['Plot size, shape and boundaries.', 'Plot numbers and layout roads.', 'Nearby roads, landmarks and surrounding developments.'],
  receive=['Professionally edited aerial video.', 'Boundary and plot number markings.', 'Ready-to-share video for WhatsApp and social media.'],
  hint="Pick an option that suits your requirements. We'll send you a quote.",
  cta=('Ready to showcase your land?', 'Get in touch with us for a quote.'),
  who=['Landowners', 'Layout developers', 'Agents and brokers'],
  inc_title="How it helps you",
  includes=['Sell faster: buyers see the plot without a site visit', 'Builds trust: the real land, not just a layout map', 'Location made clear: nearby roads and landmarks in view'],
  opt_art={'Single Plot': 'pin', 'Full Layout': 'grid'},
  options=[('Single Plot', 'One plot with boundary markings.', None),
           ('Full Layout', 'All plots numbered and marked.', None)],
  steps=[], faq=[]),
 dict(slug='stock-aerial-footage', name='Stock Aerial Footage', icon='stock', price='₹199', per='per clip', soon=True,
  cintro="Ready-to-use 4K aerial clips of Hyderabad's skyline, roads, flyovers and more. License individual clips for advertisements, news, films and social media.",
  short='Ready-to-use 4K aerial clips of Hyderabad.',
  points=['Skyline, roads, flyovers and more', 'Individual clips available for licensing'],
  intro="Explore a collection of ready-to-use 4K aerial clips featuring Hyderabad's skyline, roads, flyovers, lakes and more.",
  adv=[('Quality Footage', 'Professionally captured 4K aerial videos.', 'spark'), ('Hyderabad Focus', 'Footage from key locations and growing areas across the city.', 'pin'), ('Affordable Licensing', 'Get the clips you need, starting at ₹199.', 'check')],
  soon_box=('Coming soon', 'Our aerial footage library is launching soon. Stay tuned for updates.'),
  soon_cta=('Our footage library is coming soon', 'Get notified as soon as the clips are available.'),
  who=['Agencies and brands', 'News and media', 'Content creators'],
  inc_title="How it helps you",
  includes=['Skip the shoot: no drone, no permissions, no waiting', 'Ready in minutes: download and use straight away', 'Affordable: clips from ₹199'],
  opt_art={'Ready Clip': 'play', 'Custom Shot': 'pin'},
  options=[('Ready Clip', 'Pick a clip from our library.', None),
           ('Custom Shot', 'We fly the location you need.', None)],
  steps=[], faq=[]),
]

esc = html.escape
import re as _re
def rich(x):
    return _re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', esc(x))

WHY_IC = {
 'spark': '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
 'play': '<rect x="2.5" y="5" width="19" height="14" rx="4"/><path d="M10 9.2v5.6l4.8-2.8z" fill="currentColor"/>',
 'home': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
 'share': '<circle cx="18" cy="5" r="2.6"/><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="19" r="2.6"/><path d="M8.3 10.8l7.4-4.4M8.3 13.2l7.4 4.4"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'check': '<path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6z"/><path d="m9 12 2 2 4-4"/>',
 'grid': '<rect x="3" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.5"/>',
 'users': '<circle cx="9" cy="8" r="3.2"/><path d="M3 19c.6-3.2 3-5 6-5s5.4 1.8 6 5"/><circle cx="17" cy="9" r="2.4"/><path d="M16.5 14.2c2.4.2 4 1.8 4.5 4.3"/>',
}
def why_svg(k):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{WHY_IC.get(k, WHY_IC["spark"])}</svg>'
def why_items(adv):
    if isinstance(adv, str): return [(adv, '', 'spark')]
    return adv
def plain(x):
    return x.replace('**', '')

def link(href, text, cls='', extra=''):
    page = href.split('#')[0]
    soon = '' if (not page or href.startswith(('http', 'tel:', 'mailto:')) or page in BUILT) else ' data-soon'
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{href}"{soon}{extra}>{text}</a>'

def head(title, desc, page_css=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{try{{var t=localStorage.getItem('ff-theme');}}catch(e){{}}if(t!=='light'&&t!=='dark')t=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';document.documentElement.setAttribute('data-theme',t);}})()</script>
<title>{esc(title)}</title>
<meta name="claude:search" content="{esc(desc)}">
<meta name="description" content="{esc(desc)}">
<link rel="icon" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
{page_css}
</head>
<body>
'''

def header(active=''):
    items = [('content.html', 'Videos'), ('index.html#services', 'Services'), ('buy-sell.html', 'Buy & Sell'), ('blog.html', 'Blog'), ('about.html', 'About Us')]
    nav = '\n'.join(link(h, t, extra=' aria-current="page"' if t == active else '') for h, t in items)
    mmlinks = '\n'.join(link(h, t + '<span aria-hidden="true">›</span>', extra=' aria-current="page"' if t == active else '') for h, t in items)
    return f'''<header class="top">
<div class="wrap">
<a class="logo" href="index.html" aria-label="Flying Frames home"><img src="assets/logo-white.png" alt="Flying Frames" width="89" height="44"></a>
<nav class="nav" id="nav" aria-label="Main">
{nav}
<a class="navsp" href="sponsor.html">Sponsor a Video</a>
</nav>
<a class="btn b-sp" href="sponsor.html">Sponsor a Video</a>
<a class="btn b-y" href="#contact" data-quote="Drone shoot" data-wa="Hi Flying Frames, I visited your website and have a query.">Book a Shoot</a>
<button class="tsw" id="tsw" type="button" aria-label="Switch light or dark mode" title="Light / dark mode"><svg class="sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="moon" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg></button>
<button class="menu" id="menu" aria-label="Open menu" aria-expanded="false" aria-controls="mm"><svg class="i" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div>
</header>
<div class="mm" id="mm" hidden>
<div class="mmh"><a class="logo" href="index.html" aria-label="Flying Frames home"><img src="assets/logo-white.png" alt="Flying Frames" width="89" height="44"></a><button class="mmx" id="mmx" type="button" aria-label="Close menu"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
<nav class="mml" aria-label="Mobile">
{mmlinks}
</nav>
<div class="mmb"><a class="btn b-y" href="#contact" data-quote="Drone shoot" data-wa="Hi Flying Frames, I visited your website and have a query.">Book a Shoot</a><a class="btn mmsp" href="sponsor.html">Sponsor a Video</a></div>
<div class="mmf"><div class="mms">{FOOTER_SOC}</div><div class="mmt" role="group" aria-label="Theme"><button type="button" data-theme-set="light" aria-label="Light mode"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button><button type="button" data-theme-set="dark" aria-label="Dark mode"><svg viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg></button></div></div>
</div>

'''

def contact(msg="Hi Flying Frames, I visited your website and have a query.", title='', show_steps=False, q="Can't decide?", a="Let's plan your shoot."):
    return f'''<section class="reach" id="contact" aria-labelledby="reachh">
<h2 id="reachh">{esc(q)} <span>{esc(a)}</span></h2>
<div class="wrap">
<span class="rcw"><a class="rc wa" data-wa="{esc(msg)}" href="#" aria-label="WhatsApp us" title="WhatsApp"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20l1.3-4A8 8 0 1 1 8.2 19z"/><path d="M9 9.5c.4 2 1.9 3.8 4 4.5l1.2-1.2 2 1-.4 1.6c-3.4.4-7.4-3.3-7.1-6.8L10.4 8l1 2z"/></svg></a><small>WhatsApp</small></span>
<span class="rcw"><a class="rc call" href="tel:+916204722241" aria-label="Call +91 62047 22241" title="Call +91 62047 22241"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></a><small>Call</small></span>
<span class="rcw"><a class="rc mail" href="mailto:flyingframeschannel@gmail.com" aria-label="Email flyingframeschannel@gmail.com" title="flyingframeschannel@gmail.com"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg></a><small>Email</small></span>
</div>
</section>
'''

FOOTER_SOC = '''<a class="hs yt" href="https://www.youtube.com/@flyingframeshyd" aria-label="YouTube"><svg viewBox="0 0 24 24"><rect x="2.5" y="5.5" width="19" height="13" rx="4" fill="currentColor"/><path d="M10 9v6l5-3z" fill="#0b0d10"/></svg></a>
<a class="hs ig" href="https://www.instagram.com/flyingframeshyd" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg></a>
<a class="hs x" href="https://x.com/flyingframeshyd" aria-label="X"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.8 3h3.1l-6.8 7.8L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.3-8.3L2 3h6.4l4.4 5.8zm-1.1 16.2h1.7L7.4 4.7H5.6z"/></svg></a>
<a class="hs" style="color:var(--wa)" href="https://whatsapp.com/channel/0029VakyPqkHltYDFI9psZ0o" aria-label="WhatsApp channel"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 20l1.3-4A8 8 0 1 1 8.2 19z"/></svg></a>'''

def footer(page_js=''):
    links = ''.join(link(h, t) for h, t in [('index.html#services', 'Services'), ('buy-sell.html', 'Buy & Sell'), ('content.html', 'Videos'), ('blog.html', 'Blog'), ('about.html', 'About Us'), ('sponsor.html', 'Sponsor a video'), ('stock-aerial-footage.html', 'Stock footage'), ('privacy.html', 'Privacy Policy')])
    return f'''<footer class="foot">
<div class="wrap">
<div class="fco"><small>© 2026 Flying Frames, Hyderabad</small></div>
<nav class="flinks" aria-label="Footer">{links}</nav>
<div class="fsoc">
{FOOTER_SOC}
<a class="fph" href="tel:+916204722241"><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>+91 62047 22241</a>
</div>
</div>
</footer>
<a class="fab" data-wa="Hi Flying Frames, I visited your website and have a query." href="#" aria-label="Chat on WhatsApp">{WA_ICON}</a>
<div class="toast" id="toast" role="status">This page is coming next.</div>
<script src="assets/site.js"></script>
{page_js}
</body>
</html>
'''

def price_html(s):
    per = f' <small style="font:500 13px Inter,sans-serif;color:var(--mute)">{s["per"]}</small>' if s.get('per') else ''
    return f'<div class="price">Starting from<b>{s.get("price", PRICE)}{per}</b></div>'

def ic(s):
    return f'<span class="ic"><svg class="i" viewBox="0 0 24 24">{ICON[s["icon"]]}</svg></span>'

def home_cards():
    cards = ''.join(f'''<article class="card">
{ic(s)}
<h3>{esc(s.get("card_name", s["name"]))}</h3>
<p>{esc(s["short"])}</p>
<ul>{''.join(f'<li>{TICK}<span>{esc(x)}</span></li>' for x in s["points"])}</ul>
<div class="foot2">{price_html(s)}{link(s["slug"] + '.html', 'View details ' + ARROW, 'more')}</div>
</article>''' for s in SERVICES)
    return cards + f'''<article class="card help">
<span class="ic"><svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01"/></svg></span>
<h3>Not sure what you need?</h3>
<p>Share a few details about your project and we'll recommend the right option.</p>
<div style="flex:1"></div>
<div class="foot2"><span style="color:#fff;font-size:14px;font-weight:700">Connect on WhatsApp</span><a class="btn b-wa" style="min-height:44px" data-quote="Help choosing a service" data-wa="Hi Flying Frames, I visited your website and have a query." href="#">Ask us</a></div>
</article>'''

def build_home():
    hero = (SRC / 'home_hero.html').read_text().replace('href="services.html" data-soon', 'href="services.html"')
    why = (SRC / 'home_why.html').read_text()
    content = (SRC / 'home_content.html').read_text().replace('href="content.html" data-soon', 'href="content.html"')
    sky = (SRC / 'home_sky.js').read_text()
    services = f'''<section class="band" id="services">
<div class="wrap">
<p class="kick">Services</p>
<h2 class="h2">Drone services for <span style="color:var(--y)">every kind of project</span></h2>
<p class="lead">Pick a service to see what's included, or ask us and we'll help you choose.</p>
<div class="sgrid">{home_cards()}</div>
</div>
</section>
'''
    buysell = f'''<section class="band" id="buysell">
<div class="wrap">
<p class="kick">Buy &amp; Sell</p>
<h2 class="h2">Buying or selling a property <span style="color:var(--y)">in Hyderabad?</span></h2>
<p class="lead">Share your details with us and we'll get in touch with the right options.</p>
<div class="bsg">
<a class="bsc" href="buy-sell.html#buy"><span class="bsi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg></span><span class="bst"><h3>Looking to buy</h3><p>Share your preferred area, budget and possession.</p></span><span class="bsa">{ARROW}</span></a>
<a class="bsc" href="buy-sell.html#sell"><span class="bsi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/></svg></span><span class="bst"><h3>Looking to sell</h3><p>Share your property name, size and expected price.</p></span><span class="bsa">{ARROW}</span></a>
</div>
</div>
</section>
'''
    page = head('Flying Frames home', "Homepage for Flying Frames, a Hyderabad drone videography studio. Visitors see five aerial video services with starting prices, why to choose the studio and links to its YouTube, Instagram and X, then reach the studio by WhatsApp, phone or email. Dark cinematic design with a dusk skyline hero and yellow accents. A business website or landing page.")
    page = page.replace('</head>', VID_CSS + '\n</head>', 1)
    page += header() + hero + '\n' + content + '\n' + services + buysell + why + '\n' + MODAL_HTML + '\n' + contact() + footer(f'<script>\n{{\n{sky}\n}}\n</script>' + HOME_VJS.replace('__CH__', UPLOADS[2:]))
    (ROOT / 'index.html').write_text(page)

def build_services():
    rows = ''
    for s in SERVICES:
        opts = ''.join(f'<div><b>{esc(n)}</b><span>{esc(d)}</span></div>' for n, d, _ in s['options'])
        rows += f'''<article class="srow" id="{s["slug"]}">
<div>
{ic(s)}
<h2>{esc(s["name"])}</h2>
<p>{rich(s["intro"])}</p>
<ul class="ticks">{''.join(f'<li>{TICK}<span>{esc(x)}</span></li>' for x in s["includes"])}</ul>
</div>
<div class="side">
<h3>Options</h3>
<div class="olist">{opts}</div>
{price_html(s)}
<div class="acts">{link(s["slug"] + '.html', 'View details ' + ARROW, 'more')}<a class="btn b-wa" style="min-height:44px" data-wa="Hello Flying Frames, I'd like a quote for {esc(s["name"])}. Please share the details." href="#">Get a quote</a></div>
</div>
</article>
'''
    body = f'''<section class="phead">
<div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>›</span><span>Services</span></nav>
<h1>Our services</h1>
<p class="lead">Five ways we help builders, businesses and homeowners across Hyderabad, all shot by a DGCA-licensed pilot. Prices start from {PRICE}, and you get an exact quote once we know your project.</p>
</div>
</section>
<section class="band">
<div class="wrap">
{rows}
<div class="helper2 box" style="margin-top:16px;display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between;border-style:dashed;background:transparent"><div><h2 style="margin:0 0 4px">Need something else?</h2><p style="margin:0;color:var(--mute)">Events, campuses, hotels and more. Tell us what you have in mind.</p></div><a class="btn b-wa" data-wa="Hi Flying Frames, I visited your website and have a query." href="#">Ask on WhatsApp</a></div>
</div>
</section>
'''
    page = head('Flying Frames services', 'All five Flying Frames drone services in one place: construction progress updates, promotional videos, property tours, land and plot videos, and stock aerial footage of Hyderabad. Each lists what is included, the options and a starting price, with links to full details and a WhatsApp quote. Dark design with yellow accents.')
    page += header('Services') + body + contact() + footer()
    (ROOT / 'services.html').write_text(page)

OPT_CSS = """<style>
.svc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(28px,4vw,56px);align-items:start;margin-top:24px}
.svc h3{font-size:18px;font-weight:800;margin:28px 0 14px}
.chooser{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:26px}
.chooser legend{font:800 22px Montserrat,sans-serif;margin-bottom:6px;padding:0}
.chooser fieldset{border:0;margin:0;padding:0;display:grid;gap:10px}
.chooser .hint{color:var(--mute);font-size:15px;margin:0 0 8px}
.ch{position:relative;display:flex;gap:14px;align-items:flex-start;padding:16px;border:1px solid var(--line);border-radius:14px;background:var(--bg);cursor:pointer;transition:border-color .2s,background .2s}
.ch:hover{border-color:#5a606a}
.ch input{position:absolute;opacity:0;pointer-events:none}
.ch .rad{width:22px;height:22px;border-radius:50%;border:2px solid #5a606a;flex:none;margin-top:2px;display:grid;place-items:center}
.ch b{display:block;font-size:17px}.ch span.t{color:var(--mute);font-size:15px}
.ch:has(input:checked){border-color:var(--y);background:#1a1810}
.ch:has(input:checked) .rad{border-color:var(--y)}.ch:has(input:checked) .rad::after{content:"";width:10px;height:10px;border-radius:50%;background:var(--y)}
.ch:has(input:focus-visible){outline:3px solid var(--y);outline-offset:2px}
.ch .otx{flex:1;min-width:0}.ch b{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.obadge{font:700 11px Inter,sans-serif;font-style:normal;letter-spacing:.04em;text-transform:uppercase;padding:3px 8px;border-radius:99px;border:1px solid var(--line);color:var(--mute)}
.obadge.best{border-color:rgba(37,211,102,.5);color:#25d366}
.oart{position:relative;flex:none;width:74px;height:50px;align-self:center}
.oart .fr{position:absolute;top:calc(var(--k)*-5px + 10px);left:calc(var(--k)*12px);width:46px;height:32px;border-radius:7px;background:#20242b;border:1.5px solid #4a505a;display:grid;place-items:center;color:#8b929c;z-index:calc(5 - var(--k))}
.oart.n1 .fr{left:14px;top:9px}
.oart .fr svg{width:20px;height:20px}.oart .t360{font:800 13px Montserrat,sans-serif;display:inline}
.ch:has(input:checked) .oart .fr{border-color:var(--y);color:var(--y);background:#2a2510}
.chooser .go{width:100%;margin-top:18px;min-height:54px;font-size:17px;white-space:normal;text-align:center}
.chooser .alt{display:block;text-align:center;margin-top:12px;color:var(--mute);font-size:15px;text-decoration:none}.chooser .alt:hover{color:var(--y)}
.chooser{position:sticky;top:96px}
.chooser .pr{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;padding-bottom:18px;margin-bottom:18px;border-bottom:1px solid var(--line);color:var(--mute);font-size:14px}
.soonbox .sbh{font:800 22px Montserrat,sans-serif;margin:0 0 6px}.soonbox .go{margin-top:18px}
.chooser .pr b{color:var(--y);font:800 28px Montserrat,sans-serif}.chooser .pr small{font-size:14px}
.sh{display:flex;align-items:center;gap:16px}.sh .ic{width:56px;height:56px;border-radius:14px}.sh .ic svg{width:28px;height:28px}.sh h1{margin:0;font-size:clamp(28px,3vw,38px);line-height:1.1}
.svc .lead{margin:0}
.sh{margin-top:20px;flex-wrap:wrap}
.soonb{font:700 12px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:6px 12px;border-radius:99px;background:rgba(255,199,44,.12);color:var(--y);border:1px solid rgba(255,199,44,.4)}
.desc1{color:#e6e8eb;font-size:19px;line-height:1.55;padding:16px 0;border-block:1px solid var(--line);max-width:none}.desc1 strong,.detail .desc strong{color:#fff;font-weight:700}
.blk{margin-top:28px}.blk .lab{display:block;margin-bottom:12px}
.blk.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}.tw{padding:18px 20px;border:1px solid var(--line);border-radius:14px;background:var(--panel)}
.tl2{list-style:none;margin:0;padding:0;display:grid;gap:10px}.tl2 li{display:flex;gap:10px;font-size:15px;line-height:1.45;color:#d4d7dc}.tl2 li b{color:var(--ink);font-weight:700}.tl2 svg{width:18px;height:18px;color:var(--y);flex:none;margin-top:2px}
.scta{text-align:center}.scta .wrap{display:block!important;max-width:720px}.scta h2{font-size:clamp(24px,2.6vw,32px);margin:0;padding:0;max-width:none}.scta p{color:var(--mute);margin:10px 0 22px}.sctab{display:flex;justify-content:center;gap:12px;flex-wrap:wrap}
@media(max-width:620px){.blk.two{grid-template-columns:minmax(0,1fr)}}
.lab{font:700 12px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.tags{display:flex;flex-wrap:wrap;gap:8px}.tags span{padding:7px 14px;border-radius:99px;border:1px solid var(--line);background:var(--panel);font-size:14px;color:#e6e8eb}.bf .lab{color:var(--y)}
.why{display:flex;gap:14px;margin-top:28px;padding:18px 20px;border-radius:14px;background:var(--panel);border:1px solid var(--line);border-left:3px solid var(--y)}
.why .wi{flex:none;width:34px;height:34px;border-radius:50%;background:rgba(255,199,44,.12);color:var(--y);display:grid;place-items:center;font-size:15px}
.why{display:block}.why .lab{color:var(--y);display:block;margin-bottom:14px}
.wl{list-style:none;margin:0;padding:0;display:grid;gap:14px}.wl li{display:flex;gap:14px;align-items:center}
.wl b{display:block;font:700 16px Montserrat,sans-serif;color:#fff}.wl small{display:block;color:var(--mute);font-size:14px;margin-top:2px}
.why .wi{width:40px;height:40px;border-radius:12px}.why .wi svg{width:22px;height:22px}
.cov{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:10px}
.cov li{display:flex;gap:10px;align-items:center;padding:14px 16px;border:1px solid var(--line);border-radius:12px;background:var(--panel);color:#e6e8eb;font-size:15px}
.cov svg{width:20px;height:20px;color:var(--y);flex:none}
.cov.hbs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.cov li.hb{flex-direction:column;align-items:flex-start;gap:6px;padding:16px;}.cov li.hb b{font:700 16px Montserrat,sans-serif;color:var(--ink)}.cov li.hb span{color:var(--mute);font-size:14px;line-height:1.45}
@media(max-width:620px){.cov.hbs{grid-template-columns:minmax(0,1fr)}}
@media(max-width:900px){.svc{grid-template-columns:minmax(0,1fr)}.chooser{position:static}}
</style>"""

def build_service(s):
    per = (' ' + s['per']) if s.get('per') else ''
    gets = ''.join(f'<li>{TICK}<span>{esc(x)}</span></li>' for x in s['includes'])
    survey = '<p class="note2">Markings are for illustration purposes only and do not represent a legal survey.</p>' if s['slug'] == 'land-and-plot-videos' else ''
    art = s.get('opt_art', {})
    def _art(n):
        c = art.get(n)
        if not c: return ''
        if isinstance(c, str):
            inner = '<b class="t360">360°</b>' if c == '360' else why_svg(c)
            return f'<span class="oart n1"><span class="fr" style="--k:0">{inner}</span></span>'
        fr = ''.join(f'<span class="fr" style="--k:{i}"><svg viewBox="0 0 24 24"><path d="M8 6v12l10-6z" fill="currentColor"/></svg></span>' for i in range(c))
        return f'<span class="oart n{c}">{fr}</span>'
    def _badge(bd):
        return f'<em class="obadge{" best" if bd == "Best value" else ""}">{esc(bd)}</em>' if bd else ''
    opts = ''.join(f'<label class="ch"><input type="radio" name="opt" value="{esc(n)}"{" checked" if k == 0 else ""}><span class="rad"></span><span class="otx"><b>{esc(n)}{_badge(bd)}</b><span class="t">{esc(d)}</span></span>{_art(n)}</label>' for k, (n, d, bd) in enumerate(s['options']))
    first = s['options'][0][0]
    name = esc(s['name'])
    import json
    jsname = json.dumps(("Hello Flying Frames, please notify me when " + s['name'] + " is available") if s.get('soon') else ("Hello Flying Frames, I'd like a quote for " + s['name'])).replace('<', '\\u003c')
    js = f'''<script>
{{
const go = document.getElementById('go'), label = document.getElementById('goLabel');
function upd() {{
  const v = document.querySelector('input[name=opt]:checked').value;
  label.textContent = innerWidth <= 420 ? {json.dumps('Get notified' if s.get('soon') else 'Get a quote')} : {json.dumps('Get notified: ' if s.get('soon') else 'Get a quote for ')} + v;
  go.dataset.wa = {jsname} + " (" + v + "). Please share the details.";
  go.dataset.quote = {json.dumps(s['name'])} + ' (' + v + ')';
}}
document.querySelectorAll('input[name=opt]').forEach(r => r.addEventListener('change', upd));
upd();
addEventListener('resize', upd);
}}
</script>'''
    tags = ''.join(f'<span>{esc(w)}</span>' for w in s['who'])
    def _tile(x):
        if ': ' in x:
            h, d = x.split(': ', 1)
            return f'<li class="hb"><b>{esc(h)}</b><span>{esc(d[0].upper() + d[1:])}</span></li>'
        return f'<li>{TICK}<span>{esc(x)}</span></li>'
    tiles = ''.join(_tile(x) for x in s['includes'])
    covcls = 'cov hbs' if any(': ' in x for x in s['includes']) else 'cov'
    if s.get('capture'):
        _l = lambda xs: ''.join(f'<li>{TICK}<span>' + (f'<b>{esc(x.split(" — ",1)[0])}</b> — {esc(x.split(" — ",1)[1])}' if ' — ' in x else esc(x)) + '</span></li>' for x in xs)
        incblk = f'<div class="blk two"><div class="tw"><span class="lab">{esc(s.get("cap_title", "What we capture"))}</span><ul class="tl2">{_l(s["capture"])}</ul></div><div class="tw"><span class="lab">What you receive</span><ul class="tl2">{_l(s["receive"])}</ul></div></div>{survey}'
    elif s.get('soon_box'):
        incblk = ''
    else:
        incblk = f'<div class="blk"><span class="lab">{esc(s.get("inc_title", "What you get"))}</span><ul class="{covcls}">{tiles}</ul>{survey}</div>'
    why = (f'<div class="why"><span class="lab">Why with us</span><ul class="wl">' + ''.join(f'<li><span class="wi">{why_svg(k)}</span><span><b>{esc(h)}</b>{f"<small>{esc(d)}</small>" if d else ""}</span></li>' for h, d, k in why_items(s['adv'])) + '</ul></div>') if s.get('adv') else ''
    if s.get('soon_box'):
        chooser = f'''<div class="chooser soonbox">
<div class="pr"><span>Starting from</span><b>{s.get("price", PRICE)}</b>{f'<small>{esc(per.strip())}</small>' if per else ''}</div>
<h3 class="sbh">{esc(s["soon_box"][0])}</h3>
<p class="hint">{esc(s["soon_box"][1])}</p>
<a class="btn b-wa go" href="#" data-wa="Hi Flying Frames, please notify me when {name} is available.">{WA_ICON}<span>Get Notified</span></a>
</div>'''
    else:
        chooser = f'''<form class="chooser" onsubmit="return false">
<div class="pr"><span>Starting from</span><b>{s.get("price", PRICE)}</b>{f'<small>{esc(per.strip())}</small>' if per else ''}</div>
<fieldset>
<legend>Choose an option</legend>
<p class="hint">{esc(s["hint"]) if s.get("hint") else ("Launching soon. Pick one and we'll let you know." if s.get("soon") else "Pick one and we'll send a quote for it.")}</p>
{opts}
</fieldset>
<div class="gorow"><a class="btn b-wa go" id="go" href="#contact" data-quote="{name}">{WA_ICON}<span id="goLabel">Get a quote for {esc(first)}</span></a><a class="cbi" href="tel:+916204722241" aria-label="Call +91 62047 22241" title="Call +91 62047 22241"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></a></div>
</form>'''
    body = f'''<section class="phead" style="padding-block:clamp(28px,4vw,56px)">
<div class="wrap">
<a class="back" href="services.html">← All services</a>
<div class="sh">{ic(s)}<h1>{name}</h1>{'<span class="soonb">Coming soon</span>' if s.get("soon") else ""}</div>
<div class="svc">
<div>
<p class="lead desc1">{rich(s["intro"])}</p>
<div class="blk bf"><span class="lab">Best for</span><div class="tags">{tags}</div></div>
{why}
{incblk}
</div>
{chooser}
</div>
</div>
</section>
'''
    desc = f"Flying Frames {s['name']} service page: {plain(s['intro'])} Lists what you get and lets the visitor pick an option, then ask for a quote for it on WhatsApp, or call or email. Simple dark design with yellow accents."
    page = head(f"{s['name']} | Flying Frames", desc, OPT_CSS)
    if s.get('soon_cta'):
        endcta = f'''<section class="reach scta" id="contact"><div class="wrap"><h2>{esc(s["soon_cta"][0])}</h2><p>{esc(s["soon_cta"][1])}</p><div class="sctab"><a class="btn b-y" href="#" data-wa="Hi Flying Frames, please notify me when {name} is available.">Get Notified</a><a class="cbi" href="tel:+916204722241" aria-label="Call +91 62047 22241" title="Call +91 62047 22241"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></a></div></div></section>'''
    else:
     endcta = (f'''<section class="reach scta" id="contact"><div class="wrap"><h2>{esc(s["cta"][0])}</h2><p>{esc(s["cta"][1])}</p><div class="sctab"><a class="btn b-y" href="#" data-quote="{name}" data-wa="Hi Flying Frames, I visited your website and would like a quote for {name}.">Get a Quote</a><a class="cbi" href="tel:+916204722241" aria-label="Call +91 62047 22241" title="Call +91 62047 22241"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></a></div></div></section>''') if s.get("cta") else contact(f"Hi Flying Frames, I visited your website and have a query.", q="Have a question?", a="Let's talk.")
    page += header('Services') + body + endcta + footer('' if s.get('soon_box') else js)
    (ROOT / f"{s['slug']}.html").write_text(page)

BUILT |= {s['slug'] + '.html' for s in SERVICES}
exec((SRC / 'circle.py').read_text())  # circular 'Explore all services' page
exec((SRC / 'pages2.py').read_text())  # Our Content and Sponsor pages
exec((SRC / 'blog.py').read_text())  # Blog list and posts
exec((SRC / 'about.py').read_text())  # About Us
exec((SRC / 'privacy.py').read_text())  # Privacy Policy
exec((SRC / 'views360.py').read_text())  # 360° Views page
exec((SRC / 'extras.py').read_text())  # Buy/Sell and Polls pages
BUILT |= {'blog-' + p['slug'] + '.html' for p in POSTS}
build_home()
build_services()
build_content()
build_sponsor()
build_blog()
build_about()
build_privacy()
build_360()
build_buysell()
# build_polls()  # polls page removed for now (13 Dec 2026); re-enable to bring it back
build_404()
for s in SERVICES:
    build_service(s)
print('built', sorted(BUILT))
exec((SRC / 'seo.py').read_text())  # SEO tags, sitemap, robots
