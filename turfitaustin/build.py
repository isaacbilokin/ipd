#!/usr/bin/env python3
"""Build the turfitaustin.com static site into ./site from business.json + content.py.

Usage: python3 build.py
"""
import datetime
import html
import json
import os
import shutil

from content import HOME_FAQS, POSTS, REVIEWS, SERVICES

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
B = json.load(open(os.path.join(ROOT, "business.json")))
BASE = f"https://{B['domain']}"
TODAY = datetime.date.today().isoformat()
e = html.escape

FONTS = ("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800"
         "&family=DM+Sans:opsz,wght@9..40,400;9..40,600;9..40,700&family=Caveat:wght@600&display=swap")

# ---------------------------------------------------------------- icons / art
ICONS = {
    "lawn": '<path d="M3 20h18M5 20c0-4 1-7 2-9M9 20c0-5 .5-8 1.5-11M13 20c0-5 1-9 2.5-12M17 20c0-4 .5-6 2-8"/>',
    "paw": '<circle cx="7" cy="9" r="2"/><circle cx="12" cy="6.5" r="2"/><circle cx="17" cy="9" r="2"/><path d="M12 12c-3 0-5.5 3-5.5 5.2 0 1.6 1.4 2.3 2.8 2l2.7-.7 2.7.7c1.4.3 2.8-.4 2.8-2C17.5 15 15 12 12 12z"/>',
    "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/><path d="M9.5 14.5a2.5 2.5 0 0 0 2.5 2.5"/>',
    "flag": '<path d="M7 21V3l10 4-10 4"/><ellipse cx="12" cy="20.5" rx="7" ry="1.5"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "star": '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
    "check": '<path d="M4 12.5l5 5L20 6.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "pin": '<path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
}


def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def stars(n=5):
    return '<span class="stars" aria-label="5 out of 5 stars">' + "".join(
        f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS["star"]}</svg>' for _ in range(n)) + "</span>"


# Grass-blade edge used on top of every green band (signature detail).
GRASS_EDGE = ('<svg class="grass-edge" viewBox="0 0 1200 40" preserveAspectRatio="none" aria-hidden="true">'
              '<path d="M0 40 L0 22 ' + " ".join(
                  f"L{x} {22 - (9 if i % 3 == 0 else 5 if i % 3 == 1 else 13)} L{x + 6} 24"
                  for i, x in enumerate(range(6, 1200, 14))) + ' L1200 22 L1200 40 Z"/></svg>')

HERO_ART = """<svg class="hero-art" viewBox="0 0 520 440" role="img" aria-label="Illustration of a Texas backyard with fresh green turf, a wood fence and a happy dog">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE7EF"/><stop offset="1" stop-color="#F6EBD2"/></linearGradient>
    <linearGradient id="turf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4FA05A"/><stop offset="1" stop-color="#2F7D3B"/></linearGradient>
    <clipPath id="arch"><path d="M20 440V200C20 95 130 20 260 20s240 75 240 180v240z"/></clipPath>
  </defs>
  <g clip-path="url(#arch)">
    <rect width="520" height="440" fill="url(#sky)"/>
    <circle class="sun-spin" cx="400" cy="110" r="44" fill="#F4B860"/>
    <path d="M0 250 C90 205 170 225 260 200 S430 190 520 215 V300H0z" fill="#9DB88A" opacity=".55"/>
    <path d="M0 270 C110 240 210 260 300 240 S450 235 520 250 V320H0z" fill="#7FA36D" opacity=".6"/>
    <g fill="#B98552" stroke="#8A5E35" stroke-width="2">
      <rect x="0" y="236" width="520" height="12"/><rect x="0" y="270" width="520" height="10"/>
      <g id="pk">""" + "".join(f'<rect x="{x}" y="220" width="22" height="84" rx="3"/>' for x in range(4, 520, 28)) + """</g>
    </g>
    <g class="oak"><path d="M92 300c4-40 2-70-6-96M92 250c14-16 30-22 46-24M88 230c-14-10-28-12-40-10" stroke="#6B4A2B" stroke-width="10" fill="none" stroke-linecap="round"/>
      <g fill="#4F7F3E"><circle cx="60" cy="190" r="42"/><circle cx="110" cy="170" r="50"/><circle cx="160" cy="200" r="36"/><circle cx="90" cy="215" r="34"/></g>
      <g fill="#6A9A50" opacity=".8"><circle cx="100" cy="155" r="22"/><circle cx="55" cy="178" r="16"/><circle cx="150" cy="188" r="15"/></g></g>
    <rect x="0" y="300" width="520" height="140" fill="url(#turf)"/>
    <g stroke="#3E9049" stroke-width="2" stroke-linecap="round" opacity=".8">""" + "".join(
        f'<path d="M{x} {318 + (x * 7) % 110} l3 -9"/>' for x in range(12, 520, 23)) + """</g>
    <path d="M60 440 C120 380 210 360 300 372 S420 400 470 440Z" fill="#EADBC0" opacity=".9"/>
    <g class="dog">
      <ellipse cx="300" cy="402" rx="62" ry="8" fill="#1F5A2A" opacity=".25"/>
      <path d="M250 360c0-22 20-34 48-34h20c12 0 20 8 20 20v32h-10v-18h-50v18h-10v-18c-10 0-18-0-18 0z" fill="#C9874B"/>
      <path d="M248 368l-4 32h10l6-26zM330 370l4 30h-10l-6-26z" fill="#B47640"/>
      <path d="M262 364l-2 36h10l4-30zM318 366l2 34h-10l-4-30z" fill="#C9874B"/>
      <path d="M326 330c4-16 18-26 30-22 10 3 14 14 10 24-3 8-12 12-22 11z" fill="#C9874B"/>
      <path d="M347 309c2-9 10-14 14-10 3 3 0 11-6 15z" fill="#8F5A2C"/>
      <circle cx="356" cy="322" r="2.6" fill="#17251B"/><circle cx="367" cy="330" r="2.6" fill="#17251B"/>
      <path class="tail" d="M252 344c-14-6-20-18-16-26" stroke="#C9874B" stroke-width="8" fill="none" stroke-linecap="round"/>
      <path d="M332 338h14" stroke="#E8743B" stroke-width="5" stroke-linecap="round"/>
    </g>
    <circle cx="118" cy="392" r="13" fill="#F4E04D" stroke="#C9B52E" stroke-width="2"/>
  </g>
  <path d="M20 440V200C20 95 130 20 260 20s240 75 240 180v240" fill="none" stroke="#17251B" stroke-width="4"/>
</svg>"""

