# Real Estate Project Promotion Packages page (packages.html). Exec'd from build.py.
# Wording follows the owner's package list exactly; pricing is discussed on call.

PKGS = [
    ('20,000', 'Basic', 'Show the Project', None, [
        ('Project Drone Shoot', []),
        ('Edited Project Overview Video', ['Project highlights and key details', 'Background music and text overlays', 'No voiceover']),
        ('One Project Reel', ['Without voiceover']),
    ]),
    ('30,000', 'Essential', 'Explain the Project', 'Basic', [
        ('Full Project Walkthrough Video', ['Voiceover', 'Complete project details and specifications', 'Amenities and facilities', 'Master layout', 'Location and connectivity']),
        ('One Additional Reel', ['With voiceover', 'Highlighting project features and key details']),
    ]),
    ('35,000', 'Premium', 'Showcase the Project', 'Essential', [
        ('Animated Location Map', ['Project location', 'Connectivity and nearby landmarks']),
        ('Animated Master Plan & Floor Plan', []),
        ('Instagram Reel Collaboration', []),
        ('YouTube Collaboration', []),
    ]),
    ('50,000', 'Signature', 'Promote the Project', 'Premium', [
        ('One Additional Long-form Video', ['Model flat tour or another project-specific video']),
        ('One Additional Reel', ['Model flat or project promotional reel']),
        ('Instagram Paid Advertising', ['Wider reach', 'Targeted audience promotion']),
    ]),
]
PKG_COMMON = ['Raw project video clips (4K, 30 FPS)', 'Project photographs (unedited)', 'WhatsApp Community post', 'YouTube Community post']
PKG_EXTRA = ['Construction Progress Updates: Monthly / Quarterly / Half-yearly', '360° Video Tour', '360° Interactive Image Tour']
PKG_TABLE = [
    ('Project drone shoot', 1), ('Overview video (no VO)', 1), ('Project reel (no VO)', 1),
    ('Full walkthrough with VO', 2), ('Additional voiceover reel', 2),
    ('Animated location map', 3), ('Animated master/floor plan', 3), ('Instagram collaboration', 3), ('YouTube collaboration', 3),
    ('Additional long-form video', 4), ('Additional promotional reel', 4), ('Instagram paid advertising', 4),
]

