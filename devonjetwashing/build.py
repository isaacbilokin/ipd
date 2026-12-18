#!/usr/bin/env python3
"""Build the devonjetwashing.com static site into ./site from business.json + content.py.

Usage: python3 build.py
"""
import datetime
import html
import json
import os
import re
import shutil

from content import HOME_FAQS, PROBLEMS, SERVICES, SOURCES, SURFACES

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
B = json.load(open(os.path.join(ROOT, "business.json")))
BASE = f"https://{B['domain']}"
TODAY = datetime.date.today().isoformat()
SVC = {s["slug"]: s for s in SERVICES}
e = html.escape

FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,700..800,100"
         "&family=Nunito:wght@400;700;800&family=Caveat:wght@600&display=swap")


# ---------------------------------------------------------------- helpers
def cite(text):
    """Turn [[key]] markers into small linked source labels."""
    def rep(m):
        label, url = SOURCES[m.group(1)]
        short = label.split(":")[0]
        return f'<a class="cite" href="{url}" rel="noopener" target="_blank">{e(short)}</a>'
    return re.sub(r"\[\[(\w+)\]\]", rep, e(text))


def plain(text):
    return re.sub(r"\s*\[\[\w+\]\]", "", text)


def used_sources(*texts):
    keys = []
    for t in texts:
        for k in re.findall(r"\[\[(\w+)\]\]", t):
            if k not in keys:
                keys.append(k)
    return keys


def sources_block(keys):
    if not keys:
        return ""
    items = "".join(f'<li><a href="{SOURCES[k][1]}" rel="noopener" target="_blank">{e(SOURCES[k][0])}</a></li>' for k in keys)
    return f'<aside class="sources container"><h2 class="h4">Sources</h2><ul>{items}</ul></aside>'


def tel(cls="header-call", label=None):
    label = label or B["phone_display"]
    return f'<a class="{cls}" href="tel:{B["phone_e164"]}"><span aria-hidden="true">&#9990;</span> {label}</a>'


SQUIG = ('<svg viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true">'
         '<path pathLength="1" d="M3 13 C30 4, 55 17, 85 9 S140 4, 165 12 S190 9, 197 7"/></svg>')


# Surface illustrations: each one is half grubby, half freshly washed, with a clean diagonal edge.
def surface_art_svg(kind, uid="a"):
    stone = {"drive": "#5d5a55", "patio": "#d9c3a0", "blocks": "#b5603a", "deck": "#a8743f",
             "house": "#f1ebdf", "roof": "#8a5a44", "shop": "#cfc6b6"}[kind]
    line = {"drive": "#4a4743", "patio": "#b99f78", "blocks": "#8f4527", "deck": "#7d5328",
            "house": "#d8cfbf", "roof": "#6b4333", "shop": "#a99f8e"}[kind]
    pat = ""
    if kind == "drive":
        pat = "".join(f'<circle cx="{(i*37)%240}" cy="{(i*53)%300}" r="{1+(i%3)*.6}" fill="#77736c"/>' for i in range(90))
    elif kind == "patio":
        rows = [(0, 70, [0, 90, 170]), (70, 70, [0, 60, 150, 210]), (140, 80, [0, 110, 180]), (220, 80, [0, 70, 160])]
        for y, h, xs in rows:
            for i, x in enumerate(xs):
                w = (xs[i+1] if i+1 < len(xs) else 240) - x
                pat += f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" rx="3" fill="{stone}" stroke="{line}" stroke-width="2"/>'
    elif kind == "blocks":
        for r in range(0, 15):
            off = 0 if r % 2 == 0 else -20
            for c in range(-1, 7):
                pat += f'<rect x="{c*40+off+2}" y="{r*20+2}" width="36" height="16" rx="2" fill="{stone}" stroke="{line}" stroke-width="1.5"/>'
    elif kind == "deck":
        for r in range(0, 12):
            pat += f'<rect x="0" y="{r*26}" width="240" height="22" fill="{stone}"/><path d="M0 {r*26+8} C60 {r*26+5},120 {r*26+12},240 {r*26+9}" stroke="{line}" stroke-width="1.5" fill="none"/>'
    elif kind == "house":
        pat = (f'<rect width="240" height="300" fill="{stone}"/>'
               '<rect x="40" y="60" width="60" height="70" fill="#9fb6c4" stroke="#22201C" stroke-width="3"/>'
               '<rect x="140" y="60" width="60" height="70" fill="#9fb6c4" stroke="#22201C" stroke-width="3"/>'
               '<rect x="95" y="180" width="50" height="120" fill="#3F5F4F" stroke="#22201C" stroke-width="3"/>'
               '<rect x="34" y="130" width="72" height="8" fill="#fff" stroke="#22201C" stroke-width="2"/>'
               '<rect x="134" y="130" width="72" height="8" fill="#fff" stroke="#22201C" stroke-width="2"/>')
    elif kind == "roof":
        for r in range(0, 12):
            off = 0 if r % 2 == 0 else 15
            for c in range(-1, 9):
                x = c*30+off
                pat += f'<path d="M{x} {r*25} h30 v18 a15 8 0 0 1 -30 0z" fill="{stone}" stroke="{line}" stroke-width="1.5"/>'
    elif kind == "shop":
        for r in range(0, 10):
            for c in range(0, 4):
                pat += f'<rect x="{c*60+3}" y="{r*30+3}" width="54" height="24" fill="{stone}" stroke="{line}" stroke-width="1.5"/>'
        pat += '<rect x="20" y="40" width="200" height="22" fill="#A84D2A"/><rect x="20" y="62" width="200" height="10" fill="#E8B83F"/>'
    grime = "".join(f'<circle cx="{(i*41)%240}" cy="{(i*67)%300}" r="{2+(i%4)}" fill="#2f4a26" opacity=".55"/>' for i in range(70))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 300" preserveAspectRatio="xMidYMid slice">
