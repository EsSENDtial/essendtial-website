"""Generates the EsSENDtial static website. Run: python3 build.py  (writes the .html files in this folder)."""
import os, datetime
SITE = 'https://www.essendtial.co.uk'
EMAIL = 'hello@essendtial.co.uk'
REF_EMAIL = 'gary.rivera@essendtial.co.uk'
PHONE = '07946 354737'
DSL = ('Diana Fonseca', '07711572525', 'diana.fonseca@essendtial.co.uk')
DDSL = ('Gary Rivera', '07946 354737', 'gary.rivera@essendtial.co.uk')
NAV = [('index', 'Home'), ('about', 'About us'), ('what-we-offer', 'What we offer'), ('families', 'Families'), ('partners', 'Partners'), ('safeguarding', 'Safeguarding'), ('careers', 'Careers'), ('contact', 'Contact')]
DOTS = ['#E8188A', '#9B3A97', '#2F6DB5', '#1CB0E6', '#35BFB5', '#7AC143', '#FBB035', '#FFDE17', '#F26A3D']
_B = [(18,14,34,'#FBB035'),(40,6,24,'#E8188A'),(46,26,22,'#9B3A97'),(30,42,20,'#2F6DB5'),(14,44,10,'#1CB0E6'),(8,30,11,'#35BFB5'),(10,14,8,'#7AC143'),(4,22,5,'#F26A3D'),(30,6,6,'#FFDE17')]
def bubbles(cls='tr'):
    s = ''.join(f'<span style="left:{x/78*100:.1f}%;top:{y/78*100:.1f}%;width:{d/78*100:.1f}%;height:{d/78*100:.1f}%;background:{c}"></span>' for x, y, d, c in _B)
    return f'<div class="bubbles {cls}" aria-hidden="true">{s}</div>'
ICONS = {
 'book': '<path d="M2 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H2z"/><path d="M22 4h-7a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h8z"/>',
 'heart': '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
 'route': '<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
 'home': '<path d="M3 10l9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
 'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 'users': '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 'star': '<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 'chat': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
}
PHOTOS = {'library': 'A young person wearing headphones reads in an armchair by a library window, facing away',
          'hands-on': 'A young person and a tutor build a small wooden house frame together, hands only',
          'maths': 'Hands move coloured counters under a 4 plus 3 sum on a whiteboard'}
def photo(name, cls='photo'):
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'img', 'photos')
    if not os.path.exists(os.path.join(base, name + '.jpg')): return ''
    return (f'<figure class="{cls}">{bubbles("ph")}<picture><source srcset="/assets/img/photos/{name}.webp" type="image/webp">'
            f'<img src="/assets/img/photos/{name}.jpg" alt="{PHOTOS[name]}" width="1600" height="1067" decoding="async" loading="lazy"></picture></figure>')
def icon(name, bg): return f'<div class="icon bg-{bg}" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg></div>'

ABOUT_HEAD = '''<link rel="stylesheet" href="/assets/css/home-refresh-20261225.css">
<style>
:root{--section:clamp(38px,5vw,64px)}.read{font-weight:bold;color:#9c125c}
#our-values{scroll-margin-top:86px;padding-top:36px}#our-values .home-values-list{grid-template-columns:1fr}#our-values .home-value-letter{float:none;margin:0}
@media(max-width:620px){.home-values-list li{display:block}}
@media(max-width:420px){.home-values-list li{gap:10px}.home-values-list h3{font-size:17px}.home-values-list li>div{min-width:0}.home-value-letter{min-width:40px}}
#about .intro2{max-width:75ch}#about .teamheading{margin:2em 0 .8em}#about .people2{display:grid;gap:24px;grid-template-columns:repeat(2,minmax(0,1fr))}#about .people2 article{padding:clamp(22px,3vw,38px);border-radius:22px;background:#e7f7f5}#about .people2 article+article{background:#fff0f6}#about .people2 h3{font-size:clamp(25px,2vw,32px);margin:0}#about .role2{font-weight:700;font-size:17px;margin:8px 0 22px;line-height:1.5}#about .people2 p:last-child{margin:0;line-height:1.65}@media(max-width:800px){#about .people2{grid-template-columns:1fr}}
</style>'''

HOME_STYLE = '''<style>
:root{--section:clamp(38px,5vw,64px)}.hero{padding:clamp(32px,4.6vw,62px) 0}.hero .lead{margin-bottom:12px}.voice{font-size:20px;font-weight:700;color:#116963}.home-story p{max-width:49ch}.home-story .lead{margin-bottom:12px}.read,.ask a{font-weight:bold;color:#9c125c}.values{padding-top:0}.values details{border:1px solid #d8d4da;padding:20px 24px;margin:0;background:white;border-radius:18px}.values summary{font:600 20px var(--display);color:#262331;cursor:pointer}.values details[open] summary{margin-bottom:14px}.home-values-list{grid-template-columns:1fr 1fr}.films{background:#f5eaf5}.ribbon{display:flex;align-items:center;justify-content:space-between;gap:28px}.ribbon h2{font-size:clamp(26px,3vw,38px);color:#632363}.ribbon p{font-size:19px;margin:0}.ribbon a{flex-shrink:0}.routes{margin-top:32px;gap:26px}.routes>div{padding:28px;border-radius:20px;background:#e6f7f6}.routes>div+div{background:#e8f0fa}.routes p{max-width:45ch}.ask{font-size:20px;margin-top:28px}.ask a{margin-left:6px}.site-footer{padding-top:40px}
@media(max-width:900px){.hero-grid{gap:24px}.ribbon{display:block}.ribbon a{margin-top:20px}.home-values-list{grid-template-columns:1fr}.home-brand-hero{max-width:420px}}
@media(max-width:620px){.hero h1{font-size:clamp(30px,9vw,42px)}.hero .lead,.voice{font-size:18px;line-height:1.45}.hero .eyebrow{font-size:11px;letter-spacing:.13em}.hero .btn-row{gap:8px;margin-top:18px}.hero .btn{padding:12px 14px;font-size:14px}.values details,.routes>div{padding:18px}.values summary{font-size:17px}.safeguard-strip .container{gap:4px}.home-values-list li{display:block}.home-value-letter{float:left;margin-right:12px}.ribbon h2{overflow-wrap:anywhere}}

.nav a{padding-inline:9px}.nav .btn{margin-left:0;padding-inline:14px}
.quick{display:flex;flex-wrap:wrap;gap:6px 24px;margin-top:20px}.quick a{font-size:17px;color:#235a73;font-weight:bold}






#our-partners{padding-bottom:44px}.partner{border-radius:20px;background:#e7f7f5;color:#163b3c;display:flex;justify-content:space-between;align-items:center;gap:24px;padding:26px 32px}.partner h2{font-size:27px;margin-bottom:8px}.partner p{margin:0;max-width:68ch;font-size:18px}.partner a{flex-shrink:0;color:#125e60}
@media(max-width:1000px){.partner{align-items:start;flex-direction:column;gap:12px}}
@media(max-width:600px){.partner{padding:20px}.quick{gap:5px 16px}.quick a{font-size:16px}}
@media(max-width:355px){}

.nav a{padding-inline:6px;font-size:14px}.nav .btn{padding-inline:11px}.nav ul{gap:3px}
#our-values,#our-partners{scroll-margin-top:86px}#our-values{padding-top:36px}
#our-values .home-values-list{grid-template-columns:1fr}
#our-values .home-value-letter{float:none;margin:0}
@media(max-width:1150px){.nav a{font-size:16px;padding:9px 13px}}
@media(max-width:420px){.home-values-list li{gap:10px}.home-values-list h3{font-size:17px}.home-values-list li>div{min-width:0}.home-value-letter{min-width:40px}}
[hidden]{display:none!important}
</style>'''

