# Animated services showcase for services.html. Loaded by build.py (shares its helpers).

def _floors():
    return ''.join(f'<rect class="fl" style="--d:{k*0.35:.2f}s" x="170" y="{226-k*22}" width="120" height="20" rx="2"/>' for k in range(8))

def _skyline():
    return ''.join(f'<rect x="{x}" y="{250-h}" width="{w}" height="{h}"/>' for x, w, h in [(20,40,90),(64,30,140),(98,50,110),(152,34,170),(190,46,120),(240,28,190),(272,52,130),(328,36,160),(368,44,100),(416,44,140)])

def _plots():
    return ''.join(f'<rect x="{60+c*124}" y="{40+r*86}" width="112" height="74" rx="4"/>' for r in range(2) for c in range(3))

def _frames():
    out = ''
    for k in range(6):
        bars = ''.join(f'<rect x="{38+j*22}" y="{216-(40+((k*7+j*13)%5)*14)}" width="18" height="{40+((k*7+j*13)%5)*14}" fill="#2c333d"/>' for j in range(6))
        out += f'<g transform="translate({k*150} 0)"><rect x="30" y="84" width="136" height="132" rx="6" fill="#1b2028"/>{bars}<circle cx="{130-(k%3)*20}" cy="110" r="10" fill="#ffc72c" opacity=".7"/></g>'
    return out

def _holes():
    return ''.join(f'<rect x="{30+k*30}" y="68" width="16" height="8" rx="2" fill="#1b2028"/><rect x="{30+k*30}" y="224" width="16" height="8" rx="2" fill="#1b2028"/>' for k in range(15))

ART = {
 'construction-progress-updates': f'''<svg viewBox="0 0 480 300" class="art" aria-hidden="true">
<line x1="40" y1="250" x2="440" y2="250" stroke="#3a4048" stroke-width="2"/>
<path d="M330 250V70M300 70h120M330 90l40-20M410 70v40" stroke="#5a606a" stroke-width="4" fill="none"/><line class="hook" x1="410" y1="110" x2="410" y2="130" stroke="#ffc72c" stroke-width="2"/>
<g>{_floors()}</g>
<ellipse cx="230" cy="150" rx="150" ry="46" fill="none" stroke="#ffc72c" stroke-opacity=".25" stroke-dasharray="4 8"/>
<g class="dr"><circle r="6" fill="#ffc72c"/><path d="M-14-8h8M6-8h8M-14 8h8M6 8h8" stroke="#fff" stroke-width="2"/></g>
<rect x="40" y="268" width="400" height="6" rx="3" fill="#1f242b"/><rect class="bar" x="40" y="268" width="400" height="6" rx="3" fill="#ffc72c"/>
</svg>''',
 'promotional-videos': f'''<svg viewBox="0 0 480 300" class="art" aria-hidden="true">
<g fill="#252b34">{_skyline()}</g>
<line x1="0" y1="250" x2="480" y2="250" stroke="#3a4048" stroke-width="2"/>
<g class="vf"><rect width="170" height="110" fill="#ffc72c" fill-opacity=".06"/><path d="M0 22V0h22M148 0h22v22M170 88v22h-22M22 110H0V88" stroke="#ffc72c" stroke-width="4" fill="none"/><circle class="rec" cx="20" cy="20" r="5" fill="#e1000f"/><text x="32" y="25" fill="#fff" font-size="13" font-family="Inter,sans-serif" font-weight="600">REC</text></g>
</svg>''',
 'property-tours': '''<svg viewBox="0 0 480 300" class="art" aria-hidden="true">
<ellipse cx="240" cy="236" rx="170" ry="34" fill="none" stroke="#3a4048" stroke-width="2"/>
<ellipse class="ring" cx="240" cy="236" rx="170" ry="34" fill="none" stroke="#ffc72c" stroke-width="4" stroke-dasharray="90 980" stroke-linecap="round"/>
<path d="M160 230V140l80-62 80 62v90z" fill="#1b2028" stroke="#5a606a" stroke-width="3"/>
<rect class="win" x="182" y="160" width="34" height="30" rx="3"/><rect class="win w2" x="264" y="160" width="34" height="30" rx="3"/><rect class="win w3" x="224" y="190" width="32" height="40" rx="3"/>
<text class="deg" x="240" y="60" text-anchor="middle" fill="#ffc72c" font-family="Montserrat,sans-serif" font-weight="800" font-size="26">360°</text>
</svg>''',
 'land-and-plot-videos': f'''<svg viewBox="0 0 480 300" class="art" aria-hidden="true">
<path d="M0 240C120 220 200 260 480 210" stroke="#2b3038" stroke-width="26" fill="none"/>
<g fill="#161a20" stroke="#3a4048" stroke-width="2">{_plots()}</g>
<rect class="plot" x="184" y="40" width="112" height="74" rx="4" fill="#ffc72c" fill-opacity=".1" stroke="#ffc72c" stroke-width="3"/>
<text class="pn" x="240" y="83" text-anchor="middle" fill="#ffc72c" font-family="Montserrat,sans-serif" font-weight="800" font-size="18">Plot 12</text>
<g class="pin"><path d="M240 2c-9 0-16 7-16 16 0 12 16 26 16 26s16-14 16-26c0-9-7-16-16-16z" fill="#ffc72c"/><circle cx="240" cy="18" r="5" fill="#0b0d10"/></g>
</svg>''',
 'stock-aerial-footage': f'''<svg viewBox="0 0 480 300" class="art" aria-hidden="true">
<clipPath id="fc"><rect x="20" y="60" width="440" height="180" rx="10"/></clipPath>
<rect x="20" y="60" width="440" height="180" rx="10" fill="#07080a"/>
<g clip-path="url(#fc)"><g class="strip">{_frames()}</g>{_holes()}</g>
<rect x="392" y="22" width="56" height="28" rx="6" fill="#ffc72c"/><text x="420" y="42" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="800" font-size="16" fill="#111">4K</text>
</svg>''',
}

