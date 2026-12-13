# Buy / Sell page (lead forms) and Polls page (ongoing + past polls, results in %). Loaded by build.py.
# Both start as hidden pages (noindex, not in the menu or sitemap) until approved.

HIDDEN_PAGES = {'polls.html'}

# Polls: status 'ongoing' takes votes; 'past' shows final results only. Add new polls at the top.
POLLS = [
    dict(id='grow-2027', status='ongoing', q='Which area will grow the fastest in 2027?',
         options=['Kokapet', 'Kollur', 'Tellapur', 'Neopolis']),
    dict(id='plan-next-year', status='ongoing', q='What are you planning in the next 12 months?',
         options=['Buy a flat', 'Buy a plot', 'Invest in property', 'Just exploring']),
]

def _noindex(page):
    return page.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)

FORM_ENDPOINT_JS = "'https://formsubmit.co/ajax/1a6d4156d6aa1c7b1f8c5a95147db2c1'"

EXTRA_CSS = '''<style>
.xwrap{max-width:720px}
.seg{display:inline-flex;gap:4px;padding:5px;border:1px solid var(--line);border-radius:14px;background:var(--panel);margin:26px 0 0}
.seg button{min-height:46px;padding:0 20px;border:0;border-radius:10px;background:none;color:var(--mute);font:600 16px Inter,sans-serif;cursor:pointer}
.seg button[aria-selected=true]{background:var(--yf,#ffc72c);color:#111}
.xcard{margin-top:22px;padding:clamp(20px,3vw,32px);border:1px solid var(--line);border-radius:18px;background:var(--panel)}
.xcard[hidden]{display:none}
.xf{display:grid;grid-template-columns:1fr 1fr;gap:16px 18px}
.xf .full{grid-column:1/-1}
.xf label{display:block;font-size:14px;color:var(--mute);margin:0 0 7px}
.xf label i{font-style:normal;opacity:.7}
.xf input,.xf select{width:100%;min-height:50px;padding:0 14px;border-radius:10px;border:1px solid #3a4048;background:var(--bg);color:var(--ink);font:16px Inter,sans-serif}
.xf select{appearance:none;background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(135deg,currentColor 50%,transparent 50%);background-position:calc(100% - 20px) 21px,calc(100% - 15px) 21px;background-size:5px 5px;background-repeat:no-repeat;padding-right:36px}
.xf input:focus,.xf select:focus{outline:2px solid var(--y);outline-offset:1px;border-color:transparent}
.xf .err{grid-column:1/-1;color:#ff8a80;font-size:14px;margin:0;min-height:0}
.xf .btn{grid-column:1/-1;min-height:54px;justify-content:center;font-size:17px;border:0;cursor:pointer}
.xok{text-align:center;padding:16px 0 6px}.xok[hidden]{display:none}
.xok .okic{width:64px;height:64px;margin:0 auto 16px;border-radius:50%;display:grid;place-items:center;background:var(--yf,#ffc72c);color:#111;box-shadow:0 0 0 10px rgba(255,199,44,.18)}
.xok .okic svg{width:30px;height:30px}.xok h2{margin:0 0 8px;font-size:24px}.xok p{color:var(--mute);margin:0 0 10px}
.xok button{background:none;border:0;color:var(--y);font:600 15px Inter,sans-serif;cursor:pointer;text-decoration:underline;text-underline-offset:4px}
html[data-theme=light] .xf input,html[data-theme=light] .xf select{border-color:#D3CDBF;background-color:#fff;color:#121417}
@media(max-width:620px){.xf{grid-template-columns:minmax(0,1fr)}.seg{display:flex}.seg button{flex:1;padding:0 10px}}
/* polls */
.plist{display:grid;gap:18px}
.pcard{padding:clamp(20px,3vw,28px);border:1px solid var(--line);border-radius:18px;background:var(--panel)}
.pcard h3{font:800 clamp(18px,2vw,21px)/1.3 Montserrat,sans-serif;margin:0 0 18px}
.popts{display:grid;gap:10px}
.popt{position:relative;display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:52px;padding:0 16px;border:1.5px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink);font:600 16px Inter,sans-serif;text-align:left;cursor:pointer;overflow:hidden;width:100%}
button.popt:hover{border-color:var(--y)}
.popt .bar{position:absolute;inset:0 auto 0 0;width:0;background:rgba(255,199,44,.16);transition:width .7s ease}
.popt.mine .bar{background:rgba(255,199,44,.32)}
.popt.mine{border-color:var(--y)}
.popt span{position:relative}
.popt .pct{font-weight:800}
.pmeta{margin:14px 0 0;color:var(--mute);font-size:14px}
.ptag{display:inline-block;margin:0 0 12px;padding:4px 10px;border-radius:99px;font:700 12px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase}
.ptag.live{background:rgba(31,163,92,.15);color:#3ccf7d}.ptag.done{background:rgba(167,172,180,.15);color:var(--mute)}
.pempty{padding:26px;border:1px dashed var(--line);border-radius:16px;color:var(--mute);text-align:center}
.psec{font:800 clamp(20px,2.2vw,26px) Montserrat,sans-serif;margin:0 0 18px}
html[data-theme=light] .popt{background:#fff}
html[data-theme=light] .popt .bar{background:#FFF3CC}html[data-theme=light] .popt.mine .bar{background:#FFE08A}
html[data-theme=light] .ptag.live{color:#13843F}
</style>'''

TICK_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg>'

def _sel(name, label, opts, full=False):
    o = '<option value="" selected disabled>Select</option>' + ''.join(f'<option>{esc(x)}</option>' for x in opts)
    return f'<div class="{"full" if full else ""}"><label for="{name}">{label}</label><select id="{name}" name="{name}">{o}</select></div>'

def _inp(name, label, ph='', typ='text', full=False, extra=''):
    return f'<div class="{"full" if full else ""}"><label for="{name}">{label}</label><input id="{name}" name="{name}" type="{typ}" placeholder="{esc(ph)}" {extra}></div>'

def _chips(name, label, opts, full=True):
    c = ''.join(f'<label class="chip"><input type="radio" name="{name}" value="{esc(x)}"><span>{esc(x)}</span></label>' for x in opts)
    return f'<fieldset class="{"full" if full else ""}"><legend>{label}</legend><div class="chips">{c}</div></fieldset>'

BS_CSS = """<style>
.bsh .badge2{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border:1px solid var(--line);border-radius:99px;font:700 12px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--y);margin:0 0 16px}
.bsh .badge2 i{width:6px;height:6px;border-radius:50%;background:var(--yf,#ffc72c)}
.seg.big{display:flex;width:100%;max-width:440px}
.seg.big button{flex:1;display:inline-flex;align-items:center;justify-content:center;gap:9px;min-height:52px}
.seg.big svg{width:19px;height:19px}
.xf fieldset{border:0;margin:0;padding:0;min-width:0}
.xf legend{padding:0;font-size:14px;color:var(--mute);margin:0 0 9px}
.xf .sec{grid-column:1/-1;display:flex;align-items:center;gap:12px;margin:6px 0 -2px;font:700 12px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.xf .sec:after{content:"";flex:1;height:1px;background:var(--line)}
.xf .sec:first-child{margin-top:0}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{position:relative;margin:0!important;cursor:pointer}
.chip input{position:absolute;opacity:0;pointer-events:none}
.chip span{display:inline-flex;align-items:center;min-height:42px;padding:0 15px;border:1.5px solid #3a4048;border-radius:99px;background:var(--bg);color:var(--ink);font:500 15px Inter,sans-serif;transition:border-color .15s,background .15s}
.chip:hover span{border-color:var(--y)}
.chip input:checked+span{background:var(--yf,#ffc72c);border-color:var(--yf,#ffc72c);color:#111;font-weight:700}
.chip input:focus-visible+span{outline:2px solid var(--y);outline-offset:2px}
.xf .unit{position:relative}.xf .unit input{padding-right:58px}
.xf .unit b{position:absolute;right:14px;bottom:15px;font:500 14px Inter,sans-serif;color:var(--mute);pointer-events:none}
.xf .unit.pre input{padding-left:32px;padding-right:14px}.xf .unit.pre b{left:14px;right:auto}
.xf .bswa{grid-column:1/-1;display:inline-flex;align-items:center;justify-content:center;gap:9px;min-height:50px;margin-top:-4px;border:1.5px solid #25D366;border-radius:12px;color:var(--ink);font:600 16px Inter,sans-serif;text-decoration:none;transition:background .15s}
.xf .bswa:hover{background:rgba(37,211,102,.1)}
.xf .bswa svg{width:20px;height:20px;color:#25D366}
html[data-theme=light] .xf .bswa{color:#121417;background:#fff}
.bsh{padding-block:clamp(28px,5vw,64px)}
.bswrap{display:grid;grid-template-columns:minmax(0,640px) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
.bsside{position:sticky;top:100px;padding-top:10px}
.bsart{width:100%;height:auto;display:block}
html[data-theme=light] .bsart{filter:drop-shadow(0 18px 24px rgba(40,46,56,.10))}
.bspts{list-style:none;padding:0;margin:18px 0 0;display:flex;flex-wrap:wrap;gap:8px 20px}
.bspts li{display:inline-flex;align-items:center;gap:8px;font-size:15px;color:var(--ink)}
.bspts li span{width:22px;height:22px;border-radius:50%;display:grid;place-items:center;background:rgba(255,199,44,.14);color:var(--y)}
.bspts svg{width:13px;height:13px}
html[data-theme=light] .bspts li span{background:#FFF3CC;color:#7A4E00}
@media(max-width:900px){.bswrap{grid-template-columns:1fr}.bsside{position:static;order:-1;padding:0;margin:-14px 0 0;width:min(62%,235px)}}
@media(max-width:620px){.chips{gap:7px}.chip span{min-height:40px;padding:0 13px;font-size:14px}}
html[data-theme=light] .chip span{border-color:#D3CDBF;background:#fff;color:#121417}
html[data-theme=light] .chip input:checked+span{background:#FFC72C;border-color:#FFC72C;color:#111}
</style>"""