ACCESSIBILITY_STYLE = '''<style>
main .prose{line-height:1.7}
main .prose h2{font-size:clamp(23px,3vw,30px);line-height:1.35;margin:42px 0 16px}
main .prose .note{margin-top:0;padding:clamp(20px,4vw,32px)}
main .prose .note h2,main .prose .standard h2{margin-top:0}
main .note p:last-child{margin:0}
main .prose li{margin-bottom:18px;padding-left:6px}
main a{overflow-wrap:anywhere;text-underline-offset:4px}
main .standard{border-top:1px solid var(--grey-200);margin-top:40px;padding-top:32px}
</style>'''

COMPLAINTS_STYLE = '''<style>
main .prose{line-height:1.65}
main .note h2,main .prose h3{margin:0 0 14px;line-height:1.35;font-size:clamp(20px,3vw,24px)}
main .note:first-child{margin-top:0}
main .note p:last-child{margin-bottom:0}
main .steps{display:grid;grid-template-columns:minmax(0,1fr);gap:24px}
main .note,main .card{padding:clamp(20px,4vw,32px)}
main a{overflow-wrap:anywhere;text-underline-offset:4px}
main .direct{font-weight:bold;line-height:1.9}
main .btn{text-align:center}
</style>'''

POLICIES_STYLE = '''<style>
main .page-hero h1{max-width:22ch;text-wrap:balance}
main .narrow{max-width:820px}
main h2{font-size:clamp(24px,3vw,32px);line-height:1.35;margin-bottom:20px}
main .doc-list{gap:16px;grid-template-columns:minmax(0,1fr)}
main .doc-list a{padding:20px 22px;gap:24px}
main .doc-list strong{line-height:1.5}
main .doc-list .meta{color:var(--grey-700);font-size:15px}
main .formats{margin-top:44px}
main .formats h2{font-size:22px;margin-bottom:10px}
main .formats p{margin:0}
main p{line-height:1.65}
@media(max-width:620px){main .doc-list a{flex-direction:column;align-items:flex-start;gap:8px;padding:18px}main .doc-list strong{overflow-wrap:anywhere}}
</style>'''

REFERRALS_STYLE = '''<style>
main .section .container{max-width:820px}
main .grid.g2{grid-template-columns:minmax(0,1fr);gap:26px}
main .ref-block{margin-top:44px;padding-top:36px;border-top:1px solid var(--grey-200)}
main .note,main .card{padding:clamp(20px,4vw,32px)}
main .note{margin:32px 0}main .note p:last-child{margin:0}
main h2{font-size:clamp(24px,3vw,32px);line-height:1.3;text-wrap:balance}
main p,main li{line-height:1.65}
main ol{padding-left:1.5em}main ol li{padding-left:8px}main ol li::marker{font-weight:bold;color:var(--magenta-700)}
main li,main .ticks li{margin-bottom:16px}
main a{overflow-wrap:anywhere}
main .btn{text-align:center}
@media(max-width:600px){main .btn{width:100%;padding:14px 12px}}
</style>'''

CONTACT_STYLE = '''<style>
main .section .container{max-width:820px}
main .grid.g3{grid-template-columns:minmax(0,1fr);gap:32px}
main .card{padding:clamp(22px,5vw,42px)}
main h2{font-size:clamp(23px,3vw,30px);line-height:1.35;margin-bottom:16px}
main p{line-height:1.65}
main .card a{overflow-wrap:anywhere;text-underline-offset:4px}
main .tel{display:inline-block;font-size:1.15em}
main .tel+br+a{display:inline-block;max-width:100%;margin-top:8px}
</style>'''

CAREERS_STYLE = '''<style>
main .section .container{max-width:820px}
main .grid.g2{grid-template-columns:minmax(0,1fr);gap:40px}
main .g2>div+div,main .checks{border-top:1px solid var(--grey-200);padding-top:36px}
main .checks{margin-top:44px}
main h2{font-size:clamp(24px,3vw,32px);line-height:1.3;text-wrap:balance}
main p,main li{line-height:1.65}
main .ticks li{margin-bottom:16px}
main .card{padding:clamp(20px,4vw,38px)}
main .card a{overflow-wrap:anywhere}
main .lead+.lead{margin-top:20px}
</style>'''

PARTNERS_STYLE = '''<style>
.partners-body .narrow{max-width:760px}
.partners-body p,.pathways li{line-height:1.7}
.partners-body .pathways{margin:2.5rem 0;padding-top:2.5rem}
.partners-body .pathways li{margin-top:1.4rem}
.partners-body .pathways a{text-decoration:underline;text-underline-offset:3px}
.partners-body .btn{white-space:normal;max-width:100%}
</style>'''

FAMILIES_STYLE = '''<style>
main .grid.g4{grid-template-columns:1fr;max-width:780px;margin:auto;gap:0}
main .g4>div{display:grid;grid-template-columns:48px minmax(0,1fr);column-gap:24px;padding:32px 0}
main .g4>div+div{border-top:1px solid var(--grey-200)}
main .num{grid-row:1/3}main .g4 p{grid-column:2;margin:0}
main .g4 h3{margin:4px 0 10px}main p{line-height:1.65}
main details{margin-bottom:18px;padding:24px}main details p{margin:16px 0 0}
@media(max-width:540px){main .g4>div{display:block;padding:24px 0}main details{padding:18px}main .lead{font-size:18px}}
</style>'''

OFFER_STYLE = '''<style>
main .grid{grid-template-columns:1fr;gap:32px;max-width:850px;margin-inline:auto}
main .card{padding:clamp(24px,4vw,44px)}
main .ticks li{line-height:1.65;margin-block:14px}

main .lead{line-height:1.65;text-wrap:pretty}
main .card h3{margin-bottom:20px}
@media(max-width:520px){.site-footer{overflow-wrap:anywhere}}
</style>'''

