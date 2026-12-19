#!/usr/bin/env python3
"""Build the maidmagicclean.com static site into ./site.

Usage: python3 build.py
"""
import datetime
import html
import json
import os
import shutil

from content import ADDONS, BUSINESS as B, HOME_FAQS, POSTS, PROMISES, REGIONS, REVIEWS, SERVICES, STEPS

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
BASE = f"https://{B['domain']}"
TODAY = datetime.date.today().isoformat()
e = html.escape

FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700;9..144,800"
         "&family=Manrope:wght@400;500;600;700&family=Caveat:wght@600&display=swap")

I = {
    "repeat": '<path d="M17 2.5 20.5 6 17 9.5"/><path d="M3.5 11V9.5A3.5 3.5 0 0 1 7 6h13.5"/><path d="M7 21.5 3.5 18 7 14.5"/><path d="M20.5 13v1.5A3.5 3.5 0 0 1 17 18H3.5"/>',
    "sparkle": '<path d="M12 3c.7 4.3 2.7 6.3 7 7-4.3.7-6.3 2.7-7 7-.7-4.3-2.7-6.3-7-7 4.3-.7 6.3-2.7 7-7z"/><path d="M19 16.5c.3 1.6 1 2.3 2.5 2.5-1.5.3-2.2 1-2.5 2.5-.3-1.5-1-2.2-2.5-2.5 1.5-.2 2.2-.9 2.5-2.5z"/>',
    "box": '<path d="M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/>',
    "hammer": '<path d="M14.5 5.5 18 9l-2 2-3.5-3.5"/><path d="M12.5 7.5 4 16a1.8 1.8 0 0 0 2.5 2.5l8.5-8.5"/><path d="M13 4l2-1 5 5-1 2"/>',
    "party": '<path d="M4 20 8.5 7.5l8 8z"/><path d="M13 4c1 1 1 2.5 0 3.5M17 9c1.2-.6 2.6-.4 3.5.5M15.5 3.5l.5 1.5M20 6l-1.5.5M19.5 13.5l1 1"/>',
    "bolt": '<path d="M13 2.5 4.5 13.5H11l-1 8 8.5-11H12z"/>',
    "building": '<path d="M4 21V5l8-2v18M12 8l8 2.5V21"/><path d="M7 8h2M7 12h2M7 16h2M15 13h2M15 17h2M2.5 21h19"/>',
    "phone": '<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3.5 6 1.2 1.2L7 5M3.5 12l1.2 1.2L7 11M3.5 18l1.2 1.2L7 17"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>',
    "star": '<path d="m12 3.5 2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "wand": '<path d="M4 20 15 9"/><path d="m14 4 .7 2.3L17 7l-2.3.7L14 10l-.7-2.3L11 7l2.3-.7z"/><path d="M19 12l.4 1.1 1.1.4-1.1.4L19 15l-.4-1.1-1.1-.4 1.1-.4z"/>',
}


def icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>')


STAR_D = "m12 3.5 2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"
STARS = '<span class="stars" aria-hidden="true">' + "".join(
    f'<svg viewBox="0 0 24 24"><path d="{STAR_D}"/></svg>' for _ in range(5)) + '</span>'

LOGO = '''<svg class="logo-mark" viewBox="0 0 48 48" aria-hidden="true">
<rect x="2" y="2" width="44" height="44" rx="14" fill="#6C3BF5"/>
<path d="M14 34 30 18" stroke="#FFC845" stroke-width="4" stroke-linecap="round"/>
<path d="M31 9c.6 3.4 2 4.8 5.4 5.4-3.4.6-4.8 2-5.4 5.4-.6-3.4-2-4.8-5.4-5.4 3.4-.6 4.8-2 5.4-5.4z" fill="#fff"/>
<circle cx="36.5" cy="27" r="2" fill="#22C9A0"/><circle cx="20" cy="12.5" r="1.6" fill="#22C9A0"/>
</svg>'''