PKG_CSS = '''<style>
.pkwide>.wrap{max-width:1520px;width:100%;padding-inline:clamp(16px,2.5vw,40px)}
.pkwide .pkg4{gap:18px}.pkwide .pk{padding:26px}
.pkwide .pk li li{font-size:14.5px}
.pkh{padding-block:clamp(30px,5vw,60px) 10px}
.pkh .kick{margin-bottom:12px}
.pkh h1{margin:0 0 10px}
.pkg4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:28px}
.pk{position:relative;display:flex;flex-direction:column;padding:24px 22px;border:1.5px solid var(--line);border-radius:18px;background:var(--panel);cursor:pointer;transition:border-color .15s,box-shadow .15s}
.pk:hover{border-color:rgba(255,199,44,.5)}
.pk input{position:absolute;opacity:0;pointer-events:none}
.pk .rd{position:absolute;top:20px;right:20px;width:24px;height:24px;border-radius:50%;border:2px solid #4a515c;display:grid;place-items:center}
.pk .rd svg{width:14px;height:14px;opacity:0;color:#111}
.pk:has(input:checked){border-color:var(--y);box-shadow:0 0 0 1px var(--y)}
.pk:has(input:checked) .rd{background:var(--yf,#ffc72c);border-color:var(--yf,#ffc72c)}
.pk:has(input:checked) .rd svg{opacity:1}
html[data-theme=light] .pk .tag{color:#9A6400}
.pk:has(input:focus-visible){outline:2px solid var(--y);outline-offset:3px}
.pk h2{margin:0 34px 6px 0;font:800 30px Montserrat,sans-serif;text-transform:uppercase;letter-spacing:.02em}
.pk .tag{margin:0 0 14px;color:var(--y);font:700 16px/1.3 Montserrat,sans-serif}
.pk .pr{margin:0 0 16px;padding-bottom:14px;border-bottom:1px solid var(--line)}
.pk .pr small{display:block;color:var(--mute);font-size:13px}
.pk .pr b{font:800 26px Montserrat,sans-serif}
.pk .pr sup,.pkcta sup{color:var(--y);font-size:.6em;margin-left:2px}
.pk>ul{margin-bottom:22px!important}
.pk .plus{margin:0 0 12px;padding:7px 10px;border-radius:10px;background:rgba(255,199,44,.08);color:var(--y);font-size:13px;font-weight:600;white-space:nowrap}
.pk ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.pk li>b{display:flex;gap:9px;align-items:flex-start;font:600 15px/1.4 Inter,sans-serif}
.pk li>b svg{flex:none;width:18px;height:18px;margin-top:1px;color:var(--y)}
.pk li ul{gap:4px;margin:5px 0 0 27px}
.pk li li{color:var(--mute);font-size:14px;line-height:1.45;position:relative;padding-left:12px}
.pk li li:before{content:"";position:absolute;left:0;top:.65em;width:4px;height:4px;border-radius:50%;background:currentColor;opacity:.6}
.pkx{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
.pkb{padding:22px;border:1px solid rgba(255,199,44,.45);border-radius:18px;background:var(--panel)}
.pkb h3{margin:0 0 12px;font:800 18px Montserrat,sans-serif;color:var(--ink)}
.pkb ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.pkb li{display:flex;gap:9px;font-size:15px}.pkb li svg{flex:none;width:18px;height:18px;margin-top:2px;color:var(--y)}
.pkt-w{margin-top:clamp(64px,8vw,96px)}
.pksec .lead,.pkh .lead{margin:0}
.pkg4{margin-top:22px}
.pkt-w h2{margin:0 0 16px;font:800 clamp(22px,2.6vw,28px) Montserrat,sans-serif}
.pkt-s{overflow-x:auto;border:1px solid var(--line);border-radius:16px;background:var(--panel)}
.pkt{width:100%;border-collapse:collapse;min-width:560px;font-size:15px}
.pkt th,.pkt td{padding:12px 14px;border-bottom:1px solid var(--line);text-align:center}
.pkt th:first-child,.pkt td:first-child{text-align:left}
.pkt thead th{font:800 14px Montserrat,sans-serif;text-transform:uppercase;letter-spacing:.04em;background:rgba(255,199,44,.05)}
.pkt tbody tr:last-child td{border-bottom:0}
.pkt .y{color:var(--y);font-weight:800}.pkt .n{color:var(--mute);opacity:.6}
.pkcta{display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center;margin:44px auto 0}
.pkcta p{margin:0;color:var(--mute);font-size:14.5px}
@media(min-width:760px){.pkcta p{white-space:nowrap}}
.pkcta .sctab{display:flex;gap:10px;align-items:center}
.pkcta .sel{font:600 15px Inter,sans-serif;color:var(--ink)}.pkcta .sel b{color:var(--y)}
#pkGo[aria-disabled=true]{opacity:.45;pointer-events:none;filter:grayscale(.4)}
.pkcmp{margin-top:40px}.pkcmp>summary{cursor:pointer;list-style:none;display:inline-flex;align-items:center;gap:8px;font:700 16px Inter,sans-serif;color:var(--y)}.pkcmp>summary::-webkit-details-marker{display:none}.pkcmp>summary:after{content:'+';font-size:20px;line-height:1}.pkcmp[open]>summary:after{content:'–'}.pkcmp .pkt-w{margin-top:16px}
.pksec{padding-block:clamp(40px,6vw,72px)}.pksec .h2{margin:0 0 8px}
html[data-theme=light] .pk,html[data-theme=light] .pkt-s{background:#fff}
html[data-theme=light] .pkb{background:#fff;border-color:#EBC75A}
html[data-theme=light] .pkb h3{color:#121417}
html[data-theme=light] .pk .plus{background:#FFF6DA;color:#8A5A00}
html[data-theme=light] .pk .rd{border-color:#C9C3B6}
html[data-theme=light] .pkt thead th{background:#FFF9E8}
@media(max-width:1100px){.pkg4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.pkg4,.pkx{grid-template-columns:1fr}.pk{padding:18px}.pk h2{font-size:26px}.pkt{min-width:0;font-size:13.5px}.pkt th,.pkt td{padding:9px 4px}.pkt th:first-child,.pkt td:first-child{padding-left:12px}.pkt thead th{font-size:10px;letter-spacing:0}}
</style>'''


