#!/usr/bin/env python3
"""Build the morganremodelers.com static site into ./site from business.json + content.py.

Usage: python3 build.py
"""
import datetime
import html
import json
import os
import shutil

from content import AREA_BLURBS, HOME_FAQS, PERMIT_ITEMS, POSTS, REVIEW_SNIPPETS, SERVICES

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
B = json.load(open(os.path.join(ROOT, "business.json")))
BASE = f"https://{B['domain']}"
TODAY = datetime.date.today().isoformat()
YEAR = datetime.date.today().year
e = html.escape

FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,600,50;9..144,800,50"
         "&family=Manrope:wght@400;600;700;800&family=Caveat:wght@600&display=swap")

ADDRESS_LINE = (f"{B['street']}, " if B.get("show_street") else "") + f"{B['city']}, {B['state']} {B['zip']}"

# ---------------------------------------------------------------- icons
ICONS = {
    "kitchen": '<rect x="3" y="10" width="18" height="10" rx="1"/><path d="M3 14h18M8 10v10M7 3h10v4H7zM12 7v3"/><circle cx="15.5" cy="17" r=".6"/>',
    "bath": '<path d="M4 12h16v3a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M6 12V6a2 2 0 0 1 4 0M7 20l-1 2M17 20l1 2"/><path d="M10 6h2"/>',
    "floor": '<path d="M3 3h18v18H3z"/><path d="M3 9h8V3M11 15h10M11 9v12M15 15V9h6"/>',
    "concrete": '<path d="M3 17l9-5 9 5-9 5z"/><path d="M3 17v-3l9-5 9 5v3"/><path d="M8 14.5l4 2.3 4-2.3"/>',
    "addition": '<path d="M3 11l7-6 7 6v9H3z"/><path d="M17 13h4v7h-4M8 20v-5h4v5"/><path d="M19 7v4M17 9h4"/>',
    "siding": '<path d="M4 10l8-6 8 6"/><path d="M5 10h14v10H5z"/><path d="M5 13.5h14M5 17h14"/>',
    "house": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "star": '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
    "check": '<path d="M4 12.5l5 5L20 6.5"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "pin": '<path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "ruler": '<path d="M3 16L16 3l5 5L8 21z"/><path d="M7 12l2 2M10 9l2 2M13 6l2 2"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "doc": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 12h7M9 16h7"/>',
}


def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def stars(n=5):
    return f'<span class="stars" aria-label="{B["rating"]} out of 5 stars">' + "".join(
        f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS["star"]}</svg>' for _ in range(n)) + "</span>"


def tape(labels=None):
    """Tape-measure band: the signature divider. Ticks every inch, numbers every foot."""
    ticks = []
    for i in range(0, 241):
        x = i * 10
        h = 22 if i % 12 == 0 else 14 if i % 6 == 0 else 9 if i % 2 == 0 else 6
        ticks.append(f'<path d="M{x} 0v{h}"/>')
    nums = "".join(f'<text x="{i * 120 + 6}" y="36">{i}</text>' for i in range(1, 21))
    svg = (f'<svg viewBox="0 0 2400 44" preserveAspectRatio="xMinYMid slice" aria-hidden="true">'
           f'<g class="tk">{"".join(ticks)}</g><g class="tn">{nums}</g></svg>')
    lab = ""
    if labels:
        lab = '<div class="tape-labels">' + "".join(f"<span>{e(l)}</span>" for l in labels) + "</div>"
    return f'<div class="tape" aria-hidden="true">{svg}{lab}</div>'


