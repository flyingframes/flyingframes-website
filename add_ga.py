# Adds the Google Analytics (GA4) tag to every page in dist/. Run by make_dist.sh.
import pathlib, sys
GA = 'G-V67Q786YN6'
tag = f'''<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA}');</script>
'''
for f in pathlib.Path(sys.argv[1]).glob('*.html'):
    h = f.read_text()
    if 'googletagmanager.com/gtag' not in h:
        f.write_text(h.replace('<head>', '<head>\n' + tag, 1))
print('GA tag added')