BS_ART = '<svg class="bsart" viewBox="-197 -171 462 446" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><defs><filter id="bsblur" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="6"/></filter></defs><ellipse cx="33.7" cy="236.5" rx="194.2" ry="9" fill="#000" opacity=".18" filter="url(#bsblur)"/><path d="M258.9 156.0 L67.5 266.5 L67.5 253.5 L258.9 143.0 Z" fill="#BCC3CC"/><path d="M-191.4 117.0 L67.5 266.5 L67.5 253.5 L-191.4 104.0 Z" fill="#A3AAB4"/><path d="M0.0 -6.5 L258.9 143.0 L67.5 253.5 L-191.4 104.0 Z" fill="#E8EBEF"/><path d="M-95.7 48.6 L163.2 198.1 L144.1 209.2 L-114.8 59.7 Z" fill="#3B424C"/><path d="M-93.4 60.2 L-81.1 67.3 L-82.4 68.1 L-94.8 61.0 Z" fill="#F4F5F7"/><path d="M-68.7 74.5 L-56.3 81.6 L-57.6 82.4 L-70.0 75.3 Z" fill="#F4F5F7"/><path d="M-43.9 88.8 L-31.5 95.9 L-32.9 96.7 L-45.3 89.6 Z" fill="#F4F5F7"/><path d="M-19.1 103.1 L-6.8 110.2 L-8.1 111.0 L-20.5 103.9 Z" fill="#F4F5F7"/><path d="M5.6 117.4 L18.0 124.5 L16.7 125.3 L4.3 118.2 Z" fill="#F4F5F7"/><path d="M30.4 131.7 L42.8 138.8 L41.4 139.6 L29.0 132.5 Z" fill="#F4F5F7"/><path d="M55.2 146.0 L67.5 153.1 L66.2 153.9 L53.8 146.8 Z" fill="#F4F5F7"/><path d="M79.9 160.3 L92.3 167.4 L91.0 168.2 L78.6 161.1 Z" fill="#F4F5F7"/><path d="M104.7 174.6 L117.1 181.7 L115.7 182.5 L103.4 175.4 Z" fill="#F4F5F7"/><path d="M129.5 188.9 L141.9 196.0 L140.5 196.8 L128.1 189.7 Z" fill="#F4F5F7"/><path d="M-114.8 59.7 L144.1 209.2 L139.6 211.8 L-119.3 62.3 Z" fill="#D7DBE1"/><path d="M-91.2 46.0 L167.7 195.5 L163.2 198.1 L-95.7 48.6 Z" fill="#D7DBE1"/><path d="M91.2 52.6 L89.2 53.8 L89.2 49.3 L91.2 48.1 Z" fill="#C8CDD4"/><path d="M-0.9 1.8 L89.2 53.8 L89.2 49.3 L-0.9 -2.7 Z" fill="#ACB3BD"/><path d="M1.1 -3.9 L91.2 48.1 L89.2 49.3 L-0.9 -2.7 Z" fill="#E4E7EB"/><path d="M3.2 1.8 L-79.0 49.3 L-79.0 44.7 L3.2 -2.7 Z" fill="#C8CDD4"/><path d="M-81.1 48.1 L-79.0 49.3 L-79.0 44.7 L-81.1 43.5 Z" fill="#ACB3BD"/><path d="M1.1 -3.9 L3.2 -2.7 L-79.0 44.7 L-81.1 43.5 Z" fill="#E4E7EB"/><path d="M2.3 9.1 L43.9 33.1 L6.2 54.9 L-35.5 30.9 Z" fill="#1d222a" opacity="0.18"/><path d="M36.0 28.6 L2.3 48.1 L2.3 -120.9 L36.0 -140.4 Z" fill="#EDEFF2"/><path d="M-31.5 28.6 L2.3 48.1 L2.3 -120.9 L-31.5 -140.4 Z" fill="#D3D8DF"/><path d="M2.3 -159.9 L36.0 -140.4 L2.3 -120.9 L-31.5 -140.4 Z" fill="#FFFFFF"/><path d="M33.2 13.6 L5.1 29.8 L5.1 24.6 L33.2 8.4 Z" fill="#C3CAD3"/><path d="M-28.7 13.6 L-0.6 29.8 L-0.6 24.6 L-28.7 8.4 Z" fill="#AEB6C1"/><path d="M-28.7 17.0 L-0.6 33.2 L-0.6 32.3 L-28.7 16.1 Z" fill="#C9CFD7"/><path d="M33.2 0.6 L5.1 16.8 L5.1 11.6 L33.2 -4.6 Z" fill="#C3CAD3"/><path d="M-28.7 0.6 L-0.6 16.8 L-0.6 11.6 L-28.7 -4.6 Z" fill="#AEB6C1"/><path d="M-28.7 4.0 L-0.6 20.2 L-0.6 19.3 L-28.7 3.1 Z" fill="#C9CFD7"/><path d="M33.2 -12.4 L5.1 3.8 L5.1 -1.4 L33.2 -17.6 Z" fill="#C3CAD3"/><path d="M-28.7 -12.4 L-0.6 3.8 L-0.6 -1.4 L-28.7 -17.6 Z" fill="#AEB6C1"/><path d="M-28.7 -9.0 L-0.6 7.2 L-0.6 6.3 L-28.7 -9.9 Z" fill="#C9CFD7"/><path d="M33.2 -25.4 L5.1 -9.2 L5.1 -14.4 L33.2 -30.6 Z" fill="#C3CAD3"/><path d="M-28.7 -25.4 L-0.6 -9.2 L-0.6 -14.4 L-28.7 -30.6 Z" fill="#AEB6C1"/><path d="M-28.7 -22.0 L-0.6 -5.8 L-0.6 -6.7 L-28.7 -22.9 Z" fill="#C9CFD7"/><path d="M33.2 -38.4 L5.1 -22.2 L5.1 -27.4 L33.2 -43.6 Z" fill="#C3CAD3"/><path d="M-28.7 -38.4 L-0.6 -22.2 L-0.6 -27.4 L-28.7 -43.6 Z" fill="#AEB6C1"/><path d="M-28.7 -35.0 L-0.6 -18.8 L-0.6 -19.7 L-28.7 -35.9 Z" fill="#C9CFD7"/><path d="M33.2 -51.4 L5.1 -35.2 L5.1 -40.4 L33.2 -56.6 Z" fill="#C3CAD3"/><path d="M-28.7 -51.4 L-0.6 -35.2 L-0.6 -40.4 L-28.7 -56.6 Z" fill="#AEB6C1"/><path d="M-28.7 -48.0 L-0.6 -31.8 L-0.6 -32.7 L-28.7 -48.9 Z" fill="#C9CFD7"/><path d="M33.2 -64.4 L5.1 -48.2 L5.1 -53.4 L33.2 -69.6 Z" fill="#C3CAD3"/><path d="M-28.7 -64.4 L-0.6 -48.2 L-0.6 -53.4 L-28.7 -69.6 Z" fill="#AEB6C1"/><path d="M-28.7 -61.0 L-0.6 -44.8 L-0.6 -45.7 L-28.7 -61.9 Z" fill="#C9CFD7"/><path d="M33.2 -77.4 L5.1 -61.2 L5.1 -66.4 L33.2 -82.6 Z" fill="#C3CAD3"/><path d="M-28.7 -77.4 L-0.6 -61.2 L-0.6 -66.4 L-28.7 -82.6 Z" fill="#AEB6C1"/><path d="M-28.7 -74.0 L-0.6 -57.8 L-0.6 -58.7 L-28.7 -74.9 Z" fill="#C9CFD7"/><path d="M33.2 -90.4 L5.1 -74.2 L5.1 -79.4 L33.2 -95.6 Z" fill="#C3CAD3"/><path d="M-28.7 -90.4 L-0.6 -74.2 L-0.6 -79.4 L-28.7 -95.6 Z" fill="#AEB6C1"/><path d="M-28.7 -87.0 L-0.6 -70.8 L-0.6 -71.7 L-28.7 -87.9 Z" fill="#C9CFD7"/><path d="M33.2 -103.4 L5.1 -87.2 L5.1 -92.4 L33.2 -108.6 Z" fill="#C3CAD3"/><path d="M-28.7 -103.4 L-0.6 -87.2 L-0.6 -92.4 L-28.7 -108.6 Z" fill="#AEB6C1"/><path d="M-28.7 -100.0 L-0.6 -83.8 L-0.6 -84.7 L-28.7 -100.9 Z" fill="#C9CFD7"/><path d="M33.2 -116.4 L5.1 -100.2 L5.1 -105.4 L33.2 -121.6 Z" fill="#C3CAD3"/><path d="M-28.7 -116.4 L-0.6 -100.2 L-0.6 -105.4 L-28.7 -121.6 Z" fill="#AEB6C1"/><path d="M-28.7 -113.0 L-0.6 -96.8 L-0.6 -97.7 L-28.7 -113.9 Z" fill="#C9CFD7"/><path d="M33.2 -129.4 L5.1 -113.2 L5.1 -118.4 L33.2 -134.6 Z" fill="#C3CAD3"/><path d="M-28.7 -129.4 L-0.6 -113.2 L-0.6 -118.4 L-28.7 -134.6 Z" fill="#AEB6C1"/><path d="M-28.7 -126.0 L-0.6 -109.8 L-0.6 -110.7 L-28.7 -126.9 Z" fill="#C9CFD7"/><path d="M-24.8 -23.1 L-16.9 -18.6 L-16.9 -23.8 L-24.8 -28.3 Z" fill="#FFC72C"/><path d="M18.0 -81.6 L10.1 -77.1 L10.1 -82.3 L18.0 -86.8 Z" fill="#FFC72C"/><path d="M-11.3 -106.3 L-3.4 -101.8 L-3.4 -107.0 L-11.3 -111.5 Z" fill="#FFC72C"/><path d="M32.6 -140.4 L2.3 -122.8 L2.3 -130.0 L32.6 -147.6 Z" fill="#E5AE12"/><path d="M-28.1 -140.4 L2.3 -122.8 L2.3 -130.0 L-28.1 -147.6 Z" fill="#C99600"/><path d="M2.3 -165.1 L32.6 -147.6 L2.3 -130.0 L-28.1 -147.6 Z" fill="#FFC72C"/><path d="M48.4 31.8 L87.8 54.6 L52.4 75.1 L12.9 52.3 Z" fill="#1d222a" opacity="0.18"/><path d="M79.9 50.0 L48.4 68.2 L48.4 -61.8 L79.9 -80.0 Z" fill="#EDEFF2"/><path d="M16.9 50.0 L48.4 68.2 L48.4 -61.8 L16.9 -80.0 Z" fill="#D3D8DF"/><path d="M48.4 -98.2 L79.9 -80.0 L48.4 -61.8 L16.9 -80.0 Z" fill="#FFFFFF"/><path d="M77.1 35.0 L51.2 50.0 L51.2 44.8 L77.1 29.8 Z" fill="#C3CAD3"/><path d="M19.7 35.0 L45.6 50.0 L45.6 44.8 L19.7 29.8 Z" fill="#AEB6C1"/><path d="M19.7 38.4 L45.6 53.4 L45.6 52.5 L19.7 37.5 Z" fill="#C9CFD7"/><path d="M77.1 22.0 L51.2 37.0 L51.2 31.8 L77.1 16.8 Z" fill="#C3CAD3"/><path d="M19.7 22.0 L45.6 37.0 L45.6 31.8 L19.7 16.8 Z" fill="#AEB6C1"/><path d="M19.7 25.4 L45.6 40.4 L45.6 39.5 L19.7 24.5 Z" fill="#C9CFD7"/><path d="M77.1 9.0 L51.2 24.0 L51.2 18.8 L77.1 3.8 Z" fill="#C3CAD3"/><path d="M19.7 9.0 L45.6 24.0 L45.6 18.8 L19.7 3.8 Z" fill="#AEB6C1"/><path d="M19.7 12.4 L45.6 27.4 L45.6 26.5 L19.7 11.5 Z" fill="#C9CFD7"/><path d="M77.1 -4.0 L51.2 11.0 L51.2 5.8 L77.1 -9.2 Z" fill="#C3CAD3"/><path d="M19.7 -4.0 L45.6 11.0 L45.6 5.8 L19.7 -9.2 Z" fill="#AEB6C1"/><path d="M19.7 -0.6 L45.6 14.4 L45.6 13.5 L19.7 -1.5 Z" fill="#C9CFD7"/><path d="M77.1 -17.0 L51.2 -2.0 L51.2 -7.2 L77.1 -22.2 Z" fill="#C3CAD3"/><path d="M19.7 -17.0 L45.6 -2.0 L45.6 -7.2 L19.7 -22.2 Z" fill="#AEB6C1"/><path d="M19.7 -13.6 L45.6 1.4 L45.6 0.5 L19.7 -14.5 Z" fill="#C9CFD7"/><path d="M77.1 -30.0 L51.2 -15.0 L51.2 -20.2 L77.1 -35.2 Z" fill="#C3CAD3"/><path d="M19.7 -30.0 L45.6 -15.0 L45.6 -20.2 L19.7 -35.2 Z" fill="#AEB6C1"/><path d="M19.7 -26.6 L45.6 -11.6 L45.6 -12.5 L19.7 -27.5 Z" fill="#C9CFD7"/><path d="M77.1 -43.0 L51.2 -28.0 L51.2 -33.2 L77.1 -48.2 Z" fill="#C3CAD3"/><path d="M19.7 -43.0 L45.6 -28.0 L45.6 -33.2 L19.7 -48.2 Z" fill="#AEB6C1"/><path d="M19.7 -39.6 L45.6 -24.6 L45.6 -25.5 L19.7 -40.5 Z" fill="#C9CFD7"/><path d="M77.1 -56.0 L51.2 -41.0 L51.2 -46.2 L77.1 -61.2 Z" fill="#C3CAD3"/><path d="M19.7 -56.0 L45.6 -41.0 L45.6 -46.2 L19.7 -61.2 Z" fill="#AEB6C1"/><path d="M19.7 -52.6 L45.6 -37.6 L45.6 -38.5 L19.7 -53.5 Z" fill="#C9CFD7"/><path d="M77.1 -69.0 L51.2 -54.0 L51.2 -59.2 L77.1 -74.2 Z" fill="#C3CAD3"/><path d="M19.7 -69.0 L45.6 -54.0 L45.6 -59.2 L19.7 -74.2 Z" fill="#AEB6C1"/><path d="M19.7 -65.6 L45.6 -50.6 L45.6 -51.5 L19.7 -66.5 Z" fill="#C9CFD7"/><path d="M70.9 12.6 L63.0 17.2 L63.0 12.0 L70.9 7.4 Z" fill="#FFC72C"/><path d="M32.6 -35.5 L40.5 -30.9 L40.5 -36.1 L32.6 -40.7 Z" fill="#FFC72C"/><path d="M66.4 -80.0 L48.4 -69.6 L48.4 -76.1 L66.4 -86.5 Z" fill="#C8CDD4"/><path d="M30.4 -80.0 L48.4 -69.6 L48.4 -76.1 L30.4 -86.5 Z" fill="#ACB3BD"/><path d="M48.4 -96.8 L66.4 -86.5 L48.4 -76.1 L30.4 -86.5 Z" fill="#E4E7EB"/><path d="M-45.0 32.5 L-5.6 55.2 L-38.8 74.4 L-78.2 51.7 Z" fill="#1d222a" opacity="0.18"/><path d="M-13.5 50.7 L-42.8 67.6 L-42.8 -36.4 L-13.5 -53.3 Z" fill="#EDEFF2"/><path d="M-74.3 49.4 L-42.8 67.6 L-42.8 -36.4 L-74.3 -54.6 Z" fill="#D3D8DF"/><path d="M-45.0 -71.5 L-13.5 -53.3 L-42.8 -36.4 L-74.3 -54.6 Z" fill="#FFFFFF"/><path d="M-16.3 35.7 L-40.0 49.3 L-40.0 44.1 L-16.3 30.5 Z" fill="#C3CAD3"/><path d="M-71.5 34.4 L-45.6 49.3 L-45.6 44.1 L-71.5 29.2 Z" fill="#AEB6C1"/><path d="M-71.5 37.8 L-45.6 52.7 L-45.6 51.8 L-71.5 36.9 Z" fill="#C9CFD7"/><path d="M-16.3 22.7 L-40.0 36.3 L-40.0 31.1 L-16.3 17.5 Z" fill="#C3CAD3"/><path d="M-71.5 21.4 L-45.6 36.3 L-45.6 31.1 L-71.5 16.2 Z" fill="#AEB6C1"/><path d="M-71.5 24.8 L-45.6 39.7 L-45.6 38.8 L-71.5 23.9 Z" fill="#C9CFD7"/><path d="M-16.3 9.7 L-40.0 23.3 L-40.0 18.1 L-16.3 4.5 Z" fill="#C3CAD3"/><path d="M-71.5 8.4 L-45.6 23.3 L-45.6 18.1 L-71.5 3.2 Z" fill="#AEB6C1"/><path d="M-71.5 11.8 L-45.6 26.7 L-45.6 25.8 L-71.5 10.9 Z" fill="#C9CFD7"/><path d="M-16.3 -3.3 L-40.0 10.3 L-40.0 5.1 L-16.3 -8.5 Z" fill="#C3CAD3"/><path d="M-71.5 -4.6 L-45.6 10.3 L-45.6 5.1 L-71.5 -9.8 Z" fill="#AEB6C1"/><path d="M-71.5 -1.2 L-45.6 13.7 L-45.6 12.8 L-71.5 -2.1 Z" fill="#C9CFD7"/><path d="M-16.3 -16.3 L-40.0 -2.7 L-40.0 -7.9 L-16.3 -21.5 Z" fill="#C3CAD3"/><path d="M-71.5 -17.6 L-45.6 -2.7 L-45.6 -7.9 L-71.5 -22.8 Z" fill="#AEB6C1"/><path d="M-71.5 -14.2 L-45.6 0.7 L-45.6 -0.2 L-71.5 -15.1 Z" fill="#C9CFD7"/><path d="M-16.3 -29.3 L-40.0 -15.7 L-40.0 -20.9 L-16.3 -34.5 Z" fill="#C3CAD3"/><path d="M-71.5 -30.6 L-45.6 -15.7 L-45.6 -20.9 L-71.5 -35.8 Z" fill="#AEB6C1"/><path d="M-71.5 -27.2 L-45.6 -12.3 L-45.6 -13.2 L-71.5 -28.1 Z" fill="#C9CFD7"/><path d="M-16.3 -42.3 L-40.0 -28.7 L-40.0 -33.9 L-16.3 -47.5 Z" fill="#C3CAD3"/><path d="M-71.5 -43.6 L-45.6 -28.7 L-45.6 -33.9 L-71.5 -48.8 Z" fill="#AEB6C1"/><path d="M-71.5 -40.2 L-45.6 -25.3 L-45.6 -26.2 L-71.5 -41.1 Z" fill="#C9CFD7"/><path d="M-63.0 26.3 L-55.2 30.8 L-55.2 25.6 L-63.0 21.1 Z" fill="#FFC72C"/><path d="M-27.0 -10.1 L-34.9 -5.6 L-34.9 -10.8 L-27.0 -15.3 Z" fill="#FFC72C"/><path d="M-27.0 -53.3 L-42.8 -44.2 L-42.8 -50.7 L-27.0 -59.8 Z" fill="#C8CDD4"/><path d="M-60.8 -54.6 L-42.8 -44.2 L-42.8 -50.7 L-60.8 -61.1 Z" fill="#ACB3BD"/><path d="M-45.0 -70.2 L-27.0 -59.8 L-42.8 -50.7 L-60.8 -61.1 Z" fill="#E4E7EB"/><ellipse cx="-47.3" cy="55.9" rx="8.8" ry="4.4" fill="#1d222a" opacity=".15"/><path d="M-48.2 55.4 L-46.4 56.4 L-46.4 40.8 L-48.2 39.8 Z" fill="#8A929D"/><circle cx="-47.3" cy="31.5" r="9.8" fill="#C4CEC8"/><circle cx="-50.2" cy="28.6" r="5.4" fill="#DCE3DE"/><ellipse cx="83.3" cy="63.7" rx="8.8" ry="4.4" fill="#1d222a" opacity=".15"/><path d="M82.4 63.2 L84.2 64.2 L84.2 48.6 L82.4 47.6 Z" fill="#8A929D"/><circle cx="83.3" cy="39.3" r="9.8" fill="#C4CEC8"/><circle cx="80.4" cy="36.4" r="5.4" fill="#DCE3DE"/><ellipse cx="-4.5" cy="72.8" rx="8.8" ry="4.4" fill="#1d222a" opacity=".15"/><path d="M-5.4 72.3 L-3.6 73.3 L-3.6 57.7 L-5.4 56.7 Z" fill="#8A929D"/><circle cx="-4.5" cy="48.4" r="9.8" fill="#C4CEC8"/><circle cx="-7.4" cy="45.5" r="5.4" fill="#DCE3DE"/><ellipse cx="-132.8" cy="84.5" rx="7.6" ry="3.8" fill="#1d222a" opacity=".15"/><path d="M-133.7 84.0 L-131.9 85.0 L-131.9 72.0 L-133.7 71.0 Z" fill="#8A929D"/><circle cx="-132.8" cy="63.9" r="8.5" fill="#C4CEC8"/><circle cx="-135.4" cy="61.4" r="4.6" fill="#DCE3DE"/><ellipse cx="45.0" cy="88.4" rx="8.8" ry="4.4" fill="#1d222a" opacity=".15"/><path d="M44.1 87.9 L45.9 88.9 L45.9 73.3 L44.1 72.3 Z" fill="#8A929D"/><circle cx="45.0" cy="64.0" r="9.8" fill="#C4CEC8"/><circle cx="42.1" cy="61.1" r="5.4" fill="#DCE3DE"/><path d="M91.2 52.6 L9.0 100.1 L9.0 95.5 L91.2 48.1 Z" fill="#C8CDD4"/><path d="M7.0 98.9 L9.0 100.1 L9.0 95.5 L7.0 94.4 Z" fill="#ACB3BD"/><path d="M89.2 46.9 L91.2 48.1 L9.0 95.5 L7.0 94.4 Z" fill="#E4E7EB"/><path d="M-41.2 68.8 L-43.2 69.9 L-43.2 65.4 L-41.2 64.2 Z" fill="#C8CDD4"/><path d="M-81.1 48.1 L-43.2 69.9 L-43.2 65.4 L-81.1 43.5 Z" fill="#ACB3BD"/><path d="M-79.0 42.4 L-41.2 64.2 L-43.2 65.4 L-81.1 43.5 Z" fill="#E4E7EB"/><path d="M11.0 98.9 L9.0 100.1 L9.0 95.5 L11.0 94.4 Z" fill="#C8CDD4"/><path d="M-28.8 78.3 L9.0 100.1 L9.0 95.5 L-28.8 73.7 Z" fill="#ACB3BD"/><path d="M-26.8 72.5 L11.0 94.4 L9.0 95.5 L-28.8 73.7 Z" fill="#E4E7EB"/><path d="M-37.8 69.2 L-41.2 71.1 L-41.2 60.7 L-37.8 58.8 Z" fill="#E5AE12"/><path d="M-44.6 69.2 L-41.2 71.1 L-41.2 60.7 L-44.6 58.8 Z" fill="#C99600"/><path d="M-41.2 56.8 L-37.8 58.8 L-41.2 60.7 L-44.6 58.8 Z" fill="#FFC72C"/><path d="M-24.1 77.1 L-27.5 79.0 L-27.5 68.6 L-24.1 66.7 Z" fill="#E5AE12"/><path d="M-30.8 77.1 L-27.5 79.0 L-27.5 68.6 L-30.8 66.7 Z" fill="#C99600"/><path d="M-27.5 64.7 L-24.1 66.7 L-27.5 68.6 L-30.8 66.7 Z" fill="#FFC72C"/><path d="M-96.8 84.5 L-28.1 124.2 L-79.4 153.7 L-148.0 114.1 Z" fill="#1d222a" opacity="0.18"/><path d="M-36.0 119.6 L-83.3 146.9 L-83.3 117.0 L-36.0 89.7 Z" fill="#EDEFF2"/><path d="M-144.1 111.8 L-83.3 146.9 L-83.3 117.0 L-144.1 81.9 Z" fill="#D3D8DF"/><path d="M-96.8 54.6 L-36.0 89.7 L-83.3 117.0 L-144.1 81.9 Z" fill="#FFFFFF"/><path d="M-138.5 112.5 L-108.1 130.0 L-108.1 106.6 L-138.5 89.0 Z" fill="#3A414B"/><path d="M-101.3 136.5 L-93.4 141.0 L-93.4 116.3 L-101.3 111.8 Z" fill="#FFC72C"/><path d="M-42.8 117.0 L-65.3 130.0 L-65.3 111.8 L-42.8 98.8 Z" fill="#4A525E"/><path d="M-39.4 85.2 L-77.7 107.2 L-77.7 81.2 L-39.4 59.2 Z" fill="#EDEFF2"/><path d="M-122.7 81.2 L-77.7 107.2 L-77.7 81.2 L-122.7 55.3 Z" fill="#D3D8DF"/><path d="M-84.4 33.2 L-39.4 59.2 L-77.7 81.2 L-122.7 55.3 Z" fill="#FFFFFF"/><path d="M-118.2 81.2 L-82.2 102.1 L-82.2 82.6 L-118.2 61.8 Z" fill="#3A414B"/><path d="M-45.0 84.5 L-64.2 95.5 L-64.2 78.7 L-45.0 67.6 Z" fill="#4A525E"/><path d="M-31.5 59.8 L-77.7 86.4 L-77.7 83.6 L-31.5 56.9 Z" fill="#C8CDD4"/><path d="M-130.6 55.9 L-77.7 86.4 L-77.7 83.6 L-130.6 53.0 Z" fill="#ACB3BD"/><path d="M-84.4 26.4 L-31.5 56.9 L-77.7 83.6 L-130.6 53.0 Z" fill="#F7F8FA"/><path d="M-130.6 55.9 L-77.7 86.4 L-77.7 85.4 L-130.6 54.9 Z" fill="#FFC72C"/><path d="M-25.9 132.0 L-59.7 151.5 L-59.7 149.9 L-25.9 130.4 Z" fill="#9FC8D8"/><path d="M-75.4 142.4 L-59.7 151.5 L-59.7 149.9 L-75.4 140.8 Z" fill="#8DB7C8"/><path d="M-41.7 121.3 L-25.9 130.4 L-59.7 149.9 L-75.4 140.8 Z" fill="#BFE3F0"/><path d="M99.1 75.4 L149.7 104.6 L94.0 136.8 L43.3 107.6 Z" fill="#1d222a" opacity="0.18"/><path d="M141.9 100.1 L90.1 130.0 L90.1 49.4 L141.9 19.5 Z" fill="#C8CDD4"/><path d="M47.3 105.3 L90.1 130.0 L90.1 49.4 L47.3 24.7 Z" fill="#ACB3BD"/><path d="M99.1 -5.2 L141.9 19.5 L90.1 49.4 L47.3 24.7 Z" fill="#E4E7EB"/><path d="M138.5 87.8 L93.4 113.7 L93.4 106.6 L138.5 80.6 Z" fill="#3E4651"/><path d="M50.7 93.0 L86.7 113.7 L86.7 106.6 L50.7 85.8 Z" fill="#343B45"/><path d="M138.5 72.2 L93.4 98.1 L93.4 91.0 L138.5 65.0 Z" fill="#3E4651"/><path d="M50.7 77.3 L86.7 98.1 L86.7 91.0 L50.7 70.2 Z" fill="#343B45"/><path d="M138.5 56.6 L93.4 82.5 L93.4 75.4 L138.5 49.4 Z" fill="#3E4651"/><path d="M50.7 61.8 L86.7 82.5 L86.7 75.4 L50.7 54.6 Z" fill="#343B45"/><path d="M138.5 40.9 L93.4 66.9 L93.4 59.8 L138.5 33.8 Z" fill="#3E4651"/><path d="M50.7 46.1 L86.7 66.9 L86.7 59.8 L50.7 39.0 Z" fill="#343B45"/><path d="M47.3 34.4 L90.1 59.1 L90.1 54.6 L47.3 29.9 Z" fill="#FFC72C"/><path d="M141.9 29.2 L90.1 59.1 L90.1 54.6 L141.9 24.7 Z" fill="#E5AE12"/><path d="M63.5 114.7 L73.8 120.6 L73.8 107.6 L63.5 101.7 Z" fill="#2A2F37"/><path d="M172.3 106.0 L218.4 132.6 L176.2 157.0 L130.0 130.3 Z" fill="#1d222a" opacity="0.18"/><path d="M210.5 128.0 L172.3 150.1 L172.3 -44.9 L210.5 -67.0 Z" fill="#3A414B"/><path d="M134.0 128.0 L172.3 150.1 L172.3 -44.9 L134.0 -67.0 Z" fill="#2A2F37"/><path d="M172.3 -89.0 L210.5 -67.0 L172.3 -44.9 L134.0 -67.0 Z" fill="#4C5460"/><path d="M210.5 117.6 L172.3 139.7 L172.3 139.1 L210.5 117.0 Z" fill="#5B6573"/><path d="M134.0 117.6 L172.3 139.7 L172.3 139.1 L134.0 117.0 Z" fill="#4A525E"/><path d="M210.5 107.2 L172.3 129.3 L172.3 128.7 L210.5 106.6 Z" fill="#5B6573"/><path d="M134.0 107.2 L172.3 129.3 L172.3 128.7 L134.0 106.6 Z" fill="#4A525E"/><path d="M210.5 96.8 L172.3 118.9 L172.3 118.3 L210.5 96.2 Z" fill="#5B6573"/><path d="M134.0 96.8 L172.3 118.9 L172.3 118.3 L134.0 96.2 Z" fill="#4A525E"/><path d="M210.5 86.4 L172.3 108.5 L172.3 107.9 L210.5 85.8 Z" fill="#5B6573"/><path d="M134.0 86.4 L172.3 108.5 L172.3 107.9 L134.0 85.8 Z" fill="#4A525E"/><path d="M210.5 76.0 L172.3 98.1 L172.3 97.5 L210.5 75.4 Z" fill="#5B6573"/><path d="M134.0 76.0 L172.3 98.1 L172.3 97.5 L134.0 75.4 Z" fill="#4A525E"/><path d="M210.5 65.6 L172.3 87.7 L172.3 87.1 L210.5 65.0 Z" fill="#5B6573"/><path d="M134.0 65.6 L172.3 87.7 L172.3 87.1 L134.0 65.0 Z" fill="#4A525E"/><path d="M210.5 55.2 L172.3 77.3 L172.3 76.7 L210.5 54.6 Z" fill="#5B6573"/><path d="M134.0 55.2 L172.3 77.3 L172.3 76.7 L134.0 54.6 Z" fill="#4A525E"/><path d="M210.5 44.8 L172.3 66.9 L172.3 66.3 L210.5 44.2 Z" fill="#5B6573"/><path d="M134.0 44.8 L172.3 66.9 L172.3 66.3 L134.0 44.2 Z" fill="#4A525E"/><path d="M210.5 34.4 L172.3 56.5 L172.3 55.9 L210.5 33.8 Z" fill="#5B6573"/><path d="M134.0 34.4 L172.3 56.5 L172.3 55.9 L134.0 33.8 Z" fill="#4A525E"/><path d="M210.5 24.0 L172.3 46.1 L172.3 45.5 L210.5 23.4 Z" fill="#5B6573"/><path d="M134.0 24.0 L172.3 46.1 L172.3 45.5 L134.0 23.4 Z" fill="#4A525E"/><path d="M210.5 13.6 L172.3 35.7 L172.3 35.1 L210.5 13.0 Z" fill="#5B6573"/><path d="M134.0 13.6 L172.3 35.7 L172.3 35.1 L134.0 13.0 Z" fill="#4A525E"/><path d="M210.5 3.2 L172.3 25.3 L172.3 24.7 L210.5 2.6 Z" fill="#5B6573"/><path d="M134.0 3.2 L172.3 25.3 L172.3 24.7 L134.0 2.6 Z" fill="#4A525E"/><path d="M210.5 -7.2 L172.3 14.9 L172.3 14.3 L210.5 -7.8 Z" fill="#5B6573"/><path d="M134.0 -7.2 L172.3 14.9 L172.3 14.3 L134.0 -7.8 Z" fill="#4A525E"/><path d="M210.5 -17.6 L172.3 4.5 L172.3 3.9 L210.5 -18.2 Z" fill="#5B6573"/><path d="M134.0 -17.6 L172.3 4.5 L172.3 3.9 L134.0 -18.2 Z" fill="#4A525E"/><path d="M210.5 -28.0 L172.3 -5.9 L172.3 -6.5 L210.5 -28.6 Z" fill="#5B6573"/><path d="M134.0 -28.0 L172.3 -5.9 L172.3 -6.5 L134.0 -28.6 Z" fill="#4A525E"/><path d="M210.5 -38.4 L172.3 -16.3 L172.3 -16.9 L210.5 -39.0 Z" fill="#5B6573"/><path d="M134.0 -38.4 L172.3 -16.3 L172.3 -16.9 L134.0 -39.0 Z" fill="#4A525E"/><path d="M210.5 -48.8 L172.3 -26.7 L172.3 -27.3 L210.5 -49.4 Z" fill="#5B6573"/><path d="M134.0 -48.8 L172.3 -26.7 L172.3 -27.3 L134.0 -49.4 Z" fill="#4A525E"/><path d="M201.0 133.6 L200.4 133.9 L200.4 -61.1 L201.0 -61.4 Z" fill="#56606D"/><path d="M191.4 139.1 L190.8 139.4 L190.8 -55.6 L191.4 -55.9 Z" fill="#56606D"/><path d="M181.8 144.6 L181.3 144.9 L181.3 -50.1 L181.8 -50.4 Z" fill="#56606D"/><path d="M143.5 133.6 L144.1 133.9 L144.1 -61.1 L143.5 -61.4 Z" fill="#454D58"/><path d="M153.1 139.1 L153.7 139.4 L153.7 -55.6 L153.1 -55.9 Z" fill="#454D58"/><path d="M162.7 144.6 L163.2 144.9 L163.2 -50.1 L162.7 -50.4 Z" fill="#454D58"/><path d="M134.0 128.0 L172.3 150.1 L172.3 134.5 L134.0 112.4 Z" fill="#1F2329"/><path d="M210.5 128.0 L172.3 150.1 L172.3 134.5 L210.5 112.4 Z" fill="#2A2F37"/><path d="M203.8 -66.9 L172.3 -48.8 L172.3 -60.5 L203.8 -78.7 Z" fill="#3A414B"/><path d="M140.7 -66.9 L172.3 -48.8 L172.3 -60.5 L140.7 -78.7 Z" fill="#2A2F37"/><path d="M172.3 -96.9 L203.8 -78.7 L172.3 -60.5 L140.7 -78.7 Z" fill="#4C5460"/><path d="M140.7 -70.8 L172.3 -52.7 L172.3 -55.9 L140.7 -74.1 Z" fill="#FFC72C"/><path d="M203.8 -70.8 L172.3 -52.7 L172.3 -55.9 L203.8 -74.1 Z" fill="#E5AE12"/><ellipse cx="87.8" cy="133.9" rx="8.8" ry="4.4" fill="#1d222a" opacity=".15"/><path d="M86.9 133.4 L88.7 134.4 L88.7 118.8 L86.9 117.8 Z" fill="#8A929D"/><circle cx="87.8" cy="109.5" r="9.8" fill="#C4CEC8"/><circle cx="84.9" cy="106.6" r="5.4" fill="#DCE3DE"/><ellipse cx="209.4" cy="154.7" rx="8.8" ry="4.4" fill="#1d222a" opacity=".15"/><path d="M208.5 154.2 L210.3 155.2 L210.3 139.6 L208.5 138.6 Z" fill="#8A929D"/><circle cx="209.4" cy="130.3" r="9.8" fill="#C4CEC8"/><circle cx="206.5" cy="127.4" r="5.4" fill="#DCE3DE"/><ellipse cx="-69.8" cy="159.9" rx="7.6" ry="3.8" fill="#1d222a" opacity=".15"/><path d="M-70.7 159.4 L-68.9 160.4 L-68.9 147.4 L-70.7 146.4 Z" fill="#8A929D"/><circle cx="-69.8" cy="139.3" r="8.5" fill="#C4CEC8"/><circle cx="-72.3" cy="136.8" r="4.6" fill="#DCE3DE"/><path d="M-11.3 141.7 L34.9 168.3 L-2.8 190.1 L-49.0 163.5 Z" fill="#1d222a" opacity="0.18"/><path d="M27.0 163.8 L-6.8 183.3 L-6.8 153.4 L27.0 133.9 Z" fill="#EDEFF2"/><path d="M-45.0 161.2 L-6.8 183.3 L-6.8 153.4 L-45.0 131.3 Z" fill="#D3D8DF"/><path d="M-11.3 111.8 L27.0 133.9 L-6.8 153.4 L-45.0 131.3 Z" fill="#FFFFFF"/><path d="M-29.7 170.0 L-21.3 174.9 L-21.3 154.1 L-29.7 149.2 Z" fill="#FFC72C"/><path d="M-40.5 153.4 L-32.6 157.9 L-32.6 146.2 L-40.5 141.7 Z" fill="#4A525E"/><path d="M-18.0 166.4 L-11.3 170.3 L-11.3 158.6 L-18.0 154.7 Z" fill="#4A525E"/><path d="M18.0 158.6 L2.3 167.7 L2.3 156.0 L18.0 146.9 Z" fill="#4A525E"/><path d="M-11.3 110.2 L9.2 105.2 L-27.2 126.2 L-47.7 131.3 Z" fill="#2A2F37"/><path d="M-45.0 131.3 L-6.8 153.4 L-25.9 125.5 Z" fill="#D6DAE0"/><path d="M9.2 105.2 L-27.2 126.2 L-6.8 155.0 L29.7 133.9 Z" fill="#454D58"/><path d="M-27.2 126.2 L-6.8 155.0 L-6.8 157.3 L-27.2 128.6 Z" fill="#1F2329"/><path d="M-29.8 135.5 L-22.0 140.1 L-22.0 133.6 L-29.8 129.0 Z" fill="#4A525E"/><path d="M17.4 127.1 L12.9 129.7 L12.9 115.4 L17.4 112.8 Z" fill="#C8CDD4"/><path d="M8.4 127.1 L12.9 129.7 L12.9 115.4 L8.4 112.8 Z" fill="#ACB3BD"/><path d="M12.9 110.2 L17.4 112.8 L12.9 115.4 L8.4 112.8 Z" fill="#E4E7EB"/><ellipse cx="159.9" cy="165.1" rx="8.8" ry="4.4" fill="#1d222a" opacity=".15"/><path d="M159.0 164.6 L160.8 165.6 L160.8 150.0 L159.0 149.0 Z" fill="#8A929D"/><circle cx="159.9" cy="140.7" r="9.8" fill="#C4CEC8"/><circle cx="156.9" cy="137.8" r="5.4" fill="#DCE3DE"/><path d="M51.8 172.5 L112.6 207.6 L68.7 233.0 L7.9 197.9 Z" fill="#DDE3DA"/><path d="M67.0 181.2 L67.5 181.5 L23.6 206.8 L23.1 206.5 Z" fill="#CBD3C7"/><path d="M82.2 189.9 L82.7 190.3 L38.8 215.6 L38.3 215.3 Z" fill="#CBD3C7"/><path d="M97.4 198.7 L97.9 199.0 L54.0 224.4 L53.5 224.1 Z" fill="#CBD3C7"/><path d="M54.7 172.9 L51.8 174.6 L51.8 164.8 L54.7 163.1 Z" fill="#E5AE12"/><path d="M48.9 172.9 L51.8 174.6 L51.8 164.8 L48.9 163.1 Z" fill="#C99600"/><path d="M51.8 161.5 L54.7 163.1 L51.8 164.8 L48.9 163.1 Z" fill="#FFC72C"/><path d="M115.5 208.0 L112.6 209.7 L112.6 199.9 L115.5 198.2 Z" fill="#E5AE12"/><path d="M109.7 208.0 L112.6 209.7 L112.6 199.9 L109.7 198.2 Z" fill="#C99600"/><path d="M112.6 196.6 L115.5 198.2 L112.6 199.9 L109.7 198.2 Z" fill="#FFC72C"/><path d="M71.6 233.4 L68.7 235.0 L68.7 225.3 L71.6 223.6 Z" fill="#E5AE12"/><path d="M65.7 233.3 L68.7 235.0 L68.7 225.3 L65.7 223.6 Z" fill="#C99600"/><path d="M68.7 221.9 L71.6 223.6 L68.7 225.3 L65.7 223.6 Z" fill="#FFC72C"/><path d="M10.8 198.2 L7.9 199.9 L7.9 190.2 L10.8 188.5 Z" fill="#E5AE12"/><path d="M5.0 198.2 L7.9 199.9 L7.9 190.2 L5.0 188.5 Z" fill="#C99600"/><path d="M7.9 186.8 L10.8 188.5 L7.9 190.2 L5.0 188.5 Z" fill="#FFC72C"/><ellipse cx="-9.0" cy="195.0" rx="7.6" ry="3.8" fill="#1d222a" opacity=".15"/><path d="M-9.9 194.5 L-8.1 195.5 L-8.1 182.5 L-9.9 181.5 Z" fill="#8A929D"/><circle cx="-9.0" cy="174.4" r="8.5" fill="#C4CEC8"/><circle cx="-11.5" cy="171.9" r="4.6" fill="#DCE3DE"/></svg>'