# Window with Boca palms on the left and a Brooklyn skyline on the right: the two halves of the business.
HERO_ART = '''<svg class="hero-scene" viewBox="0 0 560 560" role="img" aria-label="Illustration of a sparkling clean living room with a window that looks out on palm trees on one side and the New York skyline on the other">
<defs>
 <linearGradient id="skyL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8EDCF2"/><stop offset="1" stop-color="#FFE9C9"/></linearGradient>
 <linearGradient id="skyR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9A6FF"/><stop offset="1" stop-color="#FFD2C4"/></linearGradient>
 <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF8EE"/><stop offset="1" stop-color="#FCEFE3"/></linearGradient>
 <linearGradient id="flr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7C9A8"/><stop offset="1" stop-color="#D3A57C"/></linearGradient>
 <clipPath id="wL"><rect x="110" y="70" width="170" height="230"/></clipPath>
 <clipPath id="wR"><rect x="280" y="70" width="170" height="230"/></clipPath>
</defs>
<rect width="560" height="560" fill="url(#wall)"/>
<rect y="420" width="560" height="140" fill="url(#flr)"/>
<path d="M0 432h560" stroke="#B98962" stroke-width="2" opacity=".35"/>
<g clip-path="url(#wL)">
 <rect x="110" y="70" width="170" height="230" fill="url(#skyL)"/>
 <circle cx="160" cy="118" r="22" fill="#FFD66B"/>
 <rect x="110" y="236" width="170" height="64" fill="#2FB7B0"/>
 <path d="M110 250c25-6 50 6 75 0s50-6 95 0" stroke="#fff" stroke-width="3" fill="none" opacity=".55"/>
 <rect x="110" y="268" width="170" height="32" fill="#F3DCAE"/>
 <path d="M228 300c-2-50 2-92 14-124" stroke="#87573A" stroke-width="7" fill="none" stroke-linecap="round"/>
 <g fill="#2E9E6A"><path d="M242 176c-28-14-56-10-72 8 24-8 46-4 72-8z"/><path d="M242 176c-14-24-40-32-62-24 22 4 42 12 62 24z"/><path d="M242 176c10-26 34-38 60-32-22 4-42 16-60 32z"/><path d="M242 176c26-8 52 2 66 20-22-10-42-14-66-20z"/></g>
</g>
<g clip-path="url(#wR)">
 <rect x="280" y="70" width="170" height="230" fill="url(#skyR)"/>
 <g fill="#5B3FB8" opacity=".55"><rect x="292" y="150" width="26" height="150"/><rect x="322" y="120" width="22" height="180"/><path d="M348 300V96l10-16 10 16v204z"/><rect x="372" y="160" width="30" height="140"/><rect x="406" y="130" width="22" height="170"/><rect x="430" y="176" width="24" height="124"/></g>
 <g fill="#3A1F7A"><rect x="280" y="230" width="44" height="70"/><rect x="328" y="214" width="40" height="86"/><rect x="372" y="240" width="50" height="60"/><rect x="424" y="222" width="30" height="78"/></g>
 <g fill="#FFC845"><rect x="288" y="242" width="6" height="8"/><rect x="304" y="258" width="6" height="8"/><rect x="336" y="226" width="6" height="8"/><rect x="352" y="250" width="6" height="8"/><rect x="384" y="252" width="6" height="8"/><rect x="402" y="268" width="6" height="8"/><rect x="432" y="236" width="6" height="8"/></g>
</g>
<rect x="104" y="64" width="352" height="242" rx="6" fill="none" stroke="#fff" stroke-width="12"/>
<path d="M280 64v242M104 186h352" stroke="#fff" stroke-width="6"/>
<rect x="88" y="300" width="384" height="16" rx="6" fill="#fff"/>
<path d="M90 60c30 40 30 200 0 250" stroke="#E8DDFF" stroke-width="26" fill="none" stroke-linecap="round"/>
<path d="M470 60c-30 40-30 200 0 250" stroke="#E8DDFF" stroke-width="26" fill="none" stroke-linecap="round"/>
<rect x="70" y="48" width="420" height="10" rx="5" fill="#3A1F7A"/>
<g transform="translate(100 336)">
 <rect x="0" y="44" width="330" height="70" rx="26" fill="#6C3BF5"/>
 <rect x="18" y="0" width="294" height="62" rx="24" fill="#8259FF"/>
 <rect x="-14" y="34" width="46" height="80" rx="18" fill="#5228D6"/>
 <rect x="298" y="34" width="46" height="80" rx="18" fill="#5228D6"/>
 <rect x="44" y="20" width="64" height="48" rx="15" fill="#FFC845" transform="rotate(-8 76 44)"/>
 <rect x="214" y="18" width="64" height="48" rx="15" fill="#22C9A0" transform="rotate(7 246 42)"/>
 <path d="M12 114v18M318 114v18" stroke="#3A1F7A" stroke-width="7" stroke-linecap="round"/>
</g>
<ellipse cx="270" cy="502" rx="190" ry="26" fill="#fff" opacity=".5"/>
<g transform="translate(472 330)">
 <path d="M8 120h46l-7 56H15z" fill="#fff" stroke="#1E1440" stroke-width="3"/>
 <g fill="#2E9E6A"><path d="M31 122c-18-30-30-58-24-92 10 28 18 56 24 92z"/><path d="M31 122c4-38 14-72 36-88-10 32-20 58-36 88z"/><path d="M31 122c-26-14-44-32-50-58 20 20 34 38 50 58z"/></g>
</g>
<g transform="translate(34 140)">
 <rect width="44" height="120" rx="6" fill="#fff" stroke="#1E1440" stroke-width="3"/>
 <circle cx="22" cy="40" r="12" fill="#FFC845"/><path d="M8 100l14-22 14 22z" fill="#22C9A0"/>
</g>
<g class="twinkle" fill="#fff">
 <path d="M200 380c1.4 8 5 11.6 13 13-8 1.4-11.6 5-13 13-1.4-8-5-11.6-13-13 8-1.4 11.6-5 13-13z"/>
 <path d="M388 470c1.2 7 4.3 10 11.3 11.3-7 1.2-10 4.3-11.3 11.3-1.2-7-4.3-10-11.3-11.3 7-1.2 10-4.3 11.3-11.3z"/>
 <path d="M60 470c1 6 3.5 8.5 9.5 9.5-6 1-8.5 3.5-9.5 9.5-1-6-3.5-8.5-9.5-9.5 6-1 8.5-3.5 9.5-9.5z" fill="#FFC845"/>
 <path d="M500 110c1.2 7 4.3 10 11.3 11.3-7 1.2-10 4.3-11.3 11.3-1.2-7-4.3-10-11.3-11.3 7-1.2 10-4.3 11.3-11.3z" fill="#FFC845"/>
</g>
</svg>'''