PKG_JS = """<script>
{
const go = document.getElementById('pkGo'), sel = document.getElementById('pkSel');
const upd = () => {
  const r = document.querySelector('input[name=pkg]:checked');
  if (!r) return;
  const n = r.value;
  go.setAttribute('aria-disabled', 'false'); go.removeAttribute('tabindex');
  go.dataset.quote = n + ' Package (Project Promotion)';
  go.dataset.wa = "Hi Flying Frames, I'm interested in the " + n + " project promotion package. Please share the details.";
  sel.innerHTML = 'Selected: <b>' + n + '</b>';
};
document.querySelectorAll('input[name=pkg]').forEach(r => r.addEventListener('change', upd));
upd();
}
</script>"""

def pkg_section(comparison_open=True):
    tick = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg>'
    cards = ''
    for price, name, tag, base, items in PKGS:
        lis = ''.join(f'<li><b>{tick}{esc(t)}</b>' + (('<ul>' + ''.join(f'<li>{esc(s)}</li>' for s in subs) + '</ul>') if subs else '') + '</li>' for t, subs in items)
        plus = f'<p class="plus">Everything in {base}, plus:</p>' if base else ''
        cards += (f'<label class="pk"><input type="radio" name="pkg" value="{name}"><span class="rd">{tick}</span><h2>{name}</h2><p class="tag">{tag}</p>'
                  f'<p class="pr"><small>Starting from</small><b>₹{price}<sup>*</sup></b></p>{plus}<ul>{lis}</ul></label>')
    box = lambda title, items: f'<div class="pkb"><h3>{title}</h3><ul>' + ''.join(f'<li>{tick}<span>{esc(i)}</span></li>' for i in items) + '</ul></div>'
    rows = ''.join(f'<tr><td>{esc(d)}</td>' + ''.join('<td class="y">✓</td>' if c >= lvl else '<td class="n">—</td>' for c in (1, 2, 3, 4)) + '</tr>' for d, lvl in PKG_TABLE)
    rows += ''.join(f'<tr><td>{esc(d)}</td>' + '<td class="y">✓</td>' * 4 + '</tr>' for d in ['Raw 4K clips and photographs', 'WhatsApp Community post', 'YouTube Community post'])
    table = f'<div class="pkt-w"><h2>Package Comparison</h2><div class="pkt-s"><table class="pkt"><thead><tr><th>Deliverable</th><th>Basic</th><th>Essential</th><th>Premium</th><th>Signature</th></tr></thead><tbody>{rows}</tbody></table></div></div>'
    if not comparison_open:
        table = f'<details class="pkcmp"><summary>Compare all packages</summary>{table}</details>'
    call = '<a class="cbi" href="tel:+916204722241" aria-label="Call +91 62047 22241" title="Call +91 62047 22241"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></a>'
    return (f'<div class="pkg4" role="radiogroup" aria-label="Choose a package">{cards}</div>'
            f'<div class="pkx">{box("Common Inclusions – All Packages", PKG_COMMON)}{box("Add-on Services (Optional)", PKG_EXTRA)}</div>'
            f'<div class="pkcta"><p><sup>*</sup> Pricing can vary depending on the project and requirements. Connect with us for the final quote.</p>'
            f'<span class="sel" id="pkSel">Select a package above to continue</span>'
            f'<div class="sctab"><a class="btn b-y" id="pkGo" href="#" aria-disabled="true" tabindex="-1">Get Final Quote</a>{call}</div></div>'
            f'{table}')