# Before/after art for the drag slider. Same yard: mud vs turf.
def yard_svg(kind):
    ground = ("#8A6A45", "#7A5C3A") if kind == "before" else ("#4FA05A", "#2F7D3B")
    extras = ("".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r/3:.1f}" fill="#5E472C" opacity=".7"/>'
                      for x, y, r in [(120, 300, 40), (330, 340, 55), (520, 290, 30), (640, 360, 46), (230, 380, 28)])
              + "".join(f'<path d="M{x} {y} l4 -10 l4 10" stroke="#9AA25A" stroke-width="2" fill="none"/>'
                        for x, y in [(80, 260), (420, 270), (600, 320), (700, 280)])
              + '<text x="40" y="70" font-family="Caveat,cursive" font-size="34" fill="#5E472C">before: mud season</text>')
    if kind == "after":
        extras = ("".join(f'<path d="M{x} {250 + (x * 13) % 160} l3 -10" stroke="#3E9049" stroke-width="2" stroke-linecap="round"/>'
                          for x in range(10, 760, 17))
                  + '<text x="470" y="70" font-family="Caveat,cursive" font-size="34" fill="#1F5A2A">after: TURFit</text>')
    return (f'<svg viewBox="0 0 760 440" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            f'<rect width="760" height="440" fill="#CFE7EF"/>'
            f'<g fill="#B98552" stroke="#8A5E35" stroke-width="2">'
            + "".join(f'<rect x="{x}" y="120" width="26" height="110" rx="3"/>' for x in range(4, 760, 32))
            + f'</g><rect x="0" y="140" width="760" height="12" fill="#A97745"/>'
              f'<rect x="0" y="230" width="760" height="210" fill="{ground[0]}"/>'
              f'<rect x="0" y="330" width="760" height="110" fill="{ground[1]}" opacity=".6"/>'
              f'<rect x="300" y="380" width="160" height="60" fill="#D8CBB3"/>{extras}</svg>')


# ---------------------------------------------------------------- schema
def business_node():
    return {
        "@type": "HomeAndConstructionBusiness",
        "additionalType": "https://www.wikidata.org/wiki/Q1137917",
        "@id": f"{BASE}/#business",
        "name": B["brand"],
        "description": "Locally owned, native-Texan artificial turf installer serving Austin, Travis County and Central Texas.",
        "url": f"{BASE}/",
        "image": f"{BASE}/assets/img/og.png",
        "logo": f"{BASE}/assets/img/favicon.svg",
        "telephone": B["phone_e164"],
        "priceRange": "$$",
        "areaServed": [{"@type": "AdministrativeArea", "name": f"{B['county']}, {B['state']}"},
                       {"@type": "AdministrativeArea", "name": f"{B['region']}, {B['state']}"}]
                      + [{"@type": "City", "name": f"{a}, {B['state']}"} for a in B["areas"]],
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification", "dayOfWeek": B["hours"]["days"],
            "opens": B["hours"]["opens"], "closes": B["hours"]["closes"]}],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": B["rating"],
                            "reviewCount": B["review_count"], "bestRating": "5"},
        "sameAs": [B["gbp_url"], B["maps_cid_url"]],
        "knowsAbout": ["Artificial turf installation", "Pet turf", "Synthetic grass", "Putting greens", "Yard drainage"],
    }


def crumbs_node(items):
    out = []
    for i, (name, url) in enumerate(items, 1):
        node = {"@type": "ListItem", "position": i, "name": name}
        if url:
            node["item"] = BASE + url
        out.append(node)
    return {"@type": "BreadcrumbList", "itemListElement": out}


def faq_node(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def ld(nodes):
    return ('<script type="application/ld+json">'
            + json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False)
            + "</script>")


# ---------------------------------------------------------------- chrome
def tel(cls="btn btn-primary", label=None):
    return f'<a class="{cls}" href="tel:{B["phone_e164"]}">{icon("phone")} {label or B["phone_display"]}</a>'