# ------------------------------------------------------------------ layout pieces
def nav():
    svc = "".join(f'<li><a href="/services/{s["slug"]}.html">{icon(s["icon"])}<span>{e(s["nav"])}</span></a></li>' for s in SERVICES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
 <div class="wrap hdr">
  <a class="brand" href="/" aria-label="{e(B["brand"])} home">{LOGO}<span class="brand-txt">Magic Clean <em>Maids</em></span></a>
  <nav class="main-nav" aria-label="Main">
   <ul>
    <li class="dd"><button type="button" aria-expanded="false">Services <span class="car" aria-hidden="true"></span></button><ul class="dd-menu">{svc}</ul></li>
    <li><a href="/service-areas.html">Areas</a></li>
    <li><a href="/reviews.html">Reviews</a></li>
    <li><a href="/about.html">About</a></li>
    <li><a href="/blog.html">Tips</a></li>
    <li><a href="/faq.html">FAQ</a></li>
   </ul>
  </nav>
  <div class="hdr-cta">
   <a class="hdr-phone" href="tel:{B["phone_e164"]}">{icon("phone")}<span>{B["phone_display"]}</span></a>
   <a class="btn btn-magic sm" href="/contact.html#quote"><span>Get a quote</span></a>
  </div>
  <button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
 </div>
</header>'''


def footer():
    svc = "".join(f'<li><a href="/services/{s["slug"]}.html">{e(s["nav"])}</a></li>' for s in SERVICES)
    fl = ", ".join(REGIONS[0]["areas"][:6])
    ny = ", ".join(REGIONS[1]["areas"])
    return f'''<section class="cta-band">
 <div class="wrap cta-in">
  <div><p class="eyebrow light">Ready when you are</p><h2>Come home to a place that feels like <span class="script">magic</span>.</h2>
  <p>Tell us about your home and we'll send a flat price, usually the same business day.</p></div>
  <div class="cta-btns"><a class="btn btn-gold" href="/contact.html#quote"><span>Request my price</span></a><a class="btn btn-ghost light" href="tel:{B["phone_e164"]}">{icon("phone")}<span>{B["phone_display"]}</span></a></div>
 </div>
 <div class="cta-sparks" aria-hidden="true"></div>
</section>
<footer class="site-footer">
 <div class="wrap ft-grid">
  <div class="ft-brand">
   <a class="brand light" href="/">{LOGO}<span class="brand-txt">Magic Clean <em>Maids</em></span></a>
   <p>House, apartment and move-out cleaning in South Florida and New York City. Black-owned and Latino-owned.</p>
   <p class="ft-rate">{STARS} <strong>{B["rating"]:.1f}</strong> from {B["reviews"]} Google reviews</p>
  </div>
  <div><h3>Services</h3><ul>{svc}</ul></div>
  <div><h3>Where we clean</h3><p><strong>South Florida:</strong> {fl} and more.</p><p><strong>New York City:</strong> {ny}.</p><p><a href="/service-areas.html">All service areas</a></p></div>
  <div><h3>Get in touch</h3><ul class="ft-contact">
   <li><a href="tel:{B["phone_e164"]}">{icon("phone")}{B["phone_display"]}</a></li>
   <li><a href="mailto:{B["email"]}">{icon("mail")}{B["email"]}</a></li>
   <li>{icon("clock")}{B["hours_label"]}</li>
   <li><a href="{B["gbp_url"]}" rel="noopener" target="_blank">{icon("star")}Read us on Google</a></li>
  </ul></div>
 </div>
 <div class="wrap ft-bottom"><p>&copy; {datetime.date.today().year} {e(B["brand"])}. All rights reserved.</p><p><a href="/privacy.html">Privacy</a> · <a href="/terms.html">Terms</a> · <a href="/sitemap.xml">Sitemap</a></p><p class="signoff">Swept with a little magic.</p></div>
</footer>
<a class="float-call" href="tel:{B["phone_e164"]}" aria-label="Call {e(B["brand"])}">{icon("phone")}</a>'''


def local_business():
    areas = [{"@type": "City", "name": a} for r in REGIONS for a in r["areas"]]
    return {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "additionalType": "https://www.wikidata.org/wiki/Q1371325",
        "@id": BASE + "/#business", "name": B["brand"], "url": BASE + "/",
        "telephone": B["phone_e164"], "email": B["email"], "image": BASE + "/assets/img/og.jpg",
        "logo": BASE + "/assets/img/favicon.svg", "priceRange": "$$",
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": B["hours_days"],
                                       "opens": B["opens"], "closes": B["closes"]}],
        "areaServed": areas,
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": B["rating"], "reviewCount": B["reviews"], "bestRating": 5},
        "sameAs": [B["gbp_url"]],
        "knowsAbout": [s["name"] for s in SERVICES],
    }


def page(path, title, desc, body, schema=None, crumbs=None, og_type="website"):
    url = BASE + "/" + ("" if path == "index.html" else path)
    url = url.replace("/index.html", "/")
    blocks = [local_business()] + (schema or [])
    if crumbs:
        blocks.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + h} for i, (n, h) in enumerate(crumbs)]})
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>' for b in blocks)
    ga = ""
    if B["ga4_id"]:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={B["ga4_id"]}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{B["ga4_id"]}");</script>')
    bc = ""
    if crumbs:
        bc = '<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>' + "".join(
            (f'<li><a href="{h}">{e(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{e(n)}</li>')
            for i, (n, h) in enumerate(crumbs)) + '</ol></nav>'
    doc = f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1E1440">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{e(B["brand"])}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/css/styles.css">
{ld}
{ga}
</head>
<body>
{nav()}
<main id="main">
{bc}
{body}
</main>
{footer()}
<script src="/assets/js/main.js" defer></script>
</body>
</html>
'''
    dest = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w") as f:
        f.write(doc)
    return path


def quote_form(source, preset=""):
    svc_opts = "".join(f'<option{" selected" if s["slug"] == preset else ""}>{e(s["name"])}</option>' for s in SERVICES)
    chips = "".join(f'<label class="chip"><input type="checkbox" name="Add-ons" value="{e(a)}"><span>{e(a)}</span></label>' for a, _ in ADDONS)
    return f'''<form class="quote" id="quote" data-quote action="https://formsubmit.co/ajax/{B["lead_email"]}" method="POST">
 <input type="hidden" name="_subject" value="New quote request: maidmagicclean.com">
 <input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
 <input type="hidden" name="Page" value="{e(source)}">
 <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
 <div class="q-head"><p class="eyebrow">Free, no-pressure quote</p><h2>Tell us about your place</h2><p class="muted">We reply {B["hours_label"].replace("Mon to Sat", "Monday to Saturday")}.</p></div>
 <div class="q-grid">
  <label class="fld"><span>Your name</span><input name="Name" required autocomplete="name"></label>
  <label class="fld"><span>Phone</span><input name="Phone" type="tel" required autocomplete="tel"></label>
  <label class="fld wide"><span>Email</span><input name="Email" type="email" autocomplete="email"></label>
  <label class="fld"><span>Area</span><select name="Region"><option>South Florida</option><option>New York City</option></select></label>
  <label class="fld"><span>City or neighborhood</span><input name="City" placeholder="e.g. Boca Raton or Park Slope"></label>
  <label class="fld"><span>Service</span><select name="Service" data-svc>{svc_opts}</select></label>
  <label class="fld"><span>How often?</span><select name="Frequency" data-freq><option>One time</option><option>Weekly</option><option>Every 2 weeks</option><option>Monthly</option></select></label>
  <div class="fld wide steppers">
   <div class="stepper" data-stepper><span>Bedrooms</span><button type="button" data-d="-1" aria-label="Fewer bedrooms">−</button><output>2</output><button type="button" data-d="1" aria-label="More bedrooms">+</button><input type="hidden" name="Bedrooms" value="2"></div>
   <div class="stepper" data-stepper><span>Bathrooms</span><button type="button" data-d="-1" aria-label="Fewer bathrooms">−</button><output>1</output><button type="button" data-d="1" aria-label="More bathrooms">+</button><input type="hidden" name="Bathrooms" value="1"></div>
  </div>
  <fieldset class="fld wide"><legend>Add-ons (optional)</legend><div class="chips">{chips}</div></fieldset>
  <label class="fld wide"><span>Anything we should know?</span><textarea name="Message" rows="3" placeholder="Pets, access, preferred date, products to avoid..."></textarea></label>
 </div>
 <button class="btn btn-magic wide" type="submit"><span>{icon("wand")} Send my request</span></button>
 <p class="q-note muted">Prefer to talk? Call or text <a href="tel:{B["phone_e164"]}">{B["phone_display"]}</a>. We never share your details.</p>
 <p class="q-status" role="status" aria-live="polite"></p>
</form>'''


def review_card(r, cls=""):
    return f'''<figure class="rev {cls}"><div class="rev-top">{STARS}<span class="rev-tag">{e(r["tag"])}</span></div>
<blockquote>“{e(r["text"])}”</blockquote><figcaption><strong>{e(r["name"])}</strong><span>{e(r["place"])} · Google review</span></figcaption></figure>'''


def faq_block(faqs, title="Questions, answered"):
    items = "".join(f'<details class="faq"><summary>{e(q)}<span class="pm" aria-hidden="true"></span></summary><div><p>{e(a)}</p></div></details>' for q, a in faqs)
    return f'<div class="faqs"><h2>{e(title)}</h2>{items}</div>', {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def svc_cards(skip=None):
    return "".join(f'''<a class="svc-card rv" href="/services/{s["slug"]}.html"><span class="svc-ic">{icon(s["icon"])}</span>
<h3>{e(s["name"])}</h3><p>{e(s["short"])}</p><span class="more">See what's included {icon("arrow")}</span></a>''' for s in SERVICES if s["slug"] != skip)


# ------------------------------------------------------------------ pages
def page_home():
    marquee = "".join(review_card(r) for r in REVIEWS)
    promises = "".join(f'<div class="promise rv"><span class="p-ic">{icon(i)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in PROMISES)
    steps = "".join(f'<li class="rv"><span class="n">{n + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for n, (t, d) in enumerate(STEPS))
    regions = "".join(f'''<div class="region rv"><h3>{icon("pin")}{e(r["name"])}</h3><p>{e(r["blurb"])}</p>
<ul class="pills">{"".join(f"<li>{e(a)}</li>" for a in r["areas"][:8])}</ul></div>''' for r in REGIONS)
    addons = "".join(f'<li><strong>{e(a)}</strong><span>{e(d)}</span></li>' for a, d in ADDONS)
    faq_html, faq_ld = faq_block(HOME_FAQS)
    body = f'''<section class="hero">
 <div class="hero-glow" aria-hidden="true"></div>
 <div class="wrap hero-grid">
  <div class="hero-copy">
   <p class="badge-row"><a class="g-badge" href="{B["gbp_url"]}" target="_blank" rel="noopener">{STARS}<strong>{B["rating"]:.1f}</strong><span>{B["reviews"]} Google reviews</span></a></p>
   <h1>House cleaning that feels like <span class="script">magic.</span></h1>
   <p class="lede">Recurring, deep and move-out cleaning for homes and apartments in <strong>Boca Raton, Delray Beach</strong> and across South Florida, and in <strong>New York City</strong>. On time, thorough, and checked room by room before we leave.</p>
   <div class="hero-btns"><a class="btn btn-magic" href="#quote"><span>{icon("wand")} Get my free quote</span></a><a class="btn btn-ghost" href="tel:{B["phone_e164"]}">{icon("phone")}<span>{B["phone_display"]}</span></a></div>
   <ul class="hero-ticks"><li>{icon("check")}Same-day slots when we can</li><li>{icon("check")}Supplies included</li><li>{icon("check")}24-hour re-clean promise</li></ul>
  </div>
  <div class="hero-art">
   <div class="wipe" data-wipe>
    {HERO_ART}
    <canvas class="grime" aria-hidden="true"></canvas>
    <p class="wipe-hint" aria-hidden="true">{icon("wand")} Drag to clean</p>
   </div>
   <div class="float-card fc1">{icon("clock")}<div><strong>Punctual</strong><span>the word our clients use most</span></div></div>
   <div class="float-card fc2">{icon("heart")}<div><strong>Black &amp; Latino-owned</strong><span>family-run care</span></div></div>
  </div>
 </div>
</section>

<section class="marquee" aria-label="What clients say">
 <div class="mq-track">{marquee}{marquee.replace('class="rev ', 'aria-hidden="true" class="rev ')}</div>
</section>

<section class="sec" id="services">
 <div class="wrap">
  <div class="sec-head rv"><p class="eyebrow">What we clean</p><h2>Pick your kind of clean</h2><p class="muted">Every visit follows a written checklist. Every team brings its own supplies.</p></div>
  <div class="svc-grid">{svc_cards()}</div>
 </div>
</section>

<section class="sec tint">
 <div class="wrap split">
  <div class="rv">
   <p class="eyebrow">Why people stay</p>
   <h2>The little things nobody else thinks to do</h2>
   <p>Our reviews keep mentioning the same details: dusted vents, a deep-cleaned fridge, cabinets organised, laundry washed and folded, a follow-up call afterwards. That's on purpose. We started Magic Clean Maids because good cleaners kept being impossible to find, and reliable ones even harder.</p>
   <div class="promises">{promises}</div>
  </div>
  <div class="addons rv"><h3>{icon("sparkle")} Popular add-ons</h3><ul>{addons}</ul><a class="btn btn-ghost" href="#quote"><span>Add them to my quote</span></a></div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <div class="sec-head rv"><p class="eyebrow">How it works</p><h2>From first call to sparkling in four steps</h2></div>
  <ol class="steps">{steps}</ol>
 </div>
</section>

<section class="sec dark">
 <div class="wrap">
  <div class="sec-head rv"><p class="eyebrow light">Two home bases</p><h2>South Florida sunshine and New York City walk-ups</h2></div>
  <div class="regions">{regions}</div>
  <p class="center"><a class="btn btn-gold" href="/service-areas.html"><span>See every area we cover</span></a></p>
 </div>
</section>

<section class="sec">
 <div class="wrap quote-wrap">
  <div class="quote-side rv">
   <p class="eyebrow">Get a price</p>
   <h2>A flat price before we book. No surprises on the day.</h2>
   <p>Tell us the size of your home and what you need. We'll confirm a price by phone, text or email, usually the same business day.</p>
   <ul class="ticks">{"".join(f"<li>{icon('check')}{t}</li>" for t in ["Monthly plans get retainer pricing", "Supplies and equipment included", "Not happy? Tell us within 24 hours and we re-clean", "Same-day and last-minute requests welcome"])}</ul>
   {review_card(REVIEWS[7], "solo")}
  </div>
  {quote_form("Home")}
 </div>
</section>

<section class="sec tint"><div class="wrap narrow">{faq_html}</div></section>'''
    page("index.html", "Magic Clean Maids | House Cleaning in Boca Raton, Delray Beach & NYC",
         "Five-star house, apartment, deep and move-out cleaning in Boca Raton, Delray Beach, South Florida and New York City. Call (347) 620-0803 for a flat-price quote.",
         body, [faq_ld])


def page_service(s):
    inc = "".join(f'<li>{icon("check")}<span>{e(x)}</span></li>' for x in s["includes"])
    good = "".join(f'<li>{icon("sparkle")}<span>{e(x)}</span></li>' for x in s["good_for"])
    revs = [r for r in REVIEWS if s["nav"].split()[0].lower() in r["tag"].lower()] or REVIEWS[:2]
    revs = (revs + [r for r in REVIEWS if r not in revs])[:2]
    faq_html, faq_ld = faq_block(s["faqs"], f'{s["name"]}: common questions')
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
              "description": s["short"], "provider": {"@id": BASE + "/#business"},
              "areaServed": [r["name"] for r in REGIONS], "url": f'{BASE}/services/{s["slug"]}.html'}
    body = f'''<section class="pg-hero">
 <div class="wrap pg-hero-in">
  <span class="pg-ic">{icon(s["icon"])}</span>
  <p class="eyebrow">Our services</p>
  <h1>{e(s["name"])}</h1>
  <p class="lede">{e(s["short"])}</p>
  <div class="hero-btns"><a class="btn btn-magic" href="#quote"><span>{icon("wand")} Price my {e(s["nav"].lower())}</span></a><a class="btn btn-ghost" href="tel:{B["phone_e164"]}">{icon("phone")}<span>{B["phone_display"]}</span></a></div>
 </div>
</section>
<section class="sec">
 <div class="wrap split">
  <div class="prose rv"><h2>How we do it</h2><p>{e(s["intro"])}</p>
   <h2>What's included</h2><ul class="inc">{inc}</ul>
   <h2>Great for</h2><ul class="good">{good}</ul>
  </div>
  <aside class="side rv">
   <div class="side-card"><h3>Where we offer this</h3>{"".join(f'<p><strong>{e(r["name"])}:</strong> {e(", ".join(r["areas"][:6]))}</p>' for r in REGIONS)}<a href="/service-areas.html">All areas {icon("arrow")}</a></div>
   {"".join(review_card(r) for r in revs)}
  </aside>
 </div>
</section>
<section class="sec tint"><div class="wrap narrow">{faq_html}</div></section>
<section class="sec"><div class="wrap quote-wrap single">{quote_form(s["name"], s["slug"])}</div></section>
<section class="sec tint"><div class="wrap"><div class="sec-head"><h2>Other ways we can help</h2></div><div class="svc-grid">{svc_cards(s["slug"])}</div></div></section>'''
    page(f'services/{s["slug"]}.html', f'{s["name"]} | Boca Raton, Delray Beach & NYC | Magic Clean Maids',
         f'{s["short"]} Serving South Florida and New York City. Call {B["phone_display"]}.', body, [svc_ld, faq_ld],
         [("Home", "/"), ("Services", "/#services"), (s["name"], f'/services/{s["slug"]}.html')])


def page_areas():
    tabs = "".join(f'<button type="button" role="tab" data-tab="{r["key"]}" aria-selected="{"true" if i == 0 else "false"}">{icon("pin")}{e(r["name"])}</button>' for i, r in enumerate(REGIONS))
    panels = "".join(f'''<div class="panel" role="tabpanel" data-panel="{r["key"]}"{"" if i == 0 else " hidden"}>
<p class="lede">{e(r["blurb"])}</p><ul class="area-grid">{"".join(f'<li>{icon("pin")}<span>{e(a)}</span></li>' for a in r["areas"])}</ul><p class="muted">{e(r["note"])}</p></div>''' for i, r in enumerate(REGIONS))
    body = f'''<section class="pg-hero"><div class="wrap pg-hero-in"><p class="eyebrow">Service areas</p><h1>Where we clean</h1>
<p class="lede">Two regions, one standard. We clean homes, apartments and small offices across South Florida and all five New York City boroughs.</p></div></section>
<section class="sec"><div class="wrap narrow">
 <div class="tabs" role="tablist" aria-label="Regions">{tabs}</div>{panels}
 <div class="callout rv">{icon("phone")}<p>Don't see your town? Call <a href="tel:{B["phone_e164"]}">{B["phone_display"]}</a>. If we can get a team there, we will.</p></div>
</div></section>
<section class="sec tint"><div class="wrap"><div class="sec-head"><h2>Services in every area</h2></div><div class="svc-grid">{svc_cards()}</div></div></section>
<section class="sec"><div class="wrap quote-wrap single">{quote_form("Service areas")}</div></section>'''
    page("service-areas.html", "Service Areas | South Florida & New York City | Magic Clean Maids",
         "Magic Clean Maids cleans homes in Boca Raton, Delray Beach, Boynton Beach, Fort Lauderdale and nearby, plus Brooklyn, Manhattan, Queens, the Bronx and Staten Island.",
         body, crumbs=[("Home", "/"), ("Service areas", "/service-areas.html")])


def page_reviews():
    cards = "".join(review_card(r, "rv") for r in REVIEWS)
    body = f'''<section class="pg-hero"><div class="wrap pg-hero-in"><p class="eyebrow">Reviews</p><h1>{B["rating"]:.1f} stars from {B["reviews"]} Google reviews</h1>
<p class="lede">Every one of our Google reviews is five stars. Here's a selection, in our clients' own words.</p>
<div class="hero-btns"><a class="btn btn-magic" href="{B["gbp_url"]}" target="_blank" rel="noopener"><span>{icon("star")} Read them all on Google</span></a></div></div></section>
<section class="sec"><div class="wrap"><div class="rev-grid">{cards}</div>
<p class="muted center small">Excerpts from public Google reviews, shortened. Reviewer names shown as first name and initial.</p></div></section>
<section class="sec tint"><div class="wrap quote-wrap single">{quote_form("Reviews")}</div></section>'''
    page("reviews.html", "Reviews | 5.0 Stars on Google | Magic Clean Maids",
         f"Read what clients in Boca Raton, Delray Beach and New York City say about Magic Clean Maids: {B['rating']:.1f} stars from {B['reviews']} Google reviews.",
         body, crumbs=[("Home", "/"), ("Reviews", "/reviews.html")])


def page_about():
    promises = "".join(f'<div class="promise rv"><span class="p-ic">{icon(i)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in PROMISES)
    body = f'''<section class="pg-hero"><div class="wrap pg-hero-in"><p class="eyebrow">About us</p><h1>A cleaning company built on referrals</h1>
<p class="lede">Magic Clean Maids is a Black-owned and Latino-owned cleaning company serving South Florida and New York City since {B["since"]}.</p></div></section>
<section class="sec"><div class="wrap split">
 <div class="prose rv">
  <h2>Why we started</h2>
  <p>Ask around and you'll hear the same story: a cleaner who was great once and never came back, or a company that sent someone different every time. We started Magic Clean Maids to be the opposite. Show up when we say we will, follow a real checklist, and treat every home like it belongs to family.</p>
  <p>Most of our clients found us the way people find anything they trust: a friend, a neighbour, a husband who recommended us for a baby shower clean-up. That's still how we grow, and it's why we follow up after every clean.</p>
  <h2>How we work</h2>
  <p>We split our time between two home bases. In South Florida we're in Boca Raton and Delray Beach most days, with regular routes through Boynton Beach, Deerfield Beach and down towards Fort Lauderdale. In New York City we clean apartments and brownstones across the boroughs. Same phone number, same standards.</p>
  <p>Our team brings its own supplies, works from a written checklist, and walks the home with you at the end. If something isn't right, tell us within 24 hours and we come back.</p>
 </div>
 <aside class="side rv"><div class="side-card stat"><strong>{B["rating"]:.1f}★</strong><span>average on Google</span></div><div class="side-card stat"><strong>{B["reviews"]}</strong><span>five-star reviews</span></div><div class="side-card stat"><strong>2</strong><span>regions: South Florida &amp; NYC</span></div></aside>
</div></section>
<section class="sec tint"><div class="wrap"><div class="sec-head"><h2>What we promise every client</h2></div><div class="promises four">{promises}</div></div></section>
<section class="sec"><div class="wrap quote-wrap single">{quote_form("About")}</div></section>'''
    page("about.html", "About Magic Clean Maids | Black & Latino-Owned Cleaning Company",
         "Magic Clean Maids is a family-run, Black-owned and Latino-owned house cleaning company serving Boca Raton, Delray Beach, South Florida and New York City.",
         body, crumbs=[("Home", "/"), ("About", "/about.html")])


def page_faq():
    allf = HOME_FAQS + [q for s in SERVICES for q in s["faqs"]]
    faq_html, faq_ld = faq_block(allf, "Frequently asked questions")
    body = f'''<section class="pg-hero"><div class="wrap pg-hero-in"><p class="eyebrow">FAQ</p><h1>Good questions, straight answers</h1>
<p class="lede">Everything people ask before booking their first clean. Can't find yours? Call <a href="tel:{B["phone_e164"]}">{B["phone_display"]}</a>.</p></div></section>
<section class="sec"><div class="wrap narrow">{faq_html}</div></section>
<section class="sec tint"><div class="wrap quote-wrap single">{quote_form("FAQ")}</div></section>'''
    page("faq.html", "FAQ | House Cleaning Questions | Magic Clean Maids",
         "Answers on pricing, supplies, scheduling, same-day cleans, service areas and our re-clean promise.",
         body, [faq_ld], [("Home", "/"), ("FAQ", "/faq.html")])


def page_contact():
    body = f'''<section class="pg-hero"><div class="wrap pg-hero-in"><p class="eyebrow">Contact</p><h1>Let's get your place sparkling</h1>
<p class="lede">Call, text or send the form. We answer {B["hours_label"].replace("Mon to Sat", "Monday to Saturday")}.</p></div></section>
<section class="sec"><div class="wrap quote-wrap">
 <div class="quote-side">
  <ul class="contact-list">
   <li><span class="p-ic">{icon("phone")}</span><div><strong>Call or text</strong><a href="tel:{B["phone_e164"]}">{B["phone_display"]}</a></div></li>
   <li><span class="p-ic">{icon("mail")}</span><div><strong>Email</strong><a href="mailto:{B["email"]}">{B["email"]}</a></div></li>
   <li><span class="p-ic">{icon("clock")}</span><div><strong>Hours</strong><span>{B["hours_label"]}. Closed Sunday.</span></div></li>
   <li><span class="p-ic">{icon("pin")}</span><div><strong>Areas</strong><span>South Florida (Boca Raton, Delray Beach and nearby) and New York City</span></div></li>
  </ul>
  {review_card(REVIEWS[0], "solo")}
 </div>
 {quote_form("Contact")}
</div></section>'''
    page("contact.html", "Contact & Free Quote | Magic Clean Maids",
         f"Get a flat-price cleaning quote from Magic Clean Maids. Call or text {B['phone_display']}, {B['hours_label']}.",
         body, crumbs=[("Home", "/"), ("Contact", "/contact.html")])


def page_blog():
    cards = "".join(f'''<a class="post-card rv" href="/blog/{p["slug"]}.html"><span class="post-meta">{datetime.date.fromisoformat(p["date"]).strftime("%B %-d, %Y")} · {p["read"]} min read</span>
<h2>{e(p["title"])}</h2><p>{e(p["desc"])}</p><span class="more">Read it {icon("arrow")}</span></a>''' for p in POSTS)
    body = f'''<section class="pg-hero"><div class="wrap pg-hero-in"><p class="eyebrow">Cleaning tips</p><h1>Tips from our cleaning team</h1>
<p class="lede">Practical advice for keeping a home clean between visits, moving out without losing your deposit, and getting the most from a cleaner.</p></div></section>
<section class="sec"><div class="wrap post-grid">{cards}</div></section>'''
    page("blog.html", "Cleaning Tips & Guides | Magic Clean Maids",
         "Cleaning schedules, move-out checklists and practical home tips from the Magic Clean Maids team.",
         body, crumbs=[("Home", "/"), ("Tips", "/blog.html")])


def page_post(p):
    parts = []
    for kind, val in p["body"]:
        if kind == "ul":
            parts.append("<ul>" + "".join(f"<li>{e(x)}</li>" for x in val) + "</ul>")
        else:
            parts.append(f"<{kind}>{e(val)}</{kind}>")
    src = ""
    if p["sources"]:
        src = '<div class="sources"><h2>Sources</h2><ul>' + "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in p["sources"]) + "</ul></div>"
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
          "datePublished": p["date"], "dateModified": p["date"], "author": {"@type": "Organization", "name": B["brand"]},
          "publisher": {"@id": BASE + "/#business"}, "mainEntityOfPage": f'{BASE}/blog/{p["slug"]}.html', "image": BASE + "/assets/img/og.jpg"}
    body = f'''<article class="sec post"><div class="wrap narrow prose">
<p class="post-meta">{datetime.date.fromisoformat(p["date"]).strftime("%B %-d, %Y")} · {p["read"]} min read · By the Magic Clean Maids team</p>
<h1>{e(p["title"])}</h1><p class="lede">{e(p["desc"])}</p>
{"".join(parts)}{src}
<div class="callout">{icon("wand")}<p>Want us to handle it? <a href="/contact.html#quote">Get a flat-price quote</a> or call <a href="tel:{B["phone_e164"]}">{B["phone_display"]}</a>.</p></div>
</div></article>'''
    page(f'blog/{p["slug"]}.html', f'{p["title"]} | Magic Clean Maids', p["desc"], body, [ld],
         [("Home", "/"), ("Tips", "/blog.html"), (p["title"], f'/blog/{p["slug"]}.html')], og_type="article")


def page_legal(kind):
    if kind == "privacy":
        title, h = "Privacy Policy", [
            ("What we collect", "When you request a quote we collect the details you enter: name, phone, email, location, home size, the service you want and any notes. We use them only to respond to you, price and schedule your clean."),
            ("How the form works", "Quote requests are delivered to our inbox through FormSubmit, a form-to-email service. We don't sell or rent your information to anyone."),
            ("Cookies and analytics", "This site doesn't set advertising cookies. If we enable Google Analytics, it collects anonymous usage data such as pages viewed, which you can block with your browser settings."),
            ("Keeping your data", "We keep client records for as long as you use our services and as required for tax and accounting. Ask us to delete your details at any time."),
            ("Contact", f"Questions about privacy? Email {B['email']} or call {B['phone_display']}."),
        ]
    else:
        title, h = "Terms of Service", [
            ("Quotes and pricing", "We confirm a price before we book. If the home is substantially larger or dirtier than described, we'll talk to you before doing extra work."),
            ("Cancellations", "Please give us at least 24 hours' notice to cancel or reschedule. Late cancellations or lockouts may be charged a fee, which we'll tell you about when you book."),
            ("Re-clean promise", "If you're not happy with any area we cleaned, tell us within 24 hours and we'll come back to re-clean it at no charge."),
            ("Access and safety", "Please secure pets and valuables, and let us know about anything fragile. We may decline tasks that are unsafe, such as climbing beyond a step ladder or handling biohazards."),
            ("Damage", "We take care with your belongings. If something is damaged, tell us within 24 hours and we'll work with you to put it right."),
            ("Contact", f"Questions about these terms? Email {B['email']} or call {B['phone_display']}."),
        ]
    secs = "".join(f"<h2>{e(a)}</h2><p>{e(b)}</p>" for a, b in h)
    body = f'''<section class="sec"><div class="wrap narrow prose"><h1>{title}</h1><p class="muted">Last updated {datetime.date.today().strftime("%B %-d, %Y")}</p>{secs}</div></section>'''
    page(f"{kind}.html", f"{title} | Magic Clean Maids", f"{title} for {B['domain']}.", body,
         crumbs=[("Home", "/"), (title, f"/{kind}.html")])


def page_404():
    body = f'''<section class="sec nf"><div class="wrap narrow center">
<p class="nf-num">4<span>{icon("wand")}</span>4</p><h1>This page vanished</h1>
<p class="lede">We cleaned so well the page disappeared. Try one of these instead.</p>
<div class="hero-btns center"><a class="btn btn-magic" href="/"><span>Back home</span></a><a class="btn btn-ghost" href="/contact.html#quote"><span>Get a quote</span></a></div>
</div></section>
<section class="sec tint"><div class="wrap"><div class="svc-grid">{svc_cards()}</div></div></section>'''
    page("404.html", "Page not found | Magic Clean Maids", "That page could not be found.", body)


def write_extras(pages):
    urls = [p for p in pages if p not in ("404.html",)]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in urls:
        loc = BASE + "/" + ("" if p == "index.html" else p)
        pri = "1.0" if p == "index.html" else ("0.8" if p.startswith("services/") else "0.6")
        sm.append(f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><priority>{pri}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    llms = [f"# {B['brand']}", "", f"> House and apartment cleaning company serving South Florida (Boca Raton, Delray Beach and nearby) and New York City. {B['rating']:.1f} stars from {B['reviews']} Google reviews. Black-owned and Latino-owned.", "",
            f"- Phone: {B['phone_display']}", f"- Email: {B['email']}", f"- Hours: {B['hours_label']}", "", "## Services"]
    llms += [f"- [{s['name']}]({BASE}/services/{s['slug']}.html): {s['short']}" for s in SERVICES]
    llms += ["", "## Service areas"] + [f"- {r['name']}: {', '.join(r['areas'])}" for r in REGIONS]
    llms += ["", "## Guides"] + [f"- [{p['title']}]({BASE}/blog/{p['slug']}.html)" for p in POSTS]
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(llms) + "\n")


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "static"), OUT)
    pages = []
    page_home(); pages.append("index.html")
    for s in SERVICES:
        page_service(s); pages.append(f'services/{s["slug"]}.html')
    page_areas(); page_reviews(); page_about(); page_faq(); page_contact(); page_blog()
    pages += ["service-areas.html", "reviews.html", "about.html", "faq.html", "contact.html", "blog.html"]
    for p in POSTS:
        page_post(p); pages.append(f'blog/{p["slug"]}.html')
    page_legal("privacy"); page_legal("terms"); pages += ["privacy.html", "terms.html"]
    page_404()
    write_extras(pages)
    print(f"Built {len(pages) + 1} pages into {OUT}")


if __name__ == "__main__":
    main()