COM_CSS = """<style>
body.com{min-height:100vh}
.comh{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-top:26px}
.comh img{height:40px;width:auto}
html[data-theme=light] .comh img{filter:brightness(0)}
.comh a.site{color:var(--mute);font-size:14px;text-decoration:none}.comh a.site:hover{color:var(--y)}
.com .pkh{padding-top:clamp(22px,4vw,44px)}
.comwa{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 26px;border-radius:12px;background:#25D366;color:#06210f;font:700 16px Inter,sans-serif;text-decoration:none}
.comwa:hover{background:#3ee07a}.comwa svg{width:22px;height:22px}
.comf{padding:34px 0 40px;text-align:center;color:var(--mute);font-size:14px}.comf a{color:inherit}
</style>"""
COM_JS = """<script>
{
const a = document.getElementById('comWa'), sel = document.getElementById('pkSel');
const wa = x => 'https://wa.me/916204722241?text=' + encodeURIComponent(x);
const base = "Hi Flying Frames, I'd like to know more about your project promotion packages.";
const upd = () => {
  const r = document.querySelector('input[name=pkg]:checked');
  const n = r ? r.value : '';
  a.href = wa(n ? "Hi Flying Frames, I'm interested in the " + n + " project promotion package. Please share the details." : base);
  sel.innerHTML = n ? 'Selected: <b>' + n + '</b>' : 'Select a package, then chat with us on WhatsApp';
};
document.querySelectorAll('input[name=pkg]').forEach(r => r.addEventListener('change', upd));
upd();
}
</script>"""

def build_packages():
    # Share page for builders: only the packages and a WhatsApp button (no site menu). Not listed for search.
    wa_svg = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5.1 5.1 0 0 0 1 2.7 11.6 11.6 0 0 0 4.5 3.9c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>'
    sec = pkg_section(True)
    # swap the quote button for a WhatsApp button
    i = sec.index('<span class="sel" id="pkSel">'); j = sec.index('</div></div>', i) + len('</div></div>')
    sec = sec[:i] + f'<span class="sel" id="pkSel"></span><div class="sctab"><a class="comwa" id="comWa" href="#" target="_blank" rel="noopener">{wa_svg}Chat on WhatsApp</a></div></div>' + sec[j:]
    body = f'''<section class="phead pkh pkwide"><div class="wrap">
<h1>Paid <span style="color:var(--y)">Promotion Packages</span></h1>
{sec}
</div></section>
'''
    og = ('<meta property="og:type" content="website">\n<meta property="og:site_name" content="Flying Frames">\n'
          '<meta property="og:title" content="Paid Promotion Packages | Flying Frames">\n'
          '<meta property="og:description" content="Drone video and reel promotion packages: Basic, Essential, Premium and Signature.">\n'
          '<meta property="og:url" content="https://flyingframes.in/promotion">\n'
          '<meta property="og:image" content="https://flyingframes.in/assets/og-promotion.jpg">\n'
          '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
          '<meta name="twitter:card" content="summary_large_image">\n')
    page = head('Paid Promotion Packages | Flying Frames', 'Drone video and reel promotion packages: Basic, Essential, Premium and Signature.', EXTRA_CSS + PKG_CSS + COM_CSS).replace('</head>', og + '</head>', 1)
    page = page.replace('<body>', '<body class="com">', 1).replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)
    page += header() + body + footer(COM_JS)
    (ROOT / 'promotion.html').write_text(page)  # share page: flyingframes.in/promotion
    # Also show the packages on the Promotional Videos page, above its closing call-to-action.
    pv = ROOT / 'promotional-videos.html'
    h = pv.read_text()
    sec = f'''<section class="band pksec" id="packages"><div class="wrap">
<p class="kick">Packages</p>
<h2 class="h2">Choose from the <span style="color:var(--y)">options below</span></h2>
{pkg_section(True)}
</div></section>
'''
    anchor = '<section class="reach" id="contact"'
    assert anchor in h and 'id="packages"' not in h
    h = h.replace(anchor, sec + anchor, 1).replace('</head>', EXTRA_CSS + PKG_CSS + '</head>', 1).replace('</body>', PKG_JS + '</body>', 1)
    pv.write_text(h)

build_packages()