def head(title, desc, path, nodes, robots="index,follow"):
    nav = "".join(f'<a href="/services/{s["slug"]}">{e(s["name"])}</a>' for s in SERVICES)
    return f"""<!doctype html>
<html lang="en-US" class="no-js">
<head>
<meta charset="utf-8">
<script>document.documentElement.className='js'</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}/assets/img/og.png">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(B['brand'])}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="US-TX">
<meta name="geo.placename" content="Austin">
<meta name="theme-color" content="#2F7D3B">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/css/styles.css">
<!-- TODO: replace {B['ga4_id']} with the real GA4 measurement ID in business.json -->
<script async src="https://www.googletagmanager.com/gtag/js?id={B['ga4_id']}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{B['ga4_id']}');</script>
{ld(nodes)}
</head>
<body>
<a class="visually-hidden" href="#main">Skip to content</a>
<div class="topbar"><div class="container">
  <span>{stars()} <b>{B['rating']}</b> on Google &middot; {B['review_count']} reviews</span>
  <span class="hide-sm">{icon('clock')} Calls answered 24/7 &middot; Locally owned, native Texans</span>
</div></div>
<header class="site-header">
  <div class="container">
    <a class="logo" href="/" aria-label="{e(B['brand'])} home">
      <svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#2F7D3B"/><path d="M8 31c2-7 3-12 3-17M15 31c0-8 1-13 3-19M22 31c0-9 2-14 4-20M29 31c0-6 1-10 4-14" stroke="#FBF7EE" stroke-width="3" stroke-linecap="round" fill="none"/></svg>
      <span class="logo-word">TURF<em>it</em></span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav"><span></span><span class="visually-hidden">Menu</span></button>
    <nav id="site-nav" aria-label="Main">
      <div class="dd"><a href="/#services" class="dd-top">Services</a><div class="dd-menu">{nav}</div></div>
      <a href="/service-areas">Areas</a>
      <a href="/reviews">Reviews</a>
      <a href="/about">About</a>
      <a href="/blog">Turf tips</a>
      <a class="nav-cta" href="/contact">Free quote</a>
    </nav>
    {tel("header-call")}
  </div>
</header>
<main id="main">
"""