<defs><clipPath id="dirty-{uid}"><path d="M0 0 H150 L90 300 H0Z"/></clipPath></defs>
<rect width="240" height="300" fill="{line}"/>{pat}
<g clip-path="url(#dirty-{uid})"><rect width="240" height="300" fill="#4d6b2f" opacity=".42"/>{grime}</g>
<path d="M150 0 L90 300" stroke="#fff" stroke-width="5" opacity=".85"/>
<path d="M156 0 L96 300" stroke="#E8B83F" stroke-width="2" opacity=".9" stroke-dasharray="6 8"/>
</svg>'''


ART_KINDS = ["drive", "patio", "blocks", "deck", "house", "roof", "shop"]


def surface_art(kind, uid=None):
    return (f'<img class="surface-art" src="/assets/img/surface-{kind}.svg" alt="" width="240" height="300" '
            f'loading="lazy" decoding="async">')


def write_art():
    os.makedirs(os.path.join(OUT, "assets", "img"), exist_ok=True)
    for k in ART_KINDS:
        with open(os.path.join(OUT, "assets", "img", f"surface-{k}.svg"), "w") as f:
            f.write(surface_art_svg(k))


def business_node():
    n = {
        "@type": "HomeAndConstructionBusiness",
        "@id": f"{BASE}/#business",
        "name": B["brand"],
        "description": B["tagline"],
        "url": f"{BASE}/",
        "image": f"{BASE}/assets/img/og.png",
        "telephone": B["phone_e164"],
        "email": B["email"],
        "priceRange": "££",
        "address": address_node(),
        "areaServed": [{"@type": "City", "name": f"{a}, {B['county']}"} for a in B["areas"]],
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification", "dayOfWeek": B["hours"]["days"],
            "opens": B["hours"]["opens"], "closes": B["hours"]["closes"]}],
    }
    if B.get("address") and B.get("geo"):
        n["geo"] = {"@type": "GeoCoordinates", "latitude": B["geo"]["lat"], "longitude": B["geo"]["lng"]}
    if B.get("people") and B["people"].get("owner_first_name"):
        n["founder"] = {"@type": "Person", "name": B["people"]["owner_first_name"]}
    same = [u for u in (B.get("gbp_url"), B.get("facebook")) if u]
    if same:
        n["sameAs"] = same
    return n


def address_node():
    a = B.get("address")
    if a:
        return {"@type": "PostalAddress", "streetAddress": a["street"], "addressLocality": a["locality"],
                "postalCode": a["postcode"], "addressRegion": a["region"], "addressCountry": "GB"}
    return {"@type": "PostalAddress", "addressLocality": B["base_town"], "addressRegion": B["county"], "addressCountry": "GB"}


def address_text():
    a = B.get("address")
    if a:
        return f"{a['street']}, {a['locality']} {a['postcode']}"
    return f"{B['base_town']}, {B['county']}"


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


def crumbs_html(items):
    parts = []
    for name, url in items:
        parts.append(f'<a href="{url}">{e(name)}</a>' if url else f'<span aria-current="page">{e(name)}</span>')
    return f'<nav class="breadcrumbs container" aria-label="Breadcrumb">{" <span aria-hidden=\"true\">/</span> ".join(parts)}</nav>'


# ---------------------------------------------------------------- shell
def head(title, desc, path, nodes, extra_head=""):
    return f"""<!doctype html>
<html lang="en-GB" class="no-js">
<head>
<meta charset="utf-8">
<script>document.documentElement.className='js'</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}/assets/img/og.png">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_GB">
<meta property="og:site_name" content="{e(B['brand'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#A84D2A">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/css/styles.css">
<!-- TODO: replace {B['ga4_id']} with the real GA4 measurement ID in business.json -->
<script async src="https://www.googletagmanager.com/gtag/js?id={B['ga4_id']}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{B['ga4_id']}');</script>
{extra_head}{ld(nodes)}
</head>
<body data-btn="sweep">
<a class="skip" href="#main">Skip to content</a>
<div class="announcement-bar">Fixed prices before we start &middot; Jet washing and soft washing across Exeter and Devon</div>
<header class="site-header">
  <div class="container">
    <a class="logo" href="/" aria-label="{e(B['brand'])} home">
      <span class="logo-stamp" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M20 6c6 8 10 13 10 18a10 10 0 0 1-20 0c0-5 4-10 10-18z" fill="#fff"/><path d="M16 26a5 5 0 0 0 5 4" stroke="#A84D2A" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg></span>
      <span class="logo-word">{e(B['brand'])}<small>Exeter &amp; all over Devon</small></span>
    </a>
    <nav aria-label="Main"><a href="/#services">Services</a><a href="/about">About</a><a href="/contact">Contact</a></nav>
    {tel()}
  </div>
</header>
<main id="main">
"""


def jet_stripe(label=None):
    """Signature: a grubby paving band with a freshly jet-washed stripe wiping across it, nozzle leading."""
    lab = f'<span class="jet-label">{e(label)}</span>' if label else ""
    return (f'<div class="jet-stripe" aria-hidden="true"><div class="jet-clean"></div>'
            f'<div class="jet-nozzle"><svg viewBox="0 0 80 40"><path d="M0 16h44v8H0z" fill="#22201C"/>'
            f'<path d="M44 12h10v16H44z" fill="#E8B83F" stroke="#22201C" stroke-width="2"/>'
            f'<path d="M56 20 L80 6 M56 20 L80 20 M56 20 L80 34" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".9"/></svg></div>{lab}</div>')


def foot():
    svc_links = "".join(f'<li><a href="/services/{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES)
    return f"""</main>
<section class="cta-band bg-primary edge-top">
  <div class="container">
    <p class="overline on-dark">go on, it'll look lovely</p>
    <h2>Ready for a drive you're proud of?</h2>
    <p>Send a few photos or give us a ring. You'll get a fixed price before anything starts.</p>
    <div class="cta-row">
      <a class="btn btn-secondary" href="tel:{B['phone_e164']}"><span class="ico" aria-hidden="true">&#9990;</span> Call {B['phone_display']}</a>
      <a class="btn btn-pop" href="/contact">Get a free quote <span class="ico" aria-hidden="true">&#8594;</span></a>
    </div>
  </div>
</section>
{jet_stripe()}
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <p class="footer-brand">{e(B['brand'])}</p>
        <p>{e(B['tagline'])}.</p>
        <p><a href="tel:{B['phone_e164']}">{B['phone_display']}</a><br><a href="mailto:{B['email']}">{B['email']}</a><br>{e(address_text())}</p>
      </div>
      <div><h2 class="h4">Services</h2><ul>{svc_links}</ul></div>
      <div><h2 class="h4">Company</h2><ul><li><a href="/about">About</a></li><li><a href="/contact">Contact</a></li><li><a href="/privacy">Privacy</a></li><li><a href="/terms">Terms</a></li></ul></div>
      <div><h2 class="h4">Hours</h2><p>{B['hours']['display']}</p><h2 class="h4">Areas</h2><p>{e(', '.join(B['areas'][:9]))} and nearby</p></div>
    </div>
    <div class="footer-bottom"><span>&copy; <span id="year">{datetime.date.today().year}</span> {e(B['brand'])}. All rights reserved.</span><span class="signoff">Made with care in Exeter, Devon</span></div>
  </div>
</footer>
<nav class="mobile-cta" id="mobile-cta" aria-label="Quick contact" aria-hidden="true">
  <a class="call" href="tel:{B['phone_e164']}">&#9990; Call now</a><a class="quote" href="#quote">Get a quote</a>
</nav>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- forms
def lead_form(page_id, heading, service=None, contact=False, fid="quote"):
    hidden_service = ""
    if service:
        hidden_service = f'<input type="hidden" name="service" value="{e(service)}">'
        svc_field = ""
    else:
        opts = "".join(f'<option>{e(s["name"])}</option>' for s in SERVICES)
        svc_field = (f'<div class="form-row"><label for="{fid}-svc">What needs cleaning?'
                     f'<select id="{fid}-svc" name="service" required><option value="">Choose one</option>{opts}<option>Something else</option></select></label></div>')
    extra = ""
    if contact:
        extra = (f'<div class="form-row"><label for="{fid}-email">Email <span class="opt">(optional)</span>'
                 f'<input id="{fid}-email" type="email" name="email" autocomplete="email"></label></div>'
                 f'<div class="form-row"><label for="{fid}-msg">Anything we should know? <span class="opt">(optional)</span>'
                 f'<textarea id="{fid}-msg" name="message" rows="4"></textarea></label></div>')
    return f"""<form class="lead-form" id="{fid}" action="https://formsubmit.co/ajax/{B['lead_email']}" method="POST" novalidate>
  <span class="form-clip" aria-hidden="true"></span>
  <h2>{e(heading)}</h2>
  <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <input type="hidden" name="_subject" value="New {e(B['brand'])} lead">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="source_page" value="{page_id}">
  {hidden_service}
  <div class="form-row"><label for="{fid}-name">Your name<input id="{fid}-name" name="name" autocomplete="name" required></label></div>
  <div class="form-row"><label for="{fid}-phone">Phone<input id="{fid}-phone" type="tel" inputmode="tel" name="phone" autocomplete="tel" required></label></div>
  <div class="form-row"><label for="{fid}-pc">Postcode<input id="{fid}-pc" name="postcode" autocomplete="postal-code" required></label></div>
  {svc_field}{extra}
  <button type="submit" class="btn btn-primary">Get my free quote <span class="ico" aria-hidden="true">&#8594;</span></button>
  <p class="form-note">We'll ring you back to arrange a price. By sending this you agree to our <a href="/privacy">privacy policy</a>.</p>
</form>"""


def faq_html(faqs, heading="Questions people ask us", hand=None):
    items = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)
    over = f'<p class="hand-head">{e(hand)}</p>' if hand else ""
    return f'<section class="faq bg-dots" id="faq"><div class="container narrow">{over}<h2>{e(heading)}</h2>{items}</div></section>'


def trust_bar():
    badges = ["Fixed price before we start", "Soft wash for render and roofs", "Waste bagged and taken away", "Before and after photos"]
    if B.get("insured"):
        badges.insert(0, B["insured"])
    lis = "".join(f'<li><span class="badge-dot" aria-hidden="true"></span>{e(b)}</li>' for b in badges)
    return f'<section class="trust-bar" aria-label="How we work"><div class="container"><ul data-stagger>{lis}</ul></div></section>'


def service_cards():
    cards = []
    for i, s in enumerate(SERVICES):
        cards.append(f'''<a class="service-card" href="/services/{s['slug']}" data-reveal="up">
  <div class="arch-frame">{surface_art(s['icon'], 'c' + str(i))}</div>
  <h3>{e(s['name'])}</h3><p>{e(s['card'])}</p><span class="more">See how we do it <span class="ico" aria-hidden="true">&#8594;</span></span></a>''')
    cards.append(f'''<a class="service-card ask-card" href="/contact" data-reveal="up">
  <p class="hand">not sure what it needs?</p>
  <h3>Send us a photo and we'll tell you straight</h3>
  <p>Bin stores, garden walls, steps, conservatory roofs, a holiday-let terrace that's gone green. If it's outdoors and grubby, ask. If it's not worth cleaning, or needs a different trade, we'll say so.</p>
  <span class="more">Ask Zak <span class="ico" aria-hidden="true">&#8594;</span></span></a>''')
    return "\n".join(cards)


