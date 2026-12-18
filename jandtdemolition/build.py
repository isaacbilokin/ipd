#!/usr/bin/env python3
"""Build the jandtdemolition.com static site into ./site from business.json + content.py.

Usage: python3 build.py
"""
import datetime
import html
import json
import os
import shutil

from content import HOME_FAQS, SERVICES, SOURCES

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
B = json.load(open(os.path.join(ROOT, "business.json")))
BASE = f"https://{B['domain']}"
TODAY = datetime.date.today().isoformat()
SVC = {s["slug"]: s for s in SERVICES}
e = html.escape

FONTS = ("https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Work+Sans:wght@400;600;800"
         "&family=Caveat:wght@600&display=swap")

# Spray-paint "X" mark: crews tag walls that are coming out. Drawn in on scroll.
XMARK = ('<svg class="xmark draw" viewBox="0 0 40 40" aria-hidden="true">'
         '<path pathLength="1" d="M7 8 C16 17, 24 24, 33 33"/>'
         '<path pathLength="1" d="M33 7 C24 16, 15 25, 6 34"/></svg>')


def tel_link(cls="header-call"):
    return f'<a class="{cls}" href="tel:{B["phone_e164"]}"><span aria-hidden="true">&#9742;</span> {B["phone_display"]}</a>'


def business_node():
    n = {
        "@type": "HomeAndConstructionBusiness",
        "@id": f"{BASE}/#business",
        "name": B["brand"],
        "url": f"{BASE}/",
        "image": f"{BASE}/assets/img/og.png",
        "telephone": B["phone_e164"],
        "email": B["email"],
        "priceRange": "$$",
        "areaServed": [{"@type": "City", "name": f"{a}, {B['state']}"} for a in B["areas"]],
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification", "dayOfWeek": B["hours"]["days"],
            "opens": B["hours"]["opens"], "closes": B["hours"]["closes"]}],
    }
    same = [u for u in (B.get("gbp_url"), B.get("facebook")) if u]
    if same:
        n["sameAs"] = same
    return n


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


def head(title, desc, path, nodes):
    return f"""<!doctype html>
<html lang="en-US" class="no-js">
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
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#B8282B">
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
<body data-btn="press">
<a class="visually-hidden" href="#main">Skip to content</a>
<div class="announcement-bar">Free walkthrough quotes &middot; Interior demo and haul-off across the Portland metro</div>
<header class="site-header">
  <div class="container">
    <a class="logo" href="/" aria-label="{e(B['brand'])} home"><span class="logo-mark" aria-hidden="true">RCT</span><span class="logo-word">{e(B['brand'])}</span></a>
    <nav aria-label="Main"><a href="/#services">Services</a><a href="/about">About</a><a href="/contact">Contact</a></nav>
    {tel_link()}
  </div>
</header>
<main id="main">
"""