def foot():
    svc = "".join(f'<li><a href="/services/{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES)
    areas = ", ".join(B["areas"][:10])
    return f"""</main>
<section class="cta-band">
  {GRASS_EDGE}
  <div class="container cta-inner reveal">
    <div>
      <p class="note">no pressure, just a tape measure</p>
      <h2>Ready to stop watering the lawn?</h2>
      <p>Call or text for a free walkthrough. We'll measure, bring samples and leave you a written quote.</p>
    </div>
    <div class="cta-actions">{tel("btn btn-sun")}<a class="btn btn-ghost-light" href="/contact">Request a quote online</a></div>
  </div>
</section>
<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <a class="logo logo-light" href="/"><span class="logo-word">TURF<em>it</em></span></a>
      <p>Artificial turf installation for Austin, {B['county']} and {B['region']}. Locally owned by native Texans.</p>
      <p>{tel("footer-call")}<br>{icon('clock')} {B['hours_note']}</p>
    </div>
    <div><h3>Services</h3><ul>{svc}</ul></div>
    <div><h3>Company</h3><ul>
      <li><a href="/about">About &amp; our process</a></li><li><a href="/reviews">Reviews</a></li>
      <li><a href="/service-areas">Service areas</a></li><li><a href="/faq">FAQ</a></li>
      <li><a href="/blog">Turf tips</a></li><li><a href="/contact">Contact</a></li></ul></div>
    <div><h3>Where we work</h3><p class="small">{e(areas)} and the rest of {B['region']}.</p>
      <p><a class="g-link" href="{B['gbp_url']}" rel="noopener" target="_blank">{stars()} See us on Google</a></p></div>
  </div>
  <div class="container footer-bottom">
    <span>&copy; {datetime.date.today().year} {e(B['legal_name'])}. All rights reserved.</span>
    <span><a href="/privacy">Privacy</a> &middot; <a href="/terms">Terms</a></span>
    <span class="signoff">Made in Texas, watered never.</span>
  </div>
</footer>
<a class="mobile-call" href="tel:{B['phone_e164']}">{icon('phone')} Call for a free quote</a>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""


def breadcrumbs(items):
    parts = []
    for name, url in items:
        parts.append(f'<a href="{url}">{e(name)}</a>' if url else f'<span aria-current="page">{e(name)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(parts) + "</nav>"


def page_hero(crumbs, h1, lede, note=None):
    n = f'<p class="note">{e(note)}</p>' if note else ""
    return f"""<section class="page-hero"><div class="container">
  {breadcrumbs(crumbs)}{n}
  <h1>{e(h1)}</h1>
  <p class="lede">{e(lede)}</p>
  <div class="hero-actions">{tel()}<a class="btn btn-outline" href="/contact">Get a free quote</a></div>
</div></section>"""


def faq_list(faqs):
    return '<div class="faq">' + "".join(
        f'<details class="reveal"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs) + "</div>"


def review_cards(items):
    return "".join(
        f'<figure class="review reveal">{stars()}<blockquote>{e(t)}</blockquote>'
        f'<figcaption><span class="avatar" aria-hidden="true">{e(n[0])}</span>{e(n)} <small>via Google</small></figcaption></figure>'
        for n, t in items)


def quote_form(source):
    svc_opts = "".join(f'<option>{e(s["name"])}</option>' for s in SERVICES)
    return f"""<form class="quote-form" action="https://formsubmit.co/{B['lead_email']}" method="POST">
  <input type="hidden" name="_subject" value="New TURFit quote request ({e(source)})">
  <input type="hidden" name="_next" value="{BASE}/contact?sent=1">
  <input type="hidden" name="_template" value="table">
  <input type="text" name="_honey" class="visually-hidden" tabindex="-1" autocomplete="off">
  <div class="row">
    <label>Name<input name="name" autocomplete="name" required></label>
    <label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
  </div>
  <div class="row">
    <label>Email<input name="email" type="email" autocomplete="email"></label>
    <label>ZIP code<input name="zip" inputmode="numeric" pattern="[0-9]{{5}}" autocomplete="postal-code"></label>
  </div>
  <label>What do you need?<select name="service"><option value="">Choose one</option>{svc_opts}<option>Not sure yet</option></select></label>
  <label>Rough size (optional)<input name="size" placeholder="e.g. backyard about 30 x 40 ft"></label>
  <label>Anything we should know?<textarea name="message" rows="4" placeholder="Dogs, drainage problems, HOA, timing..."></textarea></label>
  <button class="btn btn-primary btn-block" type="submit">Send my quote request</button>
  <p class="small muted">We'll call or text you back, usually the same day. No spam, ever.</p>
</form>"""


# ---------------------------------------------------------------- pages
def page_home():
    svc_cards = "".join(f"""<a class="svc-card reveal" href="/services/{s['slug']}">
  <span class="svc-ico">{icon(s['icon'])}</span><h3>{e(s['name'])}</h3><p>{e(s['short'])}</p><span class="more">See how we do it &rarr;</span></a>""" for s in SERVICES)
    steps = [("Call or text", "Tell us about the yard. We answer around the clock and set up a walkthrough fast."),
             ("Walkthrough & quote", "We measure, check drainage and bring turf samples to feel in your own yard. You get a written quote."),
             ("Prep the ground", "Old grass out, grade set, base compacted, weed barrier down. This is where turf lasts or fails."),
             ("Lay, seam & groom", "Turf rolled out, seams glued and nailed, edges staked, infill brushed in. Most yards: one to three days.")]
    step_html = "".join(f'<li class="stake reveal"><span class="num">{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>'
                        for i, (t, d) in enumerate(steps, 1))
    nodes = [business_node(),
             {"@type": "WebSite", "@id": f"{BASE}/#website", "url": f"{BASE}/", "name": B["brand"], "publisher": {"@id": f"{BASE}/#business"}},
             faq_node(HOME_FAQS)]
    h = head("Artificial Turf Installation Austin TX | TURFit | (512) 522-0663",
             "Locally owned artificial turf installers in Austin and Central Texas. Pet turf, dog runs, problem yards and putting greens. 5.0 on Google. Free quotes, calls answered 24/7.",
             "/", nodes)
    body = f"""
<section class="hero"><div class="container hero-grid">
  <div class="hero-copy">
    <p class="eyebrow">{icon('pin')} Austin &middot; {B['county']} &middot; {B['region']}</p>
    <h1>Green grass all year. <span class="hl">Zero</span> watering days.</h1>
    <p class="lede">TURFit installs artificial turf for patchy yards, muddy dog runs and side yards that flood. We're a locally owned crew of native Texans: fast to answer, straight on price, and quick to install.</p>
    <div class="hero-actions">{tel()}<a class="btn btn-outline" href="/contact">Get a free quote</a></div>
    <ul class="trust">
      <li>{icon('star')} <b>{B['rating']}</b>&nbsp;on Google ({B['review_count']} reviews)</li>
      <li>{icon('clock')} Calls answered 24/7</li>
      <li>{icon('check')} Most installs in 1&ndash;3 days</li>
    </ul>
  </div>
  <div class="hero-visual reveal">{HERO_ART}
    <div class="sticker"><b>Dog</b> approved</div>
    <div class="hero-review">{stars()}<p>Patchy yard to a dog-friendly space in two days.</p><small>Kenzie C., Google review</small></div>
  </div>
</div></section>

<section class="ticker" aria-label="What customers mention most"><div class="ticker-track">
  <span>Fast replies</span><span>Honest pricing</span><span>Quick installs</span><span>Dog friendly</span><span>No more mud</span><span>Water saving</span><span>Native Texans</span>
  <span aria-hidden="true">Fast replies</span><span aria-hidden="true">Honest pricing</span><span aria-hidden="true">Quick installs</span><span aria-hidden="true">Dog friendly</span><span aria-hidden="true">No more mud</span><span aria-hidden="true">Water saving</span><span aria-hidden="true">Native Texans</span>
</div></section>

<section id="services" class="section"><div class="container">
  <div class="section-head reveal"><p class="note">what we install</p><h2>Turf for every corner of the yard</h2>
  <p>From the front lawn the HOA cares about to the dog run nobody sees, we build each area for how it's actually used.</p></div>
  <div class="svc-grid">{svc_cards}</div>
</div></section>

<section class="section alt"><div class="container ba-grid">
  <div class="reveal"><p class="note">drag the handle</p><h2>Same yard, one week apart</h2>
  <p>The usual Austin story: a dog, a shady corner, a clay patch that holds water. Grass gives up, mud takes over. We regrade, build a draining base and lay turf, and the yard is usable again the same week.</p>
  <p class="small muted">Illustration. Real job photos are on our <a href="{B['gbp_url']}" target="_blank" rel="noopener">Google profile</a>.</p></div>
  <div class="ba reveal" style="--pos:50%">
    <div class="ba-layer">{yard_svg('before')}</div>
    <div class="ba-layer ba-after">{yard_svg('after')}</div>
    <input type="range" min="0" max="100" value="50" aria-label="Compare before and after">
    <span class="ba-handle" aria-hidden="true"></span>
  </div>
</div></section>

<section class="section"><div class="container calc-grid">
  <div class="reveal"><p class="note">quick math</p><h2>How much water is your lawn drinking?</h2>
  <p>One inch of water on one square foot is about 0.62 gallons. Austin limits sprinklers to a once-a-week schedule, and a lawn in full sun often needs about an inch a week in summer. Put in your numbers.</p>
  <p class="small muted">Estimate only. Your actual use depends on grass type, shade, soil and your controller. See <a href="https://www.austintexas.gov/department/find-your-watering-day" target="_blank" rel="noopener">Austin Water's schedule</a>.</p></div>
  <div class="calc reveal" data-calc>
    <label>Lawn size (sq ft) <output data-out="sqft">1,500</output><input type="range" min="200" max="6000" step="100" value="1500" data-in="sqft"></label>
    <label>Inches of water per week <output data-out="inch">1.0</output><input type="range" min="0.25" max="1.5" step="0.25" value="1" data-in="inch"></label>
    <label>Weeks of watering a year <output data-out="weeks">26</output><input type="range" min="8" max="52" step="1" value="26" data-in="weeks"></label>
    <div class="calc-result"><span>Your lawn uses roughly</span><b data-out="gal">24,300</b><span>gallons a year</span></div>
  </div>
</div></section>

<section class="section green">{GRASS_EDGE}<div class="container">
  <div class="section-head reveal"><p class="note light">how it goes</p><h2>From first call to finished yard</h2></div>
  <ol class="stakes">{step_html}</ol>
</div></section>

<section class="section"><div class="container">
  <div class="section-head reveal"><p class="note">straight from Google</p><h2>{B['rating']} stars from every review so far</h2>
  <p>All {B['review_count']} of our Google reviews are five stars. Here's what people bring up.</p></div>
  <div class="reviews-grid">{review_cards(REVIEWS[:6])}</div>
  <p class="center"><a class="btn btn-outline" href="/reviews">Read all {B['review_count']} reviews</a></p>
</div></section>

<section class="section alt"><div class="container why-grid">
  <div class="reveal"><p class="note">why TURFit</p><h2>Local crew, short answers, clean work</h2>
  <ul class="ticks">
    <li>{icon('check')}<span><b>Native Texans, locally owned.</b> We know clay, caliche and what August does to a yard.</span></li>
    <li>{icon('check')}<span><b>We pick up.</b> The phone is answered 24/7, and emails usually get a reply within the hour.</span></li>
    <li>{icon('check')}<span><b>Honest quotes.</b> Written, itemized and explained. No pressure to sign on the spot.</span></li>
    <li>{icon('check')}<span><b>Fast installs.</b> Most yards take one to three days once materials arrive.</span></li>
    <li>{icon('check')}<span><b>Built for dogs and kids.</b> Drainage first, then turf.</span></li>
  </ul></div>
  <div class="areas-card reveal"><h3>{icon('pin')} Where we work</h3>
    <ul class="chips">{''.join(f'<li>{e(a)}</li>' for a in B['areas'])}</ul>
    <a class="more" href="/service-areas">All service areas &rarr;</a></div>
</div></section>

<section class="section"><div class="container narrow">
  <div class="section-head reveal"><p class="note">good questions</p><h2>Turf questions we hear every week</h2></div>
  {faq_list(HOME_FAQS)}
  <p class="center"><a href="/faq" class="more">More answers &rarr;</a></p>
</div></section>
"""
    return h + body + foot()


def page_service(s):
    others = "".join(f'<li><a href="/services/{o["slug"]}">{icon(o["icon"])} {e(o["name"])}</a></li>' for o in SERVICES if o is not s)
    secs = "".join(f'<h2>{e(t)}</h2>' + "".join(f"<p>{e(p)}</p>" for p in ps) for t, ps in s["sections"])
    inc = "".join(f'<li>{icon("check")}<span>{e(i)}</span></li>' for i in s["includes"])
    path = f"/services/{s['slug']}"
    nodes = [business_node(),
             {"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"],
              "provider": {"@id": f"{BASE}/#business"}, "url": BASE + path,
              "areaServed": [{"@type": "City", "name": f"{a}, {B['state']}"} for a in B["areas"]]},
             crumbs_node([("Home", "/"), ("Services", "/#services"), (s["name"], None)]),
             faq_node(s["faqs"])]
    h = head(s["title"], s["desc"], path, nodes)
    body = page_hero([("Home", "/"), ("Services", "/#services"), (s["name"], None)], s["h1"], s["lede"], note=s["short"])
    body += f"""<section class="section"><div class="container two-col">
  <article class="prose reveal">{secs}
    <h2>Questions about {e(s['name'].lower())}</h2>{faq_list(s['faqs'])}
  </article>
  <aside class="side">
    <div class="side-card reveal"><h3>What's included</h3><ul class="ticks small">{inc}</ul>{tel('btn btn-primary btn-block')}<a class="btn btn-outline btn-block" href="/contact">Request a quote</a></div>
    <div class="side-card reveal">{stars()}<p class="mt">{e(REVIEWS[SERVICES.index(s) % len(REVIEWS)][1])}</p><small>{e(REVIEWS[SERVICES.index(s) % len(REVIEWS)][0])}, Google review</small></div>
    <div class="side-card reveal"><h3>Other services</h3><ul class="side-links">{others}</ul></div>
  </aside>
</div></section>"""
    return h + body + foot()


def page_areas():
    blurbs = {
        "Austin": "From Mueller to South Lamar, small city lots with big dogs are our bread and butter.",
        "Round Rock": "Newer subdivisions with HOA rules. We'll prep the layout and product sheets for your application.",
        "Cedar Park": "Rocky, shallow soil over limestone. Base prep here is about leveling, not digging deep.",
        "Pflugerville": "Blackland clay that swells when wet and cracks in drought. Drainage-first installs matter.",
        "Georgetown": "Large backyards and lots of retirees who are done mowing in July.",
        "Leander": "New builds where the builder's sod never took. We pull it and start over properly.",
        "Lakeway": "Hillside lots and slopes. Stepped, anchored bases that stay put in storms.",
        "Dripping Springs": "Acreage homes that want a clean, green area near the house without the water bill.",
    }
    cards = "".join(f'<div class="area-card reveal"><h3>{icon("pin")} {e(a)}, TX</h3><p>{e(blurbs.get(a, "Artificial turf, pet turf and problem-yard fixes for homes in " + a + "."))}</p></div>'
                    for a in B["areas"])
    nodes = [business_node(), crumbs_node([("Home", "/"), ("Service areas", None)])]
    h = head("Artificial Turf Service Areas | Austin & Central Texas | TURFit",
             "TURFit installs artificial turf across Austin, Travis County and Central Texas: Round Rock, Cedar Park, Pflugerville, Georgetown, Leander, Lakeway and more.",
             "/service-areas", nodes)
    body = page_hero([("Home", "/"), ("Service areas", None)], "Artificial turf across Austin and Central Texas",
                     f"We're based in the Austin area and work throughout {B['county']} and the surrounding Central Texas towns. Soil changes a lot from one side of town to the other, and we plan each base for it.")
    body += f"""<section class="section"><div class="container">
  <div class="area-grid">{cards}</div>
  <p class="center mt">Don't see your town? We cover most of {B['region']}. {tel('inline-call')}</p>
</div></section>"""
    return h + body + foot()


def page_reviews():
    nodes = [business_node(), crumbs_node([("Home", "/"), ("Reviews", None)])]
    h = head("TURFit Reviews | 5.0 Stars on Google | Austin Artificial Turf",
             f"Read what Austin homeowners say about TURFit. {B['rating']} stars from {B['review_count']} Google reviews for artificial turf and pet turf installs.",
             "/reviews", nodes)
    body = page_hero([("Home", "/"), ("Reviews", None)], f"{B['rating']} stars from {B['review_count']} Google reviews",
                     "Every review we've received on Google so far is five stars. Here's a summary of each one. Read them in full on our Google profile.")
    body += f"""<section class="section"><div class="container">
  <div class="reviews-grid">{review_cards(REVIEWS)}</div>
  <div class="center mt"><a class="btn btn-primary" href="{B['gbp_reviews_url']}" target="_blank" rel="noopener">Read the full reviews on Google</a>
  <p class="small muted mt">Customer comments are summarized. Worked with us? We'd love a review on Google.</p></div>
</div></section>"""
    return h + body + foot()


def page_about():
    nodes = [business_node(), crumbs_node([("Home", "/"), ("About", None)])]
    h = head("About TURFit | Locally Owned Austin Turf Installers",
             "TURFit is a locally owned, native-Texan artificial turf company in Austin. Fast replies, honest pricing and installs built on a proper base.",
             "/about", nodes)
    body = page_hero([("Home", "/"), ("About", None)], "Native Texans who'd rather you never water a lawn again",
                     "TURFit is a locally owned turf company serving Austin and Central Texas. We started it because too many yards here were fighting a losing battle with heat, drought rules and dogs.")
    body += f"""<section class="section"><div class="container two-col">
  <article class="prose reveal">
    <h2>What we care about</h2>
    <p>Three things come up again and again in our reviews: we answer fast, we explain the options plainly, and we finish quickly. That's on purpose. Getting a yard redone shouldn't mean chasing a contractor for a callback.</p>
    <p>We're from here, so we know the ground. West of MoPac you hit limestone a few inches down. East of I-35 it's clay that swells and shrinks with every rain. The turf on top is the easy part. The base underneath decides whether the yard still looks right in five summers.</p>
    <h2>How a TURFit job runs</h2>
    <ol class="numbered">
      <li><b>Walkthrough.</b> We measure, look at where water goes, note trees and sprinklers, and bring samples.</li>
      <li><b>Written quote.</b> Itemized, with the exact turf product named so you can look it up.</li>
      <li><b>Prep day.</b> Excavation, grading, base, compaction, weed barrier.</li>
      <li><b>Install day.</b> Turf, seams, edges, infill, cleanup and haul-off.</li>
      <li><b>Walk-around.</b> We go over the yard with you and leave simple care notes.</li>
    </ol>
    <!-- TODO: add owner name, photo and short story once provided -->
  </article>
  <aside class="side">
    <div class="side-card reveal"><h3>Quick facts</h3><ul class="ticks small">
      <li>{icon('check')}<span>Locally owned and operated</span></li>
      <li>{icon('check')}<span>Native Texans</span></li>
      <li>{icon('check')}<span>{B['rating']} stars on Google</span></li>
      <li>{icon('check')}<span>Phone answered 24/7</span></li>
      <li>{icon('check')}<span>Serving {B['county']} &amp; {B['region']}</span></li></ul>
      {tel('btn btn-primary btn-block')}</div>
  </aside>
</div></section>"""
    return h + body + foot()


def page_faq():
    allf = HOME_FAQS + [f for s in SERVICES for f in s["faqs"]]
    nodes = [business_node(), crumbs_node([("Home", "/"), ("FAQ", None)]), faq_node(allf)]
    h = head("Artificial Turf FAQ | Austin Homeowners | TURFit",
             "Answers to common artificial turf questions in Austin: cost factors, heat, pets, drainage, HOAs and install time.",
             "/faq", nodes)
    body = page_hero([("Home", "/"), ("FAQ", None)], "Artificial turf questions, answered",
                     "Straight answers to what Austin homeowners ask us most. Don't see yours? Call, we pick up.")
    body += f'<section class="section"><div class="container narrow">{faq_list(allf)}</div></section>'
    return h + body + foot()


def page_contact():
    nodes = [business_node(), crumbs_node([("Home", "/"), ("Contact", None)]),
             {"@type": "ContactPage", "url": f"{BASE}/contact", "about": {"@id": f"{BASE}/#business"}}]
    h = head("Contact TURFit | Free Artificial Turf Quote in Austin",
             f"Get a free artificial turf quote in Austin and Central Texas. Call {B['phone_display']}, open 24 hours, or send the form.",
             "/contact", nodes)
    body = page_hero([("Home", "/"), ("Contact", None)], "Get a free turf quote",
                     "Call or text any time, or send the form and we'll get back to you, usually the same day.")
    body += f"""<section class="section"><div class="container two-col">
  <div class="form-card reveal"><div class="sent-msg" hidden>Thanks! Your request is in. We'll be in touch shortly.</div>{quote_form('contact page')}</div>
  <aside class="side">
    <div class="side-card reveal"><h3>Call or text</h3>{tel('btn btn-primary btn-block')}<p class="small">{icon('clock')} {B['hours_note']}</p></div>
    <div class="side-card reveal"><h3>Service area</h3><p>{B['county']} and {B['region']}, including {', '.join(B['areas'][:7])}.</p><a class="more" href="/service-areas">See all areas &rarr;</a></div>
    <div class="side-card reveal">{stars()}<p class="mt"><b>{B['rating']}</b> from {B['review_count']} Google reviews</p><a class="more" href="{B['gbp_url']}" target="_blank" rel="noopener">View on Google &rarr;</a></div>
  </aside>
</div></section>"""
    return h + body + foot()


def page_blog_index():
    cards = "".join(f'<a class="post-card reveal" href="/blog/{p["slug"]}"><time datetime="{p["date"]}">{p["date"]}</time><h2>{e(p["title"])}</h2><p>{e(p["desc"])}</p><span class="more">Read &rarr;</span></a>' for p in POSTS)
    nodes = [business_node(), crumbs_node([("Home", "/"), ("Turf tips", None)])]
    h = head("Turf Tips for Austin Homeowners | TURFit Blog",
             "Practical guides on artificial turf in Austin: HOA rules, watering restrictions and pet turf care.", "/blog", nodes)
    body = page_hero([("Home", "/"), ("Turf tips", None)], "Turf tips for Austin yards", "Short, practical guides from the crew.")
    body += f'<section class="section"><div class="container post-grid">{cards}</div></section>'
    return h + body + foot()


def render_body(items):
    out = []
    for kind, val in items:
        if kind == "p":
            out.append(f"<p>{e(val)}</p>")
        elif kind == "h2":
            out.append(f"<h2>{e(val)}</h2>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li>{e(v)}</li>" for v in val) + "</ul>")
    return "".join(out)


def page_post(p):
    path = f"/blog/{p['slug']}"
    src = ""
    if p["sources"]:
        src = '<h2>Sources</h2><ul class="sources">' + "".join(
            f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in p["sources"]) + "</ul>"
    nodes = [business_node(), crumbs_node([("Home", "/"), ("Turf tips", "/blog"), (p["title"], None)]),
             {"@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": p["date"],
              "dateModified": p["date"], "mainEntityOfPage": BASE + path, "image": f"{BASE}/assets/img/og.png",
              "author": {"@id": f"{BASE}/#business"}, "publisher": {"@id": f"{BASE}/#business"}}]
    h = head(f"{p['title']} | TURFit", p["desc"], path, nodes)
    body = f"""<section class="page-hero"><div class="container narrow">
  {breadcrumbs([("Home", "/"), ("Turf tips", "/blog"), (p['title'], None)])}
  <h1>{e(p['title'])}</h1><p class="small muted">By the TURFit crew &middot; <time datetime="{p['date']}">{p['date']}</time></p>
</div></section>
<section class="section"><div class="container narrow prose reveal">{render_body(p['body'])}{src}
<div class="inline-cta">{icon('phone')}<div><b>Thinking about turf?</b> Free walkthrough and written quote. {tel('inline-call')}</div></div></div></section>"""
    return h + body + foot()


def legal(kind):
    if kind == "privacy":
        title, h1 = "Privacy Policy | TURFit", "Privacy policy"
        text = [("h2", "What we collect"), ("p", "When you send a quote request we collect what you enter: name, phone, email, ZIP code and project details. We use it only to respond to you and to quote and schedule your job."),
                ("h2", "Form processing"), ("p", "Our quote form is delivered by FormSubmit, a third-party form service, which passes your submission to our inbox."),
                ("h2", "Analytics"), ("p", "We use Google Analytics to understand how visitors use the site. It uses cookies and collects anonymous usage data. You can opt out with Google's browser add-on or your browser's cookie settings."),
                ("h2", "Sharing"), ("p", "We don't sell your information. We share it only with services we use to run the business, or when the law requires it."),
                ("h2", "Contact"), ("p", f"Questions about your data? Call us at {B['phone_display']}.")]
    else:
        title, h1 = "Terms of Use | TURFit", "Terms of use"
        text = [("p", "This website gives general information about TURFit's artificial turf services. It is not a quote or a contract."),
                ("h2", "Quotes and work"), ("p", "Prices, timelines and product details are confirmed only in a written quote after an on-site walkthrough. Any warranty is the one stated in your written agreement and the manufacturer's warranty for the product installed."),
                ("h2", "Guides and articles"), ("p", "Our articles are general information, not legal advice. Check your HOA documents and local rules before you install."),
                ("h2", "Reviews"), ("p", "Customer reviews shown on this site are summaries of public Google reviews. Individual results vary."),
                ("h2", "Changes"), ("p", "We may update these terms at any time by posting a new version here.")]
    path = f"/{kind}"
    h = head(title, f"{h1} for {B['domain']}.", path, [business_node()])
    body = f"""<section class="page-hero"><div class="container narrow">{breadcrumbs([("Home", "/"), (h1.capitalize(), None)])}<h1>{e(h1.capitalize())}</h1><p class="small muted">Last updated {TODAY}</p></div></section>
<section class="section"><div class="container narrow prose">{render_body(text)}</div></section>"""
    return h + body + foot()


def page_404():
    h = head("Page not found | TURFit", "That page doesn't exist.", "/404", [business_node()], robots="noindex")
    body = f"""<section class="page-hero center"><div class="container narrow">
  <p class="note">well, that's a bare patch</p><h1>404: nothing growing here</h1>
  <p class="lede">The page you're after moved or never existed.</p>
  <div class="hero-actions" style="justify-content:center"><a class="btn btn-primary" href="/">Back to home</a>{tel('btn btn-outline')}</div>
</div></section>"""
    return h + body + foot()


# ---------------------------------------------------------------- write
def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


def main():
    if os.path.isdir(OUT):
        for name in os.listdir(OUT):
            if name != "assets":
                p = os.path.join(OUT, name)
                shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    urls = []

    def add(rel, text, url, pri):
        write(rel, text)
        urls.append((url, pri))

    add("index.html", page_home(), "/", "1.0")
    for s in SERVICES:
        add(f"services/{s['slug']}.html", page_service(s), f"/services/{s['slug']}", "0.9")
    add("service-areas.html", page_areas(), "/service-areas", "0.8")
    add("reviews.html", page_reviews(), "/reviews", "0.7")
    add("about.html", page_about(), "/about", "0.7")
    add("faq.html", page_faq(), "/faq", "0.7")
    add("contact.html", page_contact(), "/contact", "0.8")
    add("blog.html", page_blog_index(), "/blog", "0.6")
    for p in POSTS:
        add(f"blog/{p['slug']}.html", page_post(p), f"/blog/{p['slug']}", "0.6")
    add("privacy.html", legal("privacy"), "/privacy", "0.2")
    add("terms.html", legal("terms"), "/terms", "0.2")
    write("404.html", page_404())

    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in urls)
          + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write("llms.txt", f"""# {B['brand']}

> Locally owned, native-Texan artificial turf installer serving Austin, {B['county']} and {B['region']}. Phone {B['phone_display']}, open 24 hours. {B['rating']} stars from {B['review_count']} Google reviews.

## Services
""" + "".join(f"- [{s['name']}]({BASE}/services/{s['slug']}): {s['short']}\n" for s in SERVICES) + f"""
## Key pages
- [Service areas]({BASE}/service-areas)
- [Reviews]({BASE}/reviews)
- [FAQ]({BASE}/faq)
- [Contact / free quote]({BASE}/contact)
""")
    write("_headers", """/*
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; connect-src 'self' https://formsubmit.co https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com; form-action 'self' https://formsubmit.co

/assets/*
  Cache-Control: public, max-age=604800
""")
    write("_redirects", """# Common paths from typical old builder sites, sent to the closest new page
/home / 301
/about-us /about 301
/contact-us /contact 301
/services /#services 301
/our-services /#services 301
/testimonials /reviews 301
/gallery /reviews 301
/pet-turf /services/pet-turf-dog-runs 301
/putting-greens /services/putting-greens 301
""")
    print(f"built {len(urls)} pages into {OUT}")


if __name__ == "__main__":
    main()