def rating_bar():
    r = B.get("rating")
    if not r:
        return ""
    link = f' <a href="{B["gbp_url"]}" rel="noopener" target="_blank">See them on Google</a>' if B.get("gbp_url") else ""
    return (f'<div class="rating-bar"><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> '
            f'Rated {r["value"]} from {r["count"]} {r["source"]} reviews.{link}</div>')


def reviews_section():
    revs = B.get("reviews") or []
    if not revs:
        return "<!-- TODO: reviews section is hidden until genuine reviews are added to business.json -->"
    cards = "".join(
        f'<figure class="review-card" data-reveal="up"><div class="stars" aria-label="{r["stars"]} out of 5 stars">{"&#9733;" * int(r["stars"])}</div>'
        f'<blockquote>{"".join("<p>" + e(x) + "</p>" for x in r["text"].split(chr(10)+chr(10)))}</blockquote><figcaption><cite>{e(r["name"])}</cite> on {e(r["source"])}</figcaption></figure>'
        for r in revs)
    return (f'<section class="reviews bg-gingham"><div class="container"><p class="hand-head">What the neighbours say</p>'
            f'<h2>Reviews from Devon Jet Washing customers</h2><div class="reviews-grid" data-stagger>{cards}</div>'
            f'<p class="review-more">Reviews copied word for word from our <a href="{B["gbp_url"]}" rel="noopener" target="_blank">Google Business Profile</a>. Had a job done by us? We\'d love to hear how it went.</p></div></section>')