ICON_BUY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>'
ICON_SELL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/></svg>'

def build_buysell():
    types = ['Flat', 'Villa', 'Plot', 'Commercial']
    you = lambda p: ('<div class="sec">Your details</div>'
                     + _inp(p + '_name', 'Name', 'Your name', extra='autocomplete="name"')
                     + _inp(p + '_phone', 'Mobile number', 'Your mobile number', 'tel', extra='inputmode="tel" autocomplete="tel"'))
    buy = ('<form class="xf" id="fbuy" novalidate data-kind="Buyer">' + you('b')
           + '<div class="sec">What you\'re looking for</div>'
           + _inp('b_project', 'Preferred project', 'e.g. My Home Apas')
           + _inp('b_area', 'Preferred area', 'e.g. Kokapet')
           + _chips('b_type', 'Property type', types)
           + _chips('b_budget', 'Budget', ['Under ₹1 Cr', '₹1 – 1.5 Cr', '₹1.5 – 2.5 Cr', '₹2.5 – 4 Cr', '₹4 – 6 Cr', 'Above ₹6 Cr'])
           + _chips('b_poss', 'Possession', ['0–3 months', '3 months – 1 year', '1–3 years', '3+ years'])
           + '<p class="err" role="alert"></p><button class="btn b-y" type="submit">Submit</button>'
           + '<a class="bswa" href="#" target="_blank" rel="noopener" data-bswa="buy"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5.1 5.1 0 0 0 1 2.7 11.6 11.6 0 0 0 4.5 3.9c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>Chat on WhatsApp</a></form>')
    sell = ('<form class="xf" id="fsell" novalidate data-kind="Seller">' + you('s')
            + '<div class="sec">Your property</div>'
            + _inp('s_prop', 'Property name', 'Project or community name', full=True)
            + _chips('s_type', 'Property type', types)
            + '<div class="unit"><label for="s_size">Size</label><input id="s_size" name="s_size" type="text" inputmode="numeric" placeholder="e.g. 1850"><b>sq ft</b></div>'
            + '<div class="unit pre"><label for="s_price">Expected price</label><input id="s_price" name="s_price" type="text" placeholder="e.g. 1.6 Cr"><b>₹</b></div>'
            + '<p class="err" role="alert"></p><button class="btn b-y" type="submit">Submit</button>'
            + '<a class="bswa" href="#" target="_blank" rel="noopener" data-bswa="sell"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5.1 5.1 0 0 0 1 2.7 11.6 11.6 0 0 0 4.5 3.9c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>Chat on WhatsApp</a></form>')
    ok = lambda k: f'<div class="xok" id="ok{k}" hidden><div class="okic">{TICK_SVG}</div><h2>Request received!</h2><p>We\'ve got your details and will get in touch soon.</p></div>'
    pt = lambda ic, s: f'<li><span>{ic}</span>{s}</li>'
    ICP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg>'
    body = f'''<section class="phead bsh">
<div class="wrap bswrap">
<div class="bsmain">
<span class="badge2"><i></i>Buy &amp; Sell</span>
<h1>Buy or sell property in Hyderabad</h1>
<p class="lead">Looking for the right home, or the right buyer for yours? Tell us what you need and we'll get back to you.</p>
<ul class="bspts">{pt(ICP, 'Flats, villas, plots and commercial')}{pt(ICP, 'All across Hyderabad')}{pt(ICP, 'Quick call back')}</ul>
<div class="seg big" role="tablist" aria-label="Buy or sell"><button type="button" role="tab" aria-selected="true" data-tab="buy">{ICON_BUY}I want to buy</button><button type="button" role="tab" aria-selected="false" data-tab="sell">{ICON_SELL}I want to sell</button></div>
<div class="xcard" id="pbuy">{buy}{ok('buy')}</div>
<div class="xcard" id="psell" hidden>{sell}{ok('sell')}</div>
</div>
<div class="bsside">{BS_ART}</div>
</div>
</section>
'''
    js = '''<script>
{
const EP = ''' + FORM_ENDPOINT_JS + ''';
const tabs = document.querySelectorAll('[data-tab]');
const show = t => { tabs.forEach(b => b.setAttribute('aria-selected', b.dataset.tab === t)); document.getElementById('pbuy').hidden = t !== 'buy'; document.getElementById('psell').hidden = t !== 'sell'; };
tabs.forEach(b => b.addEventListener('click', () => { show(b.dataset.tab); try { history.replaceState(null, '', '#' + b.dataset.tab); } catch (e) {} }));
if (location.hash === '#sell') show('sell');
const LABELS = { b_name: 'Name', b_phone: 'Mobile', b_project: 'Preferred project', b_area: 'Preferred area', b_type: 'Property type', b_budget: 'Budget', b_poss: 'Possession',
  s_name: 'Name', s_phone: 'Mobile', s_prop: 'Property name', s_type: 'Property type', s_size: 'Size (sq ft)', s_price: 'Expected price (Rs)' };
document.querySelectorAll('form.xf').forEach(f => f.addEventListener('submit', async e => {
  e.preventDefault();
  const kind = f.dataset.kind, err = f.querySelector('.err'), btn = f.querySelector('button[type=submit]');
  const tel = f.querySelector('input[type=tel]'), phone = tel.value.replace(/[^\\d+]/g, '');
  if (phone.replace(/\\D/g, '').length < 10) { err.textContent = 'Enter a valid mobile number.'; tel.focus(); return; }
  err.textContent = ''; btn.disabled = true; btn.textContent = 'Sending…';
  const data = { _subject: 'New ' + kind.toLowerCase() + ' lead', _template: 'table', _captcha: 'false', type: kind };
  const fd = new FormData(f);
  Object.keys(LABELS).filter(k => k[0] === (kind === 'Buyer' ? 'b' : 's')).forEach(k => { data[LABELS[k]] = String(fd.get(k) || '').trim() || '(not given)'; });
  data.Mobile = phone; data.page = location.href; data.time = new Date().toLocaleString('en-IN', { timeZone: 'Asia/Kolkata' });
  try {
    const send = fetch(EP, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(data) })
      .then(async r => { const x = await r.json().catch(() => ({})); if (!r.ok || String(x.success) === 'false') throw new Error('send'); return 'ok'; });
    const res = await Promise.race([send, new Promise(ok => setTimeout(() => ok('slow'), 1000))]);
    if (res === 'slow') send.catch(() => {});
    const k = f.id === 'fbuy' ? 'buy' : 'sell';
    f.hidden = true; document.getElementById('ok' + k).hidden = false; f.reset();
    if (typeof track === 'function') track('generate_lead', { method: kind.toLowerCase() + '_form' });
  } catch (x) { err.textContent = "Couldn't send. Please try again or WhatsApp us."; }
  finally { btn.disabled = false; btn.textContent = 'Submit'; }
}));
const WAMSG = { buy: "Hi Flying Frames, I'm looking to buy a property in Hyderabad.", sell: "Hi Flying Frames, I'd like to sell my property in Hyderabad." };
document.querySelectorAll('[data-bswa]').forEach(a => {
  const f = a.closest('form'), k = a.dataset.bswa;
  const upd = () => {
    const fd = new FormData(f), lines = [];
    Object.keys(LABELS).filter(n => n[0] === k[0] && !/_(name|phone)$/.test(n)).forEach(n => { const v = String(fd.get(n) || '').trim(); if (v) lines.push(LABELS[n].replace(' (Rs)', '') + ': ' + v); });
    a.href = window.ffWa ? window.ffWa(WAMSG[k] + (lines.length ? '\\n\\n' + lines.join('\\n') : '')) : '#';
  };
  upd(); f.addEventListener('input', upd); f.addEventListener('change', upd);
  a.addEventListener('click', () => { upd(); if (typeof track === 'function') track('whatsapp_click', { service: k + '_form' }); });
});
document.querySelectorAll('[data-again]').forEach(b => b.addEventListener('click', () => { const k = b.dataset.again; document.getElementById('ok' + k).hidden = true; document.getElementById('f' + k).hidden = false; }));
}
</script>'''
    page = head('Buy or sell property | Flying Frames', 'Share your property requirement to buy or sell in Hyderabad and Flying Frames will get in touch.', EXTRA_CSS + BS_CSS)
    page += header('Buy & Sell') + body + footer(js)
    (ROOT / 'buy-sell.html').write_text(page)

