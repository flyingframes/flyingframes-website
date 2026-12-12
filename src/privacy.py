# Privacy Policy and 404 pages
PV_CSS = """<style>
.pv{max-width:780px}
.pv h1 span{color:var(--y)}
.pv .upd{color:var(--mute);font-size:14px;margin:10px 0 0}
.pv .lead{color:#e6e8eb;font-size:18px;line-height:1.6;margin:22px 0 0}
.pv h2{font-size:20px;margin:34px 0 10px}
.pv p:not(.kick),.pv li{color:#c9ccd2;font-size:16px;line-height:1.7}
.pv p:not(.kick){margin:0 0 10px}
.pv ul{margin:0 0 10px;padding-left:20px}.pv li{margin:4px 0}
.pv b{color:#fff;font-weight:600}
.pv a{color:var(--y)}
</style>"""

PRIVACY = [
 ('Who we are', ["Flying Frames is a drone videography and aerial content business based in Hyderabad, India. In this policy, “we” and “us” mean Flying Frames, and “the website” means flyingframes.in."]),
 ('What we collect', [
   "We only collect what you choose to share with us:",
   ["<b>Callback requests:</b> your phone number, your name (optional) and the service you asked about.",
    "<b>WhatsApp, calls and email:</b> anything you send us when you contact us directly.",
    "<b>Website usage:</b> basic, anonymous information such as pages visited, device type and how you reached the site, if analytics is enabled."]]),
 ('How we use it', [
   ["To reply to your enquiry and call you back",
    "To prepare quotes and deliver the work you book",
    "To understand how the website is used and improve it"],
   "We do not sell your information, and we do not use it to send you unrelated marketing."]),
 ('Services we use', [
   "A few trusted services help run the website. They only receive what they need to do their job:",
   ["<b>FormSubmit</b> delivers callback requests to our email.",
    "<b>WhatsApp</b> (Meta) handles chats you start with us.",
    "<b>YouTube</b> (Google) plays the videos on our pages. YouTube may set its own cookies when you play a video.",
    "<b>Google Analytics</b> (Google) measures website visits, if enabled.",
    "<b>Google Fonts</b> serves the fonts used on the site."],
   "Each of these services has its own privacy policy."]),
 ('Cookies', ["The website itself does not use cookies to track you. Cookies may be set by YouTube when you play a video, and by Google Analytics if it is enabled. You can block or delete cookies in your browser settings."]),
 ('How long we keep it', ["We keep enquiry details only as long as needed to respond to you, complete any work and keep basic business records. You can ask us to delete them at any time."]),
 ('Your choices', [
   "You can ask us to:",
   ["Tell you what information we hold about you",
    "Correct it",
    "Delete it"],
   'Just email <a href="mailto:flyingframeschannel@gmail.com">flyingframeschannel@gmail.com</a> and we will respond as soon as we can.']),
 ('Other websites', ["Our pages link to YouTube, Instagram, X and WhatsApp. When you visit them, their own privacy policies apply."]),
 ('Changes to this policy', ["We may update this policy from time to time. The date at the top shows when it was last updated."]),
 ('Contact', ['For any privacy question, email <a href="mailto:flyingframeschannel@gmail.com">flyingframeschannel@gmail.com</a> or call <a href="tel:+916204722241">+91 62047 22241</a>.']),
]

def build_privacy():
    secs = ''
    for h, parts in PRIVACY:
        secs += f'<h2>{esc(h)}</h2>'
        for part in parts:
            if isinstance(part, list):
                secs += '<ul>' + ''.join(f'<li>{x}</li>' for x in part) + '</ul>'
            else:
                secs += f'<p>{part}</p>'
    body = f"""<section class="phead" style="padding-block:clamp(36px,6vw,72px)">
<div class="wrap pv">
<p class="kick">Privacy Policy</p>
<h1>Your privacy, <span>simply explained</span></h1>
<p class="upd">Last updated: 12 December 2026</p>
<p class="lead">We collect very little, only to reply to your enquiry, and we never sell it.</p>
{secs}
</div>
</section>
"""
    page = head('Privacy Policy | Flying Frames', 'How Flying Frames collects, uses and protects your information.', PV_CSS)
    page += header() + body + footer()
    (ROOT / 'privacy.html').write_text(page)

def build_404():
    body = """<section class="phead" style="padding-block:clamp(60px,10vw,140px);text-align:center">
<div class="wrap">
<p class="kick">404</p>
<h1>This page flew <span style="color:var(--y)">off the map</span></h1>
<p class="lead" style="margin:16px auto 28px;max-width:520px">The page you're looking for doesn't exist or has moved.</p>
<a class="btn b-y" href="/">Back to home</a>
</div>
</section>
"""
    page = head('Page not found | Flying Frames', 'Page not found.')
    # 404 can be served from any path, so use root-relative asset and link paths
    page = page.replace('href="assets/', 'href="/assets/')
    page += header() + body + footer()
    page = page.replace('src="assets/', 'src="/assets/').replace('href="assets/', 'href="/assets/')
    import re as _r
    page = _r.sub(r'href="(?!/|https?:|tel:|mailto:|#)([^"]+)"', r'href="/\1"', page)
    page = page.replace('<img src="assets/', '<img src="/assets/')
    (ROOT / '404.html').write_text(page)
