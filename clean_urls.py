# Rewrites links in dist/ to clean URLs (/about instead of about.html). Run by make_dist.sh.
import re, pathlib, sys
D = pathlib.Path(sys.argv[1])
pages = [p.stem for p in D.glob('*.html') if p.stem not in ('index', '404')]
alt = '|'.join(sorted(map(re.escape, pages), key=len, reverse=True))
def fix(s):
    s = re.sub(r'(href=")/?index\.html#', r'\1/#', s)
    s = re.sub(r'(href=")/?index\.html"', r'\1/"', s)
    s = re.sub(r'(href=")/?(' + alt + r')\.html([#"?])', r'\1/\2\3', s)
    s = re.sub(r'(https://flyingframes\.in/)(' + alt + r')\.html', r'\1\2', s)
    return s
for f in list(D.glob('*.html')) + [D / 'assets/site.js', D / 'sitemap.xml']:
    f.write_text(fix(f.read_text()))
print('clean urls:', len(pages), 'pages')