# ---------------------------------------------------------------- pages
def write(path, content):
    full = os.path.join(OUT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)


def page_home():
    title = f"Jet Washing in Exeter and Devon | {B['brand']}"
    desc = (f"Jet washing in Exeter and across Devon: drives, patios, block paving, decking, render and roofs. "
            f"Fixed prices. Call {B['phone_display']} for a free quote.")
    nodes = [business_node(), {"@type": "WebSite", "@id": f"{BASE}/#site", "url": f"{BASE}/", "name": B["brand"]}, faq_node(HOME_FAQS)]
    probs = "".join(f'<article class="mini"><h3>{e(t)}</h3><p>{cite(d)}</p></article>' for t, d in PROBLEMS)
    surf = "".join(f'<article class="mini"><h3><a href="/services/{slug}">{e(t)}</a></h3><p>{e(d)}</p></article>' for t, d, slug in SURFACES)
    areas = "".join(f"<li>{e(a)}</li>" for a in B["areas"])
    ex_areas = ", ".join(B["exeter_areas"])
    srcs = used_sources(*[d for _, d in PROBLEMS], "[[rhs]] [[he]] [[gov]] [[met]]")
    body = f"""
{rating_bar()}
<section class="hero">
  <div class="hero-scene" aria-hidden="true">
    <svg viewBox="0 0 1440 220" preserveAspectRatio="none"><path d="M0 120 C200 80 380 150 560 110 S900 60 1080 100 S1340 140 1440 90 V220 H0Z" fill="#3F5F4F" opacity=".18"/>
    <path d="M0 170 C240 140 420 190 700 160 S1150 130 1440 165 V220 H0Z" fill="#A84D2A" opacity=".22"/></svg>
  </div>
  <div class="container">
    <div class="postcard">
      <div class="stamp" aria-hidden="true"><span class="stamp-art">{surface_art('patio', 'stamp')}</span><span class="stamp-txt">EXETER &middot; DEVON</span></div>
      <div class="postmark" aria-hidden="true"><span>EX POST</span></div>
      <p class="overline">wish your drive looked like this?</p>
      <h1>Jet washing in Exeter and <span class="squiggle">all over Devon{SQUIG}</span></h1>
      <p class="subhead">Drives, patios, block paving, decks, render and roofs, cleaned with the right pressure for the surface. You get a fixed price before we start.</p>
      <ul class="ticks">
        <li>Fixed, written price before any work starts</li>
        <li>Soft washing for render and roofs, never blasted</li>
        <li>Moss, silt and weeds bagged and taken away</li>
        <li>Dirty washwater kept out of road drains</li>
      </ul>
      <div class="cta-row">{tel('btn btn-primary', 'Call ' + B['phone_display'])}<a class="btn btn-secondary" href="#services">See services <span class="ico" aria-hidden="true">&#8595;</span></a></div>
    </div>
    <div class="hero-form">
      <p class="hand arrow-note" aria-hidden="true">pop your details in here</p>
      {lead_form('home-hero', 'Get a free quote')}
    </div>
  </div>
</section>
{trust_bar()}
{jet_stripe('before / after')}
<section id="services" class="services bg-alt">
  <div class="container">
    <p class="overline">what we clean</p>
    <h2>Jet washing and soft washing services</h2>
    <p class="lede">Every surface is different. Here's how we handle each one, and what we won't do to it.</p>
    <div class="services-grid" data-stagger>{service_cards()}</div>
  </div>
</section>
<section class="why edge-zigzag" style="--edge:var(--bg-alt)">
  <div class="container">
    <p class="overline">why people call us back</p>
    <h2>Why choose us for jet washing in Exeter</h2>
    <div class="zig">
      <div class="zig-row" data-reveal="left">
        <div class="enamel">1</div>
        <div><h3>The right pressure for the surface, not one setting for everything</h3>
        <p>Tarmac and porcelain can take a firm clean. Sandstone, resin-bound drives, decking and render can't. We check the surface before we pick a method, and we soft wash walls and roofs rather than blasting them. Historic England notes that high-pressure jets can roughen and damage masonry {cite('[[he]]')}, which is exactly the kind of damage we're careful to avoid.</p></div>
      </div>
      <div class="zig-row flip" data-reveal="right">
        <div class="enamel">2</div>
        <div><h3>We deal with the mess, and the water</h3>
        <p>Jet washing makes a mess: moss, silt, weeds and grey water. We sweep up and bag the solids and take them away. GOV.UK guidance says only clean water should go into surface water drains, because they run straight to the environment {cite('[[gov]]')}. So we keep dirty washwater out of the road gully, which matters here with the Exe and its estuary downstream.</p></div>
      </div>
      <div class="zig-row" data-reveal="left">
        <div class="enamel">3</div>
        <div><h3>A fixed price, and honest advice about how long it'll last</h3>
        <p>You get a written price before we start, from photos or a short visit. We'll also be straight about regrowth: the RHS points out that pressure washing on its own is a temporary fix and moss and algae return if the spot stays damp and shady {cite('[[rhs]]')}. So we tell you what will help, like trimming back a hedge, and offer a treatment where it's worth it.</p></div>
      </div>
    </div>
  </div>
</section>
<section class="mid-form bg-accent edge-zigzag" style="--edge:var(--bg)">
  <div class="container two-col">
    <div>
      <p class="overline on-dark">no obligation, no hard sell</p>
      <h2>Want a price this week?</h2>
      <p>Tell us your postcode and what needs doing. We'll ring you back, ask for a few photos, and give you a fixed price. If it's a job we don't think is worth doing (like blasting old lime render), we'll say so.</p>
      <p class="hand on-dark">ask for Zak</p>
    </div>
    {lead_form('home-mid', 'Book a free quote', fid='quote-2')}
  </div>
</section>
<section class="problems">
  <div class="container">
    <p class="overline">what we're up against</p>
    <h2>What types of grime do we deal with?</h2>
    <div class="mini-grid" data-stagger>{probs}</div>
  </div>
</section>
<section class="surfaces bg-stripes">
  <div class="container">
    <p class="overline">where we work</p>
    <h2>What types of surfaces do we clean?</h2>
    <div class="mini-grid" data-stagger>{surf}</div>
  </div>
</section>
{reviews_section()}
<section class="about-preview">
  <div class="container two-col">
    <div class="arch-frame big" data-reveal="right">{surface_art('house', 'about')}</div>
    <div>
      <p class="overline">who you'll be dealing with</p>
      <h2>Zak and the Devon Jet Washing team</h2>
      <!-- TODO: add a real photo of Zak and two or three true lines about him (see business.json "people") -->
      <p>{e(B['brand'])} is Zak's jet washing and soft washing business, based in {B['base_town']} and working across the city and the rest of Devon. Ring the number and you'll be talking to the people who'll actually do the job, and the price you agree on the phone is the price on the day.</p>
      <p>We'd rather tell you a surface isn't worth cleaning than do a job that damages it. <a href="/about">More about how we work</a>.</p>
    </div>
  </div>
</section>
<section class="how bg-alt">
  <div class="container">
    <p class="overline">from first call to clean drive</p>
    <h2>How a job works</h2>
    <ol class="steps" data-stagger>
      <li data-reveal="up"><h3>Call or send the form</h3><p>Tell us what needs cleaning and roughly where. We'll ring back and ask for a few photos.</p></li>
      <li data-reveal="up"><h3>Fixed price</h3><p>From photos or a short visit. Written down, so there's nothing to argue about later.</p></li>
      <li data-reveal="up"><h3>The clean</h3><p>Pots moved, plants covered, the right method for each surface, and the water handled properly.</p></li>
      <li data-reveal="up"><h3>Tidy and walk round</h3><p>Silt and moss bagged and removed. We walk round with you, or send photos if you're out.</p></li>
    </ol>
  </div>
</section>
<section class="area">
  <div class="container two-col">
    <div>
      <p class="overline">where you'll see our van</p>
      <h2>Jet washing across Exeter and Devon</h2>
      <p>We're based in {B['base_town']} and cover most of the city, including {e(ex_areas)}, plus the towns around it. Coastal jobs in Exmouth, Sidmouth, Budleigh Salterton, Dawlish and Teignmouth often need salt and sand rinsed off before cleaning; inland, shade and Devon's damp winters are the usual culprits.</p>
      <p>Exeter averages about 829 mm of rain a year {cite('[[met]]')}, which is why so many drives and patios here go green. Not on the list? Ask anyway.</p>
    </div>
    <div class="area-card" data-reveal="right">
      <div class="postmark small" aria-hidden="true"><span>EX</span></div>
      <p class="hand">we're often in...</p>
      <ul class="area-list">{areas}</ul>
    </div>
  </div>
</section>
{faq_html(HOME_FAQS, 'Jet washing questions, answered', 'things people ask us over the garden wall')}
{sources_block(srcs)}
"""
    write("index.html", head(title, desc, "/", nodes) + body + foot())


