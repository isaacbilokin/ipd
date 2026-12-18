#!/usr/bin/env python3
"""Render the Prime Build Roofing & Construction site into ./site/"""
import json, os, shutil, datetime, html
from content import SERVICES, HOME_FAQS, SRC

B = json.load(open(os.path.join(os.path.dirname(__file__), "business.json")))
OUT = os.path.join(os.path.dirname(__file__), "site")
D = B["domain"]
TODAY = datetime.date.today().isoformat()
SV = {s["slug"]: s for s in SERVICES}
e = html.escape

FONTS = "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Caveat:wght@600&family=Nunito+Sans:wght@400;700;800&display=swap"

ICONS = {
 "roof": '<path d="M4 30 32 8l28 22"/><path d="M12 24v30h40V24"/><path d="M20 18l4 3m8-9 4 3m8 3 4 3"/>',
 "gutter": '<path d="M6 14h44a6 6 0 0 1-6 8H12a6 6 0 0 1-6-8z"/><path d="M42 22v26a6 6 0 0 0 6 6h8"/><path d="M50 58c0 2-1.5 3-3 3"/>',
 "sheet": '<path d="M6 46 22 14h36L42 46z"/><path d="M14 46l16-32M22 46l16-32M30 46l16-32"/>',
 "tap": '<path d="M14 20h22a8 8 0 0 1 8 8v4"/><path d="M24 12v8M18 12h12"/><path d="M44 40c-3 4-3 7 0 9 3-2 3-5 0-9z"/><path d="M8 56h48"/>',
 "house": '<path d="M8 30 32 10l24 20"/><path d="M14 26v28h36V26"/><path d="M27 54V40h10v14"/><path d="M42 18v-8h6v13"/>',
 "pergola": '<path d="M6 18h52M10 24h44"/><path d="M14 18v38M50 18v38"/><path d="M20 12v12M32 12v12M44 12v12"/>',
 "leaf": '<path d="M14 50C14 26 30 12 54 10c0 24-14 40-38 40z"/><path d="M14 50 40 24"/><path d="M6 56h52"/>',
}
def icon(n, cls="svc-ico"):
    return f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</svg>'

# Signature: a Colorbond gutter run with a downpipe; a raindrop falls down it once when scrolled into view.
def gutter(edge="var(--bg)", label=""):
    return f'''<div class="gutter-rule" style="--edge:{edge}" aria-hidden="true"><svg viewBox="0 0 1200 70" preserveAspectRatio="none" class="gutter-run"><path d="M0 8h1120c8 0 12 4 12 12v0c0 8-6 14-14 14H0z" class="g-body"/><path d="M0 8h1120" class="g-lip"/></svg><div class="g-pipe"><span class="g-drop"></span></div></div>'''

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": obj}, ensure_ascii=False) + '</script>'

BIZ_ID = D + "/#business"
def business_schema():
    b = {
        "@type": "RoofingContractor", "@id": BIZ_ID, "name": B["name"], "url": D + "/",
        "logo": D + "/assets/img/favicon.svg", "image": D + "/assets/img/og.png",
        "telephone": B["phone_e164"], "email": B["email"], "priceRange": "$$",
        "address": {"@type": "PostalAddress", "addressLocality": "Sydney", "addressRegion": "NSW", "addressCountry": "AU"},
        "areaServed": [{"@type": "City", "name": "Sydney, NSW"}],
        "sameAs": [B["gbp"]],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{D}/services/{s['slug']}"}} for s in SERVICES],
    }
    if B.get("abn"):
        b["taxID"] = B["abn"]
    return b

def crumbs_schema(items):
    out = []
    for i, (name, url) in enumerate(items, 1):
        it = {"@type": "ListItem", "position": i, "name": name}
        if url: it["item"] = D + url
        out.append(it)
    return {"@type": "BreadcrumbList", "itemListElement": out}

def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def tel(cls="", text=None):
    return f'<a href="tel:{B["phone_e164"]}" class="{cls}">{text or B["phone_display"]}</a>'

PHONE_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.46.57 3.6a1 1 0 0 1-.25 1z"/></svg>'

LOGO = f'''<a href="/" class="logo" aria-label="{e(B['name'])} home"><svg viewBox="0 0 48 40" width="44" height="37" aria-hidden="true"><path d="M3 20 24 4l21 16" fill="none" stroke="var(--primary)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M10 19v18h28V19" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linejoin="round"/><path d="M20 37V27h8v10" fill="var(--pop)" stroke="var(--ink)" stroke-width="3"/></svg><span class="logo-text"><b>Prime Build</b><small>Roofing &amp; Construction</small></span></a>'''