# ---------------------------------------------------------------- art
HERO_ART = """<svg class="hero-art" viewBox="0 0 560 460" role="img" aria-label="Drawing of a remodeled kitchen with an island, pendant lights and new cabinets, sketched on a blueprint">
  <defs>
    <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0v20" fill="none" stroke="#9DB7C6" stroke-width=".6" opacity=".6"/></pattern>
    <linearGradient id="win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7C98B"/><stop offset="1" stop-color="#EE8F5A"/></linearGradient>
  </defs>
  <rect x="10" y="10" width="540" height="440" rx="6" fill="#E6EEF2"/>
  <rect x="10" y="10" width="540" height="440" rx="6" fill="url(#grid)"/>
  <g class="color-in">
    <rect x="40" y="60" width="480" height="300" fill="#F8F1E6"/>
    <rect x="215" y="80" width="130" height="110" rx="4" fill="url(#win)"/>
    <path d="M215 160c30-12 60-30 130-18v48H215z" fill="#C98A5C" opacity=".55"/>
    <circle cx="300" cy="115" r="14" fill="#FFF3D6" opacity=".9"/>
    <g fill="#2E5361"><rect x="50" y="80" width="150" height="80" rx="3"/><rect x="360" y="80" width="150" height="80" rx="3"/></g>
    <g fill="#E9E2D4"><rect x="40" y="215" width="480" height="12"/></g>
    <rect x="40" y="227" width="480" height="133" fill="#2E5361"/>
    <rect x="60" y="190" width="440" height="25" fill="#F4ECE0"/>
    <g fill="#D6C7AE" opacity=".7">""" + "".join(f'<rect x="{x}" y="{y}" width="18" height="10"/>' for x in range(64, 496, 22) for y in (192, 203)) + """</g>
    <rect x="245" y="185" width="70" height="8" rx="3" fill="#B9C2C7"/>
    <path d="M280 185v-22h12" stroke="#8C979D" stroke-width="4" fill="none" stroke-linecap="round"/>
    <rect x="110" y="300" width="340" height="90" rx="4" fill="#B5482A"/>
    <rect x="100" y="290" width="360" height="14" rx="3" fill="#F2EEE8"/>
    <g fill="#8E3720"><rect x="140" y="318" width="80" height="60" rx="3"/><rect x="240" y="318" width="80" height="60" rx="3"/><rect x="340" y="318" width="80" height="60" rx="3"/></g>
    <g stroke="#1E2A2F" stroke-width="3"><path d="M200 20v70M280 20v70M360 20v70"/></g>
    <g fill="#E7A43A"><path d="M186 90h28l-6 18h-16z"/><path d="M266 90h28l-6 18h-16z"/><path d="M346 90h28l-6 18h-16z"/></g>
    <g class="glow" fill="#FFE2A6" opacity=".55"><ellipse cx="200" cy="118" rx="16" ry="6"/><ellipse cx="280" cy="118" rx="16" ry="6"/><ellipse cx="360" cy="118" rx="16" ry="6"/></g>
    <g fill="#2E5361"><rect x="135" y="252" width="8" height="38"/><rect x="415" y="252" width="8" height="38"/></g>
    <path d="M130 250h20a6 6 0 0 1 6 6v2h-32v-2a6 6 0 0 1 6-6zM410 250h20a6 6 0 0 1 6 6v2h-32v-2a6 6 0 0 1 6-6z" fill="#E7A43A"/>
    <path d="M140 276c4-12 16-12 20 0M150 276v-10" stroke="#6E8B6B" stroke-width="3" fill="none"/>
    <g fill="#6E8B6B"><ellipse cx="420" cy="284" rx="10" ry="6"/><path d="M420 280c-6-14 2-22 8-24-2 8 0 16-8 24z"/></g>
  </g>
  <g class="lines" fill="none" stroke="#1E2A2F" stroke-width="2" stroke-linejoin="round">
    <path pathLength="1" d="M40 60h480v300H40z"/>
    <path pathLength="1" d="M215 80h130v110H215zM280 80v110M215 135h130"/>
    <path pathLength="1" d="M50 80h150v80H50zM125 80v80M360 80h150v80H360zM435 80v80"/>
    <path pathLength="1" d="M40 215h480M40 227h480M60 190h440"/>
    <path pathLength="1" d="M100 290h360v14H100zM110 304h340v86H110z"/>
    <path pathLength="1" d="M140 318h80v60h-80zM240 318h80v60h-80zM340 318h80v60h-80z"/>
  </g>
  <g class="dims" stroke="#B5482A" stroke-width="1.5" fill="#B5482A" font-family="Caveat, cursive" font-size="22">
    <path d="M100 410h360M100 403v14M460 403v14" fill="none"/>
    <path d="M100 410l10-4v8zM460 410l-10-4v8z" stroke="none"/>
    <text x="238" y="440" stroke="none">island 12' 0"</text>
    <path d="M530 60v300M523 60h14M523 360h14" fill="none"/>
    <text x="470" y="52" stroke="none">new layout</text>
  </g>
</svg>"""


def bath_svg(kind):
    """Before/after bathroom for the drag slider: old tub with dated tile vs walk-in shower."""
    if kind == "before":
        tiles = "".join(f'<rect x="{x}" y="{y}" width="38" height="38" fill="{c}" stroke="#C9C2A8" stroke-width="2"/>'
                        for i, x in enumerate(range(80, 520, 40)) for j, y in enumerate(range(90, 290, 40))
                        for c in ["#E8E3C8" if (i + j) % 5 else "#D9CF9F"])
        return ('<svg viewBox="0 0 760 440" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
                '<rect width="760" height="440" fill="#EDE3C9"/>' + tiles +
                '<rect x="80" y="280" width="440" height="110" rx="8" fill="#F4F1E6" stroke="#B9B39A" stroke-width="3"/>'
                '<rect x="96" y="292" width="408" height="22" rx="10" fill="#E4DFCB"/>'
                '<path d="M120 60h360" stroke="#9A9277" stroke-width="5"/>'
                '<path d="M140 64v210M180 64v210M220 64v210M260 64v210" stroke="#D8C6E8" stroke-width="30" opacity=".75"/>'
                '<rect x="560" y="210" width="150" height="180" fill="#A88458"/><rect x="552" y="198" width="166" height="16" fill="#D8CFAE"/>'
                '<rect x="575" y="90" width="120" height="90" fill="#C9D6D8" stroke="#A88458" stroke-width="6"/>'
                '<path d="M600 240h40M600 300h40" stroke="#7E6240" stroke-width="5"/>'
                '<path d="M80 390h680" stroke="#8E8A78" stroke-width="2"/><rect y="390" width="760" height="50" fill="#C8B98E"/>'
                '<text x="40" y="44" font-family="Caveat,cursive" font-size="36" fill="#6B5B3A">before: 1978 called</text></svg>')
    return ('<svg viewBox="0 0 760 440" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<rect width="760" height="440" fill="#F3EFE8"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="58" height="118" fill="#E4E9EA" stroke="#FFFFFF" stroke-width="3"/>'
                      for x in range(80, 520, 60) for y in (40, 160, 280)) +
            '<rect x="80" y="380" width="440" height="10" fill="#C9D1D3"/>'
            '<rect x="300" y="40" width="10" height="350" fill="#A6C3CC" opacity=".55"/><rect x="306" y="40" width="214" height="350" fill="#BFE0EA" opacity=".25"/>'
            '<path d="M200 70v40h-30" stroke="#1E2A2F" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="160" cy="112" r="16" fill="#1E2A2F"/>'
            '<rect x="400" y="300" width="120" height="30" rx="4" fill="#B98A5E"/>'
            '<rect x="120" y="200" width="80" height="100" rx="6" fill="#D9DFE0" stroke="#FFFFFF" stroke-width="3"/>'
            '<path d="M380 200h80" stroke="#8C979D" stroke-width="6" stroke-linecap="round"/>'
            '<rect x="560" y="230" width="160" height="160" fill="#2E5361"/><rect x="552" y="216" width="176" height="18" fill="#F2EEE8"/>'
            '<rect x="575" y="80" width="130" height="110" rx="60" fill="#E9D7B8" stroke="#B98A5E" stroke-width="6"/>'
            '<path d="M640 216v-18" stroke="#1E2A2F" stroke-width="5"/><g fill="#6E8B6B"><ellipse cx="700" cy="206" rx="10" ry="8"/></g>'
            '<rect y="390" width="760" height="50" fill="#BFA98A"/>'
            + "".join(f'<path d="M{x} 390v50" stroke="#A98F6E" stroke-width="2"/>' for x in range(0, 760, 95)) +
            '<text x="470" y="34" font-family="Caveat,cursive" font-size="36" fill="#B5482A">after: walk right in</text></svg>')


