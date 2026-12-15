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
    ('Animated location map', 3), ('Animated master/floor plan', 3), ('Instagram collaboration', 3),
    ('Additional long-form video', 4), ('Additional promotional reel', 4), ('Instagram paid advertising', 4),
]

PKG_CSS = '''<style>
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
.pk h2{margin:0 34px 4px 0;font:800 24px Montserrat,sans-serif;text-transform:uppercase;letter-spacing:.02em}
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
.pkb{padding:22px;border:1px solid rgba(255,199,44,.32);border-radius:18px;background:linear-gradient(135deg,rgba(255,199,44,.07),var(--panel) 60%)}
.pkb h3{margin:0 0 12px;font:800 18px Montserrat,sans-serif;color:var(--y)}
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
html[data-theme=light] .pkb{background:linear-gradient(135deg,#FFF8E3,#fff 60%);border-color:#F3DC97}
html[data-theme=light] .pkb h3{color:#8A5A00}
html[data-theme=light] .pk .plus{background:#FFF6DA;color:#8A5A00}
html[data-theme=light] .pk .rd{border-color:#C9C3B6}
html[data-theme=light] .pkt thead th{background:#FFF9E8}
@media(max-width:1100px){.pkg4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.pkg4,.pkx{grid-template-columns:1fr}.pk{padding:18px}.pk h2{font-size:21px}.pkt{min-width:0;font-size:13.5px}.pkt th,.pkt td{padding:9px 4px}.pkt th:first-child,.pkt td:first-child{padding-left:12px}.pkt thead th{font-size:10px;letter-spacing:0}}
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

def build_packages():
    body = f'''<section class="phead pkh"><div class="wrap">
<p class="kick">Packages</p>
<h1>Real Estate Project <span style="color:var(--y)">Promotion Packages</span></h1>
<p class="lead">Choose from the options below.</p>
{pkg_section(True)}
</div></section>
'''
    page = head('Real Estate Project Promotion Packages | Flying Frames', 'Drone video promotion packages for real estate projects in Hyderabad: Basic, Essential, Premium and Signature.', EXTRA_CSS + PKG_CSS)
    page += header() + body + footer(PKG_JS)
    (ROOT / 'packages.html').write_text(page)
    # Also show the packages on the Promotional Videos page, above its closing call-to-action.
    pv = ROOT / 'promotion.html'
    h = pv.read_text()
    sec = f'''<section class="band pksec" id="packages"><div class="wrap">
<p class="kick">Packages</p>
<h2 class="h2">Choose from the <span style="color:var(--y)">options below</span></h2>
{pkg_section(True)}
</div></section>
'''
    anchor = '<section class="reach scta" id="contact">'
    assert anchor in h and 'id="packages"' not in h
    h = h.replace(anchor, sec + anchor, 1).replace('</head>', EXTRA_CSS + PKG_CSS + '</head>', 1).replace('</body>', PKG_JS + '</body>', 1)
    pv.write_text(h)

build_packages()