def head(title, desc, path, extra_ld=None, og_type="website"):
    url = D + (path if path != "/" else "/")
    ga = B["ga4"]
    graph = [business_schema()] + (extra_ld or [])
    return f'''<!doctype html>
<html lang="en-AU" class="no-js">
<head>
<meta charset="utf-8">
<script>document.documentElement.className='js'</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{D}/assets/img/og.png">
<meta property="og:url" content="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="en_AU">
<meta property="og:site_name" content="{e(B['name'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{D}/assets/img/og.png">
<meta name="theme-color" content="#9A3A1C">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/css/styles.css">
<!-- TODO: replace {ga} with the real GA4 measurement ID (business.json > ga4) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={ga}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{ga}');</script>
{ld(graph)}
</head>
<body data-btn="press">
<a class="skip" href="#main">Skip to content</a>
<div class="announcement-bar">Roofing, gutters and renovations across {e(B['area_text'])}</div>
<header class="site-header"><div class="container">
{LOGO}
<nav aria-label="Main"><a href="/#services">Services</a><a href="/about">About</a><a href="/contact">Contact</a></nav>
<a class="header-call" href="tel:{B['phone_e164']}">{PHONE_SVG}<span>{B['phone_display']}</span></a>
</div></header>
<main id="main">
'''

def footer():
    svc = "".join(f'<li><a href="/services/{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES)
    abn = f'<br>ABN {e(B["abn"])}' if B.get("abn") else '<!-- TODO: ABN (business.json > abn) -->'
    lic = f'<br>NSW contractor licence {e(B["licence"])}' if B.get("licence") else '<!-- TODO: NSW contractor licence number. NSW requires it on advertising for licensed work (business.json > licence) -->'
    return f'''</main>
<footer class="site-footer">
{gutter("var(--ink)")}
<div class="container"><div class="footer-grid">
<div>{LOGO.replace('class="logo"','class="logo logo-foot"')}
<p class="foot-tag">Roof repairs, new roofs, gutters and home renovations for {e(B['area_text'])}.</p>
<p><strong>{e(B['name'])}</strong><br>Servicing Sydney, NSW<br>Phone: {tel()}<br>Email: <a href="mailto:{B['email']}">{B['email']}</a>{abn}{lic}</p></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Company</h4><ul><li><a href="/about">About us</a></li><li><a href="/contact">Contact</a></li><li><a href="/privacy">Privacy policy</a></li><li><a href="/terms">Terms</a></li></ul></div>
<div><h4>Hours and area</h4><p><!-- TODO: business hours (business.json > hours) -->Call for availability.</p><p>Sydney and surrounding areas, NSW.</p></div>
</div>
<div class="footer-bottom"><span>&copy; <span id="year">2026</span> {e(B['name'])}. All rights reserved.</span><span class="hand signoff">Built with care in Sydney, NSW</span></div>
</div></footer>
<div class="mobile-cta" id="mobile-cta" aria-hidden="true"><a class="call" href="tel:{B['phone_e164']}">{PHONE_SVG} Call now</a><a class="quote" href="#quote">Get a quote</a></div>
<script src="/assets/js/main.js" defer></script>
</body></html>
'''

def form(page_id, heading, service=None, contact=False, fid="quote"):
    if service:
        svc = f'<input type="hidden" name="service" value="{e(service)}">'
    else:
        opts = "".join(f"<option>{e(s['name'])}</option>" for s in SERVICES)
        svc = f'<div><label for="{fid}-service">What do you need?</label><select id="{fid}-service" name="service" required><option value="">Choose a service</option>{opts}<option>Something else</option></select></div>'
    extra = ""
    if contact:
        extra = f'<div><label for="{fid}-email">Email (optional)</label><input id="{fid}-email" name="email" type="email" autocomplete="email"></div><div><label for="{fid}-msg">Tell us about the job (optional)</label><textarea id="{fid}-msg" name="message" rows="4"></textarea></div>'
    return f'''<form class="lead-form" id="{fid}" action="https://formsubmit.co/ajax/{B['form_email']}" method="POST" novalidate>
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<input type="hidden" name="_subject" value="New {e(B['name'])} lead">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="source_page" value="{page_id}">
<h2>{heading}</h2>
<div class="form-row">
<div><label for="{fid}-name">Your name</label><input id="{fid}-name" name="name" autocomplete="name" required></div>
<div><label for="{fid}-phone">Phone</label><input id="{fid}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></div>
<div><label for="{fid}-suburb">Suburb</label><input id="{fid}-suburb" name="suburb" autocomplete="address-level2" required></div>
{svc}{extra}
</div>
<button type="submit" class="btn btn-primary">Get a free quote <span class="ico" aria-hidden="true">&rarr;</span></button>
<p class="form-note">We'll call you back to talk it through. By submitting you agree to our <a href="/privacy">privacy policy</a>.</p>
</form>'''

def cta_band(h="Got a leak, a tired roof or a reno in mind?", p="Give us a ring or send your details and we'll come and take a look."):
    return f'''<section class="cta-band bg-primary"><div class="container">
<h2>{h}</h2><p>{p}</p>
<div class="cta-actions"><a class="btn btn-secondary" href="tel:{B['phone_e164']}">{PHONE_SVG} Call {B['phone_display']}</a><a class="btn btn-accent" href="/contact">Request a quote <span class="ico" aria-hidden="true">&rarr;</span></a></div>
</div></section>'''

def breadcrumbs(items):
    parts = []
    for name, url in items:
        parts.append(f'<a href="{url}">{e(name)}</a>' if url else f'<span aria-current="page">{e(name)}</span>')
    return '<nav class="breadcrumbs container" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(parts) + '</nav>'

def faq_block(faqs, heading="Questions we get asked"):
    items = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs)
    return f'<section class="faq" id="faq"><div class="container narrow"><span class="overline">fair questions</span><h2>{heading}</h2>{items}</div></section>'