# ---------------------------------------------------------------- schema
def business_node():
    addr = {"@type": "PostalAddress", "addressLocality": B["city"], "addressRegion": B["state"],
            "postalCode": B["zip"], "addressCountry": "US"}
    if B.get("show_street"):
        addr["streetAddress"] = B["street"]
    node = {
        "@type": "GeneralContractor",
        "@id": f"{BASE}/#business",
        "name": B["brand"],
        "legalName": B["legal_name"],
        "description": "Licensed Arizona remodeling contractor (ROC #345413) for kitchens, bathrooms, flooring, concrete, additions and exterior repairs in Phoenix and the West Valley.",
        "url": f"{BASE}/",
        "image": f"{BASE}/assets/img/og.png",
        "logo": f"{BASE}/assets/img/favicon.svg",
        "telephone": B["phone_e164"],
        "address": addr,
        "geo": {"@type": "GeoCoordinates", "latitude": B["geo"]["lat"], "longitude": B["geo"]["lng"]},
        "founder": {"@type": "Person", "name": B["owner"]},
        "priceRange": "$$",
        "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "license",
                          "name": f"Arizona ROC License #{B['roc_license']} ({B['roc_class']})",
                          "recognizedBy": {"@type": "GovernmentOrganization", "name": "Arizona Registrar of Contractors", "url": "https://azroc.gov/"}},
        "areaServed": [{"@type": "City", "name": f"{a}, {B['state']}"} for a in B["areas"]],
        "sameAs": [B["maps_url"], B["facebook_url"]],
        "knowsAbout": [s["name"] for s in SERVICES],
    }
    return node


def crumbs_node(items):
    out = []
    for i, (name, url) in enumerate(items, 1):
        n = {"@type": "ListItem", "position": i, "name": name}
        if url:
            n["item"] = BASE + url
        out.append(n)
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


LOGO_MARK = ('<svg class="logo-mark" viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" rx="10" fill="#B5482A"/>'
             '<path d="M9 33V19l13-9 13 9v14" stroke="#F6EFE4" stroke-width="3.2" fill="none" stroke-linejoin="round"/>'
             '<path d="M15 33V23l7 6 7-6v10" stroke="#E7A43A" stroke-width="3.2" fill="none" stroke-linejoin="round"/></svg>')


def head(title, desc, path, nodes, robots="index,follow"):
    nav = "".join(f'<a href="/services/{s["slug"]}">{icon(s["icon"])} {e(s["name"])}</a>' for s in SERVICES)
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
<meta name="geo.region" content="US-AZ">
<meta name="geo.placename" content="Phoenix">
<meta name="geo.position" content="{B['geo']['lat']};{B['geo']['lng']}">
<meta name="theme-color" content="#B5482A">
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
<a class="visually-hidden skip" href="#main">Skip to content</a>
<div class="topbar"><div class="container">
  <span>{icon('shield')} Licensed AZ contractor &middot; ROC #{B['roc_license']}</span>
  <span class="hide-sm">{stars()} <b>{B['rating']}</b> on Google &middot; Owner on every job</span>
</div></div>
<header class="site-header">
  <div class="container">
    <a class="logo" href="/" aria-label="{e(B['brand'])} home">{LOGO_MARK}
      <span class="logo-word">Morgan<small>Remodelers</small></span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav"><span></span><span class="visually-hidden">Menu</span></button>
    <nav id="site-nav" aria-label="Main">
      <div class="dd"><a href="/#services" class="dd-top">Services</a><div class="dd-menu">{nav}</div></div>
      <a href="/service-areas">Areas</a>
      <a href="/about">About</a>
      <a href="/faq">FAQ</a>
      <a href="/blog">Guides</a>
      <a class="nav-cta" href="/contact">Free estimate</a>
    </nav>
    {tel("header-call")}
  </div>
</header>
<main id="main">
"""


def foot():
    svc = "".join(f'<li><a href="/services/{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES)
    return f"""</main>
<section class="cta-band">
  {tape()}
  <div class="container cta-inner reveal">
    <div>
      <p class="note light">measure twice, quote once</p>
      <h2>Let's measure up your project</h2>
      <p>Call or text for a free in-home estimate. You'll get a written, line-by-line quote, not a number on a napkin.</p>
    </div>
    <div class="cta-actions">{tel("btn btn-sun")}<a class="btn btn-ghost-light" href="/contact">Request an estimate online</a></div>
  </div>