def page_service(s):
    path = f"/services/{s['slug']}"
    title = f"{s['kw']} | {B['brand']}"
    if len(title) > 60:
        title = s["kw"]
    desc = (f"Need {s['kw'][0].lower() + s['kw'][1:]}? {B['brand']} uses the right method for each surface, "
            f"with a fixed price up front. Call {B['phone_display']} for a free quote.")
    crumbs = [("Home", "/"), ("Services", "/#services"), (s["name"], None)]
    service_node = {
        "@type": "Service", "serviceType": s["name"], "name": s["kw"],
        "description": plain(s["lead"])[:300], "provider": {"@id": f"{BASE}/#business"},
        "areaServed": [{"@type": "City", "name": f"{a}, {B['county']}"} for a in B["areas"]],
        "url": BASE + path, "offers": {"@type": "Offer", "priceCurrency": "GBP"},
    }
    nodes = [business_node(), service_node, crumbs_node(crumbs), faq_node(s["faqs"])]
    inc = "".join(f"<li>{e(x)}</li>" for x in s["included"])
    signs = "".join(f"<li>{e(x)}</li>" for x in s["signs"])
    steps = "".join(f'<li data-reveal="up"><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in s["process"])
    opts = "".join(f'<tr><th scope="row">{e(t)}</th><td>{e(d)}</td></tr>' for t, d in s["options"])
    pricing = "".join(f"<li>{e(x)}</li>" for x in s["pricing"])
    rel = "".join(f'<li><a class="rel-card" href="/services/{r}">{e(SVC[r]["name"])} <span class="ico" aria-hidden="true">&#8594;</span></a></li>' for r in s["related"])
    srcs = used_sources(s["local"], s["lead"])
    city = "Exeter"
    body = f"""
{crumbs_html(crumbs)}
<section class="svc-hero">
  <div class="container svc-grid">
    <div>
      <p class="overline">{e(s['name'].lower())}</p>
      <h1>{e(s['kw'])}</h1>
      <p class="subhead">{cite(s['lead'])}</p>
      <p><strong>Who it suits:</strong> {e(s['who'])}</p>
      <div class="cta-row">{tel('btn btn-primary', 'Call ' + B['phone_display'])}<a class="btn btn-secondary" href="#quote">Get a quote <span class="ico" aria-hidden="true">&#8595;</span></a></div>
    </div>
    <div class="arch-frame big svc-art">{surface_art(s['icon'], 'hero')}<span class="sticker" aria-hidden="true">before<br>&amp;<br>after</span></div>
  </div>
</section>
<section class="bg-alt edge-zigzag" style="--edge:var(--bg)">
  <div class="container two-col top">
    <div data-reveal="left"><h2>What's included in our {e(s['name'].lower())}</h2><ul class="ticks">{inc}</ul></div>
    <div data-reveal="right"><h2>Signs it's time</h2><ul class="dots">{signs}</ul>
      <!-- TODO: real job photo for {e(s['name'].lower())} in {city} -->
      <div class="photo-todo arch-todo">Photo of a real {e(s['name'].lower())} job goes here</div></div>
  </div>
</section>
{jet_stripe()}
<section>
  <div class="container">
    <h2>Our {e(s['name'].lower())} process</h2>
    <ol class="steps" data-stagger>{steps}</ol>
  </div>
</section>
<section class="bg-stripes">
  <div class="container narrow">
    <h2>{e(s['options_title'])}</h2>
    <div class="table-wrap"><table class="compare"><tbody>{opts}</tbody></table></div>
  </div>
</section>
<section>
  <div class="container two-col">
    <div>
      <h2>What affects the price</h2>
      <p>Every price is fixed and agreed before we start. These are the things that move it:</p>
      <ul class="dots">{pricing}</ul>
      <p class="small-print">Prices are in pounds sterling. <!-- TODO: state whether prices include VAT once VAT status is confirmed --></p>
    </div>
    <div class="local-card" data-reveal="right">
      <p class="hand">a bit of local knowledge</p>
      <h2 class="h3">{e(s['name'])} in {city} and East Devon</h2>
      <p>{cite(s['local'])}</p>
    </div>
  </div>
</section>
<section class="bg-accent edge-zigzag" style="--edge:var(--bg)">
  <div class="container two-col">
    <div>
      <h2>Get a price for {e(s['name'].lower())}</h2>
      <p>Leave your number and postcode and we'll ring back to talk it through. Photos help us give you a fixed price quickly.</p>
      <p class="hand on-dark">no pushy sales, promise</p>
    </div>
    {lead_form('service-' + s['slug'], 'Free quote', service=s['name'])}
  </div>
</section>
{faq_html(s['faqs'], s['name'] + ' FAQs')}
<section>
  <div class="container">
    <h2>Related services</h2>
    <ul class="related">{rel}</ul>
    <p>Want to know who'll turn up? <a href="/about">About us</a> &middot; <a href="/contact">Contact us</a></p>
  </div>
</section>
{sources_block(srcs)}
<script>window.addEventListener('load',function(){{if(typeof gtag==='function')gtag('event','view_service_page',{{service:'{s['slug']}'}});}});</script>
"""
    write(f"services/{s['slug']}.html", head(title, desc, path, nodes) + body + foot())


def page_about():
    title = f"About {B['brand']} | Jet Washing in Exeter"
    desc = (f"About {B['brand']}: Zak's jet washing and soft washing business in Exeter, working across Devon. "
            "How we work, what we won't do, and how to get a quote.")
    crumbs = [("Home", "/"), ("About", None)]
    nodes = [business_node(), crumbs_node(crumbs)]
    body = f"""
{crumbs_html(crumbs)}
<section class="svc-hero">
  <div class="container svc-grid">
    <div>
      <p class="overline">nice to meet you</p>
      <h1>About {e(B['brand'])}</h1>
      <p class="subhead">Devon Jet Washing is run by Zak, based in {B['base_town']}. Zak and the team clean drives, patios, decks, walls and roofs for homes, holiday lets and businesses around Exeter and across Devon.</p>
      <!-- TODO: how Zak got into jet washing, how long he's been doing it, anything true and personal he's happy to share. Add to business.json "people". -->
    </div>
    <div class="arch-frame big"><div class="photo-todo arch-todo tall">Photo of Zak with the van goes here</div></div>
  </div>
</section>
<section class="bg-alt edge-zigzag" style="--edge:var(--bg)">
  <div class="container narrow">
    <h2>How we work</h2>
    <p>When you ring, you're talking to Zak and the team who'll do the work. You'll get a fixed price before we start, and that's the price on the day. If something changes once we're on site, like hidden damage under the moss, we stop and talk to you before doing anything extra.</p>
    <p>We match the method to the surface. Tarmac and porcelain get a firm clean; sandstone, resin, decking, render and roofs get a much gentler approach. For walls and roofs that means soft washing or hand-scraping, never high pressure.</p>
    <p>We clear up properly. Moss, weeds and silt are swept up and taken away, and we keep dirty washwater out of surface water drains, which run straight to Devon's streams, rivers and beaches.</p>
  </div>
</section>
<section>
  <div class="container two-col">
    <div data-reveal="left">
      <h2>What we won't do</h2>
      <ul class="dots">
        <li>Pressure wash a roof. It damages tiles and forces water under them.</li>
        <li>Blast render, pebble-dash or painted walls. We soft wash them instead.</li>
        <li>Jet wash lime render or cob without a proper look first, and we may advise against it altogether.</li>
        <li>Promise that old oil stains or lichen will vanish in one go. We'll show you a test patch.</li>
        <li>Wash dirty water into the road drain.</li>
      </ul>
    </div>
    <div class="local-card" data-reveal="right">
      <p class="hand">the honest bit</p>
      <h2 class="h3">Cleaning doesn't stop moss coming back</h2>
      <p>Moss and algae grow wherever it stays damp and shady. A clean resets the clock; a treatment, better drainage and a trimmed hedge slow it down. We'll tell you which of those is worth it for your patio, drive or roof.</p>
    </div>
  </div>
</section>
"""
    body += reviews_section()
    write("about.html", head(title, desc, "/about", nodes) + body + foot())


def page_contact():
    title = f"Contact {B['brand']} | Exeter Jet Washing"
    desc = (f"Contact {B['brand']} for jet washing and soft washing in Exeter and East Devon. Call {B['phone_display']}, "
            "email us, or send the form for a free, fixed quote.")
    crumbs = [("Home", "/"), ("Contact", None)]
    nodes = [business_node(), crumbs_node(crumbs)]
    areas = ", ".join(B["areas"])
    body = f"""
{crumbs_html(crumbs)}
<section class="svc-hero">
  <div class="container svc-grid">
    <div>
      <p class="overline">say hello</p>
      <h1>Contact us for a free quote</h1>
      <p class="subhead">The quickest way is a call. If we're up a ladder, leave a message or send the form and we'll ring you back.</p>
      <div class="contact-card">
        <p><strong>Phone:</strong> <a href="tel:{B['phone_e164']}">{B['phone_display']}</a></p>
        <p><strong>Email:</strong> <a href="mailto:{B['email']}">{B['email']}</a></p>
        <p><strong>Hours:</strong> {B['hours']['display']}</p>
        <p><strong>Address:</strong> {e(address_text())}</p>
        <p><strong>Areas we cover:</strong> {e(areas)}</p>
      </div>
      <p class="hand">photos of the area help us price it quicker</p>
    </div>
    {lead_form('contact', 'Send us the details', contact=True)}
  </div>
</section>
"""
    write("contact.html", head(title, desc, "/contact", nodes) + body + foot())


def legal(slug, title_txt, intro, sections):
    title = f"{title_txt} | {B['brand']}"
    desc = f"{title_txt} for {B['brand']}, jet washing and soft washing in Exeter and East Devon. {intro}"[:158]
    crumbs = [("Home", "/"), (title_txt, None)]
    nodes = [business_node(), crumbs_node(crumbs)]
    secs = "".join(f"<h2>{e(h)}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in sections)
    body = f"""
{crumbs_html(crumbs)}
<section class="legal">
  <div class="container narrow">
    <h1>{e(title_txt)}</h1>
    <p class="small-print">Last updated {datetime.date.today().strftime('%-d %B %Y')}</p>
    <p>{e(intro)}</p>
    {secs}
  </div>
</section>
"""
    write(f"{slug}.html", head(title, desc, f"/{slug}", nodes) + body + foot())


def page_privacy():
    contact = f'<a href="mailto:{B["email"]}">{B["email"]}</a>'
    legal("privacy", "Privacy policy",
          "How we collect and use your personal information, under UK GDPR and the Data Protection Act 2018.",
          [
              ("Who we are", [f"{e(B['brand'])} provides jet washing and soft washing services in and around {B['base_town']}, {B['county']}. We are the controller of the personal data described here. You can contact us at {contact}. <!-- TODO: add the legal name of the business owner or company, and the company number if a limited company -->"]),
              ("What we collect", ["When you send a quote form we collect your name, phone number, postcode, the service you're interested in and, on the contact form, your email and message. When you phone or email us we keep a record of the conversation details you give us. We also collect anonymous website usage data through Google Analytics."]),
              ("Why we use it", ["We use your details to respond to your enquiry, give you a quote, arrange and carry out the work, and keep basic records afterwards. Our lawful basis is taking steps at your request before entering a contract, and performing that contract. For analytics, our lawful basis is legitimate interests in understanding how the website is used."]),
              ("Who we share it with", ["We don't sell your data. Form submissions are delivered to us by FormSubmit (formsubmit.co), a service based in the United States, so your form details are transferred outside the UK when you submit. Website analytics are processed by Google. We may share information with our accountant or insurer where required."]),
              ("Cookies and analytics", ["We use Google Analytics 4 to see how visitors use the site, such as which pages are viewed. It sets cookies in your browser. You can block or delete cookies in your browser settings. <!-- TODO: add a cookie consent banner before launch if analytics cookies are kept; UK PECR requires consent for non-essential cookies -->"]),
              ("How long we keep it", ["Enquiries that don't go ahead are deleted within 12 months. Records of work we've done are kept for as long as we need them for tax and insurance purposes, usually six years."]),
              ("Your rights", [f"You can ask to see the personal data we hold about you, ask us to correct or delete it, object to how we use it, or ask us to restrict its use. Email {contact} and we'll respond within one month."]),
              ("Complaints", ["If you're unhappy with how we've handled your data, please tell us first. You also have the right to complain to the Information Commissioner's Office (ICO) at <a href=\"https://ico.org.uk/make-a-complaint/\" rel=\"noopener\" target=\"_blank\">ico.org.uk</a> or on 0303 123 1113."]),
          ])


def page_terms():
    legal("terms", "Terms of service",
          "The terms that apply when you ask us for a quote or book work with us.",
          [
              ("Quotes", ["Quotes are free and based on the photos or visit we've had. A quote is a fixed price for the work described in it. If we find something on the day that changes the job, such as hidden damage, we'll stop and agree any change with you before carrying on. Quotes are valid for 30 days. <!-- TODO: confirm VAT status and add 'prices include VAT' or 'we are not VAT registered' -->"]),
              ("Before we arrive", ["Please make sure we can get to the area, that cars are moved and that we have access to an outside tap, unless we've agreed to bring water. Let us know about anything fragile, any known damage, and any pets."]),
              ("Results", ["We'll always use a method suited to the surface. Some stains, such as old oil and established lichen, may fade rather than disappear completely. Cleaning can reveal existing damage, like cracked slabs or failing mortar, that was hidden by moss or dirt. We'll point it out, but we're not responsible for damage that was already there."]),
              ("Cancelling", ["You can cancel or rearrange a booking at no charge by letting us know at least 24 hours before. Where a contract is agreed at your home, you may have a 14-day right to cancel under the Consumer Contracts Regulations 2013. If you ask us to start within that period, you may have to pay for work already done."]),
              ("Payment", ["Payment is due on completion unless we agree otherwise in writing. <!-- TODO: payment methods accepted -->"]),
              ("Your statutory rights", ["Nothing in these terms affects your statutory rights under the Consumer Rights Act 2015, including your right to have the service carried out with reasonable care and skill. If you're not happy with the work, tell us as soon as possible and we'll put it right."]),
              ("Liability", ["We don't exclude or limit liability for death or personal injury caused by our negligence, or for anything else that can't be limited by law. Otherwise our liability is limited to the reasonable cost of putting right any loss directly caused by our failure to take reasonable care and skill."]),
              ("Law", ["These terms are governed by the law of England and Wales, and the courts of England and Wales have jurisdiction."]),
          ])


def page_404():
    title = f"Page not found | {B['brand']}"
    desc = f"Sorry, that page has washed away. Head back to {B['brand']} for jet washing in Exeter and East Devon."
    nodes = [business_node()]
    top = "".join(f'<li><a href="/services/{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES[:3])
    body = f"""
<section class="notfound">
  <div class="container narrow text-center">
    <div class="drip" aria-hidden="true"><svg viewBox="0 0 120 140"><path d="M60 10c22 30 38 52 38 72a38 38 0 0 1-76 0c0-20 16-42 38-72z" fill="#9fb6c4" stroke="#22201C" stroke-width="4"/><path d="M42 88a18 18 0 0 0 18 18" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/></svg></div>
    <h1>Oops, we've jet washed this page clean off</h1>
    <p>The page you were after isn't here. Maybe it went down the drain (the foul one, obviously).</p>
    <div class="cta-row center"><a class="btn btn-primary" href="/">Back to the homepage</a>{tel('btn btn-secondary', 'Call ' + B['phone_display'])}</div>
    <p class="hand">or try one of these:</p>
    <ul class="related plain">{top}</ul>
  </div>
</section>
"""
    html_ = head(title, desc, "/404", nodes) + body + foot()
    html_ = html_.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex">')
    write("404.html", html_)


def static_files():
    pages = ["/", "/about", "/contact", "/privacy", "/terms"] + [f"/services/{s['slug']}" for s in SERVICES]
    urls = "".join(f"<url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in pages)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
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
    # Paths from the old GoDaddy site seen on the Wayback Machine.
    write("_redirects", """/contact-us /contact 301
/jetwashing-blogs / 301
/m/* / 301
""")


def main():
    if os.path.isdir(OUT):
        for item in os.listdir(OUT):
            if item == "assets":
                continue
            p = os.path.join(OUT, item)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    write_art()
    page_home()
    for s in SERVICES:
        page_service(s)
    page_about()
    page_contact()
    page_privacy()
    page_terms()
    page_404()
    static_files()
    print("built", OUT)


if __name__ == "__main__":
    main()