def cite(keys):
    return " ".join(f'<a class="src" href="{SRC[k][1]}" rel="noopener" target="_blank">{e(SRC[k][0])}</a>' for k in keys)

def review_cards():
    out = ""
    for r in B["reviews"]:
        out += f'<figure class="review-card polaroid-ish" data-reveal="up"><blockquote><p>&ldquo;{e(r["quote"])}&rdquo;</p></blockquote><figcaption><cite>{e(r["name"])}</cite><span class="muted">Client</span></figcaption></figure>'
    out += '<!-- TODO: add more genuine reviews (Google Business Profile). Do not write any. --><div class="review-card review-todo" data-reveal="up"><p class="hand">Your next Google review goes here.</p><p>We only show real reviews from real customers. <a href="' + B["gbp"] + '" rel="noopener" target="_blank">See us on Google</a>.</p></div>'
    return out

def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

HOUSE_ILLO = '''<svg class="hero-illo" viewBox="0 0 520 440" role="img" aria-label="Illustration of a Sydney house with a new tiled roof and gutters">
<rect width="520" height="440" fill="var(--bg-alt)"/>
<circle cx="420" cy="90" r="46" fill="var(--pop)"/>
<path d="M0 360 C120 330 260 350 520 320 V440 H0z" fill="#C9B79C"/>
<g class="illo-house">
<rect x="110" y="200" width="300" height="170" fill="#E9D7C2" stroke="var(--ink)" stroke-width="4"/>
<g fill="#C66A3D" stroke="var(--ink)" stroke-width="3">
<path d="M80 210 260 80 440 210z"/>
</g>
<g stroke="#8E3A1A" stroke-width="3" fill="none" opacity=".75">
<path d="M130 196h260M160 174h200M190 152h140M220 130h80"/>
<path d="M150 196l12-22M190 196l12-22M230 196l12-22M270 196l12-22M310 196l12-22M350 196l12-22M200 174l12-22M240 174l12-22M280 174l12-22M320 174l-0 0M230 152l12-22M270 152l12-22"/>
</g>
<path d="M76 210h368" stroke="var(--ink)" stroke-width="10" stroke-linecap="round"/>
<path d="M76 210h368" stroke="#4A5A5E" stroke-width="5" stroke-linecap="round"/>
<path d="M436 214v150" stroke="#4A5A5E" stroke-width="9" stroke-linecap="round"/>
<rect x="150" y="240" width="70" height="60" fill="#F7EFE3" stroke="var(--ink)" stroke-width="4"/>
<path d="M185 240v60M150 270h70" stroke="var(--ink)" stroke-width="3"/>
<rect x="300" y="240" width="70" height="60" fill="#F7EFE3" stroke="var(--ink)" stroke-width="4"/>
<path d="M335 240v60M300 270h70" stroke="var(--ink)" stroke-width="3"/>
<rect x="232" y="290" width="56" height="80" fill="var(--accent)" stroke="var(--ink)" stroke-width="4"/>
<circle cx="276" cy="332" r="4" fill="var(--pop)"/>
</g>
<g fill="#3E6B3A"><circle cx="70" cy="330" r="34"/><circle cx="470" cy="345" r="26"/></g>
</svg>'''