</section>
<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <a class="logo logo-light" href="/">{LOGO_MARK}<span class="logo-word">Morgan<small>Remodelers</small></span></a>
      <p>{e(B['legal_name'])}. Remodeling for Phoenix and {e(B['region'])}.</p>
      <p>{tel("footer-call")}<br>{icon('pin')} {e(ADDRESS_LINE)}</p>
      <p class="roc-badge">{icon('shield')} <span>AZ ROC #{B['roc_license']}<br><small>{e(B['roc_class'])}</small></span></p>
    </div>
    <div><h3>Services</h3><ul>{svc}</ul></div>
    <div><h3>Company</h3><ul>
      <li><a href="/about">About Erik &amp; the crew</a></li><li><a href="/service-areas">Service areas</a></li>
      <li><a href="/faq">FAQ</a></li><li><a href="/blog">Homeowner guides</a></li><li><a href="/contact">Contact</a></li></ul></div>
    <div><h3>Where we work</h3><p class="small">{e(', '.join(B['areas']))}.</p>
      <p><a class="g-link" href="{B['maps_url']}" rel="noopener" target="_blank">{stars()} See us on Google</a></p></div>
  </div>
  <div class="container footer-bottom">
    <span>&copy; {YEAR} {e(B['legal_name'])}. All rights reserved. ROC #{B['roc_license']}.</span>
    <span><a href="/privacy">Privacy</a> &middot; <a href="/terms">Terms</a></span>
    <span class="signoff">Measured twice. Built the Morgan way.</span>
  </div>
</footer>
<a class="mobile-call" href="tel:{B['phone_e164']}">{icon('phone')} Call for a free estimate</a>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""


def breadcrumbs(items):
    parts = [f'<a href="{u}">{e(n)}</a>' if u else f'<span aria-current="page">{e(n)}</span>' for n, u in items]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(parts) + "</nav>"


def page_hero(crumbs, h1, lede, note=None, ico=None):
    n = f'<p class="note">{e(note)}</p>' if note else ""
    badge = f'<div class="ph-ico" aria-hidden="true">{icon(ico)}</div>' if ico else ""
    return f"""<section class="page-hero"><div class="container ph-grid">
  <div>{breadcrumbs(crumbs)}{n}
  <h1>{e(h1)}</h1>
  <p class="lede">{e(lede)}</p>
  <div class="hero-actions">{tel()}<a class="btn btn-outline" href="/contact">Get a free estimate</a></div></div>
  {badge}
</div></section>"""


