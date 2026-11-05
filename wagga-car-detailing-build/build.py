import json, os, sys, html, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *

OUT = sys.argv[1]
TODAY = datetime.date.today().isoformat()
SVC = {s["slug"]: s for s in SERVICES}
SUB = dict(SUBURBS)
pages = []  # paths for sitemap

def esc(s): return html.escape(s, quote=True)

def abs_url(path): return DOMAIN + path

FONTS = "https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Manrope:wght@400;600;700&display=swap"

def business_node():
    return {
        "@type": "AutomotiveBusiness",
        "@id": DOMAIN + "/#business",
        "name": BRAND,
        "url": DOMAIN + "/",
        "logo": DOMAIN + "/assets/img/logo.png",
        "image": DOMAIN + "/assets/img/og.jpg",
        "description": "Mobile car detailing, paint correction and ceramic coating across Wagga Wagga and surrounding suburbs.",
        "telephone": TEL,
        "email": EMAIL,
        "priceRange": "$$",
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": LOCALITY,
                    "addressRegion": STATE, "postalCode": POSTCODE, "addressCountry": "AU"},
        "areaServed": [{"@type": "City", "name": "Wagga Wagga, NSW"}] + [{"@type": "Place", "name": f"{n}, NSW"} for _, n in SUBURBS],
        "sameAs": SAME_AS,
    }

def website_node():
    return {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": BRAND,
            "publisher": {"@id": DOMAIN + "/#business"}, "inLanguage": "en-AU"}

def crumbs_node(items):
    el = []
    for i, (name, path) in enumerate(items, 1):
        d = {"@type": "ListItem", "position": i, "name": name}
        if path is not None and i < len(items):
            d["item"] = abs_url(path)
        el.append(d)
    return {"@type": "BreadcrumbList", "itemListElement": el}

def faq_node(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def head(title, desc, path, graph, extra=""):
    url = abs_url(path)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_AU">
<meta property="og:site_name" content="{esc(BRAND)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{DOMAIN}/assets/img/og.jpg">
<meta name="theme-color" content="#15171b">
<link rel="icon" href="/assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/css/styles.css">
<!-- Google Analytics 4. TODO: replace {GA4} with the real measurement ID -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA4}');{extra}</script>
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
"""

NAV = [("Services", "/services"), ("Service areas", "/areas"), ("About", "/about"), ("Contact", "/contact")]

def header(active=""):
    nav = "".join(f'<a href="{p}"{" aria-current=\"page\"" if p == active else ""}>{n}</a>' for n, p in NAV)
    return f"""<div class="announcement-bar">Mobile car detailing · Wagga Wagga &amp; surrounds · By appointment</div>
<header class="site-header">
  <div class="container">
    <a class="brand" href="/" aria-label="{esc(BRAND)} home">
      <img src="/assets/img/logo-mark.png" alt="" width="56" height="28">
      <span class="brand-text"><strong>Wagga Wagga</strong><small>Car Detailing &amp; Ceramic Coating</small></span>
    </a>
    <nav aria-label="Main">{nav}</nav>
    <a class="header-call" href="tel:{TEL}"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>{PHONE}</a>
  </div>