def home():
    cards = "".join(f'''<a class="service-card" href="/services/{s['slug']}" data-reveal="up">{icon(s['icon'])}<h3>{e(s['name'])}</h3><p>{e(s['card'])}</p><span class="more">See how we do it <span class="ico" aria-hidden="true">&rarr;</span></span></a>''' for s in SERVICES)
    regions = "".join(f"<li>{e(r)}</li>" for r in B["regions"])
    problems = [
        ("Leaks during storms", "A drip after heavy rain usually traces back to one spot: a cracked tile, gaps in ridge capping, a rusted flashing or a blocked valley. We find it on the roof, photograph it and fix that first.", "roof-restoration-and-repairs"),
        ("Overflowing or rusted gutters", "Gutters that spill in a downpour often need more downpipes or better fall, not just a clean. Gutters and downpipes are sized to the stormwater standard AS/NZS 3500.3.", "gutters-and-downpipes"),
        ("Cracked, slipped or broken tiles", "Tiles crack from foot traffic, branches and age. Where matching tiles can be sourced we swap them out; where they can't, we talk through options.", "roof-restoration-and-repairs"),
        ("Crumbling ridge capping", "On tile roofs the mortar under the ridge caps breaks down over time. Re-bedding and re-pointing stops a very common source of leaks.", "roof-restoration-and-repairs"),
        ("Leaking bathrooms", "Water marks outside the shower usually mean failed waterproofing. In NSW, wet area waterproofing is licensed work and is done to AS 3740.", "bathroom-and-kitchen-renovations"),
        ("A pergola that leaks at the wall", "The join between a patio roof and the house is where most leaks start. It needs proper flashing, which is everyday work for a roofer.", "porches-and-pergolas"),
    ]
    prob = "".join(f'<div class="type-item" data-reveal="up"><h3>{e(t)}</h3><p>{e(p)} <a href="/services/{l}">More on {e(SV[l]["name"].lower())}</a>.</p></div>' for t, p, l in problems)
    kinds = [
        ("Colorbond steel roofs", "Light, fewer joins and a wide colour range. BlueScope makes COLORBOND Ultra steel for more severe coastal conditions.", "colorbond-and-tile-roof-installation"),
        ("Concrete and terracotta tile roofs", "Repairs, ridge re-bedding and full re-roofs. Tiles are installed to AS 2050.", "colorbond-and-tile-roof-installation"),
        ("Full roof restorations", "Clean, repair and recoat a roof that's structurally sound but tired.", "roof-restoration-and-repairs"),
        ("Bathrooms, kitchens and laundries", "Strip-out to fit-off with licensed trades coordinated for you.", "bathroom-and-kitchen-renovations"),
        ("Whole house renovations", "Layouts opened up and tired homes updated, roof included if needed.", "house-renovations-and-remodelling"),
        ("Yards and outdoor areas", "Pergolas, porches, paving, turf and drainage.", "landscaping"),
    ]
    kind = "".join(f'<div class="type-item" data-reveal="up"><h3>{e(t)}</h3><p>{e(p)} <a href="/services/{l}">{e(SV[l]["name"])}</a>.</p></div>' for t, p, l in kinds)
    steps = [
        ("Call or send your details", "Tell us what's going on. A photo from your phone helps if you have one."),
        ("We come and look", "On the roof, not from the street. We take photos of what we find."),
        ("Written quote", "You get the photos and a written quote, with urgent work separated from nice-to-haves."),
        ("We do the work", "Safe set-up, the job done properly, and the site kept tidy as we go."),
        ("Clean up and check", "Rubbish gone, gutters cleared of our mess, and after photos sent to you."),
    ]
    st = "".join(f'<li class="ticket" data-reveal="up"><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in steps)
    desc = "Roof restoration, repairs, gutters and home renovations across Sydney. Prime Build gives free written quotes with photos. Call 0406 031 009."
    page = head("Roofing & Renovations Sydney | Prime Build Roofing", desc, "/", [faq_schema(HOME_FAQS), {"@type": "WebSite", "@id": D + "/#website", "url": D + "/", "name": B["name"]}])
    page += f'''
<section class="hero"><div class="container">
<div class="hero-copy">
<span class="overline">Sydney roofers &amp; builders</span>
<h1>Roof repairs and renovations <span class="squiggle">done properly<svg viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M3 14 C40 4, 70 18, 105 9 S170 5, 197 12"/></svg></span> across Sydney</h1>
<p class="subhead">Leaks, cracked tiles, new Colorbond or tile roofs, gutters, bathrooms, kitchens and whole-house renos. One team for the roof and the rest of the house.</p>
<ul class="ticks"><li>Free written quotes</li><li>Photos of your roof before we quote</li><li>Roofing and building on the same job</li><li>Sydney based, servicing surrounding areas</li></ul>
<div class="hero-actions"><a class="btn btn-primary btn-big" href="tel:{B['phone_e164']}">{PHONE_SVG} Call {B['phone_display']}</a><span class="hand arrow-note" aria-hidden="true">or pop your details in here
<svg viewBox="0 0 90 50" width="90" height="50"><path d="M4 8c30 0 60 10 78 34M70 40l12 2 0-12" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg></span></div>
</div>
<div class="hero-side">
<figure class="hero-blob"><!-- TODO: real photo of a finished Prime Build roof (WebP, under 400KB, fetchpriority=high) -->{HOUSE_ILLO}</figure>
{form("home-hero", "Get a free quote")}
</div>
</div></section>

<section class="trust-bar bg-alt" aria-label="Why people call us"><div class="container"><ul>
<li>Sydney based</li><li>Free written quotes</li><li>Roofing + building, one team</li><li>Real photos of your roof</li>
<!-- TODO: add "Licensed: NSW [number]" and "Insured" badges once confirmed (business.json > licence, insurance) -->
</ul></div></section>

<section id="services"><div class="container">
<span class="overline">what we do</span>
<h2>Roofing and renovation services in Sydney</h2>
<p class="lede">Most jobs start on the roof. Plenty finish in the kitchen, the bathroom or the backyard.</p>
<div class="services-grid" data-stagger>{cards}</div>
</div></section>

{gutter("var(--bg)")}
<section class="why bg-accent"><div class="container">
<span class="overline on-dark">why us</span>
<h2>Why Sydney homeowners call Prime Build</h2>
<div class="why-grid">
<div class="why-big" data-reveal="up"><h3>We show you the problem before we fix it</h3><p>Most people never see their own roof. We take photos up there and send them with the quote, so you can see the cracked tile, the rusted flashing or the gap in the ridge for yourself. One of our clients put it well: we explain the problem and what needs to be done. That's how we like to work, and it means you only pay for what the roof actually needs.</p><p class="hand note">no scare tactics, just photos</p></div>
<div class="why-stack">
<div data-reveal="up"><h3>Roof and reno, one team</h3><p>A renovation that touches the roof, a pergola that needs flashing into the house, a bathroom with a leak from above: we handle the roofing and the building, so there's no finger-pointing between two trades and you deal with one contact.</p></div>
<div data-reveal="up"><h3>Done to the rules</h3><p>In NSW, residential building work over $5,000 must be done by a licensed contractor, with a written contract, and work over $20,000 needs home building insurance. We work to those rules and to the Australian Standards for roofing, drainage and waterproofing. <a href="{SRC['licence'][1]}" rel="noopener" target="_blank">NSW licensing rules</a>.</p></div>
</div></div>
</div></section>

<section class="mid-form bg-alt"><div class="container mid-grid">
<div><span class="overline">quick one</span><h2>Not sure what's wrong with your roof?</h2><p>Send your details and we'll call you back. If you can, have a photo of the ceiling stain or the roof from the street handy, it helps us work out what to bring.</p><p class="hand">we'd rather look than guess</p></div>
{form("home-mid", "Ask us to take a look", fid="quote-2")}
</div></section>

<section class="types"><div class="container">
<span class="overline">sound familiar?</span>
<h2>What roofing problems do we fix?</h2>
<div class="type-grid" data-stagger>{prob}</div>
</div></section>

<section class="types bg-dots"><div class="container">
<h2>What types of roofing and building work do we do?</h2>
<div class="type-grid" data-stagger>{kind}</div>
</div></section>

<section class="reviews bg-gingham"><div class="container">
<h2 class="hand-heading">What our clients say</h2>
<div class="review-grid">{review_cards()}</div>
</div></section>

<section class="people"><div class="container people-grid">
<figure class="polaroid tape" data-reveal="up" style="--tilt:-3deg"><!-- TODO: real photo of the team or the ute on a job --><div class="photo-todo">Photo of the team on a Sydney roof goes here</div><figcaption>the crew</figcaption></figure>
<div><span class="overline">who you'll deal with</span><h2>A Sydney team that answers its own phone</h2>
<p>Prime Build Roofing &amp; Construction is a Sydney roofing and building business. Clients have mentioned {e(B['manager'])} by name for being honest and responsive, and that's the standard the whole team works to.</p>
<!-- TODO: owner story (who started the business, when, why). Do not invent. -->
<p><a href="/about">More about us</a></p></div>
</div></section>

<section class="how bg-alt"><div class="container">
<span class="overline">how a job runs</span>
<h2>From first call to clean-up</h2>
<ol class="tickets" data-stagger>{st}</ol>
</div></section>

<section class="area" id="service-area"><div class="container area-grid">
<div><span class="overline">where we work</span><h2>Servicing Sydney and surrounding areas</h2><p>We're based in Sydney and work across the city. If you're not sure we cover your suburb, call and ask, it takes ten seconds.</p></div>
<div class="map-card" data-reveal="up"><p class="hand">we're often in...</p><!-- TODO: confirm regions with the owner --><ul class="tag-cloud">{regions}</ul></div>
</div></section>

{faq_block(HOME_FAQS)}
{cta_band()}
'''
    page += footer()
    write("index.html", page)

def service_page(s):
    path = f"/services/{s['slug']}"
    title = f"{s['kw']} Sydney | Prime Build"
    if len(title) > 60: title = f"{s['kw']} Sydney"
    desc = f"Need {s['kw'].lower()} in Sydney? Prime Build inspects first and sends photos with a written quote. Call {B['phone_display']} for a free quote."
    svc_schema = {"@type": "Service", "serviceType": s["name"], "name": f"{s['name']} in Sydney", "description": s["lead"], "provider": {"@id": BIZ_ID}, "areaServed": [{"@type": "City", "name": "Sydney, NSW"}], "url": D + path, "offers": {"@type": "Offer", "priceCurrency": "AUD"}}
    crumbs = [("Home", "/"), ("Services", "/#services"), (s["name"], None)]
    page = head(title, desc, path, [svc_schema, crumbs_schema(crumbs), faq_schema(s["faqs"])])
    inc = "".join(f"<li>{e(x)}</li>" for x in s["included"])
    signs = "".join(f"<li>{e(x)}</li>" for x in s["signs"])
    steps = "".join(f'<li class="ticket" data-reveal="up"><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in s["process"])
    rows = "".join(f"<tr><th scope='row'>{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in s["compare"])
    price = "".join(f"<li>{e(x)}</li>" for x in s["pricing"])
    rel = "".join(f'<a class="service-card" href="/services/{r}">{icon(SV[r]["icon"])}<h3>{e(SV[r]["name"])}</h3><p>{e(SV[r]["card"])}</p></a>' for r in s["related"])
    page += breadcrumbs([("Home", "/"), ("Services", "/#services"), (s["name"], None)])
    page += f'''
<section class="svc-hero"><div class="container svc-hero-grid">
<div><span class="overline">{e(s['name'].lower())}</span>
<h1>{e(s['kw'])} in Sydney</h1>
<p class="subhead">{e(s['lead'])}</p>
<p><strong>Good fit for:</strong> {e(s['suits'])}</p>
<div class="hero-actions"><a class="btn btn-primary btn-big" href="tel:{B['phone_e164']}">{PHONE_SVG} Call {B['phone_display']}</a></div>
</div>
{form("svc-" + s['slug'], "Free quote for " + e(s['name'].lower()), service=s['name'])}
</div></section>

<section class="bg-alt"><div class="container two-col">
<div><h2>What's included in our {e(s['kw'].lower())}</h2><ul class="ticks">{inc}</ul></div>
<div><h2>Signs you need it</h2><ul class="dots-list">{signs}</ul><figure class="polaroid tape" style="--tilt:2deg" data-reveal="up"><!-- TODO: real job photo for {s['slug']} --><div class="photo-todo">Photo of a real {e(s['name'].lower())} job goes here</div><figcaption>a recent job</figcaption></figure></div>
</div></section>

<section><div class="container"><h2>Our {e(s['kw'].lower())} process</h2><ol class="tickets" data-stagger>{steps}</ol></div></section>

{gutter("var(--bg)")}
<section class="bg-dots"><div class="container"><h2>Options compared</h2>
<div class="table-wrap"><table class="compare"><thead><tr><th scope="col">Option</th><th scope="col">Best for</th><th scope="col">What to know</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>

<section><div class="container two-col">
<div><h2>What affects the price</h2><p>Every job is quoted after we've looked at it. These are the things that move the number:</p><ul class="dots-list">{price}</ul><p class="muted">Quotes are in AUD and state whether GST is included. <!-- TODO: confirm GST registration --></p></div>
<div class="local-card"><h2>{e(s['kw'])} in Sydney: local things to know</h2><p>{e(s['local'])}</p><p class="sources">Sources: {cite(s['local_src'])}</p></div>
</div></section>

<section class="reviews bg-gingham"><div class="container"><h2 class="hand-heading">What our clients say</h2><div class="review-grid">{review_cards()}</div></div></section>

{faq_block(s['faqs'], e(s['name']) + " questions")}

<section class="bg-alt"><div class="container"><h2>Related services</h2><div class="services-grid">{rel}</div>
<p class="more-links"><a href="/about">About Prime Build</a> &middot; <a href="/contact">Contact us</a></p></div></section>
<script>window.addEventListener('load',function(){{if(typeof gtag==='function')gtag('event','view_service_page',{{service:'{s['slug']}'}});}});</script>
{cta_band("Ready for a quote on " + e(s['name'].lower()) + "?")}
'''
    page += footer()
    write(f"services/{s['slug']}.html", page)

def simple_page(fname, path, title, desc, crumbname, body, extra_ld=None):
    page = head(title, desc, path, [crumbs_schema([("Home", "/"), (crumbname, None)])] + (extra_ld or []))
    page += breadcrumbs([("Home", "/"), (crumbname, None)])
    page += body + footer()
    write(fname, page)

def about():
    body = f'''<section class="page-hero"><div class="container narrow"><span class="overline">about us</span><h1>About Prime Build Roofing &amp; Construction</h1>
<p class="subhead">A Sydney roofing and building team that does the roof and the renovation, and explains both in plain English.</p></div></section>
<section class="bg-alt"><div class="container two-col">
<div><h2>Who we are</h2>
<p>Prime Build Roofing &amp; Construction works across Sydney and surrounding areas on roof repairs, restorations, new Colorbond and tile roofs, gutters and downpipes, bathrooms, kitchens, renovations, pergolas and landscaping.</p>
<p>Clients have named {e(B['manager'])} for running an honest, responsive team. We'd rather show you photos of the problem and let you decide than talk you into work you don't need.</p>
<!-- TODO: real owner story: who, since when, why they started, anything personal and true. Do not invent. -->
<p class="hand">photos first, then a quote</p></div>
<figure class="polaroid tape" style="--tilt:2deg"><!-- TODO: real photo of the owner or team --><div class="photo-todo">Photo of the Prime Build team goes here</div><figcaption>on the tools</figcaption></figure>
</div></section>
<section><div class="container"><h2>How we work</h2>
<div class="why-grid simple">
<div><h3>We look before we quote</h3><p>On the roof, with photos, so the quote matches what's really there.</p></div>
<div><h3>Written quotes and contracts</h3><p>Everything in writing. In NSW, residential building work over $5,000 needs a written contract and a licensed contractor. <a href="{SRC['contracts'][1]}" rel="noopener" target="_blank">NSW contract rules</a>.</p></div>
<div><h3>Safe on the roof</h3><p>Roof work with a risk of falling more than 2 metres is planned with a safe work method statement under NSW rules. <a href="{SRC['swms'][1]}" rel="noopener" target="_blank">SafeWork NSW</a>.</p></div>
</div></div></section>
<section class="reviews bg-gingham"><div class="container"><h2 class="hand-heading">What our clients say</h2><div class="review-grid">{review_cards()}</div></div></section>
{cta_band()}'''
    simple_page("about.html", "/about", "About Prime Build | Roofing & Renovations Sydney", "About Prime Build Roofing & Construction, a Sydney roofing and building team for roof repairs, new roofs, gutters and renovations. Call 0406 031 009 for a free quote.", "About", body)

def contact():
    body = f'''<section class="page-hero"><div class="container contact-grid">
<div><span class="overline">say g'day</span><h1>Contact Prime Build Roofing &amp; Construction</h1>
<p class="subhead">The quickest way to reach us is a phone call. Otherwise, send your details and we'll ring you back.</p>
<div class="contact-card">
<p><strong>Phone:</strong> {tel()}</p>
<p><strong>Email:</strong> <a href="mailto:{B['email']}">{B['email']}</a></p>
<p><strong>Service area:</strong> Sydney and surrounding areas, NSW</p>
<p><strong>Hours:</strong> <!-- TODO: hours -->Call for availability</p>
</div>
<p class="hand">a photo of the problem always helps</p></div>
{form("contact", "Send us your details", contact=True)}
</div></section>
{cta_band()}'''
    simple_page("contact.html", "/contact", "Contact Prime Build | Sydney Roofing & Building", "Contact Prime Build Roofing & Construction in Sydney for roof repairs, new roofs, gutters and renovations. Call 0406 031 009 or send your details for a free quote.", "Contact", body)

def privacy():
    body = f'''<section class="legal"><div class="container narrow"><h1>Privacy Policy</h1>
<p>Last updated: {TODAY}. This policy explains how {e(B['name'])} ("we", "us") handles personal information. We follow the Australian Privacy Principles (APPs) in the Privacy Act 1988 (Cth).</p>
<h2>What we collect</h2><p>When you fill in a form, call or email us, we collect what you give us: usually your name, phone number, suburb, email and details about the job. When you visit the site, Google Analytics collects usage information such as pages viewed, device type and approximate location, using cookies.</p>
<h2>Why we collect it</h2><p>To respond to your enquiry, quote and carry out work, keep records, and understand how the site is used so we can improve it. We don't sell your information.</p>
<h2>Who we share it with</h2><p>Your enquiry goes to {e(B['name'])}. We may share job details with licensed trades who work on your job (for example a plumber or electrician) where needed to do the work.</p>
<h2>Overseas disclosure</h2><p>Website forms are processed by FormSubmit, a service based in the United States, which passes your submission to us by email. Google Analytics data is processed by Google, which may store it outside Australia. By using the forms you acknowledge your information may be handled overseas (APP 8).</p>
<h2>Cookies</h2><p>Google Analytics uses cookies. You can block or delete cookies in your browser settings; the site will still work.</p>
<h2>Access and correction</h2><p>You can ask to see or correct the personal information we hold about you by contacting us at <a href="mailto:{B['email']}">{B['email']}</a> or {tel()}.</p>
<h2>Complaints</h2><p>If you have a privacy complaint, contact us first and we'll respond within 30 days. If you're not satisfied, you can contact the Office of the Australian Information Commissioner at <a href="https://www.oaic.gov.au" rel="noopener" target="_blank">oaic.gov.au</a>.</p>
</div></section>'''
    simple_page("privacy.html", "/privacy", "Privacy Policy | Prime Build Roofing & Construction", "How Prime Build Roofing & Construction collects, uses and protects personal information from enquiries, calls and website visits, under the Australian Privacy Principles.", "Privacy policy", body)

def terms():
    body = f'''<section class="legal"><div class="container narrow"><h1>Terms of Use</h1>
<p>Last updated: {TODAY}. These terms apply to this website and to quotes provided by {e(B['name'])}.</p>
<h2>Website information</h2><p>Information on this site is general. It is not a quote, and it doesn't replace an inspection of your property.</p>
<h2>Quotes and pricing</h2><p>Quotes are given in writing after inspection, in Australian dollars, and state whether GST is included. A quote is valid for the period shown on it. Work over $5,000 is carried out under a written contract as required by the Home Building Act 1989 (NSW). Some work may be carried out by licensed trades engaged by us.</p>
<h2>Your rights under the Australian Consumer Law</h2><p>Our services come with guarantees that cannot be excluded under the Australian Consumer Law. Nothing in these terms limits those guarantees or any statutory warranties under the Home Building Act 1989 (NSW).</p>
<h2>Limitation of liability</h2><p>To the extent permitted by law, and except for the consumer guarantees above, we are not liable for any loss arising from use of this website.</p>
<h2>Governing law</h2><p>These terms are governed by the laws of New South Wales.</p>
<h2>Contact</h2><p>{tel()} &middot; <a href="mailto:{B['email']}">{B['email']}</a></p>
</div></section>'''
    simple_page("terms.html", "/terms", "Terms | Prime Build Roofing & Construction", "Website terms and quote terms for Prime Build Roofing & Construction in Sydney, including pricing, written contracts and your rights under the Australian Consumer Law.", "Terms", body)

def notfound():
    top = "".join(f'<li><a href="/services/{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES[:3])
    page = head("Page not found | Prime Build Roofing", "This page has slipped off the roof. Head back to Prime Build Roofing & Construction for roof repairs, gutters and renovations across Sydney.", "/404")
    page = page.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex">')
    page += f'''<section class="page-hero nf"><div class="container narrow text-center">
<svg class="nf-tile" viewBox="0 0 120 80" aria-hidden="true"><path d="M10 70 30 10h60l20 60z" fill="var(--primary)" stroke="var(--ink)" stroke-width="4"/><path d="M60 10 50 40l15 5-8 25" fill="none" stroke="var(--bg)" stroke-width="5" stroke-linecap="round"/></svg>
<h1>This page has slipped off the roof</h1>
<p class="subhead">Like a loose tile, it's not where it should be. We can fix tiles, not broken links, so try one of these:</p>
<ul class="nf-links"><li><a href="/">Home</a></li>{top}</ul>
<p>Or call us on {tel()}.</p></div></section>'''
    page += footer()
    write("404.html", page)

def extras():
    urls = ["/", "/about", "/contact", "/privacy", "/terms"] + [f"/services/{s['slug']}" for s in SERVICES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{D}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n")
    write("_headers", """/*
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; connect-src 'self' https://formsubmit.co https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com; frame-src https://www.google.com; form-action 'self' https://formsubmit.co

/assets/*
  Cache-Control: public, max-age=604800
""")
    write("_redirects", """/our-services/ /#services 301
/our-services /#services 301
/our-locations/ /#service-area 301
/our-locations /#service-area 301
/about-us/ /about 301
/about-us /about 301
/contact/ /contact 301
/privacy-policy/ /privacy 301
/privacy-policy /privacy 301
/services/roof-restoration/ /services/roof-restoration-and-repairs 301
/services/roof-restoration /services/roof-restoration-and-repairs 301
/services/porch-and-pergola/ /services/porches-and-pergolas 301
/services/porch-and-pergola /services/porches-and-pergolas 301
/top-notch-roofing-and-building-maintenance-services-across-sydney/ / 301
/shop/ / 301
/services/safety-comfort/ /#services 301
/services/laminate/ /#services 301
/services/ventilation/ /#services 301
/services/storage-seating/ /#services 301
/services/varnished-wood/ /#services 301
/feed/ / 301
""")

if __name__ == "__main__":
    if os.path.exists(OUT):
        for n in os.listdir(OUT):
            p = os.path.join(OUT, n)
            if n == "assets": continue
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    home(); [service_page(s) for s in SERVICES]; about(); contact(); privacy(); terms(); notfound(); extras()
    print("built", len(SERVICES) + 6, "pages")