def faq_list(faqs):
    return '<div class="faq">' + "".join(
        f'<details class="reveal"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs) + "</div>"


def quote_form(source):
    svc_opts = "".join(f'<option>{e(s["name"])}</option>' for s in SERVICES)
    return f"""<form class="quote-form" action="https://formsubmit.co/{B['lead_email']}" method="POST">
  <input type="hidden" name="_subject" value="New Morgan Remodelers estimate request ({e(source)})">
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
  <label>What are you thinking about?<select name="service"><option value="">Choose one</option>{svc_opts}<option>Something else</option></select></label>
  <label>When would you like to start?<select name="timing"><option>As soon as possible</option><option>In the next 1 to 3 months</option><option>3 to 6 months out</option><option>Just getting ideas</option></select></label>
  <label>Tell us about the project<textarea name="message" rows="4" placeholder="Room, rough size, what you'd like to change, HOA..."></textarea></label>
  <button class="btn btn-primary btn-block" type="submit">Send my estimate request</button>
  <p class="small muted">We'll call or text you back to set up a time. No spam, no pushy sales.</p>
</form>"""


def snippet_cards():
    return "".join(
        f'<figure class="review reveal">{stars()}<blockquote>&ldquo;{e(t)}&rdquo;</blockquote>'
        f'<figcaption><span class="avatar" aria-hidden="true">G</span>{e(n)}</figcaption></figure>'
        for n, t in REVIEW_SNIPPETS)


# ---------------------------------------------------------------- pages
def page_home():
    svc_cards = "".join(f"""<a class="svc-card reveal" href="/services/{s['slug']}">
  <span class="svc-ico">{icon(s['icon'])}</span><h3>{e(s['name'])}</h3><p>{e(s['short'])}</p><span class="more">See the details &rarr;</span></a>""" for s in SERVICES)
    steps = [("Call or text", "Tell us what you're thinking. We'll set up a time to come out, usually within a few days."),
             ("Measure & listen", "Erik walks the space with you, measures, checks what's behind the walls where he can, and talks budget honestly."),
             ("Written quote", "Line by line: materials, labor, permits, haul-off. You'll know what every dollar is for."),
             ("Build", "Our crew does the work, keeps the site clean and keeps you posted. Changes go on a signed change order."),
             ("Walkthrough", "We go over every detail together and fix the punch list before we call it done.")]
    step_html = "".join(f'<li class="step reveal"><span class="num">{i:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>'
                        for i, (t, d) in enumerate(steps, 1))
    permit = "".join(
        f'<li><label class="chk"><input type="checkbox" data-permit="{1 if need else 0}" data-note="{e(note)}"><span class="box">{icon("check")}</span><span>{e(lbl)}</span></label></li>'
        for lbl, need, note in PERMIT_ITEMS)
    nodes = [business_node(),
             {"@type": "WebSite", "@id": f"{BASE}/#website", "url": f"{BASE}/", "name": B["brand"], "publisher": {"@id": f"{BASE}/#business"}},
             faq_node(HOME_FAQS)]
    h = head(f"Kitchen & Bathroom Remodeling Phoenix | Morgan Remodelers | {B['phone_display']}",
             "Licensed West Valley remodeling contractor (AZ ROC #345413). Kitchens, bathrooms, flooring, concrete and additions in Phoenix, Glendale, Peoria and beyond. Free in-home estimates.",
             "/", nodes)
    body = f"""
<section class="hero"><div class="container hero-grid">
  <div class="hero-copy">
    <p class="eyebrow">{icon('pin')} West Phoenix &middot; serving the whole West Valley</p>
    <h1>Remodeling done <span class="measure">the Morgan way<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M2 10h296M2 3v14M298 3v14" /></svg></span>.</h1>
    <p class="lede">Kitchens, bathrooms, floors, concrete and additions for homes in Phoenix and {e(B['region'])}. A licensed, local crew with the owner on the job, a written quote you can actually read, and a site we clean up every day.</p>
    <div class="hero-actions">{tel()}<a class="btn btn-outline" href="/contact">Get a free estimate</a></div>
    <ul class="trust">
      <li>{icon('star')} <b>{B['rating']}</b>&nbsp;stars on Google</li>
      <li>{icon('shield')} AZ ROC #{B['roc_license']}</li>
      <li>{icon('ruler')} {B['years_experience']}+ years in the trades</li>
    </ul>
  </div>
  <div class="hero-visual reveal">{HERO_ART}
    <div class="sticker"><small>licensed</small><b>ROC</b><small>#{B['roc_license']}</small></div>
    <div class="pencil-note">yes, we pull<br>the permits &#x2713;</div>
  </div>
</div></section>

{tape(["Kitchens", "Bathrooms", "Flooring", "Concrete", "Additions", "Exteriors"])}

<section id="services" class="section"><div class="container">
  <div class="section-head reveal"><p class="note">what we build</p><h2 class="dim">Remodeling, start to finish</h2>
  <p>One local contractor for the whole job: the demo, the rough work behind the walls, and the finishes you'll look at every day.</p></div>
  <div class="svc-grid">{svc_cards}</div>
</div></section>

<section class="section alt"><div class="container ba-grid">
  <div class="reveal"><p class="note">drag the handle</p><h2 class="dim">The tub nobody uses, gone</h2>
  <p>Tub-to-shower conversions are our most requested bathroom job in the West Valley. Out goes the dated tile and the tub you step over. In goes a low-curb walk-in shower with a bench, a niche, a handheld and full waterproofing behind every tile.</p>
  <p><a class="more" href="/services/bathroom-remodeling">How we build bathrooms &rarr;</a></p>
  <p class="small muted">Illustration. Ask us for photos of real jobs.</p></div>
  <div class="ba reveal" style="--pos:50%">
    <div class="ba-layer">{bath_svg('before')}</div>
    <div class="ba-layer ba-after">{bath_svg('after')}</div>
    <input type="range" min="0" max="100" value="50" aria-label="Compare before and after">
    <span class="ba-handle" aria-hidden="true"></span>
  </div>
</div></section>

<section class="section"><div class="container permit-grid">
  <div class="reveal"><p class="note">quick check</p><h2 class="dim">Does my project need a permit?</h2>
  <p>Tick everything your project includes. This follows the City of Phoenix's own list of what does and doesn't need a residential permit. Glendale, Peoria and the other West Valley cities have their own rules, so we check your address before we start.</p>
  <p class="small muted">General guide only. Source: <a href="https://phoenix.gov/pdd/development/permits/residential/general-information" target="_blank" rel="noopener">City of Phoenix residential permits</a>. Read more in our <a href="/blog/phoenix-remodel-permits">permit guide</a>.</p></div>
  <div class="permit reveal" data-permit-tool>
    <ul class="chk-list">{permit}</ul>
    <div class="permit-result" data-state="none" aria-live="polite">
      <b data-verdict>Tick what you're planning</b><span data-why>We'll tell you which items usually need a permit in Phoenix.</span>
    </div>
  </div>
</div></section>

<section class="section blue"><div class="container">
  <div class="section-head reveal"><p class="note light">how it goes</p><h2>Five steps, no surprises</h2></div>
  <ol class="steps">{step_html}</ol>
</div></section>

<section class="section"><div class="container owner-grid">
  <div class="owner-card reveal">
    <div class="owner-portrait" aria-hidden="true"><span>EM</span></div>
    <!-- TODO: replace the initials badge with a real photo of Erik -->
    <p class="note">meet the owner</p>
    <p class="owner-lead">Hire Morgan Remodelers and you get Erik. He walks every estimate, stays with the job from demo to punch list, and keeps one phone number you can actually reach.</p>
    <!-- TODO: swap in a short quote in Erik's own words -->
    <p class="sig">Erik Morgan <small>Owner, Morgan Way Solutions LLC</small></p>
  </div>
  <div class="reveal"><p class="note">why Morgan</p><h2 class="dim">Small enough to care, licensed to do it right</h2>
  <ul class="ticks">
    <li>{icon('check')}<span><b>Licensed and checkable.</b> Arizona ROC #{B['roc_license']}. Look us up before you call, we'd encourage it.</span></li>
    <li>{icon('check')}<span><b>The owner on the job.</b> Not a salesperson who hands you off. Erik scopes it and stays with it.</span></li>
    <li>{icon('check')}<span><b>Written, itemized quotes.</b> Materials, labor, permits and haul-off on separate lines.</span></li>
    <li>{icon('check')}<span><b>Permits handled.</b> We tell you up front what needs one and take care of the paperwork and inspections.</span></li>
    <li>{icon('check')}<span><b>Local.</b> Based in west Phoenix. We're never far from your job.</span></li>
  </ul></div>
</div></section>

<section class="section alt"><div class="container">
  <div class="section-head reveal"><p class="note">from Google</p><h2 class="dim">{B['rating']} stars from West Valley homeowners</h2>
  <p>Read every review in full on our Google profile.</p></div>
  <div class="reviews-grid">
    <div class="rating-card reveal"><b>{B['rating']}</b>{stars()}<span>Google rating</span><a class="btn btn-primary" href="{B['maps_url']}" target="_blank" rel="noopener">Read our reviews</a></div>
    {snippet_cards()}
  </div>
</div></section>

<section class="section"><div class="container areas-wrap">
  <div class="reveal"><p class="note">where we work</p><h2 class="dim">Phoenix and the West Valley</h2>
  <p>Our shop is in west Phoenix (85037), so most of the West Valley is a short drive. If you're not sure we cover your street, call and ask.</p>
  <a class="more" href="/service-areas">All service areas &rarr;</a></div>
  <ul class="chips reveal">{''.join(f'<li>{icon("pin")}{e(a)}</li>' for a in B['areas'])}</ul>
</div></section>

<section class="section alt"><div class="container narrow">
  <div class="section-head reveal"><p class="note">good questions</p><h2 class="dim">Before you call</h2></div>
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
    crumbs = [("Home", "/"), ("Services", "/#services"), (s["name"], None)]
    nodes = [business_node(),
             {"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"],
              "provider": {"@id": f"{BASE}/#business"}, "url": BASE + path,
              "areaServed": [{"@type": "City", "name": f"{a}, {B['state']}"} for a in B["areas"]]},
             crumbs_node(crumbs), faq_node(s["faqs"])]
    h = head(s["title"], s["desc"], path, nodes)
    body = page_hero(crumbs, s["h1"], s["lede"], note=s["short"], ico=s["icon"])
    body += f"""<section class="section"><div class="container two-col">
  <article class="prose reveal">{secs}
    <h2>Questions about {e(s['name'].lower())}</h2>{faq_list(s['faqs'])}
    <div class="inline-cta">{icon('ruler')}<div><b>Want a number for your home?</b> Free in-home measure and written quote. {tel('inline-call')}</div></div>
  </article>
  <aside class="side">
    <div class="side-card sticky reveal"><h3>What's included</h3><ul class="ticks small">{inc}</ul>{tel('btn btn-primary btn-block')}<a class="btn btn-outline btn-block" href="/contact">Request an estimate</a>
      <p class="roc-line">{icon('shield')} AZ ROC #{B['roc_license']}</p></div>
    <div class="side-card reveal"><h3>Other services</h3><ul class="side-links">{others}</ul></div>
  </aside>
</div></section>"""
    return h + body + foot()


def page_areas():
    cards = "".join(f'<div class="area-card reveal"><h3>{icon("pin")} {e(a)}</h3><p>{e(AREA_BLURBS.get(a, ""))}</p></div>'
                    for a in B["areas"])
    crumbs = [("Home", "/"), ("Service areas", None)]
    nodes = [business_node(), crumbs_node(crumbs)]
    h = head("Remodeling Contractor Service Areas | Phoenix & West Valley | Morgan Remodelers",
             "Morgan Remodelers serves Phoenix, Maryvale, Glendale, Peoria, Tolleson, Avondale, Goodyear, Litchfield Park, Laveen, Surprise, Sun City, El Mirage and Buckeye.",
             "/service-areas", nodes)
    body = page_hero(crumbs, "Remodeling across Phoenix and the West Valley",
                     "We're based in west Phoenix and work in every city from Laveen up to Surprise and out to Buckeye. Each city runs its own permits, and we know who to call at each one.", ico="pin")
    body += f"""<section class="section"><div class="container">
  <div class="area-grid">{cards}</div>
  <p class="center mt">Not on the list? We take jobs across the Valley. {tel('inline-call')}</p>
</div></section>"""
    return h + body + foot()


def page_about():
    crumbs = [("Home", "/"), ("About", None)]
    nodes = [business_node(), crumbs_node(crumbs),
             {"@type": "AboutPage", "url": f"{BASE}/about", "about": {"@id": f"{BASE}/#business"}}]
    h = head("About Morgan Remodelers | Erik Morgan, West Valley Remodeling Contractor",
             "Morgan Way Solutions LLC is a licensed West Phoenix remodeling company led by owner Erik Morgan. Kitchens, baths, floors, concrete and additions.",
             "/about", nodes)
    body = page_hero(crumbs, "A West Valley remodeler with the owner on every job",
                     f"Morgan Remodelers is the trade name of {B['legal_name']}, a licensed Arizona contractor based in west Phoenix and led by owner {B['owner']}.", ico="house")
    body += f"""<section class="section"><div class="container two-col">
  <article class="prose reveal">
    <h2>Who we are</h2>
    <p>Erik Morgan has spent more than {B['years_experience']} years in the trades. In 2023 he set up Morgan Way Solutions LLC and got the company licensed with the Arizona Registrar of Contractors so he could take on full remodels under his own name. Customers mention him by name in reviews, which is how we like it.</p>
    <p>We're a small company on purpose. Erik walks every estimate, the same crew works your job from demo to punch list, and you have one phone number that gets answered by someone who knows your project.</p>
    <!-- TODO: add Erik's own story (how he started, family, crew members like Miguel) and real photos -->
    <h2>How we work</h2>
    <ol class="numbered">
      <li><b>Honest scope.</b> We tell you what we'd do in your shoes, including when a smaller project makes more sense.</li>
      <li><b>Itemized quote.</b> You see materials, labor, permits and haul-off separately.</li>
      <li><b>Clean site.</b> Floors covered, dust walls up, debris hauled, and a broom swept every evening.</li>
      <li><b>Signed changes.</b> Anything added after the contract goes on a written change order first.</li>
      <li><b>Payments follow progress.</b> Laid out in the contract. Never cash.</li>
    </ol>
    <h2>Licensed and checkable</h2>
    <p>{e(B['legal_name'])} holds Arizona ROC license #{B['roc_license']}, class {e(B['roc_class'])}. Arizona lets every homeowner look up a contractor's license, status and complaint history on the <a href="{B['roc_lookup_url']}" target="_blank" rel="noopener">Registrar of Contractors</a> website, and we'd encourage you to do that with anyone you hire. Not sure what to check? Read our guide on <a href="/blog/check-arizona-contractor-license">checking an Arizona contractor</a>.</p>
  </article>
  <aside class="side">
    <div class="side-card reveal"><h3>Quick facts</h3><ul class="ticks small">
      <li>{icon('check')}<span>Owner: {e(B['owner'])}</span></li>
      <li>{icon('check')}<span>AZ ROC #{B['roc_license']}</span></li>
      <li>{icon('check')}<span>{B['years_experience']}+ years in the trades</span></li>
      <li>{icon('check')}<span>{B['rating']} stars on Google</span></li>
      <li>{icon('check')}<span>Based in {e(B['city'])}, {B['zip']}</span></li></ul>
      {tel('btn btn-primary btn-block')}</div>
  </aside>
</div></section>"""
    return h + body + foot()


def page_faq():
    allf = HOME_FAQS + [f for s in SERVICES for f in s["faqs"]]
    crumbs = [("Home", "/"), ("FAQ", None)]
    nodes = [business_node(), crumbs_node(crumbs), faq_node(allf)]
    h = head("Remodeling FAQ | Phoenix & West Valley Homeowners | Morgan Remodelers",
             "Answers to common remodeling questions in Phoenix: permits, timelines, licensing, payments, kitchens, bathrooms, flooring and concrete.",
             "/faq", nodes)
    body = page_hero(crumbs, "Remodeling questions, answered straight",
                     "What West Valley homeowners ask us most, from permits to payment schedules. Don't see yours? Call and ask Erik.", ico="doc")
    body += f'<section class="section"><div class="container narrow">{faq_list(allf)}</div></section>'
    return h + body + foot()


def page_contact():
    crumbs = [("Home", "/"), ("Contact", None)]
    nodes = [business_node(), crumbs_node(crumbs),
             {"@type": "ContactPage", "url": f"{BASE}/contact", "about": {"@id": f"{BASE}/#business"}}]
    h = head("Contact Morgan Remodelers | Free Remodeling Estimate Phoenix",
             f"Get a free in-home remodeling estimate in Phoenix and the West Valley. Call {B['phone_display']} or send the form.",
             "/contact", nodes)
    body = page_hero(crumbs, "Get a free in-home estimate",
                     "Call or text, or send the form and we'll get back to you to set up a time to come out and measure.", ico="phone")
    body += f"""<section class="section"><div class="container two-col">
  <div class="form-card reveal"><div class="sent-msg" hidden>Thanks! Your request is in. We'll call or text you shortly.</div>{quote_form('contact page')}</div>
  <aside class="side">
    <div class="side-card reveal"><h3>Call or text</h3>{tel('btn btn-primary btn-block')}<p class="small">{icon('clock')} {e(B['hours_note'])}</p></div>
    <div class="side-card reveal"><h3>Our shop</h3><p>{e(B['legal_name'])}<br>{e(ADDRESS_LINE)}</p><a class="more" href="{B['maps_url']}" target="_blank" rel="noopener">Open in Google Maps &rarr;</a></div>
    <div class="side-card reveal"><h3>Licensed</h3><p>{icon('shield')} AZ ROC #{B['roc_license']}<br><small>{e(B['roc_class'])}</small></p></div>
  </aside>
</div></section>"""
    return h + body + foot()


def page_blog_index():
    cards = "".join(f'<a class="post-card reveal" href="/blog/{p["slug"]}"><time datetime="{p["date"]}">{p["date"]}</time><h2>{e(p["title"])}</h2><p>{e(p["desc"])}</p><span class="more">Read the guide &rarr;</span></a>' for p in POSTS)
    crumbs = [("Home", "/"), ("Guides", None)]
    nodes = [business_node(), crumbs_node(crumbs)]
    h = head("Remodeling Guides for Phoenix Homeowners | Morgan Remodelers",
             "Plain-English guides for Phoenix remodels: checking an Arizona contractor's license, City of Phoenix permits and pouring concrete in desert heat.", "/blog", nodes)
    body = page_hero(crumbs, "Homeowner guides", "Short, practical reads from the crew, with sources you can check.", ico="doc")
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
    crumbs = [("Home", "/"), ("Guides", "/blog"), (p["title"], None)]
    src = '<h2>Sources</h2><ul class="sources">' + "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in p["sources"]) + "</ul>"
    nodes = [business_node(), crumbs_node(crumbs),
             {"@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": p["date"],
              "dateModified": p["date"], "mainEntityOfPage": BASE + path, "image": f"{BASE}/assets/img/og.png",
              "author": {"@type": "Person", "name": B["owner"]}, "publisher": {"@id": f"{BASE}/#business"}}]
    h = head(f"{p['title']} | Morgan Remodelers", p["desc"], path, nodes)
    body = f"""<section class="page-hero"><div class="container narrow">
  {breadcrumbs(crumbs)}
  <h1>{e(p['title'])}</h1><p class="small muted">By {e(B['owner'])}, {e(B['brand'])} &middot; <time datetime="{p['date']}">{p['date']}</time></p>
</div></section>
<section class="section"><div class="container narrow prose reveal">{render_body(p['body'])}{src}
<div class="inline-cta">{icon('ruler')}<div><b>Planning a remodel?</b> Free in-home estimate and a written quote. {tel('inline-call')}</div></div></div></section>"""
    return h + body + foot()


def legal(kind):
    if kind == "privacy":
        title, h1 = "Privacy Policy | Morgan Remodelers", "Privacy policy"
        text = [("h2", "What we collect"), ("p", "When you send an estimate request we collect what you enter: name, phone, email, ZIP code and project details. We use it only to respond to you and to quote and schedule your project."),
                ("h2", "Form processing"), ("p", "Our estimate form is delivered by FormSubmit, a third-party form service, which passes your submission to our inbox."),
                ("h2", "Analytics"), ("p", "We use Google Analytics to understand how visitors use the site. It uses cookies and collects anonymous usage data. You can opt out with Google's browser add-on or your browser's cookie settings."),
                ("h2", "Sharing"), ("p", "We don't sell your information. We share it only with services we use to run the business, or when the law requires it."),
                ("h2", "Contact"), ("p", f"Questions about your data? Call {B['phone_display']}.")]
    else:
        title, h1 = "Terms of Use | Morgan Remodelers", "Terms of use"
        text = [("p", f"This website gives general information about the remodeling services of {B['legal_name']} (Morgan Remodelers). It is not a quote or a contract. Every project is priced in a written estimate and governed by a signed contract."),
                ("h2", "Guides and permit information"), ("p", "Our guides and permit checker summarize public information as a convenience. Rules change and vary by city. Confirm requirements with your city and the Arizona Registrar of Contractors before relying on them."),
                ("h2", "Licensing"), ("p", f"{B['legal_name']} is licensed by the Arizona Registrar of Contractors, license #{B['roc_license']}."),
                ("h2", "Illustrations"), ("p", "Drawings on this site are illustrations, not photos of specific projects."),
                ("h2", "Contact"), ("p", f"Call {B['phone_display']} with any questions.")]
    path = f"/{kind}"
    crumbs = [("Home", "/"), (h1, None)]
    h = head(title, f"{h1} for {B['domain']}.", path, [business_node(), crumbs_node(crumbs)])
    body = f"""<section class="page-hero"><div class="container narrow">{breadcrumbs(crumbs)}<h1>{h1}</h1><p class="small muted">Last updated {TODAY}</p></div></section>
<section class="section"><div class="container narrow prose">{render_body(text)}</div></section>"""
    return h + body + foot()


def page_404():
    h = head("Page not found | Morgan Remodelers", "That page doesn't exist.", "/404", [business_node()], robots="noindex")
    body = f"""<section class="page-hero nf"><div class="container narrow center">
  <p class="note">measured twice, still missing</p><h1>404: this room isn't built yet</h1>
  <p class="lede">The page you're after has moved or never existed. Try one of these instead.</p>
  <div class="hero-actions center-row"><a class="btn btn-primary" href="/">Home</a><a class="btn btn-outline" href="/#services">Services</a><a class="btn btn-outline" href="/contact">Contact</a></div>
</div></section>"""
    return h + body + foot()


# ---------------------------------------------------------------- static files
FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><rect width="44" height="44" rx="10" fill="#B5482A"/><path d="M9 33V19l13-9 13 9v14" stroke="#F6EFE4" stroke-width="3.2" fill="none" stroke-linejoin="round"/><path d="M15 33V23l7 6 7-6v10" stroke="#E7A43A" stroke-width="3.2" fill="none" stroke-linejoin="round"/></svg>"""

HEADERS = """/*
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; connect-src 'self' https://formsubmit.co https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com; form-action 'self' https://formsubmit.co

/assets/*
  Cache-Control: public, max-age=604800
"""

REDIRECTS = """# Likely paths from the old site, sent to the closest new page
/about-us /about 301
/contact-us /contact 301
/services /#services 301
/our-services /#services 301
/kitchen-remodeling /services/kitchen-remodeling 301
/bathroom-remodeling /services/bathroom-remodeling 301
/home-additions /services/home-additions 301
/concrete /services/concrete-patios 301
/flooring /services/flooring-installation 301
"""


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    if os.path.isdir(OUT):
        for name in os.listdir(OUT):
            p = os.path.join(OUT, name)
            if name == "assets":
                continue
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    pages = {"index.html": page_home(), "service-areas.html": page_areas(), "about.html": page_about(),
             "faq.html": page_faq(), "contact.html": page_contact(), "blog.html": page_blog_index(),
             "privacy.html": legal("privacy"), "terms.html": legal("terms"), "404.html": page_404()}
    for s in SERVICES:
        pages[f"services/{s['slug']}.html"] = page_service(s)
    for p in POSTS:
        pages[f"blog/{p['slug']}.html"] = page_post(p)
    for rel, text in pages.items():
        write(rel, text)
    # static assets live in ./static and are copied over
    src = os.path.join(ROOT, "static")
    shutil.copytree(src, os.path.join(OUT, "assets"), dirs_exist_ok=True)
    write("assets/img/favicon.svg", FAVICON)
    write("_headers", HEADERS)
    write("_redirects", REDIRECTS)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    urls = ["/"] + [f"/{k[:-5]}" for k in pages if k not in ("index.html", "404.html")]
    pri = lambda u: "1.0" if u == "/" else "0.9" if u.startswith("/services/") else "0.6" if u in ("/privacy", "/terms") else "0.7"
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{pri(u)}</priority></url>" for u in urls]
    write("sitemap.xml", "\n".join(sm + ["</urlset>", ""]))
    svc = "\n".join(f"- [{s['name']}]({BASE}/services/{s['slug']}): {s['short']}" for s in SERVICES)
    posts = "\n".join(f"- [{p['title']}]({BASE}/blog/{p['slug']}): {p['desc']}" for p in POSTS)
    write("llms.txt", f"""# {B['brand']} ({B['legal_name']})

> Licensed Arizona remodeling contractor (ROC #{B['roc_license']}, {B['roc_class']}) based in {B['city']}, {B['state']} {B['zip']}, owned by {B['owner']}. Kitchens, bathrooms, flooring, concrete, additions and exterior repairs across Phoenix and the West Valley. Phone {B['phone_display']}.

## Services
{svc}

## Service areas
{', '.join(B['areas'])}

## Guides
{posts}

## Contact
- [Free estimate]({BASE}/contact)
""")
    print(f"built {len(pages)} pages into {OUT}")


if __name__ == "__main__":
    main()