</header>
<main id="main">
"""

def breadcrumbs(items):
    parts = []
    for i, (name, path) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f'<span aria-current="page">{esc(name)}</span>')
        else:
            parts.append(f'<a href="{path}">{esc(name)}</a>')
    return f'<nav class="breadcrumbs container" aria-label="Breadcrumb">{" <span aria-hidden=\"true\">/</span> ".join(parts)}</nav>'

SERVICE_NAMES = [s["name"] for s in SERVICES] + ["Not sure yet, help me choose"]

def lead_form(page_id, heading, fid, service=None, contact=False, note="We reply to every enquiry with a quote for the work your car needs."):
    if service:
        svc = f'<input type="hidden" name="service" value="{esc(service)}">'
    else:
        opts = "".join(f"<option>{esc(n)}</option>" for n in SERVICE_NAMES)
        svc = f'<label for="{fid}-service">Service<select id="{fid}-service" name="service" required><option value="">Choose a service</option>{opts}</select></label>'
    extra = ""
    if contact:
        extra = f"""<label for="{fid}-email">Email (optional)<input id="{fid}-email" name="email" type="email" autocomplete="email"></label>
      <label for="{fid}-message">Vehicle and what you need (optional)<textarea id="{fid}-message" name="message" rows="4"></textarea></label>"""
    return f"""<form class="lead-form" id="{fid}" action="https://formsubmit.co/ajax/{FORM_EMAIL}" method="POST" novalidate>
    <h2>{esc(heading)}</h2>
    <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <input type="hidden" name="_subject" value="New {esc(BRAND)} lead">
    <input type="hidden" name="_captcha" value="false">
    <input type="hidden" name="_template" value="table">
    <input type="hidden" name="source_page" value="{page_id}">
    <div class="form-row">
      <label for="{fid}-name">Name<input id="{fid}-name" name="name" type="text" autocomplete="name" required></label>
      <label for="{fid}-phone">Phone<input id="{fid}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></label>
      <label for="{fid}-suburb">Suburb<input id="{fid}-suburb" name="suburb" type="text" autocomplete="address-level2" required></label>
      {svc}
      {extra}
    </div>
    <button type="submit" class="btn btn-primary">{CTA}</button>
    <p class="form-note">{note}</p>
    <p class="form-note">By submitting you agree to our <a href="/privacy">privacy policy</a>.</p>
  </form>"""

def cta_band(h="Ready for a showroom shine at home?", p="Tell us about your car and where it is parked. We will come back to you with a written quote."):
    return f"""<section class="cta-band">
  <div class="container container-narrow">
    <h2>{h}</h2>
    <p>{p}</p>
    <div class="btn-row center"><a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a><a class="btn btn-ghost" href="/contact">{CTA}</a></div>
  </div>
</section>"""

def footer():
    svc = "".join(f'<li><a href="/services/{s["slug"]}">{esc(s["name"])}</a></li>' for s in SERVICES)
    areas = ", ".join(n for _, n in SUBURBS)
    return f"""</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <img src="/assets/img/logo-mark.png" alt="" width="72" height="36" loading="lazy">
        <p class="footer-brand">{esc(BRAND)}</p>
        <p>Mobile car detailing, paint correction and ceramic coating for Wagga Wagga and surrounding suburbs.</p>
        <address>
          {STREET}<br>{LOCALITY} {STATE} {POSTCODE}<br>
          <small>{ADDRESS_NOTE}</small><br>
          <a href="tel:{TEL}">{PHONE}</a><br>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </address>
        <!-- TODO: add "ABN XX XXX XXX XXX" here if the owner wants it displayed -->
      </div>
      <div><h4>Services</h4><ul>{svc}</ul></div>
      <div><h4>Company</h4><ul><li><a href="/about">About</a></li><li><a href="/services">All services</a></li><li><a href="/areas">Service areas</a></li><li><a href="/contact">Contact &amp; quotes</a></li><li><a href="{FACEBOOK}" rel="noopener" target="_blank">Facebook</a></li></ul></div>
      <div><h4>Hours &amp; area</h4><p>By appointment.<br>Visits by prior arrangement only.</p><!-- TODO: add regular business hours if the owner wants them shown --><p>Servicing Wagga Wagga, including {areas}.</p></div>
    </div>
    <div class="footer-bottom"><span>&copy; <span id="year">{datetime.date.today().year}</span> {esc(BRAND)}</span><span><a href="/privacy">Privacy</a> · <a href="/terms">Terms</a></span></div>
  </div>
</footer>
<div class="mobile-cta" id="mobile-cta" aria-hidden="true">
  <a class="call" href="tel:{TEL}">Call Now</a>
  <a class="quote" href="/contact#quote">Get Quote</a>
</div>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""

def write(path, content):
    fp = os.path.join(OUT, "index.html" if path == "/" else path.lstrip("/") + ".html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w") as f: f.write(content)
    pages.append(path)

def faq_html(faqs, h="Frequently asked questions"):
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    return f'<section class="faq"><div class="container container-narrow"><p class="overline">Your questions, answered</p><h2>{h}</h2>{items}</div></section>'

def pillars_html(h, intro=""):
    cards = "".join(f'<div class="pillar"><span class="num">0{i}</span><h3>{esc(t)}</h3><p>{esc(p)}</p></div>' for i, (t, p) in enumerate(PILLARS, 1))
    return f'<section class="why"><div class="container"><p class="overline">Why choose us</p><h2>{h}</h2>{intro}<div class="pillars">{cards}</div></div></section>'