def foot():
    svc_links = "".join(f'<li><a href="/services/{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES)
    ccb = (f"<br>Oregon CCB #{e(B['ccb_license'])}" if B.get("ccb_license")
           else "<!-- TODO: Oregon requires the CCB license number on contractor advertising. Add it to business.json. -->")
    return f"""</main>
<section class="cta-band bg-primary">
  <div class="container">
    <h2>Got something that needs to come out?</h2>
    <p>Tell us what you're tearing out and we'll set up a free walkthrough.</p>
    <a class="btn btn-secondary" href="tel:{B['phone_e164']}">Call {B['phone_display']} <span class="ico" aria-hidden="true">&#8594;</span></a>
    <a class="btn btn-accent" href="/contact">Get a free quote <span class="ico" aria-hidden="true">&#8594;</span></a>
  </div>
</section>
<div class="caution" aria-hidden="true"></div>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <p class="footer-brand">{e(B['brand'])}</p>
        <p>{e(B['tagline'])}.</p>
        <p><a href="tel:{B['phone_e164']}">{B['phone_display']}</a><br><a href="mailto:{B['email']}">{B['email']}</a><br>Serving the Portland metro, {B['state']}{ccb}</p>
      </div>
      <div><h4>Services</h4><ul>{svc_links}</ul></div>
      <div><h4>Company</h4><ul><li><a href="/about">About</a></li><li><a href="/contact">Contact</a></li><li><a href="/privacy">Privacy</a></li><li><a href="/terms">Terms</a></li></ul></div>
      <div><h4>Hours</h4><p>{B['hours']['display']}</p><h4>Areas</h4><p>{e(', '.join(B['areas'][:8]))} and nearby</p></div>
    </div>
    <div class="footer-bottom"><span>&copy; <span id="year">{datetime.date.today().year}</span> {e(B['brand'])}. All rights reserved.</span><span class="signoff">Made with care in Portland, Oregon</span></div>
  </div>
</footer>
<nav class="mobile-cta" id="mobile-cta" aria-label="Quick contact" aria-hidden="true">
  <a class="call" href="tel:{B['phone_e164']}">&#9742; Call now</a><a class="quote" href="#quote">Get a quote</a>
</nav>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""


def lead_form(page_id, heading, service=None, contact=False, fid="quote"):
    if service:
        svc = f'<input type="hidden" name="service" value="{e(service)}">'
    else:
        opts = "".join(f"<option>{e(s['name'])}</option>" for s in SERVICES)
        svc = (f'<label>What needs to come out?<select name="service" required><option value="">Choose one</option>'
               f'{opts}<option>Something else</option></select></label>')
    extra = ""
    if contact:
        extra = ('<label>Email (optional)<input type="email" name="email" autocomplete="email"></label>'
                 '<label>Tell us about the job (optional)<textarea name="message" rows="4"></textarea></label>')
    cc = f'<input type="hidden" name="_cc" value="{e(B["cc_email"])}">' if B.get("cc_email") else ""
    return f"""<form class="lead-form dog-ear" id="{fid}" action="https://formsubmit.co/ajax/{B['lead_email']}" method="POST" novalidate>
  <h2>{heading}</h2>
  <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <input type="hidden" name="_subject" value="New {e(B['brand'])} lead">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="_template" value="table">{cc}
  <input type="hidden" name="source_page" value="{page_id}">
  <div class="form-row">
    <label>Your name<input type="text" name="name" autocomplete="name" required></label>
    <label>Phone<input type="tel" name="phone" inputmode="tel" autocomplete="tel" required></label>
    <label>City or neighborhood<input type="text" name="suburb" autocomplete="address-level2" required></label>
    {svc}{extra}
  </div>
  <button type="submit" class="btn btn-primary">Get my free quote <span class="ico" aria-hidden="true">&#8594;</span></button>
  <p class="form-note">We'll call you back to book a walkthrough. By submitting you agree to our <a href="/privacy">privacy policy</a>.</p>
</form>"""


def photo(label, cls="arch"):
    return (f'<figure class="frame {cls}"><!-- TODO: real job photo --><div class="photo-todo">'
            f'<span>{e(label)}</span></div></figure>')


def breadcrumbs(items):
    parts = []
    for name, url in items:
        parts.append(f'<a href="{url}">{e(name)}</a>' if url else f'<span aria-current="page">{e(name)}</span>')
    return f'<nav class="breadcrumbs container" aria-label="Breadcrumb">{" / ".join(parts)}</nav>'


def faq_html(faqs):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(text)


def cite(key):
    name, url = SOURCES[key]
    return f'<a href="{url}" rel="noopener" target="_blank">{e(name)}</a>'


# ---------- pages ----------

def home():
    cards = "".join(f"""<a class="service-card" href="/services/{s['slug']}" data-reveal="up">
<h3>{e(s['name'])}</h3><p>{e(s['short'])}</p><span class="more">See how we do it <span class="ico" aria-hidden="true">&#8594;</span></span></a>"""
                    for s in SERVICES)
    steps = [
        ("Call or send the form", "Tell us what's coming out. Photos help."),
        ("Free walkthrough", "We look at the job, check the age of the house and give you a written quote."),
        ("Surveys and permits sorted", "We make sure the asbestos survey and any permits are handled before work starts."),
        ("Demo day", "Floors protected, dust walls up, tear-out done in the right order."),
        ("Haul and sweep", "Every load leaves with us and the space is swept clean."),
    ]
    steps_html = "".join(f'<li class="ticket" data-reveal="up"><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in steps)
    areas = "".join(f"<li>{e(a)}</li>" for a in B["areas"])
    title = "Interior Demolition in Portland, OR | Rose City Teardown"
    desc = ("Interior demolition in Portland, OR: kitchens, bathrooms, flooring, decks and debris hauling. "
            "Dust control, haul-off included, free quotes.")
    nodes = [business_node(), {"@type": "WebSite", "@id": f"{BASE}/#site", "url": f"{BASE}/", "name": B["brand"]},
             faq_node(HOME_FAQS)]
    body = f"""
<section class="hero">
  <div class="container">
    <div class="hero-copy">
      <p class="overline">Portland's tear-out crew</p>
      <h1>Interior demolition in Portland, done <span class="squiggle">tidy<svg viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M3 14 C40 4, 70 18, 105 9 S170 5, 197 12"/></svg></span></h1>
      <p class="subhead">Kitchens, bathrooms, floors and decks taken out properly, the rest of your house protected, and every load hauled away the same day we finish.</p>
      <ul class="ticks">
        <li>Free walkthrough and written quote</li>
        <li>Dust walls, floor protection and a daily sweep</li>
        <li>Hauling and recycling included in every demo quote</li>
        <li>Asbestos survey and permit path checked before we start</li>
      </ul>
      <div class="hero-ctas">{tel_link('btn btn-primary')}<a class="btn btn-secondary" href="#quote">Get a quote <span class="ico" aria-hidden="true">&#8594;</span></a></div>
    </div>
    <div class="hero-side">
      {photo('Photo of a gutted room, broom clean, goes here', 'arch hero-arch')}
      <span class="sticker" aria-hidden="true">Haul-off<br>included</span>
      {lead_form('home-hero', 'Free demo quote')}
    </div>
  </div>
</section>

<section class="trust-bar bg-alt">
  <div class="container">
    <ul>
      <li>Free written quotes</li>
      <li>Haul-off included</li>
      <li>Portland metro, Oregon side</li>
      <li>Mon to Sat, 7am to 6pm</li>
      <!-- TODO: add "Oregon CCB #____" and "Bonded and insured" badges once confirmed in business.json -->
    </ul>
  </div>
</section>

<section id="services">
  <div class="container">
    <p class="overline">What we take out</p>
    <h2 class="xhead">{XMARK}Demolition services in Portland</h2>
    <p class="mb-3">Pick the job closest to yours. Every service includes protection, tear-out, hauling and a sweep at the end.</p>
    <div class="services-grid" data-stagger>{cards}</div>
  </div>
</section>

<section class="bg-dots">
  <div class="container why">
    <div class="why-main">
      <p class="overline">Why people call us</p>
      <h2>Demo that doesn't wreck the rest of the house</h2>
      <p>Demolition is the part of a remodel where the most can go wrong for the least reason: gouged hardwood in the hallway, dust through every vent, a dumpster on the lawn for two weeks. We plan the tear-out so none of that happens. It's the same careful, survey-first approach good crews use everywhere; a team doing <a href="https://housedemolitionnewcastle.com">house demolition in Newcastle</a> on the other side of the Pacific deals with the same old-house surprises, from asbestos sheeting to buried footings. Floors get covered from the front door to the work area, HVAC returns get sealed, and plastic walls go up before anyone picks up a bar.</p>
    </div>
    <div class="why-card" data-reveal="up"><h3>Survey first, swing second</h3><p>Oregon DEQ requires an accredited asbestos survey before demolition on homes built before 2004 ({cite('asb')}). We check it's done, and we don't touch flagged materials until the right licensed contractor has dealt with them.</p></div>
    <div class="why-card" data-reveal="up"><h3>One crew, one trip to the dump</h3><p>Hauling is part of every demo quote. We load as we go, sort out metal, clean wood and cardboard for recycling, and leave nothing behind for you to deal with.</p></div>
  </div>
</section>

<section>
  <div class="container narrow-grid">
    <div>
      <p class="overline">Not sure where to start?</p>
      <h2>Tell us what's coming out</h2>
      <p>Leave your name, number and neighborhood and we'll call you back to book a free walkthrough. Got photos? Have them handy for the call, they help a lot. Most kitchens and bathrooms can be quoted on a single visit.</p>
    </div>
    {lead_form('home-mid', 'Tell us about the job', fid='quote-2')}
  </div>
</section>

<section class="bg-alt">
  <div class="container">
    <p class="overline">What we run into</p>
    <h2 class="xhead">{XMARK}Problems we tear out every week</h2>
    <div class="two-col">
      <div><h3>Soft floors by the tub or toilet</h3><p>Usually a slow leak that's been rotting the subfloor for years. We take it out to solid framing and show you photos before going further.</p></div>
      <div><h3>Plaster and lath walls</h3><p>Common in Portland's older homes and much heavier than drywall. It changes the dumpster count, so we plan for it at the walkthrough.</p></div>
      <div><h3>Two or three floors stacked up</h3><p>Carpet over vinyl over fir boards. We pull every layer and tell you if the original wood underneath is worth saving.</p></div>
      <div><h3>Old sheet vinyl and black mastic</h3><p>A classic asbestos suspect. It gets tested before demolition, and handled by a licensed contractor if it's positive.</p></div>
      <div><h3>Rotted decks and ledgers</h3><p>Our wet winters are hard on wood. We dismantle the deck and check the siding and rim joist where it was attached.</p></div>
      <div><h3>Lead paint on trim</h3><p>Homes built before 1978 may have it. The EPA's lead-safe work practices change how the area is contained and cleaned ({cite('lead')}).</p></div>
    </div>
  </div>
</section>

<section class="bg-gingham">
  <div class="container">
    <p class="overline">What the neighbors say</p>
    <h2>Reviews</h2>
    <!-- TODO: add real reviews (name, quote, source) to business.json once collected. Never invent reviews. -->
    <div class="review-todo">
      <p class="hand">Real reviews from Portland customers go here once we have them.</p>
      <p>Worked with us? We'd love to hear how it went. <a href="/contact">Get in touch</a>.</p>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <p class="overline">How a job runs</p>
    <h2 class="xhead">{XMARK}From first call to a swept-out room</h2>
    <ol class="steps tickets" data-stagger>{steps_html}</ol>
  </div>
</section>

<section class="bg-accent">
  <div class="container">
    <h2>Where we work</h2>
    <p>We cover Portland and the Oregon side of the metro. If your town isn't listed, ask anyway.</p>
    <ul class="area-tags">{areas}</ul>
  </div>
</section>

<section class="faq">
  <div class="container">
    <p class="overline">Good questions</p>
    <h2>Demolition FAQ</h2>
    {faq_html(HOME_FAQS)}
  </div>
</section>
"""
    write("index.html", head(title, desc, "/", nodes) + body + foot())


def service_page(s):
    path = f"/services/{s['slug']}"
    items = [("Home", "/"), ("Services", "/#services"), (s["name"], None)]
    nodes = [
        business_node(),
        {"@type": "Service", "serviceType": s["name"], "name": s["title"], "description": s["meta"],
         "provider": {"@id": f"{BASE}/#business"},
         "areaServed": [{"@type": "City", "name": f"{B['base_city']}, {B['state']}"}],
         "url": BASE + path, "offers": {"@type": "Offer", "priceCurrency": "USD"}},
        crumbs_node(items), faq_node(s["faqs"]),
    ]
    inc = "".join(f"<li>{e(x)}</li>" for x in s["included"])
    signs = "".join(f"<li>{e(x)}</li>" for x in s["signs"])
    steps = "".join(f'<li class="ticket" data-reveal="up"><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in s["steps"])
    opts = "".join(f'<div class="opt" data-reveal="up"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in s["options"])
    price = "".join(f"<li>{e(x)}</li>" for x in s["pricing"])
    rel = "".join(f'<a class="service-card" href="/services/{r}"><h3>{e(SVC[r]["name"])}</h3><p>{e(SVC[r]["short"])}</p></a>'
                  for r in s["related"])
    cites = cite("asb")
    if s["slug"] == "selective-deconstruction":
        cites = cite("decon") + " &middot; " + cite("asb")
    city = f"{B['base_city']}"
    body = f"""{breadcrumbs(items)}
<section class="hero service-hero">
  <div class="container">
    <div class="hero-copy">
      <p class="overline">{e(s['name'])}</p>
      <h1>{e(s['name'])} in {city}, OR</h1>
      <p class="subhead">{e(s['lede'])}</p>
      <p>{e(s['who'])}</p>
      <div class="hero-ctas">{tel_link('btn btn-primary')}<a class="btn btn-secondary" href="#quote">Get a quote <span class="ico" aria-hidden="true">&#8594;</span></a></div>
    </div>
    <div class="hero-side">{lead_form('svc-' + s['slug'], 'Free ' + s['name'].lower() + ' quote', service=s['name'])}</div>
  </div>
</section>

<section class="bg-alt">
  <div class="container two-col">
    <div><h2 class="xhead">{XMARK}What's included</h2><ul class="ticks">{inc}</ul></div>
    <div><h2>Signs it's time</h2><ul class="dash">{signs}</ul>{photo('Photo of a ' + s['name'].lower() + ' job goes here', 'arch')}</div>
  </div>
</section>

<section>
  <div class="container">
    <h2>Our {e(s['name'].lower())} process</h2>
    <ol class="steps tickets" data-stagger>{steps}</ol>
  </div>
</section>

<section class="bg-dots">
  <div class="container">
    <h2>{e(s['name'])} options compared</h2>
    <div class="opts" data-stagger>{opts}</div>
  </div>
</section>

<section>
  <div class="container two-col">
    <div>
      <h2>What affects the price</h2>
      <p>Every quote is written after a walkthrough, because the same-looking room can hide very different work. These are the things that move the number:</p>
      <ul class="dash">{price}</ul>
    </div>
    <div>
      <h2>{e(s['name'])} in {city}: the local picture</h2>
      <p>{e(s['local'])}</p>
      <p class="sources">Sources: {cites}</p>
    </div>
  </div>
</section>

<section class="faq bg-alt">
  <div class="container">
    <h2>{e(s['name'])} questions</h2>
    {faq_html(s['faqs'])}
  </div>
</section>

<section>
  <div class="container">
    <h2>Related services</h2>
    <div class="services-grid">{rel}</div>
    <p class="mt">Want to know more about how we work? Read <a href="/about">about us</a> or <a href="/contact">get in touch</a>.</p>
  </div>
</section>
<script>window.addEventListener('load',function(){{if(typeof gtag==='function')gtag('event','view_service_page',{{service:'{s['slug']}'}});}});</script>
"""
    write(f"services/{s['slug']}.html", head(s["title"] + " | " + B["brand"], s["meta"], path, nodes) + body + foot())


def about():
    items = [("Home", "/"), ("About", None)]
    body = f"""{breadcrumbs(items)}
<section class="hero">
  <div class="container two-col">
    <div>
      <p class="overline">About us</p>
      <h1>About {e(B['brand'])}</h1>
      <p class="subhead">We're a Portland demolition crew that does the first, dirtiest part of a remodel so the people building the new room can start clean.</p>
      <!-- TODO: add the real owner/crew story (names, how long, why) once supplied. Do not invent it. -->
      <p>Our focus is interior demolition, decks and haul-off for houses and small commercial spaces across the Portland metro. That focus is deliberate: it's work that rewards care more than heavy machinery, and it's where most remodels go wrong first.</p>
      <h2>How we work</h2>
      <ul class="ticks">
        <li>A free walkthrough before every quote, with the price in writing</li>
        <li>Asbestos survey and permit path checked before work starts</li>
        <li>Floors, vents and doorways protected on every job</li>
        <li>We stop and show you photos before tearing out anything unexpected</li>
        <li>Hauling and recycling included, and the space swept when we leave</li>
      </ul>
      <p>Ready to talk about a project? <a href="/contact">Contact us</a> or call <a href="tel:{B['phone_e164']}">{B['phone_display']}</a>.</p>
    </div>
    <div>{photo('Photo of the crew and truck goes here', 'arch')}</div>
  </div>
</section>
"""
    write("about.html", head(f"About {B['brand']} | Demolition in Portland", "About Rose City Teardown: a Portland interior demolition and haul-off crew focused on careful tear-outs, dust control and clean job sites.", "/about",
                             [business_node(), crumbs_node(items)]) + body + foot())


def contact():
    items = [("Home", "/"), ("Contact", None)]
    areas = "".join(f"<li>{e(a)}</li>" for a in B["areas"])
    body = f"""{breadcrumbs(items)}
<section class="hero">
  <div class="container">
    <div class="hero-copy">
      <h1>Contact {e(B['brand'])}</h1>
      <p class="subhead">The quickest way to a quote is a phone call. The form works too, and we'll call you back.</p>
      <p><strong>Phone:</strong> <a href="tel:{B['phone_e164']}">{B['phone_display']}</a><br>
      <strong>Email:</strong> <a href="mailto:{B['email']}">{B['email']}</a><br>
      <strong>Hours:</strong> {B['hours']['display']}</p>
      <h2>Service area</h2>
      <ul class="area-tags light">{areas}</ul>
    </div>
    <div class="hero-side">{lead_form('contact', 'Request a free quote', contact=True)}</div>
  </div>
</section>
"""
    write("contact.html", head(f"Contact {B['brand']} | Portland Demolition", "Contact Rose City Teardown for interior demolition, deck removal and debris hauling in Portland, OR. Call or send the form for a free walkthrough quote.", "/contact",
                               [business_node(), crumbs_node(items)]) + body + foot())


def legal(slug, title, sections):
    items = [("Home", "/"), (title, None)]
    s = "".join(f"<h2>{e(h)}</h2><p>{p}</p>" for h, p in sections)
    body = f"""{breadcrumbs(items)}<section><div class="container prose"><h1>{e(title)}</h1><p>Last updated {TODAY}.</p>{s}</div></section>"""
    write(f"{slug}.html", head(f"{title} | {B['brand']}", f"{title} for {B['brand']}, an interior demolition and debris hauling service in the Portland, Oregon metro area.", f"/{slug}",
                               [business_node(), crumbs_node(items)]) + body + foot())


def privacy():
    legal("privacy", "Privacy Policy", [
        ("What we collect", "When you fill in a form we collect your name, phone number, city or neighborhood, the service you're interested in and anything you choose to tell us. If you call or email, we keep a record of that contact."),
        ("Why we collect it", "Only to respond to your request, quote your job and do the work. We don't sell your information."),
        ("Who processes it", "Form submissions are delivered to us by FormSubmit (formsubmit.co), a third-party service. We use Google Analytics 4, which uses cookies to tell us how visitors use the site. You can block these cookies in your browser or use Google's opt-out tool."),
        ("How long we keep it", "We keep job and contact records as long as needed for quoting, the job itself, warranty questions and our legal and tax obligations."),
        ("Your choices", f"You can ask us what information we hold about you, ask us to correct it, or ask us to delete it, by emailing <a href=\"mailto:{B['email']}\">{B['email']}</a>."),
    ])


def terms():
    legal("terms", "Terms of Service", [
        ("Quotes", "Quotes are written after a walkthrough and are based on what we can see. If we find something unexpected, such as hidden rot or materials that need testing, we stop and agree on any change with you before doing extra work."),
        ("Hazardous materials", "Asbestos, lead paint and other regulated materials must be identified and handled according to Oregon DEQ and EPA rules. We don't disturb materials flagged by a survey until they've been dealt with by a properly licensed contractor."),
        ("Scope", "We remove only what's in the agreed scope. Structural changes require plans from your engineer or general contractor."),
        ("Website content", "Information on this site is general and isn't legal or engineering advice. Check permit and regulatory requirements for your specific project."),
        ("Governing law", "These terms are governed by the laws of the State of Oregon."),
    ])


def notfound():
    top = "".join(f'<li><a href="/services/{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES[:3])
    body = f"""<section class="hero"><div class="container prose text-center">
<p class="overline">Well, this is awkward</p>
<h1>Looks like we demolished this page</h1>
<p>It's been hauled away. Try the <a href="/">homepage</a>, one of these, or just give us a call on <a href="tel:{B['phone_e164']}">{B['phone_display']}</a>.</p>
<ul class="dash center">{top}</ul></div></section>"""
    page = head(f"Page not found | {B['brand']}", "This page could not be found. Head back to the Rose City Teardown homepage for interior demolition and debris hauling in Portland.", "/404", [business_node()])
    write("404.html", page.replace('content="index,follow"', 'content="noindex"') + body + foot())


def static_files():
    urls = ["/", "/about", "/contact", "/privacy", "/terms"] + [f"/services/{s['slug']}" for s in SERVICES]
    sm = "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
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
    write("_redirects", "# Likely paths from the old WordPress site, sent to the closest new page\n"
          "/about-us /about 301\n/our-services /#services 301\n/contact-us /contact 301\n"
          "/terms-and-conditions /terms 301\n")


if __name__ == "__main__":
    if os.path.isdir(OUT):
        for name in os.listdir(OUT):
            if name != "assets":
                p = os.path.join(OUT, name)
                shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    home()
    for s in SERVICES:
        service_page(s)
    about(); contact(); privacy(); terms(); notfound(); static_files()
    print("built", OUT)
