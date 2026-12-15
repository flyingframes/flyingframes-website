# SEO layer: titles, descriptions, canonical, social preview tags, structured data, sitemap, robots, .htaccess
import re as _re, json as _json
SITE = 'https://flyingframes.in'

def _svc_desc(s):
    return f"{plain(s['intro'])} Drone videography in Hyderabad, starting from {s.get('price', PRICE)}{(' ' + s['per']) if s.get('per') else ''}. Get a quote on WhatsApp."

SEO = {
 'index.html': ('Flying Frames | Drone Videography in Hyderabad',
   'Drone videography in Hyderabad: construction progress updates, promotional videos, property tours, land and plot videos and aerial footage. Get a quote on WhatsApp.'),
 'services.html': ('Drone Services in Hyderabad | Flying Frames',
   'All Flying Frames drone services in Hyderabad: construction progress updates, promotional videos, property tours, land and plot videos and stock aerial footage.'),
 'content.html': ('Drone Videos of Hyderabad | Flying Frames',
   "Watch Flying Frames aerial videos of Hyderabad's skyline, real estate projects and growth corridors on YouTube and Instagram."),
 'sponsor.html': ('Sponsor a Video | Flying Frames',
   'Feature your brand in Flying Frames aerial videos of Hyderabad: YouTube long-form videos from ₹5,000 and Instagram Reels from ₹2,500.'),
 'about.html': ('About Us | Flying Frames',
   'Flying Frames is a Hyderabad drone videography and aerial content platform, started in 2023 by a DGCA-licensed drone pilot. 17K+ YouTube subscribers and 26K+ Instagram followers.'),
 'privacy.html': ('Privacy Policy | Flying Frames', 'How Flying Frames collects, uses and protects your information.'),
}
SEO['packages.html'] = ('Real Estate Project Promotion Packages | Flying Frames', 'Drone video promotion packages for real estate projects in Hyderabad: Basic, Essential, Premium and Signature.')
SEO['buy-sell.html'] = ('Buy or Sell Property in Hyderabad | Flying Frames', 'Looking to buy or sell a property in Hyderabad? Share your requirement or property details with Flying Frames and we will get in touch.')
SEO['blog.html'] = ('Blog | Flying Frames', 'News, real estate and featured projects from Hyderabad, by Flying Frames.')
for _p in POSTS:
    SEO['blog-' + _p['slug'] + '.html'] = (_p['title'] + ' | Flying Frames', _p['excerpt'])
for s in SERVICES:
    SEO[s['slug'] + '.html'] = (f"{s['name']} in Hyderabad | Flying Frames", _svc_desc(s))

LD = {
 '@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'Flying Frames',
 'description': 'Drone videography and aerial content in Hyderabad.',
 'url': SITE + '/', 'logo': SITE + '/assets/logo-white.png', 'image': SITE + '/assets/og.png',
 'telephone': '+91-6204722241',
 'address': {'@type': 'PostalAddress', 'addressLocality': 'Hyderabad', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
 'areaServed': {'@type': 'City', 'name': 'Hyderabad'},
 'sameAs': ['https://www.youtube.com/@flyingframeshyd', 'https://www.instagram.com/flyingframeshyd', 'https://x.com/flyingframeshyd'],
}

OG_IMG = {'blog-' + _p['slug'] + '.html': _p['image'] for _p in POSTS if _p.get('image')}
def _seo_page(fn, title, desc):
    p = ROOT / fn
    h = p.read_text()
    url = SITE + ('/' if fn == 'index.html' else '/' + fn)
    t, d = esc(title), esc(desc)
    h = _re.sub(r'<title>.*?</title>', f'<title>{t}</title>', h, count=1)
    h = _re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', h, count=1)
    extra = (f'<link rel="canonical" href="{url}">\n<meta name="theme-color" content="#0b0d10">\n'
             f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Flying Frames">\n'
             f'<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n'
             f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{SITE}/{OG_IMG.get(fn, "assets/og.png")}">\n'
             f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
             f'<meta name="twitter:card" content="summary_large_image">\n<link rel="apple-touch-icon" href="assets/favicon.png">\n')
    if fn == 'index.html':
        extra += '<script type="application/ld+json">' + _json.dumps(LD, ensure_ascii=False) + '</script>\n'
    if 'rel="canonical"' not in h:
        h = h.replace('<link rel="icon"', extra + '<link rel="icon"', 1)
    p.write_text(h)

for fn, (title, desc) in SEO.items():
    _seo_page(fn, title, desc)
# 404 and blog pages must not be indexed
for fn in ['404.html']:
    f = ROOT / fn
    if f.exists():
        h = f.read_text()
        if 'noindex' not in h:
            f.write_text(h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1))

order = ['index.html', 'services.html'] + [s['slug'] + '.html' for s in SERVICES] + ['content.html', 'blog.html'] + ['blog-' + _p['slug'] + '.html' for _p in POSTS] + ['buy-sell.html', 'sponsor.html', 'about.html', 'privacy.html']
urls = ''.join(f"<url><loc>{SITE}{'/' if f == 'index.html' else '/' + f}</loc><lastmod>2026-12-12</lastmod></url>\n" for f in order)
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
(ROOT / '.htaccess').write_text("""# Flying Frames static site (replaces the old WordPress rules)
DirectoryIndex index.html
ErrorDocument 404 /404.html
Options -Indexes
# Hide repository files
RedirectMatch 404 /\\.git
RedirectMatch 404 /README\\.md$

RewriteEngine On
# Always use https and the bare domain
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^ https://flyingframes.in%{REQUEST_URI} [L,R=301]

# Old WordPress addresses go to the home page
RewriteRule ^(wp-admin|wp-login\\.php|wp-content|feed|category|tag|author)(/.*)?$ / [L,R=301]
RewriteRule ^index\\.php$ / [L,R=301]
# Short link that opens the Request a video form
RewriteRule ^request-video$ /content#request-video [NE,L,R=302]
RewriteRule ^stats$ /api/stats.php [L,QSA]
# Promotional Videos moved to a shorter address
RewriteRule ^promotional-videos(\\.html)?$ /promotion [L,R=301]
# Short link straight to the promotion packages
RewriteRule ^packages(\\.html)?$ /promotion#packages [NE,L,R=301]

# Clean URLs: /about.html -> /about and /index.html -> /
RewriteCond %{THE_REQUEST} \\s/+index\\.html[\\s?] [NC]
RewriteRule ^ / [L,R=301]
RewriteCond %{THE_REQUEST} \\s/+([^\\s?]+?)\\.html[\\s?] [NC]
RewriteRule ^ /%1 [L,R=301]
# Remove a trailing slash: /about/ -> /about
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule ^(.+)/$ /$1 [L,R=301]
# Serve /about from about.html
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{DOCUMENT_ROOT}/$1.html -f
RewriteRule ^([A-Za-z0-9-]+)$ /$1.html [L]

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/png "access plus 30 days"
ExpiresByType text/css "access plus 7 days"
ExpiresByType application/javascript "access plus 7 days"
</IfModule>
""")
print('seo done')