def build_polls():
    import json
    live = [p for p in POLLS if p['status'] == 'ongoing']
    past = [p for p in POLLS if p['status'] == 'past']
    live_html = ''.join(f'<article class="pcard" data-poll="{esc(p["id"])}"><h3>{esc(p["q"])}</h3><div class="popts">' + ''.join(f'<button type="button" class="popt" data-i="{n}"><span>{esc(o)}</span></button>' for n, o in enumerate(p['options'])) + '</div><p class="pmeta">Tap an option to vote.</p></article>' for p in live) or '<div class="pempty">No active polls right now. Check back soon.</div>'
    past_html = ''.join(f'<button type="button" class="prow" data-open="{esc(p["id"])}"><span>{esc(p["q"])}</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg></button>' for p in past) or '<div class="pempty">Results of closed polls will appear here.</div>'
    body = f"""<section class="phead" style="padding-block:clamp(32px,5vw,64px)">
<div class="wrap xwrap">
<h1>Polls</h1>
<p class="lead">Vote on what's happening in Hyderabad real estate.</p>
<div class="seg" role="tablist" aria-label="Polls"><button type="button" role="tab" aria-selected="true" data-ptab="active">Active</button><button type="button" role="tab" aria-selected="false" data-ptab="past">Past</button></div>
</div>
</section>
<section class="band" style="padding-top:clamp(24px,3vw,40px)">
<div class="wrap xwrap">
<div id="pactive"><div class="plist">{live_html}</div></div>
<div id="ppast" hidden><div class="plist" id="plistpast">{past_html}</div>
<div id="presult" hidden><button type="button" class="pback" id="pback"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg>All past polls</button><article class="pcard"><span class="ptag done">Final results</span><h3 id="prq"></h3><div class="popts" id="pro"></div><p class="pmeta" id="prm"></p></article></div>
</div>
</div>
</section>
<div class="pthanks" id="pthanks" hidden><div class="pth"><div class="okic">{TICK_SVG}</div><h2>Thanks for voting!</h2><p>Results will be shared once the poll closes.</p></div></div>
"""
    data = {p['id']: {'q': p['q'], 'options': p['options'], 'status': p['status']} for p in POLLS}
    (ROOT / 'api').mkdir(exist_ok=True)
    (ROOT / 'api' / 'polls.json').write_text(json.dumps(data, ensure_ascii=False))
    js = """<script>
{
const POLLS = """ + json.dumps(data, ensure_ascii=False) + """;
const API = '/api/poll.php';
const voted = id => { try { return localStorage.getItem('ffpoll:' + id); } catch (e) { return null; } };
const tabs = document.querySelectorAll('[data-ptab]');
function showTab(t) {
  tabs.forEach(b => b.setAttribute('aria-selected', b.dataset.ptab === t));
  document.getElementById('pactive').hidden = t !== 'active'; document.getElementById('ppast').hidden = t !== 'past';
  try { history.replaceState(null, '', t === 'past' ? '#past' : location.pathname); } catch (e) {}
}
tabs.forEach(b => b.addEventListener('click', () => { showTab(b.dataset.ptab); closeResult(); }));
// Active: mark polls already voted from this browser
function markVoted(card) {
  const box = card.querySelector('.popts'); box.innerHTML = '<div class="pdone">✓ You voted: ' + POLLS[card.dataset.poll].options[+voted(card.dataset.poll)].replace(/</g, '&lt;') + '</div>';
  card.querySelector('.pmeta').textContent = 'Results will be shared once the poll closes.';
}
document.querySelectorAll('#pactive [data-poll]').forEach(card => {
  if (voted(card.dataset.poll) !== null) markVoted(card);
  card.addEventListener('click', async e => {
    const b = e.target.closest('button.popt'); if (!b) return;
    const id = card.dataset.poll, i = +b.dataset.i;
    card.querySelectorAll('button.popt').forEach(x => x.disabled = true); b.classList.add('mine');
    let ok = false;
    try { const r = await fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ poll: id, option: i }) }); ok = r.ok || r.status === 429; } catch (x) {}
    if (!ok) { card.querySelector('.pmeta').textContent = "Couldn't record your vote. Please try again."; card.querySelectorAll('button.popt').forEach(x => x.disabled = false); b.classList.remove('mine'); return; }
    try { localStorage.setItem('ffpoll:' + id, String(i)); } catch (x) {}
    if (typeof track === 'function') track('poll_vote', { poll: id, option: POLLS[id].options[i] });
    const th = document.getElementById('pthanks'); th.hidden = false;
    setTimeout(() => { th.hidden = true; markVoted(card); document.getElementById('pactive').scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 1800);
  });
});
// Past: list of titles, tap to open final results
let results = null;
const getResults = () => results || (results = fetch(API, { cache: 'no-store' }).then(r => r.json()).catch(() => ({}))); 
function closeResult() { document.getElementById('presult').hidden = true; document.getElementById('plistpast').hidden = false; }
document.getElementById('pback').addEventListener('click', closeResult);
document.querySelectorAll('[data-open]').forEach(b => b.addEventListener('click', async () => {
  const id = b.dataset.open, p = POLLS[id];
  document.getElementById('plistpast').hidden = true; document.getElementById('presult').hidden = false;
  document.getElementById('prq').textContent = p.q;
  const box = document.getElementById('pro'), meta = document.getElementById('prm'); box.innerHTML = ''; meta.textContent = 'Loading results…';
  const res = (await getResults())[id];
  const total = res ? res.total : 0, max = res ? Math.max(...res.counts) : 0;
  // whole-number percentages that always add up to 100
  const pcts = (() => { if (!total) return p.options.map(() => 0); const raw = res.counts.map(c => c * 100 / total), fl = raw.map(Math.floor); let left = 100 - fl.reduce((a, b) => a + b, 0); raw.map((r, i) => [r - fl[i], i]).sort((a, b) => b[0] - a[0]).forEach(([, i]) => { if (left > 0) { fl[i]++; left--; } }); return fl; })();
  p.options.forEach((o, i) => {
    const pct = pcts[i];
    const el = document.createElement('div'); el.className = 'popt' + (total && res.counts[i] === max ? ' mine' : '');
    el.innerHTML = '<i class="bar"></i><span>' + o.replace(/</g, '&lt;') + '</span><span class="pct">' + pct + '%</span>';
    box.appendChild(el); requestAnimationFrame(() => requestAnimationFrame(() => { el.querySelector('.bar').style.width = pct + '%'; }));
  });
  meta.textContent = res ? total + (total === 1 ? ' vote' : ' votes') : 'Results unavailable right now.';
}));
if (location.hash === '#past') showTab('past');
}
</script>"""
    css = EXTRA_CSS.replace('</style>', """.prow{display:flex;align-items:center;justify-content:space-between;gap:14px;width:100%;min-height:64px;padding:16px 20px;border:1px solid var(--line);border-radius:14px;background:var(--panel);color:var(--ink);font:700 17px/1.35 Inter,sans-serif;text-align:left;cursor:pointer}
.prow:hover{border-color:var(--y)}.prow svg{width:20px;height:20px;flex:none;color:var(--y)}
.pback{display:inline-flex;align-items:center;gap:6px;margin:0 0 16px;padding:0;border:0;background:none;color:var(--mute);font:600 15px Inter,sans-serif;cursor:pointer}.pback svg{width:18px;height:18px}.pback:hover{color:var(--y)}
.pdone{padding:14px 16px;border-radius:12px;background:rgba(255,199,44,.1);border:1px solid rgba(255,199,44,.35);font-weight:600}
.pthanks{position:fixed;inset:0;z-index:70;display:grid;place-items:center;background:rgba(5,6,8,.55);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
.pthanks[hidden]{display:none}
.pth{width:min(380px,calc(100vw - 32px));padding:30px 26px;border-radius:20px;background:var(--panel);border:1px solid var(--line);text-align:center;animation:pin .25s ease}
.pth .okic{width:64px;height:64px;margin:0 auto 16px;border-radius:50%;display:grid;place-items:center;background:var(--yf,#ffc72c);color:#111;box-shadow:0 0 0 10px rgba(255,199,44,.18)}.pth .okic svg{width:30px;height:30px}
.pth h2{margin:0 0 6px;font-size:22px}.pth p{margin:0;color:var(--mute)}
@keyframes pin{from{transform:scale(.94);opacity:0}to{transform:none;opacity:1}}
html[data-theme=light] .prow{background:#fff}html[data-theme=light] .pdone{background:#FFF3CC;border-color:#F1D27A}
</style>""")
    page = _noindex(head('Polls | Flying Frames', 'Active and past polls on Hyderabad real estate by Flying Frames.', css))
    page += header() + body + footer(js)
    (ROOT / 'polls.html').write_text(page)