def reviews_html():
    return """<section class="reviews"><div class="container">
  <p class="overline">Reviews</p><h2>What our customers say</h2>
  <!-- TODO: replace this block with 3 genuine Google or Facebook reviews (name, star rating, exact quote, source). Never write or edit reviews. -->
  <div class="reviews-cta"><p>Had your car detailed by us? We would love to hear how it went.</p><a class="btn btn-secondary" href="https://www.facebook.com/profile.php?id=61595440040376" rel="noopener" target="_blank">Find us on Facebook</a></div>
</div></section>"""

def service_cards(exclude=None):
    out = []
    for s in SERVICES:
        if s["slug"] == exclude: continue
        out.append(f'<a class="service-card" href="/services/{s["slug"]}"><h3>{esc(s["name"])}</h3><p>{esc(s["card"])}</p><span class="arrow">Explore {esc(s["name"].lower())} &rarr;</span></a>')
    return '<div class="services-grid">' + "".join(out) + "</div>"

def suburb_list():
    return '<ul class="suburbs">' + "".join(f'<li><a href="/areas/{slug}">{n}</a></li>' for slug, n in SUBURBS) + "</ul>"

# ---------------- HOMEPAGE ----------------
def build_home():
    title = "Car Detailing Wagga | Mobile Detailing & Ceramic Coating"
    desc = "Car detailing in Wagga Wagga at your home or work: interior, exterior, paint correction and ceramic coating. Written quote first. Call (02) 5940 8128."
    graph = [business_node(), website_node(), faq_node(HOME_FAQ)]
    problems = "".join(f'<div class="type"><h3>{esc(h)}</h3><p>{p}</p><a href="/services/{l}">{esc(SVC[l]["name"])} &rarr;</a></div>' for h, p, l in PROBLEMS)
    vehicles = "".join(f'<div class="type"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h, p in VEHICLES)
    body = f"""
<section class="hero">
  <div class="container">
    <div class="hero-copy">
      <p class="overline">Precision care. Local convenience.</p>
      <h1>Car Detailing in <span class="gold">Wagga Wagga</span></h1>
      <p class="subhead">Premium mobile car detailing, paint correction and ceramic coating, delivered at your home or workplace. We protect your car from the Riverina sun, dust and road grime.</p>
      <ul class="ticks">
        <li>Mobile service: we come to you</li>
        <li>Written quote before any work starts</li>
        <li>Interior, exterior, paint correction and coating</li>
        <li>Local base in Turvey Park</li>
      </ul>
      <div class="btn-row"><a class="btn btn-primary btn-lg" href="tel:{TEL}">Call {PHONE}</a></div>
    </div>
    <!-- TODO: add a real job photo here (e.g. /assets/img/ceramic-coating-wagga-wagga.webp, under 400KB, fetchpriority="high") -->
    <div id="quote">{lead_form("home-hero", "Get a free quote", "lead-form")}</div>
  </div>
</section>
<section class="trust-bar" aria-label="Why customers choose us">
  <div class="container"><ul>
    <li>We come to you</li><li>Written quote first</li><li>Based in Turvey Park</li><li>Honest, realistic results</li><li>Call {PHONE}</li>
  </ul></div>
</section>
<section class="services">
  <div class="container">
    <p class="overline">Our services</p>
    <h2>Car detailing services in Wagga Wagga</h2>
    <p class="lead">From a fresher cabin to a refined, protected finish. Every service is mobile and every quote is tailored to your car.</p>
    {service_cards()}
  </div>
</section>
{pillars_html("Thoughtful care. A clear approach.")}
<section class="mid-form">
  <div class="container split">
    <div>
      <p class="overline">No invented package prices</p>
      <h2>Just a quote for the work your car needs.</h2>
      <p>Tell us your vehicle, your suburb and what you have in mind. We will talk through the condition, the right scope and the cost before anything is booked.</p>
      <p>Prefer to talk? Call <a href="tel:{TEL}">{PHONE}</a>.</p>
    </div>
    {lead_form("home-mid", "Request my personalised quote", "lead-form-2")}
  </div>
</section>
<section class="types alt">
  <div class="container">
    <p class="overline">Clean. Refine. Protect.</p>
    <h2>What types of paint and interior problems do we fix?</h2>
    <div class="types-grid">{problems}</div>
  </div>
</section>
<section class="types">
  <div class="container">
    <p class="overline">Every kind of vehicle</p>
    <h2>What types of vehicles do we detail in Wagga Wagga?</h2>
    <div class="types-grid">{vehicles}</div>
  </div>
</section>
{reviews_html()}
<section class="about-preview">
  <div class="container container-narrow">
    <p class="overline">About us</p>
    <h2>Car care that fits your life, not the other way around</h2>
    <p>Your vehicle does a lot: the daily commute, the school run, a weekend away. {esc(BRAND)} offers mobile professional car detailing, interior and exterior cleaning, polishing and paint protection. We start with your vehicle's condition and your priorities, then agree the right approach.</p>
    <p><a href="/about">Meet your local detailing service &rarr;</a></p>
  </div>
</section>
<section class="area alt">
  <div class="container">
    <p class="overline">Wagga Wagga &amp; surrounds</p>
    <h2>Mobile car detailing across Wagga Wagga</h2>
    <p>Tell us where your vehicle is and we will confirm the practical arrangements. We regularly travel to:</p>
    {suburb_list()}
    <p>Outside these suburbs? <a href="/contact">Ask us</a> about nearby towns.</p>
  </div>
</section>
{faq_html(HOME_FAQ, "Car detailing in Wagga Wagga: a few things worth knowing")}
{cta_band()}
"""
    write("/", head(title, desc, "/", graph) + header() + body + footer())

# ---------------- SERVICE PAGES ----------------
def build_service(s):
    path = f"/services/{s['slug']}"
    h1 = f"{s['kw']} in Wagga Wagga"
    crumbs = [("Home", "/"), ("Services", "/services"), (s["name"], None)]
    svc_node = {"@type": "Service", "serviceType": s["kw"], "name": h1,
                "description": s["meta"], "provider": {"@id": DOMAIN + "/#business"},
                "areaServed": [{"@type": "City", "name": "Wagga Wagga, NSW"}],
                "url": abs_url(path), "offers": {"@type": "Offer", "priceCurrency": "AUD"}}
    graph = [svc_node, crumbs_node(crumbs), faq_node(s["faq"])]
    extra = f"gtag('event','view_service_page',{{service:'{s['slug']}'}});"
    inc = "".join(f"<li>{esc(i)}</li>" for i in s["included"])
    signs = "".join(f"<div class=\"type\"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>" for h, p in s["signs"])
    steps = "".join(f"<li><h3>{esc(h)}</h3><p>{esc(p)}</p></li>" for h, p in s["process"])
    hd, rows = s["options"]
    table = "<div class=\"table-wrap\"><table class=\"compare\"><thead><tr>" + "".join(f"<th scope=\"col\">{esc(x)}</th>" for x in hd) + "</tr></thead><tbody>" + "".join("<tr>" + "".join((f"<th scope=\"row\">{esc(c)}</th>" if j == 0 else f"<td>{esc(c)}</td>") for j, c in enumerate(r)) + "</tr>" for r in rows) + "</tbody></table></div>"
    pricing = "".join(f"<li>{esc(p)}</li>" for p in s["pricing"])
    related = "".join(f'<a class="service-card" href="/services/{r}"><h3>{esc(SVC[r]["name"])}</h3><p>{esc(SVC[r]["card"])}</p><span class="arrow">Learn about {esc(SVC[r]["name"].lower())} &rarr;</span></a>' for r in s["related"])
    suburbs = ", ".join(f'<a href="/areas/{slug}">{n}</a>' for slug, n in SUBURBS)
    intro = "".join(f"<p>{esc(p)}</p>" for p in s["intro"])
    body = f"""{breadcrumbs([(c[0], c[1]) for c in crumbs])}
<section class="hero hero-inner">
  <div class="container">
    <div class="hero-copy">
      <p class="overline">{esc(s['name'])} · Mobile service</p>
      <h1>{esc(h1)}</h1>
      {intro}
      <div class="btn-row"><a class="btn btn-primary btn-lg" href="tel:{TEL}">Call {PHONE}</a></div>
    </div>
    <div id="quote">{lead_form("service-" + s['slug'], "Get a free " + s['name'].lower() + " quote", "lead-form", service=s['name'])}</div>
  </div>
</section>
<section>
  <div class="container container-narrow prose">
    <h2>What's included in our {esc(s['kw'].lower())} service</h2>
    <ul class="checklist">{inc}</ul>
    <p>The exact scope is agreed in your written quote, so you know what will be done before we arrive.</p>
  </div>
</section>
<section class="alt">
  <div class="container">
    <h2>Signs you need {esc(s['kw'].lower())}</h2>
    <div class="types-grid">{signs}</div>
  </div>
</section>
<section>
  <div class="container container-narrow prose">
    <h2>Our {esc(s['kw'].lower())} process</h2>
    <ol class="steps">{steps}</ol>
  </div>
</section>
<section class="alt">
  <div class="container container-narrow prose">
    <h2>Options compared</h2>
    {table}
  </div>
</section>
<section>
  <div class="container container-narrow prose">
    <h2>What affects the price of {esc(s['kw'].lower())} in Wagga Wagga?</h2>
    <p>We do not publish one-size package prices, because two cars of the same model can need very different amounts of work. Your quote is based on:</p>
    <ul>{pricing}</ul>
    <p>Your written quote sets out the total price and whether GST is included before you decide.</p>
    <h2>{esc(s['kw'])} and the Wagga Wagga climate</h2>
    <p>{s['local']}</p>
    <p>We bring this service to {suburbs} and other parts of Wagga Wagga.</p>
  </div>
</section>
{pillars_html("Why choose us for " + s['kw'].lower())}
{reviews_html()}
{faq_html(s['faq'], s['kw'] + " FAQs")}
<section class="related alt">
  <div class="container">
    <h2>Related services</h2>
    <div class="services-grid">{related}</div>
    <p class="mt">Want to know who you are booking? <a href="/about">Read about us</a> or <a href="/contact">contact us</a> with a question.</p>
  </div>
</section>
{cta_band("Book " + s['kw'].lower() + " in Wagga Wagga")}
"""
    write(path, head(s["title"], s["meta"], path, graph, extra) + header("/services") + body + footer())

# ---------------- AREA PAGES ----------------
def build_area(slug, name):
    a = AREAS[slug]
    path = f"/areas/{slug}"
    h1 = f"Car Detailing in {name}"
    title = f"Car Detailing {name} | Wagga Car Detailing"
    desc = f"Car detailing in {name}, Wagga Wagga, at your home or work. Interior, exterior, paint correction and ceramic coating. Call (02) 5940 8128 for a quote."
    crumbs = [("Home", "/"), ("Service areas", "/areas"), (name, None)]
    faqs = [
        (f"Do you come to {name}?", f"Yes. We provide mobile car detailing in {name} and across Wagga Wagga. We confirm parking, access and any water or power needs before booking."),
        (f"Which services can I book in {name}?", "All of them: interior detailing, exterior detailing, full details, cut and polish, paint correction and ceramic coating. Coating and polishing need shade and a clean work area, which we discuss when you enquire."),
        ("How do I get a price?", f"Call {PHONE} or send the quote form with your vehicle and suburb. We give you a written quote before any work starts."),
    ]
    svc_node = {"@type": "Service", "serviceType": "Car Detailing", "name": h1,
                "description": desc, "provider": {"@id": DOMAIN + "/#business"},
                "areaServed": [{"@type": "Place", "name": f"{name}, NSW"}], "url": abs_url(path),
                "offers": {"@type": "Offer", "priceCurrency": "AUD"}}
    graph = [svc_node, crumbs_node(crumbs), faq_node(faqs)]
    svcs = "".join(f'<li><a href="/services/{s["slug"]}">{esc(s["name"])}</a>: {esc(s["card"])}</li>' for s in SERVICES)
    sibs = " and ".join(f'<a href="/areas/{x}">car detailing in {SUB[x]}</a>' for x in a["siblings"])
    body = f"""{breadcrumbs(crumbs)}
<section class="hero hero-inner">
  <div class="container">
    <div class="hero-copy">
      <p class="overline">{esc(name)} · Wagga Wagga NSW</p>
      <h1>{esc(h1)}</h1>
      <p>Car detailing in {esc(name)} is easy to arrange: we are a mobile service, so the detail happens at your home or workplace. {esc(a['lead'])}</p>
      <div class="btn-row"><a class="btn btn-primary btn-lg" href="tel:{TEL}">Call {PHONE}</a></div>
    </div>
    <div id="quote">{lead_form("area-" + slug, "Get a free quote in " + name, "lead-form")}</div>
  </div>
</section>
<section>
  <div class="container container-narrow prose">
    <h2>Mobile car detailing in {esc(name)}</h2>
    <p>{esc(a['local'])}</p>
    <p class="tip"><strong>Local tip:</strong> {esc(a['tip'])}</p>
    <h2>Services available in {esc(name)}</h2>
    <ul>{svcs}</ul>
    <p>Not sure where to start? Our <a href="/services/car-detailing-wagga-wagga">car detailing overview</a> explains how the options differ.</p>
    <h2>How a mobile detail works</h2>
    <p>Tell us the vehicle and where it will be parked. We check access, shade, and whether water and power are available, then send a written quote. On the day we set up, complete the agreed work and walk you through the result. We also provide {sibs}.</p>
  </div>
</section>
{pillars_html("Why " + name + " locals choose us")}
{faq_html(faqs, "Car detailing in " + name + ": FAQs")}
{cta_band("Book car detailing in " + name)}
"""
    write(path, head(title, desc, path, graph) + header("/areas") + body + footer())

# ---------------- INDEX PAGES ----------------
def build_services_index():
    path = "/services"
    title = "Car Detailing Services | Wagga Car Detailing"
    desc = "Car detailing services in Wagga Wagga: interior, exterior, full detail, cut and polish, paint correction and ceramic coating, all mobile. Call (02) 5940 8128."
    crumbs = [("Home", "/"), ("Services", None)]
    body = f"""{breadcrumbs(crumbs)}
<section class="page-head"><div class="container">
  <p class="overline">The right care for your vehicle</p>
  <h1>Car Detailing Services in Wagga Wagga</h1>
  <p class="lead">Car detailing services in Wagga Wagga, from a fresher interior to a refined and protected finish. Every service is mobile, and every quote is matched to your car's condition.</p>
</div></section>
<section class="services pt-0"><div class="container">{service_cards()}</div></section>
{cta_band()}
"""
    write(path, head(title, desc, path, [crumbs_node(crumbs)]) + header("/services") + body + footer())

def build_areas_index():
    path = "/areas"
    title = "Service Areas | Mobile Car Detailing Wagga Wagga"
    desc = "Mobile car detailing in Wagga Wagga: Turvey Park, Kooringal, Lake Albert, Glenfield Park, Estella, Boorooma, Gobbagombalin and Bourkelands. Call for a quote."
    crumbs = [("Home", "/"), ("Service areas", None)]
    cards = "".join(f'<a class="service-card" href="/areas/{slug}"><h3>{n}</h3><p>{esc(AREAS[slug]["lead"])}</p><span class="arrow">Car detailing in {n} &rarr;</span></a>' for slug, n in SUBURBS)
    body = f"""{breadcrumbs(crumbs)}
<section class="page-head"><div class="container">
  <p class="overline">Wagga Wagga &amp; surrounds</p>
  <h1>Mobile Car Detailing Service Areas</h1>
  <p class="lead">Our mobile car detailing service covers Wagga Wagga and its surrounding suburbs from our base in Turvey Park. Choose your suburb below, or <a href="/contact">ask us</a> about nearby towns.</p>
</div></section>
<section class="pt-0"><div class="container"><div class="services-grid">{cards}</div></div></section>
{cta_band()}
"""
    write(path, head(title, desc, path, [crumbs_node(crumbs)]) + header("/areas") + body + footer())

# ---------------- ABOUT ----------------
def build_about():
    path = "/about"
    title = "About Us | Car Detailing in Wagga Wagga"
    desc = "About Wagga Wagga Car Detailing & Ceramic Coating: a mobile car detailing service based in Turvey Park, focused on clear quotes and honest results."
    crumbs = [("Home", "/"), ("About", None)]
    body = f"""{breadcrumbs(crumbs)}
<section class="page-head"><div class="container container-narrow">
  <p class="overline">Local care. Considered work.</p>
  <h1>About {esc(BRAND)}</h1>
  <p class="lead">{esc(BRAND)} is a mobile vehicle care service for Wagga Wagga and surrounding areas. Our approach starts with your vehicle, the way you use it and the results you want.</p>
</div></section>
<section class="pt-0"><div class="container container-narrow prose">
  <!-- TODO: add the owner's story: name, how and when the business started, training, products used, a real photo of the owner or van. Do not invent any of these. -->
  <h2>Convenience, with practical planning</h2>
  <p>Mobile detailing brings vehicle care to a suitable location rather than asking you to drop your car at a workshop. We discuss permission, access and setup before arranging service. More involved polishing or coating work may require particular conditions such as shade and a clean, dry work area.</p>
  <h2>A service matched to condition</h2>
  <p>The same approach does not suit every material, vehicle or concern. Interior and exterior detailing, machine polishing and ceramic coating serve different purposes. We help define the scope and discuss realistic results, including what cleaning or polishing cannot fix.</p>
  <h2>Care that continues after the detail</h2>
  <p>Good washing habits matter after a service. Preparation and aftercare are part of the discussion, especially for paint correction and ceramic protection, so the result lasts.</p>
  <h2>How it works</h2>
  <ol class="steps">
    <li><h3>Enquire</h3><p>Tell us your vehicle, suburb and the service you are considering.</p></li>
    <li><h3>Discuss</h3><p>We discuss condition, priorities and practical location requirements.</p></li>
    <li><h3>Receive a quote</h3><p>Understand the work, expected results and cost before you decide.</p></li>
    <li><h3>Arrange service</h3><p>Agree the appointment, access and preparation for your vehicle.</p></li>
  </ol>
  <p><a class="btn btn-primary" href="/contact">Contact us</a> <a class="btn btn-secondary" href="/services">Explore our services</a></p>
</div></section>
{cta_band()}
"""
    write(path, head(title, desc, path, [crumbs_node(crumbs)]) + header("/about") + body + footer())

# ---------------- CONTACT ----------------
def build_contact():
    path = "/contact"
    title = "Contact Us | Wagga Wagga Car Detailing Quotes"
    desc = "Contact Wagga Wagga Car Detailing & Ceramic Coating for a free car detailing quote. Call (02) 5940 8128 or email hello@waggacardetailing.com.au."
    crumbs = [("Home", "/"), ("Contact", None)]
    body = f"""{breadcrumbs(crumbs)}
<section class="page-head"><div class="container">
  <p class="overline">We start with a conversation</p>
  <h1>Contact Us for a Car Detailing Quote</h1>
  <p class="lead">Have a particular concern, a service in mind or a question about your location? Call or send an enquiry. We will discuss the scope before any appointment is arranged.</p>
</div></section>
<section class="pt-0"><div class="container split">
  <div class="contact-details">
    <h2>Call us</h2>
    <p class="big"><a href="tel:{TEL}">{PHONE}</a></p>
    <h2>Email</h2>
    <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <h2>Base</h2>
    <address>{esc(BRAND)}<br>{STREET}<br>{LOCALITY} {STATE} {POSTCODE}</address>
    <p>{ADDRESS_NOTE} We do not have a showroom; we come to you.</p>
    <h2>Hours</h2>
    <p>By appointment.</p>
    <h2>Service area</h2>
    <p>Wagga Wagga and surrounding suburbs. <a href="/areas">View service areas</a>.</p>
  </div>
  <div id="quote">{lead_form("contact", "Request my personalised quote", "lead-form", contact=True)}</div>
</div></section>
"""
    write(path, head(title, desc, path, [crumbs_node(crumbs)]) + header("/contact") + body + footer())

# ---------------- LEGAL ----------------
def build_privacy():
    path = "/privacy"
    title = f"Privacy Policy | {SHORT}"
    desc = "How Wagga Wagga Car Detailing & Ceramic Coating collects, uses and protects your personal information under the Australian Privacy Principles."
    crumbs = [("Home", "/"), ("Privacy policy", None)]
    body = f"""{breadcrumbs(crumbs)}
<section class="page-head"><div class="container container-narrow prose">
<h1>Privacy Policy</h1>
<p><em>Last updated: {datetime.date.today().strftime('%-d %B %Y')}</em></p>
<p>{esc(BRAND)} ("we", "us") respects your privacy. This policy explains how we handle personal information in line with the Australian Privacy Principles (APPs) in the <em>Privacy Act 1988</em> (Cth).</p>
<h2>What we collect</h2>
<p>When you use our quote form, call or email us, we may collect your name, phone number, email address, suburb, details about your vehicle and the service you are interested in, and anything else you choose to tell us. When you visit the website we collect anonymous usage information through Google Analytics, such as pages viewed, device type and approximate location.</p>
<h2>Why we collect it</h2>
<p>We use your information to respond to your enquiry, prepare a quote, arrange and carry out the service, and follow up afterwards. We use analytics data to understand how the website is used and to improve it. We do not sell your personal information.</p>
<h2>Who we share it with</h2>
<p>Enquiries submitted through our website forms are processed by FormSubmit (formsubmit.co), a form delivery service based overseas (United States), which forwards the submission to our email inbox. Website analytics are processed by Google. These overseas disclosures are made under APP 8. We may also disclose information where required by law.</p>
<h2>Cookies and analytics</h2>
<p>Google Analytics uses cookies to collect anonymous usage data. You can block or delete cookies in your browser settings, or use Google's opt-out browser add-on.</p>
<h2>Storage and security</h2>
<p>We take reasonable steps to protect your personal information from misuse, loss and unauthorised access, and we delete or de-identify it when it is no longer needed.</p>
<h2>Access and correction</h2>
<p>You can ask to access or correct the personal information we hold about you by contacting us using the details below. We will respond within a reasonable time.</p>
<h2>Complaints</h2>
<p>If you have a concern about how we have handled your information, contact us first at <a href="mailto:{EMAIL}">{EMAIL}</a> or <a href="tel:{TEL}">{PHONE}</a>. If you are not satisfied with our response, you can contact the Office of the Australian Information Commissioner at <a href="https://www.oaic.gov.au" rel="noopener" target="_blank">oaic.gov.au</a>.</p>
<h2>Contact</h2>
<p>{esc(BRAND)}, {ADDRESS}. {ADDRESS_NOTE}</p>
</div></section>
"""
    write(path, head(title, desc, path, [crumbs_node(crumbs)]) + header() + body + footer())

def build_terms():
    path = "/terms"
    title = f"Terms of Service | {SHORT}"
    desc = "Terms of service for Wagga Wagga Car Detailing & Ceramic Coating: quotes, bookings, mobile service requirements, pricing and your consumer guarantees."
    crumbs = [("Home", "/"), ("Terms of service", None)]
    body = f"""{breadcrumbs(crumbs)}
<section class="page-head"><div class="container container-narrow prose">
<h1>Terms of Service</h1>
<p><em>Last updated: {datetime.date.today().strftime('%-d %B %Y')}</em></p>
<p>These terms apply to services provided by {esc(BRAND)} ("we", "us"). By booking a service you agree to these terms.</p>
<h2>Services</h2>
<p>We provide mobile car detailing, paint correction, cut and polish and ceramic coating services in Wagga Wagga and surrounding areas. The scope of each job is set out in your written quote.</p>
<h2>Quotes and pricing</h2>
<p>Quotes are based on the information you give us about your vehicle and its condition. If the vehicle's condition is materially different on the day, we will discuss any change to the scope or price with you before continuing. Your quote states the total price and whether GST is included.</p>
<h2>Mobile service requirements</h2>
<p>You are responsible for making sure we have permission to work at the agreed location, safe access to the vehicle and keys, and any water or power we have agreed you will provide. Some services, including ceramic coating and paint correction, require shade and suitable weather. We may reschedule if conditions make it unsafe or unsuitable to work.</p>
<h2>Realistic results</h2>
<p>Detailing improves the appearance and condition of a vehicle but cannot fix every defect. Deep scratches, stone chips, permanent stains and damaged materials may need repair beyond detailing. We will explain any limitations before work begins.</p>
<h2>Cancellations</h2>
<p>Please give us as much notice as possible if you need to cancel or reschedule. <!-- TODO: confirm the owner's cancellation and deposit policy, if any --></p>
<h2>Your consumer guarantees</h2>
<p>Our services come with guarantees that cannot be excluded under the Australian Consumer Law, including that services will be provided with due care and skill. Nothing in these terms excludes, restricts or modifies those rights.</p>
<h2>Limitation of liability</h2>
<p>To the extent permitted by law, and subject to your rights under the Australian Consumer Law, we are not liable for loss arising from pre-existing damage or defects in the vehicle, or from information you did not disclose to us.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of New South Wales, Australia.</p>
<h2>Contact</h2>
<p><a href="tel:{TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>
"""
    write(path, head(title, desc, path, [crumbs_node(crumbs)]) + header() + body + footer())

def build_404():
    fp = os.path.join(OUT, "404.html")
    body = """<section class="page-head"><div class="container container-narrow">
<h1>Page not found</h1><p class="lead">That page has moved or does not exist.</p>
<p><a class="btn btn-primary" href="/">Back to home</a> <a class="btn btn-secondary" href="/services">View services</a></p>
</div></section>"""
    h = head("Page Not Found | Wagga Car Detailing", "The page you were looking for could not be found. Browse our car detailing services in Wagga Wagga or call us on (02) 5940 8128 for a free quote today.", "/404", [website_node()]).replace('content="index,follow"', 'content="noindex"')
    with open(fp, "w") as f: f.write(h + header() + body + footer())

build_home()
build_services_index()
for s in SERVICES: build_service(s)
build_areas_index()
for slug, n in SUBURBS: build_area(slug, n)
build_about(); build_contact(); build_privacy(); build_terms(); build_404()

with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in pages:
        f.write(f"  <url><loc>{abs_url(p)}</loc><lastmod>{TODAY}</lastmod></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
print(len(pages), "pages")