def layout(slug, title, desc, body):
    nav = ''.join(f'<li><a href="/{"" if s=="index" else s}"{" aria-current=page" if s==slug else ""}>{t}</a></li>' for s, t in NAV)
    if slug == 'index':
        nav = nav.replace('<li><a href="/safeguarding"', '<li><a href="/videos">Videos</a></li><li><a href="/safeguarding"')
    dots = ''.join(f'<span style="background:{c}"></span>' for c in DOTS)
    full_title = 'EsSENDtial | Personalised alternative provision' if slug == 'index' else f'{title} | EsSENDtial'
    url = SITE + ('/' if slug == 'index' else '/' + slug)
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{full_title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/img/og-image.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#F7F7F7">
<link rel="preload" href="/assets/fonts/Poppins-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/AtkinsonHyperlegible-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
{'<link rel="stylesheet" href="/assets/css/home-refresh-20261225.css">' + HOME_STYLE if slug == 'index' else ABOUT_HEAD if slug == 'about' else ''}
{OFFER_STYLE if slug == 'what-we-offer' else FAMILIES_STYLE if slug == 'families' else PARTNERS_STYLE if slug == 'partners' else CAREERS_STYLE if slug == 'careers' else CONTACT_STYLE if slug == 'contact' else REFERRALS_STYLE if slug == 'referrals' else POLICIES_STYLE if slug == 'policies' else COMPLAINTS_STYLE if slug == 'complaints' else ACCESSIBILITY_STYLE if slug == 'accessibility' else ''}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<div class="safeguard-strip"><div class="container"><span>Worried about a young person's safety? Call our safeguarding lead on <a href="tel:07711572525">07711572525</a>. In an emergency call <a href="tel:999">999</a>.</span><a href="/safeguarding">Safeguarding</a></div></div>
<header class="site-header"><div class="container">
<a class="brand" href="/" aria-label="EsSENDtial home"><picture><source srcset="/assets/img/logo.webp" type="image/webp"><img src="/assets/img/logo.png" alt="EsSENDtial Alternative Provision" width="776" height="241"></picture></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main"><ul>{nav}<li><a class="btn btn-primary" href="/referrals">Make a referral</a></li></ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="container">
<div class="footer-grid">
<div><img src="/assets/img/logo.png" alt="EsSENDtial Alternative Provision" width="220" height="68" style="width:220px"><p class="mt24">Personalised education and mentoring for young people aged 6 to 25 with special educational needs and disabilities, at home and in the community{'' if slug in ('what-we-offer', 'families', 'partners', 'careers', 'contact', 'referrals', 'policies', 'complaints', 'accessibility', 'index', 'about', 'safeguarding') else ' across Buckinghamshire'}.</p></div>
<div><h2>Work with us</h2><ul><li><a href="/referrals">Make a referral</a></li><li><a href="/what-we-offer">What we offer</a></li><li><a href="/families">For families</a></li><li><a href="/careers">Careers</a></li></ul></div>
<div><h2>Information</h2><ul><li><a href="/safeguarding">Safeguarding</a></li><li><a href="/policies">Policies</a></li><li><a href="/complaints">Complaints</a></li><li><a href="/privacy">Privacy</a></li><li><a href="/accessibility">Accessibility</a></li></ul></div>
<div><h2>Contact</h2><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{PHONE.replace(" ","")}">{PHONE}</a></li><li><a href="/contact">Contact us</a></li></ul></div>
</div>
<div class="dots" aria-hidden="true">{dots}</div>
<p class="legal">&copy; {datetime.date.today().year} Essendtial Ltd, trading as EsSENDtial. Registered in England and Wales, company number 16502225. Registered office: 11 Guinions Road, High Wycombe, England, HP13 7NT. ICO registration ZC318481. UK Register of Learning Providers <a href="https://ukrlp.education.gov.uk/search/provider/10099489">UKPRN 10099489</a>.</p>
</div></footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''

def hero(eyebrow, h1, lead, extra='', cls='sm'):
    return f'<section class="page-hero">{bubbles(cls)}<div class="container"><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div></section>'

def cta(badge='Accepting referrals', h='Talk to us about a young person.', p='Whether you are a school or a local authority, we will help you work out if we are the right fit.'):
    return f'''<section class="section"><div class="container"><div class="cta">{bubbles('tr')}<div class="inner"><span class="badge badge-green">{badge}</span><h2 class="mt24">{h}</h2><p>{p}</p><div class="btn-row"><a class="btn btn-primary" href="/referrals">Make a referral</a><a class="btn btn-light" href="/contact">Ask a question</a></div></div></div></div></section>'''

PAGES = {}
# ---------------- HOME ----------------
steps = [('Referral', 'A school or local authority gets in touch and sends us the referral information.', 'magenta'), ('Getting to know you', 'We meet the young person and the people who know them best.', 'blue'),
         ('A personal plan', 'Together we agree goals, a timetable and the right tutor.', 'teal'), ('Review and celebrate', 'Regular progress reports and personalised formal reviews based on each young person’s needs.', 'sun')]
PAGES['index'] = ('Home', 'EsSENDtial provides personalised alternative provision and mentoring for young people aged 6 to 25 with SEND, at home and in the community.', '''<div id="homepage">

<section class="hero"><div class="container hero-grid"><div>
<span class="eyebrow">Personalised education</span><h1>Different minds,<br><span class="home-hero-accent">bright futures.</span></h1>
<p class="lead">We work with schools and local authorities to provide personalised teaching and mentoring for young people aged 6 to 25 with special educational needs and disabilities (SEND).</p><p class="voice">We start with what you enjoy and build learning around you.</p><div class="btn-row"><a class="btn btn-primary" target="_blank" rel="noopener" href="/referrals">Make a referral</a><a class="btn btn-outline" target="_blank" rel="noopener" href="/families">For families</a></div><div class="quick"><a href="/about#our-values">Our values →</a><a href="#our-partners">Our partnerships ↓</a></div></div><figure class="home-brand-hero"><img src="/assets/img/photos/essendtial-learning-hero.webp" alt="Illustrative scenes of outdoor navigation, a tutor and student working together in a library and hands-on creative model-building, framed by colourful bubbles." width="1536" height="1024" decoding="async" fetchpriority="high"><figcaption>Illustrative learning experiences.</figcaption></figure></div></section>

<section class="section white" id="our-approach"><div class="container home-story"><div>
<span class="eyebrow">How we work</span><h2>Learning starts with the individual.</h2><p class="lead">We begin with what a young person enjoys, what motivates them and where they want to go.</p><p>Then we connect those interests to meaningful educational targets, building confidence and understanding at their own pace.</p><p><strong>Learning can happen beyond the classroom.</strong></p><a class="read" target="_blank" rel="noopener" href="/what-we-offer">Explore what we offer →</a>
</div><div class="home-video"><video style="max-width:100%;height:auto" controls playsinline preload="metadata" poster="/assets/img/photos/essendtial-intro-poster.jpg" aria-label="Our story in 30 seconds" width="1280" height="720"><source src="/assets/video/essendtial-introduction.mp4" type="video/mp4"><track kind="captions" src="/assets/video/essendtial-introduction.vtt" srclang="en" label="English"><p><a href="/assets/video/essendtial-introduction.mp4">Download our introduction video</a>.</p></video><h3>Our story in 30 seconds</h3><p class="home-illustration-note">Illustrative scenes of learning activities.</p><details class="home-video-transcript"><summary>Read the video transcript</summary><p>Different minds, bright futures. Personalised education and mentoring. Learning beyond the classroom: fishing builds focus, patience and connection. Confidence through movement: fitness builds coordination, confidence and resilience. Turning interests into ambition: enterprise develops planning and problem-solving. Gentle instrumental orchestral music accompanies the illustrative scenes.</p></details></div></div></section>

<section id="our-partners"><div class="container"><div class="partner"><div><h2>Our partnerships</h2><p>Students who want to gain a vocational qualification can explore courses through our partnership with <strong>Open Study College</strong>. Options include <strong>NCFE qualifications</strong>.</p></div><a class="read" href="/partners">Explore our partners →</a></div></div></section><section class="section films"><div class="container ribbon"><div><h2>Understanding Different Minds</h2><p>Seven short videos about how learning can feel and what can help.</p></div><a href="/videos" class="btn btn-primary">Watch our videos</a></div></section>
<section class="section white"><div class="container"><h2>Getting started</h2><div class="grid g2 routes">
<div><h3>For schools and local authorities</h3><p>We offer 12 to 18 hours of support a week, tailored to each young person’s needs. We share progress updates as agreed in the Placement Agreement.</p><a class="read" target="_blank" rel="noopener" href="/referrals">How to make a referral →</a></div>
<div><h3>For families</h3><p>Sessions take place at home or in the community. A school or local council can make a referral for your child.</p><a class="read" target="_blank" rel="noopener" href="/families">What to expect →</a></div>
</div>
<div class="ask"><strong>Have a question?</strong> <a target="_blank" rel="noopener" href="/contact">Talk to us</a></div></div></section></div>''')

# ---------------- ABOUT ----------------
vals = [('Strengths first', 'We start with what a young person enjoys and is good at, and build learning from there.', 'magenta', 'star'), ('Small and consistent', 'The same trusted adults, week after week.', 'blue', 'users'),
        ('Learning everywhere', 'At home, in the community, in workshops and outdoors.', 'teal', 'home'), ('Open with families', 'Clear, regular updates for everyone involved.', 'sun', 'chat')]
PAGES['about'] = ('About us', 'Who EsSENDtial is, what we believe and how we work with young people, families, schools and local authorities.', '''<div id="about"><section class="page-hero"><div class="bubbles sm" aria-hidden="true"><span style="left:23.1%;top:17.9%;width:43.6%;height:43.6%;background:#FBB035"></span><span style="left:51.3%;top:7.7%;width:30.8%;height:30.8%;background:#E8188A"></span><span style="left:59.0%;top:33.3%;width:28.2%;height:28.2%;background:#9B3A97"></span><span style="left:38.5%;top:53.8%;width:25.6%;height:25.6%;background:#2F6DB5"></span><span style="left:17.9%;top:56.4%;width:12.8%;height:12.8%;background:#1CB0E6"></span><span style="left:10.3%;top:38.5%;width:14.1%;height:14.1%;background:#35BFB5"></span><span style="left:12.8%;top:17.9%;width:10.3%;height:10.3%;background:#7AC143"></span><span style="left:5.1%;top:28.2%;width:6.4%;height:6.4%;background:#F26A3D"></span><span style="left:38.5%;top:7.7%;width:7.7%;height:7.7%;background:#FFDE17"></span></div><div class="container"><span class="eyebrow">About us</span><h1>Every young person brings their own mix of colours.</h1><p class="lead">Our logo is a head made of overlapping colours: many different parts making one whole person. That is how we see the young people we work with.</p></div><div class="container"><a class="read" href="#our-values">Our ten values ↓</a></div></section><section class="section white"><div class="container"><div class="intro2"><h2>Who we are</h2><p>esSENDtial is an alternative provision for young people with special educational needs and disabilities. We work with young people who learn best outside a mainstream classroom, many of whom have spent a long time out of education.</p></div><h2 class="teamheading">Our leadership team</h2><div class="people2"><article><h3>Gary Rivera</h3><p class="role2">Founder, Managing Director and Deputy Designated Safeguarding Lead (DSL)</p><p>Gary has worked in education otherwise than in school (EOTAS) for many years. He holds a Bachiller in Dentistry from Universidad Andina del Cusco, is a Certified ADHD Coach and has completed DSL training with Buckinghamshire Council, alongside specialist training in autism and trauma-informed practice.</p></article><article><h3>Diana Fonseca</h3><p class="role2">Deputy Director and Designated Safeguarding Lead (DSL)</p><p>Diana holds a degree in Criminology and Psychology and has experience supporting children and young people with special educational needs and disabilities (SEND). She has completed Designated Safeguarding Lead training and oversees safeguarding, staff recruitment and the coordination of educational provision at EsSENDtial.</p></article></div></div></section><section class="section"><div class="container"><h2>How we work</h2><p class="lead">We match each young person with a tutor who understands their needs and shares their interests. Together, they work towards personal goals and prepare for the next step, whether that’s school, college, training or work.</p></div></section><section class="section white" id="our-values"><div class="container home-values"><div><h2>Our name. Our values.</h2><p class="lead">Every letter of our name stands for a value. Together, they define who we are and how we work.</p></div><ol class="home-values-list"><li><span class="home-value-letter home-value-magenta" aria-hidden="true">e</span><div><h3>Efficiency</h3><p>Making every step count.</p></div></li><li><span class="home-value-letter home-value-blue" aria-hidden="true">s</span><div><h3>Speed</h3><p>Responding promptly and thoughtfully.</p></div></li><li><span class="home-value-letter home-value-teal" aria-hidden="true">S</span><div><h3>Service</h3><p>Putting young people and families first.</p></div></li><li><span class="home-value-letter home-value-sun" aria-hidden="true">E</span><div><h3>Excellence</h3><p>Delivering exceptional support from the very first contact.</p></div></li><li><span class="home-value-letter home-value-green" aria-hidden="true">N</span><div><h3>Nurturing</h3><p>Creating a safe space to grow.</p></div></li><li><span class="home-value-letter home-value-orange" aria-hidden="true">D</span><div><h3>Delivery</h3><p>Turning individual plans into action.</p></div></li><li><span class="home-value-letter home-value-blue" aria-hidden="true">t</span><div><h3>Trust</h3><p>Being honest, reliable and consistent.</p></div></li><li><span class="home-value-letter home-value-magenta" aria-hidden="true">i</span><div><h3>Inclusion</h3><p>Recognising every mind and every voice.</p></div></li><li><span class="home-value-letter home-value-green" aria-hidden="true">a</span><div><h3>Achievement</h3><p>Achieving our goals through our students’ success.</p></div></li><li><span class="home-value-letter home-value-teal" aria-hidden="true">l</span><div><h3>Leadership</h3><p>Leading by example, raising standards and striving to be the best.</p></div></li></ol></div></section></div>''')

# ---------------- WHAT WE OFFER ----------------
PAGES['what-we-offer'] = ('What we offer', 'Personalised education, mentoring and transition support for young people aged 6 to 25 with SEND, with support tailored to individual needs.', hero('What we offer', 'Learning starts with what you enjoy.', 'We offer teaching and mentoring for young people aged 6 to 25. We tailor the level of support to each young person’s needs.</p><p class="lead" style="margin-top:1.2em">We plan sessions around their interests and goals. If they have an Education, Health and Care Plan (EHCP), we also work towards the outcomes in their plan.') + f'''
<section class="section white"><div class="container"><div class="grid g3">
<div class="card tint-magenta">{icon('book','magenta')}<h3>Education</h3><ul class="ticks"><li>Personalised education tailored to each young person’s needs, interests and aspirations.</li><li>Practical projects that connect learning with everyday life</li><li>Qualifications where appropriate, with exams through approved centres</li></ul></div>
<div class="card tint-teal">{icon('heart','teal')}<h3>Mentoring</h3><ul class="ticks teal"><li>Rebuilding confidence and routines</li><li>Communication and social skills</li><li>Independence and preparing for adulthood</li></ul></div>
<div class="card tint-blue"><div class="icon bg-blue" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/></svg></div><h3>Next steps</h3><ul class="ticks blue"><li>Return to school or a new setting</li><li>College, training or work</li><li>A shared transition plan and final report</li></ul></div></div></div></section>
<section class="section"><div class="container"><div class="grid g2"><div>
<span class="eyebrow">Practical details</span><h2>Sessions at a glance</h2>
<table><tr><th scope="row" style="width:38%">Ages</th><td>6 to 25</td></tr><tr><th scope="row">Where</th><td>At home, in a library, a workshop or within the community.</td></tr>
<tr><th scope="row">Hours</th><td>12 to 18 hours per week, depending on individual needs</td></tr><tr><th scope="row">Support</th><td>Our tutors adapt their approach to each young person’s needs, interests and abilities.</td></tr>
<tr><th scope="row">Reporting</th><td>We share progress updates as agreed in the Placement Agreement. We review targets at agreed times or sooner if the young person’s needs change.</td></tr></table></div>
<div><span class="eyebrow">Two ways to commission</span><h2>EOTAS or school-commissioned.</h2>
<div class="card outline"><h3>Education otherwise than in school (EOTAS)</h3><p>The local authority arranges provision under the young person's EHCP. We work directly with the council's SEND team, who remain responsible for the young person's education.</p></div>
<div class="card outline mt24"><h3>School-commissioned</h3><p>A school places the young person with us part-time. They stay on the school roll and the school keeps responsibility for attendance and safeguarding, with us reporting to you the same day.</p></div></div></div></div></section>
{cta(p='Families can ask us questions. Schools and local authorities can make a referral.')}''')
# ---------------- REFERRALS ----------------
PAGES['referrals'] = ('Make a referral', 'How schools and local authorities refer a young person to EsSENDtial, what to send and what happens next.', hero('For schools and local authorities', 'Make a referral', 'Schools and local authorities can refer a young person to esSENDtial. We consider each referral individually and only offer a place when we can meet the young person’s needs safely.') + f'''
<section class="section white"><div class="container"><h2>How to refer</h2>
<p>Complete our <a href="/assets/docs/essendtial-referral-form.docx">referral form (Word)</a> and gather the documents listed below.</p>
<div class="btn-row"><a class="btn btn-primary" href="/assets/docs/essendtial-referral-form.docx">Download the referral form</a><a class="btn btn-outline" href="/assets/docs/esd-09-admissions-referral-and-induction-policy.pdf">Admissions policy (PDF)</a></div>
<div class="note note-info"><h3>Use secure email only</h3>
<p>Send the form and supporting documents to {DDSL[0]} at <a href="mailto:{REF_EMAIL}">{REF_EMAIL}</a> using your organisation’s secure email system.</p>
<p>Please don’t use ordinary email. If you’re unsure how to send the referral securely, call <a href="tel:07946354737">{DDSL[1]}</a> first.</p></div>
<div class="card tint-sun"><h3>Urgent referrals</h3><p>Call us on {DDSL[1]}. We still complete all essential safeguarding, staffing, risk and registration checks. We need a signed Placement Agreement or a written interim agreement from the school or local authority.</p></div>
<div class="ref-block"><h2>What to include</h2>
<ul class="ticks">
<li>Details of the young person and their family, including who has parental responsibility</li>
<li>Education history, any exclusions and attendance records for the last 12 months</li>
<li>The Education, Health and Care Plan (EHCP) and latest annual review, or the SEN support plan</li>
<li>Recent professional reports, such as educational psychology or speech and language reports</li>
<li>Safeguarding information, risk assessments and any behaviour or support plans</li>
<li>Medical needs</li>
<li>Requested hours, placement length, intended outcomes and funding details</li>
<li>Named contacts for safeguarding, attendance and contracts</li>
</ul></div>
<div class="ref-block"><h2>What happens next?</h2>
<ol><li>We acknowledge your referral within <strong>3 working days</strong> and let you know if anything is missing.</li>
<li>We review the young person’s needs and, where appropriate, meet them and their family to understand their interests, strengths and support needs.</li>
<li>We make a decision within <strong>15 working days</strong> of receiving a complete referral, or sooner if the contract requires it.</li>
<li>If we can offer a place, we send you a proposal and ask you to sign a Placement Agreement before the placement starts. If we can’t offer a place, we explain why in writing.</li></ol></div>
</div></section>
<section class="section"><div class="container"><h2>Our commitments to commissioners</h2><div class="grid g2 mt40">
<div class="card"><h3>Written confirmation of checks</h3><p>Before a new tutor meets your young person, we confirm their DBS, barred list and other checks in writing.</p></div>
<div class="card"><h3>Same-day communication</h3><p>We report unexplained absences within one hour of the session start time and share safeguarding concerns the same working day.</p></div>
<div class="card"><h3>Registered provider</h3><p>Listed on the UK Register of Learning Providers, UKPRN 10099489. <a href="https://ukrlp.education.gov.uk/search/provider/10099489">Check our record</a>.</p></div>
<div class="card"><h3>Regular reporting</h3><p>We report attendance and share progress updates as set out in the Placement Agreement. Each term, we provide a full written progress report and hold a review meeting with the young person, their family and the commissioner.</p></div></div></div></section>''')
# ---------------- FAMILIES ----------------
faqs = [
    ('How can I get support for my child?', 'Your child’s school or local authority makes the referral. You can start by speaking to the school’s special educational needs coordinator (SENCO) or your contact at the local authority. You’re welcome to ask us questions directly.'),
    ('Where do sessions happen?', 'Sessions take place at home or in the community, for example in a library or workshop. We agree the location with you and check it is safe before the first session.</p><p>If your child is under 18, an adult must be at home during home sessions.'),
    ('How many hours will my child have?', 'Young people receive 12 to 18 hours per week, agreed with the school or council. We build up gradually if that helps your child settle.'),
    ('Who will work with my child?', 'We aim to keep the same tutors working with your child so they can get to know each other. The level of support depends on your child’s needs. Every tutor has an enhanced DBS check, references and safeguarding training, and carries an EsSENDtial ID badge.'),
    ('How will I know how things are going?', 'Our tutors will talk with you regularly about how your child is getting on. We send progress reports to the local authority. You can ask us for a copy at any time.'),
    ('What if I have a concern?', 'Please tell us what’s worrying you so we can look into it. Our complaints policy explains every step, including an independent review.'),
]
PAGES['families'] = ('For parents and carers', 'What to expect when your child works with EsSENDtial: sessions, tutors, safety and communication.', hero('For parents and carers', 'What to expect for your child', 'You know your child best. We start by listening to you and your child to understand what they enjoy, what they find difficult and what helps them learn.') + f'''
<section class="section white"><div class="container"><div class="grid g4">{''.join(f'<div><div class="num bg-{c}">{i+1}</div><h3>{t}</h3><p>{d}</p></div>' for i,(t,d,c) in enumerate([('We meet you and your child', 'At our first visit, we talk about what has worked well for your child and what they would like to achieve.', 'magenta'), ('We plan together', 'We agree goals and a timetable with you and the school or local authority. We match tutors to your child’s needs and interests.', 'blue'), ('Sessions begin', 'Our tutors give your child time to settle in and adapt activities to suit the way they learn.', 'teal'), ('We keep in touch', 'We stay in touch so you can share how things are going at home and ask questions.', 'sun')]))}</div></div></section>
<section class="section"><div class="container narrow"><h2>Questions families ask</h2>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)}
<p class="mt24">Read our <a href="/assets/docs/esd-n02-privacy-notice-for-parents-and-carers.pdf">privacy notice for parents and carers</a> and the <a href="/assets/docs/esd-n01-privacy-notice-for-learners-easy-read.pdf">easy-read notice for young people</a>.</p></div></section>
{cta('Questions welcome', 'Would you like to talk about your child?', 'You can contact us directly with questions. Schools and local authorities can make a referral.')}''')
# ---------------- SAFEGUARDING ----------------
PAGES['safeguarding'] = ('Safeguarding', 'How EsSENDtial keeps young people safe, and who to contact if you are worried about a young person.', hero('Safeguarding', 'Keeping young people safe comes first.', 'Safeguarding is everyone\'s responsibility. If you are worried about a young person, tell us straight away. You do not need to be sure.') + f'''
<section class="section white"><div class="container"><div class="note note-danger"><h3>If a young person is in immediate danger, call 999.</h3><p>Anyone can contact children's social care or the police directly. You do not need anyone's permission.</p></div>
<table><tr><th>Who</th><th>When to call</th><th>Phone</th></tr>
<tr><td><strong>{DSL[0]}</strong><br>Deputy Director and Designated Safeguarding Lead</td><td>Any concern about a young person working with EsSENDtial</td><td><a class="tel" href="tel:{DSL[1].replace(' ', '')}">{DSL[1]}</a></td></tr><tr><td><strong>{DDSL[0]}</strong><br>Managing Director and Deputy Designated Safeguarding Lead</td><td>Safeguarding concerns or when the DSL is unavailable</td><td><a class="tel" href="tel:{DDSL[1].replace(' ', '')}">{DDSL[1]}</a></td></tr>
<tr><td><strong>Buckinghamshire First Response</strong><br>Children's social care</td><td>Monday to Thursday 9am to 5.30pm, Friday 9am to 5pm</td><td><a class="tel" href="tel:01296383962">01296 383962</a></td></tr>
<tr><td><strong>Emergency Duty Team</strong></td><td>Out of hours, children and adults</td><td><a class="tel" href="tel:08009997677">0800 999 7677</a></td></tr>
<tr><td><strong>Buckinghamshire LADO</strong></td><td>Concerns about an adult who works with children</td><td><a class="tel" href="tel:01296382070">01296 382070</a></td></tr>
<tr><td><strong>Childline</strong></td><td>For children and young people</td><td><a class="tel" href="tel:08001111">0800 1111</a></td></tr></table>
<div class="grid g3 mt40"><div class="card outline"><h3>Checked staff</h3><p>Enhanced DBS with barred list checks, references and identity checks before anyone works with a young person.</p></div>
<div class="card outline"><h3>Trained staff</h3><p>Safeguarding training at induction and every year, with every tutor reading Keeping Children Safe in Education Part One.</p></div>
<div class="card outline"><h3>Safe sessions</h3><p>Risk assessments for every home and venue, check-in and check-out for every lone session, and ID badges.</p></div></div>
<div class="btn-row"><a class="btn btn-primary" href="/assets/docs/esd-01-safeguarding-and-child-protection-policy.pdf">Safeguarding policy (PDF)</a><a class="btn btn-outline" href="/assets/docs/safeguarding-poster-a4.pdf">Safeguarding poster (PDF)</a></div></div></section>''')
# ---------------- CAREERS ----------------
PAGES['careers'] = ('Careers', 'Join EsSENDtial as a tutor or specialist support worker and help young people with SEND learn in a way that fits them.', hero('Careers', 'Tutors who make learning feel possible.', 'We’re looking for kind, patient tutors and specialist support workers who take time to get to know young people with special educational needs and disabilities (SEND).</p><p class="lead"><strong>All roles are self-employed.</strong>') + f'''
<section class="section white"><div class="container"><div class="grid g2"><div><h2>What you’ll do</h2><p>You’ll start with what each young person enjoys and what they want to achieve. You’ll plan activities around those interests and adapt your approach as their needs change.</p><p>Sessions take place in the young person’s home or in the community, including libraries and workshops.</p></div>
<div><h2>What we’re looking for</h2><ul class="ticks"><li>Experience of teaching, tutoring, mentoring or supporting young people with SEND</li><li>Knowledge and skills in a range of subjects or specialist areas that can support young people’s learning and development.</li><li>A calm, reliable approach and the ability to build trust</li><li>A full driving licence is helpful for travelling between sessions</li></ul></div>
<div><h2>What we offer</h2><ul class="ticks teal"><li>Full induction, safeguarding training and access to professional development</li><li>Regular supervision and support from practitioners experienced in education otherwise than at school (EOTAS)</li><li>Flexible hours that fit around the young person’s timetable</li><li>The chance to help young people build confidence and work towards their own goals</li></ul></div></div>
<div class="card tint-magenta mt40"><h2>How to apply</h2><p>Email <a href="mailto:{DSL[2]}">{DSL[2]}</a> to ask for an application form. Please include your full employment history on the form. We cannot accept a CV on its own.</p>
</div><div class="checks"><h2>Our commitment to safeguarding</h2><p>EsSENDtial is committed to safeguarding and promoting the welfare of children and young people.</p><p>All posts are subject to safer recruitment checks, including an enhanced DBS check with children's barred list check, two references, identity and right to work checks, and online searches for shortlisted candidates. Roles working with children are exempt from the Rehabilitation of Offenders Act 1974.</p><p>Read our <a href="/assets/docs/esd-n03-privacy-notice-for-staff-and-applicants.pdf">privacy notice for applicants</a>.</p></div></div></section>''')
# ---------------- CONTACT ----------------
PAGES['contact'] = ('Contact us', 'Contact EsSENDtial about referrals, careers or general questions.', hero('Contact', 'Get in touch', 'Whether you’re a parent, a carer or a professional, we’re here to answer your questions. Choose the contact below that best fits what you need.') + f'''
<section class="section white"><div class="container"><div class="grid g3">
<div class="card tint-magenta"><h2>Referrals and commissioning</h2><p>Schools and local authorities can contact Gary to discuss support for a young person.</p><p>{DDSL[0]}, Managing Director</p><p><a class="tel" href="tel:07946354737">{DDSL[1]}</a><br><a href="mailto:{REF_EMAIL}">{REF_EMAIL}</a></p><p><strong>Please send referrals by secure email only.</strong></p></div>
<div class="card tint-teal"><h2>General enquiries</h2><p>Contact us here if you have questions about support for your child, working with us or becoming a partner.</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>We aim to reply within 2 working days.</p></div>
<div class="card tint-sun"><h2>Safeguarding</h2><p>If you’re worried about a young person’s safety, call Diana straight away.</p><p>{DSL[0]}, Designated Safeguarding Lead</p><p><a class="tel" href="tel:{DSL[1]}">{DSL[1][:5]} {DSL[1][5:]}</a></p><p><strong>In an emergency, call 999.</strong></p></div></div>
<div class="mt40"><h2>Registered office</h2><p>Essendtial Ltd, 11 Guinions Road, High Wycombe, England, HP13 7NT</p><p>We don’t teach at this address. Please contact us before visiting.</p></div></div></section>''')
# ---------------- POLICIES ----------------
docs = [('Safeguarding and Child Protection Policy', 'ESD-01', 'esd-01-safeguarding-and-child-protection-policy.pdf'), ('Behaviour, Anti-bullying and Physical Intervention Policy', 'ESD-04', 'esd-04-behaviour-anti-bullying-and-physical-intervention-policy.pdf'),
        ('Admissions, Referral and Induction Policy', 'ESD-09', 'esd-09-admissions-referral-and-induction-policy.pdf'), ('Curriculum, Teaching and Assessment Policy', 'ESD-10', 'esd-10-curriculum-teaching-and-assessment-policy.pdf'),
        ('Equality, Diversity and Inclusion Policy', 'ESD-12', 'esd-12-equality-diversity-and-inclusion-policy.pdf'), ('Complaints Policy', 'ESD-13', 'esd-13-complaints-policy.pdf'),
        ('Data Protection and Information Security Policy', 'ESD-14', 'esd-14-data-protection-and-information-security-policy.pdf')]
notices = [('Privacy notice for young people (easy read)', 'ESD-N01', 'esd-n01-privacy-notice-for-learners-easy-read.pdf'), ('Privacy notice for parents and carers', 'ESD-N02', 'esd-n02-privacy-notice-for-parents-and-carers.pdf'), ('Privacy notice for staff and applicants', 'ESD-N03', 'esd-n03-privacy-notice-for-staff-and-applicants.pdf')]
dl = lambda L: '<ul class="doc-list">' + ''.join(f'<li><a href="/assets/docs/{f}"><strong>{t}</strong><span class="meta">{r} · PDF</span></a></li>' for t, r, f in L) + '</ul>'
PAGES['policies'] = ('Policies', 'EsSENDtial policies and privacy notices for families, schools and local authorities.', f'''<section class="page-hero">{bubbles('sm')}<div class="container"><h1>Policies and privacy notices</h1><p class="lead">Find out how we keep young people safe, support their learning and look after personal information.</p></div></section>
<section class="section white"><div class="container narrow"><h2>Policies</h2>{dl(docs)}<h2 class="mt40">Privacy notices</h2>{dl(notices)}
<div class="note note-info formats"><h2>Need a different format?</h2><p>Please <a href="/contact">contact us</a> if you need a policy in easy read, large print or another format.</p></div>
<h2 class="mt40">For schools and local authorities</h2><p>You can request our full set of policies, insurance certificates and written confirmation of staff checks at any time.</p></div></section>''')
# ---------------- COMPLAINTS ----------------
PAGES['complaints'] = ('Complaints', 'How to make a complaint to EsSENDtial and what happens next.', hero('Complaints', 'Tell us if something is not right.', 'You can make a complaint for free in a way that works for you. No one will lose support because you raised a concern.') + f'''
<section class="section white"><div class="container narrow prose">
<div class="note note-danger"><h2>Worried about a young person’s safety?</h2>
<p><strong>In an emergency, call 999.</strong> Don’t wait for the complaints process.</p>
<p>Call Diana Fonseca, our safeguarding lead, on <a href="tel:07711572525">{DSL[1][:5]} {DSL[1][5:]}</a> or Gary Rivera, her deputy for safeguarding, on <a href="tel:07946354737">{DDSL[1]}</a>. You can also contact children’s social care or the police directly.</p></div>
<h2>How to make a complaint</h2>
<p>Speak to any member of our team or contact Diana Fonseca, Deputy Director.</p>
<p class="direct"><a href="tel:07711572525">{DSL[1][:5]} {DSL[1][5:]}</a><br><a href="mailto:{DSL[2]}">{DSL[2]}</a></p>
<p>You can also write to us or ask someone to speak for you. We can write down what you tell us, provide easy-read information or arrange an interpreter.</p>
<p>Please tell us within <strong>three months</strong> of the problem or of finding out about it. We accept later complaints if there’s a good reason.</p>
<div class="note note-info"><h3>What if my complaint is about a director?</h3>
<p>If it’s about Diana Fonseca, contact Gary Rivera, Managing Director, on <a href="tel:07946354737">{DDSL[1]}</a>.</p>
<p>If it’s about Gary Rivera, we pass it to Dominic Taylor, our independent reviewer. You can also contact the school or local authority that arranged the support.</p></div>
<h2>What happens next?</h2>
<div class="steps">
<div class="card outline"><h3>1. We try to resolve the problem</h3><p>We acknowledge your complaint within <strong>3 working days</strong> and tell you who is handling it. We aim to resolve it within <strong>10 working days</strong>.</p><p>Serious complaints and those we can’t resolve quickly go straight to stage 2.</p></div>
<div class="card outline"><h3>2. Formal investigation</h3><p>Someone who wasn’t involved investigates your complaint. We aim to send you a written response within <strong>20 working days</strong> of starting stage 2.</p><p>If we need longer, we’ll explain why, give you a new date and update you at least every 10 working days.</p></div>
<div class="card outline"><h3>3. Independent review</h3><p>If you’re unhappy with the outcome, ask for a review within <strong>10 working days</strong> of receiving our stage 2 response. We accept later requests if there’s a good reason.</p><p>Dominic Taylor carries out the review. You can call him on <a href="tel:07921073430">07921 073430</a>. We aim to respond within <strong>20 working days</strong>.</p></div>
</div>
<h2>Who else can I contact?</h2>
<p>You can also complain directly to the school or local authority that arranged the support.</p>
<div class="btn-row"><a class="btn btn-primary" href="/assets/docs/esd-13-complaints-policy.pdf">Read the complaints policy (PDF)</a></div></div></section>''')
# ---------------- PRIVACY ----------------
PAGES['privacy'] = ('Privacy', 'How the EsSENDtial website handles personal information. No cookies, no tracking.', hero('Privacy', 'Website privacy.', 'This page explains how this website handles information. Our full privacy notices explain how we use information about young people, families and staff.') + f'''
<section class="section white"><div class="container narrow prose">
<h2>Who we are</h2><p>Essendtial Ltd, trading as EsSENDtial (company number 16502225), registered office 11 Guinions Road, High Wycombe, England, HP13 7NT. Registered with the Information Commissioner's Office, reference ZC318481. Data protection lead: Gary Rivera, <a href="mailto:{REF_EMAIL}">{REF_EMAIL}</a>.</p>
<h2>Cookies and tracking</h2><p>This website does not use cookies, analytics or tracking, and it does not load fonts or scripts from other companies. That is why you have not been asked to accept cookies.</p>
<h2>Hosting</h2><p>The website is hosted by Vercel Inc. Like all web hosts, Vercel's servers briefly process technical information such as your IP address so that pages can be delivered and the service protected from attack. We do not use this information to identify you.</p>
<h2>When you contact us</h2><p>If you email or phone us, we use your details only to reply and, where relevant, to handle a referral, job application or complaint, as explained in our privacy notices.</p>
<h2>Full privacy notices</h2><ul><li><a href="/assets/docs/esd-n01-privacy-notice-for-learners-easy-read.pdf">Young people (easy read)</a></li><li><a href="/assets/docs/esd-n02-privacy-notice-for-parents-and-carers.pdf">Parents and carers</a></li><li><a href="/assets/docs/esd-n03-privacy-notice-for-staff-and-applicants.pdf">Staff and job applicants</a></li></ul>
<h2>Your rights and complaints</h2><p>You can ask to see, correct or delete your information. Contact us as above. You can also complain to the Information Commissioner's Office at <a href="https://ico.org.uk/make-a-complaint/">ico.org.uk/make-a-complaint</a> or on 0303 123 1113.</p></div></section>''')
# ---------------- ACCESSIBILITY ----------------
PAGES['accessibility'] = ('Accessibility', 'Accessibility statement for the EsSENDtial website.', f'''<section class="page-hero">{bubbles('sm')}<div class="container"><h1>Accessibility statement</h1><p class="lead">We want everyone to be able to use our website. If you find a page difficult to use or need a document in a different format, please tell us.</p></div></section>
<section class="section white"><div class="container narrow prose">
<div class="note note-info"><h2>Need a document in another format?</h2>
<p>Some PDF and Word documents may be difficult to use with a screen reader.</p>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with the name of the document and the format you need, such as easy read, large print or plain text.</p>
<p>We’ll send it to you within <strong>5 working days</strong>.</p></div>
<h2>Using this website</h2>
<ul>
<li>Press <strong>Tab</strong> when you first open a page to find the “Skip to main content” link. Press <strong>Enter</strong> to go straight to the main text.</li>
<li>As you move through links and buttons with your keyboard, an outline shows where you are.</li>
<li>You can use your browser’s zoom controls to make the text larger.</li>
<li>We use Atkinson Hyperlegible, a font designed for people with low vision.</li>
<li>If you turn on reduced motion on your device, the website switches off animations.</li>
</ul>
<h2>Tell us about a problem</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> and tell us what you found difficult. If you can, include the page link so we can find the problem.</p>
<div class="standard"><h2>Our accessibility aim</h2>
<p>We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA.</p>
<p>Statement prepared in December 2026.</p></div></div></section>''')
# ---------------- EDUCATIONAL PARTNERS ----------------
PAGES['partners'] = ('Educational Partners &amp; Course Providers',
    'Explore distance learning courses from Open Study College.',
    f'''<section class="page-hero partners-hero">{bubbles('sm')}<div class="container">
<span class="eyebrow">Our educational partner</span>
<h1>Learning with Open Study College</h1>
</div></section>
<section class="section white partners-body" aria-label="Open Study College"><div class="container narrow prose">
<img src="/assets/img/open-study-college.jpg" alt="Open Study College" width="1536" height="172">
<p>At esSENDtial, we start with what each young person enjoys and what they want to achieve. For some, that might mean working towards a GCSE. For others, it might mean learning practical skills for a job.</p>
<p>Our partner, Open Study College, has supported <strong>over 150,000 learners</strong>. It offers <strong>more than 700 distance learning courses</strong> in subjects including accounting, IT, beauty therapy and childcare.</p>
<p>Open Study College can send you printed course materials or give you access to them online.</p>
<p>Our esSENDtial tutors will work through the materials with you at your pace. They’ll explain each topic and help you practise the skills you need to complete your course or earn your qualification.</p>
<section class="pathways" aria-labelledby="pathways">
<h2 id="pathways">What can I study?</h2>
<p>Here are some of the options available through Open Study College.</p>
<ul>
<li><strong>Pearson Edexcel Functional Skills</strong> in <a href="https://www.openstudycollege.com/collections/functional-skills">English and Maths</a></li>
<li><strong>GCSEs and A Levels</strong></li>
<li><strong><a href="https://www.openstudycollege.com/collections/ncfe-cache">NCFE CACHE qualifications</a></strong> in childcare, education, and health and social care</li>
<li><strong>Vocational qualifications</strong> that develop practical skills for work</li>
</ul>
</section>
<section class="pathways">
<h2>How do exams work?</h2>
<p>Exam arrangements depend on the course. For GCSEs and A Levels, you usually sit your exams in person at an approved exam centre.</p>
<p><a href="https://www.openstudycollege.com/how-it-works">Check study and exam options with Open Study College</a></p>
</section>
<section class="pathways">
<h2>Who awards the qualification?</h2>
<p>Open Study College provides the course. The awarding body for that course issues the qualification. esSENDtial does not award qualifications.</p>
</section>
<a class="btn btn-primary" href="https://www.openstudycollege.com/">Visit Open Study College</a>
</div></section>''')

# ---------------- 404 ----------------
PAGES['404'] = ('Page not found', 'Page not found.', hero('Error 404', 'Sorry, we can\'t find that page.', 'It may have moved. Try the menu above, or go back to the <a href="/">home page</a>.'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for slug, (title, desc, body) in PAGES.items():
        open(os.path.join(here, f'{slug}.html'), 'w').write(layout(slug, title, desc, body))
    urls = [s for s in PAGES if s != '404'] + ['videos']
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}{"/" if s=="index" else "/"+s}</loc></url>\n' for s in urls) + '</urlset>\n'
    open(os.path.join(here, 'sitemap.xml'), 'w').write(sm)
    print('built', len(PAGES), 'pages')
