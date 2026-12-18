"""Build the static site for performancelaborllc.com.

Usage: python performancelaborllc-build/build.py performancelaborllc-site
"""
import json, os, sys, html, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *

OUT = sys.argv[1] if len(sys.argv) > 1 else "performancelaborllc-site"
HERE = os.path.dirname(os.path.abspath(__file__))
LASTMOD = "2026-12-17"
pages = []

def esc(s): return html.escape(s, quote=True)

FONTS = "https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@400;600;700&display=swap"

LOGO = """<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="6" fill="#f26a1b"/><path d="M11 30V10h10.5a6.5 6.5 0 0 1 0 13H16v7z M16 18.5h5a2 2 0 0 0 0-4h-5z" fill="#0f1b2d" fill-rule="evenodd"/><rect x="24" y="26" width="6" height="4" fill="#0f1b2d"/></svg>"""

def business_node():
    d = {
        "@type": "EmploymentAgency",
        "@id": DOMAIN + "/#business",
        "name": BRAND,
        "url": DOMAIN + "/",
        "logo": DOMAIN + "/assets/img/logo.svg",
        "email": EMAIL,
        "description": TAGLINE + ".",
        "openingHours": "Mo-Sa 06:00-18:00",
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"],
                        "url": f"{DOMAIN}/services/{s['slug']}"}} for s in SERVICES],
    }
    if TEL: d["telephone"] = TEL
    if CITY and STATE:
        d["address"] = {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": STATE, "addressCountry": "US"}
        d["areaServed"] = {"@type": "City", "name": f"{CITY}, {STATE}"}
    return d

def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        dict({"@type": "ListItem", "position": i, "name": n}, **({"item": DOMAIN + p} if p and i < len(items) else {}))
        for i, (n, p) in enumerate(items, 1)]}

def faq_node(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def nav():
    links = [("/services", "Services"), ("/about", "About"), ("/blog", "Guides"), ("/contact", "Contact")]
    items = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in links)
    call = f'<a class="btn btn-sm btn-ghost" href="tel:{TEL}" data-ev="click_to_call">{TEL_DISPLAY}</a>' if TEL else ""
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="tape" aria-hidden="true"></div>
<header class="site-header">
 <div class="wrap hdr">
  <a class="brand" href="/" aria-label="{esc(BRAND)} home">{LOGO}<span>Performance<b>Labor</b></span></a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span><span></span></button>
  <nav id="nav"><ul>{items}</ul>{call}<a class="btn btn-sm" href="/contact#quote">Request a crew</a></nav>
 </div>
</header>"""

def footer():
    svc = "".join(f'<li><a href="/services/{s["slug"]}">{esc(s["name"])}</a></li>' for s in SERVICES)
    where = f"<p>Serving {esc(CITY)}, {esc(STATE)} and nearby.</p>" if CITY else ""
    tel = f'<li><a href="tel:{TEL}" data-ev="click_to_call">{TEL_DISPLAY}</a></li>' if TEL else ""
    return f"""<footer class="site-footer">
 <div class="wrap cols">
  <div><a class="brand" href="/">{LOGO}<span>Performance<b>Labor</b></span></a><p>{esc(TAGLINE)}.</p>{where}</div>
  <div><h3>Services</h3><ul>{svc}</ul></div>
  <div><h3>Company</h3><ul><li><a href="/about">About</a></li><li><a href="/blog">Guides</a></li><li><a href="/contact">Contact</a></li><li><a href="/privacy">Privacy</a></li><li><a href="/terms">Terms</a></li></ul></div>
  <div><h3>Get in touch</h3><ul>{tel}<li><a href="mailto:{EMAIL}" data-ev="click_email">{EMAIL}</a></li><li>{esc(HOURS)}</li></ul></div>
 </div>
 <div class="wrap legal">&copy; <span data-year>2026</span> {esc(BRAND)}. All rights reserved.</div>
</footer>
<script src="/assets/js/main.js" defer></script>
</body></html>"""

def page(path, title, desc, body, graph=None, og_type="website"):
    url = DOMAIN + (path if path != "/index" else "/")
    g = [business_node(), {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": BRAND}] + (graph or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)
    doc = f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{esc(BRAND)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0f1b2d">
<link rel="icon" href="/assets/img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/css/styles.css">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA4}');</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{nav()}
<main id="main">
{body}
</main>
{footer()}"""
    fp = os.path.join(OUT, path.lstrip("/") + ".html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w") as f: f.write(doc)
    if path != "/404": pages.append("/" if path == "/index" else path)

def faq_html(faqs):
    return '<div class="faq">' + "".join(
        f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs) + "</div>"

def cta():
    return """<section class="cta-band"><div class="wrap cta-in">
<div><h2>Short a crew this week?</h2><p>Tell us the job, the date and how many people. We'll confirm a quote before anyone is dispatched.</p></div>
<a class="btn btn-lg" href="/contact#quote">Request a crew</a></div></section>"""

def quote_form():
    opts = "".join(f"<option>{esc(s['name'])}</option>" for s in SERVICES)
    return f"""<form id="quote" class="quote-form" action="https://formsubmit.co/ajax/{EMAIL}" method="POST" data-form>
<input type="hidden" name="_subject" value="New crew request: performancelaborllc.com">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off">
<div class="row"><label>Name<input name="name" required autocomplete="name"></label><label>Company (optional)<input name="company" autocomplete="organization"></label></div>
<div class="row"><label>Phone<input name="phone" type="tel" required autocomplete="tel"></label><label>Email<input name="email" type="email" required autocomplete="email"></label></div>
<div class="row"><label>Type of work<select name="service">{opts}<option>Something else</option></select></label><label>Workers needed<input name="workers" type="number" min="1" value="2"></label></div>
<div class="row"><label>Start date<input name="date" type="date"></label><label>Job location (city or ZIP)<input name="location"></label></div>
<label>Job details<textarea name="details" rows="4" placeholder="What will the crew be doing, for how long, and what PPE does the site need?"></textarea></label>
<button class="btn btn-lg" type="submit">Send request</button>
<p class="form-msg" role="status" aria-live="polite"></p>
</form>"""

# ---------- pages ----------

def home():
    cards = "".join(f"""<a class="card" href="/services/{s['slug']}"><span class="num">{i:02d}</span><h3>{esc(s['name'])}</h3><p>{esc(s['short'])}</p><span class="more">Learn more</span></a>"""
                    for i, s in enumerate(SERVICES, 1))
    inds = "".join(f"<li>{esc(x)}</li>" for x in INDUSTRIES)
    posts = "".join(f'<a class="post-card" href="/blog/{p["slug"]}"><time datetime="{p["date"]}">{p["date"]}</time><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p></a>' for p in POSTS)
    body = f"""<section class="hero"><div class="wrap hero-in">
 <div class="hero-copy">
  <p class="eyebrow">Labor staffing &middot; crews on demand</p>
  <h1>The crew shows up.<br><span>The work gets done.</span></h1>
  <p class="lead">{esc(BRAND)} supplies reliable laborers for construction sites, warehouses, moves and events. One worker for a morning or a full crew for the season.</p>
  <div class="hero-cta"><a class="btn btn-lg" href="/contact#quote">Request a crew</a><a class="btn btn-lg btn-ghost" href="/services">See services</a></div>
 </div>
 <ul class="hero-stats">
  <li><b>4 hr</b><span>minimum booking</span></li>
  <li><b>Same day</b><span>crews when you call before noon</span></li>
  <li><b>No</b><span>long-term contracts</span></li>
 </ul>
</div></section>

<section class="section"><div class="wrap">
 <div class="sec-head"><p class="eyebrow">What we do</p><h2>Labor for every stage of the job</h2></div>
 <div class="cards">{cards}</div>
 <div class="note-box"><h3>Strip-out or full teardown?</h3><p>Our demolition crews handle non-structural work: kitchens, flooring, drywall and cleanouts. Knocking down a whole house is a different job. It needs engineering sign-off, permits, service disconnections and, in older homes, asbestos testing before anything comes down, so it belongs with a licensed demolition contractor. For a good picture of what that work involves, look at how a specialist handles <a href="https://housedemolitionnewcastle.com/">house demolition in Newcastle</a>: the CDC or DA approval, SafeWork notification, asbestos identified and priced up front, and the block cleared and levelled for the builder. Once the structure is gone, our laborers can handle the site cleanup, material sorting and prep for the next trade.</p></div>
</div></section>

<section class="section alt"><div class="wrap split">
 <div><p class="eyebrow">How it works</p><h2>Three steps from call to crew</h2>
 <ol class="steps"><li><b>Tell us the job.</b> What the work is, where, when, how many people and what PPE your site needs.</li>
 <li><b>Get a written quote.</b> Hourly rate per worker, minimum hours and start time, confirmed before anyone is dispatched.</li>
 <li><b>Crew arrives briefed.</b> Every worker knows the address, the site contact and the job before they get there.</li></ol></div>
 <div class="panel"><h3>Who we work with</h3><ul class="ticks">{inds}</ul></div>
</div></section>

<section class="section"><div class="wrap">
 <div class="sec-head"><p class="eyebrow">Guides</p><h2>From the job site</h2></div>
 <div class="posts">{posts}</div>
</div></section>

<section class="section alt"><div class="wrap narrow">
 <div class="sec-head"><p class="eyebrow">FAQ</p><h2>Common questions</h2></div>
 {faq_html(HOME_FAQS)}
</div></section>
{cta()}"""
    page("/index", f"{BRAND} | Construction, Warehouse and General Labor Crews",
         "Reliable laborers on demand for construction sites, warehouses, moving and events. Same-day crews, four-hour minimum, no long-term contracts.",
         body, [faq_node(HOME_FAQS)])

def services_index():
    cards = "".join(f"""<a class="card" href="/services/{s['slug']}"><span class="num">{i:02d}</span><h3>{esc(s['name'])}</h3><p>{esc(s['short'])}</p><span class="more">Learn more</span></a>"""
                    for i, s in enumerate(SERVICES, 1))
    body = f"""<section class="page-hero"><div class="wrap"><p class="crumbs"><a href="/">Home</a> / Services</p><h1>Labor services</h1><p class="lead">Laborers and helpers for six kinds of work. Book by the hour, per worker.</p></div></section>
<section class="section"><div class="wrap"><div class="cards">{cards}</div></div></section>{cta()}"""
    page("/services", f"Labor Services | {BRAND}", "General labor, construction labor, warehouse staffing, moving labor, demolition and cleanup, and event crews.",
         body, [crumbs([("Home", "/"), ("Services", None)])])

def service(s):
    pts = "".join(f"<li>{esc(p)}</li>" for p in s["points"])
    paras = "".join(f"<p>{esc(p)}</p>" for p in s["body"])
    others = "".join(f'<li><a href="/services/{o["slug"]}">{esc(o["name"])}</a></li>' for o in SERVICES if o is not s)
    body = f"""<section class="page-hero"><div class="wrap"><p class="crumbs"><a href="/">Home</a> / <a href="/services">Services</a> / {esc(s['name'])}</p><h1>{esc(s['title'])}</h1><p class="lead">{esc(s['intro'])}</p><a class="btn btn-lg" href="/contact#quote">Request a crew</a></div></section>
<section class="section"><div class="wrap split">
 <article class="prose"><h2>What the crew can do</h2><ul class="ticks">{pts}</ul>{paras}
 <h2>Questions</h2>{faq_html(s['faqs'])}</article>
 <aside class="panel sticky"><h3>Book {esc(s['name'].lower())}</h3><p>{esc(HOURS)}</p><a class="btn" href="/contact#quote">Get a quote</a><h3 class="mt">Other services</h3><ul class="links">{others}</ul></aside>
</div></section>{cta()}"""
    page(f"/services/{s['slug']}", f"{s['title']} | {SHORT}", s["short"], body,
         [crumbs([("Home", "/"), ("Services", "/services"), (s["name"], None)]), faq_node(s["faqs"]),
          {"@type": "Service", "name": s["name"], "description": s["short"], "provider": {"@id": DOMAIN + "/#business"}}])

def about():
    body = f"""<section class="page-hero"><div class="wrap"><p class="crumbs"><a href="/">Home</a> / About</p><h1>About {esc(BRAND)}</h1><p class="lead">A labor company built around one promise: the crew shows up, on time, ready to work.</p></div></section>
<section class="section"><div class="wrap split"><article class="prose">
<h2>Why we exist</h2>
<p>Every contractor, warehouse manager and event planner has the same story: the crew that didn't show, or showed up an hour late without boots. {esc(BRAND)} was set up to fix that. We keep a bench of dependable workers, brief every one of them before a job, and confirm every booking the day before.</p>
<h2>How we work</h2>
<ul class="ticks"><li>Written quotes before anyone is dispatched</li><li>Workers briefed on the site, the contact and the PPE</li><li>Same-day replacements when a worker isn't the right fit</li><li>Hourly billing with no long-term contracts</li></ul>
<h2>The people</h2>
<p>Our workers are the business. We pay on time, match people to jobs they're good at, and send the best ones back to the clients who ask for them.</p>
<!-- TODO: owner's name, when the company started, where it's based, and a team photo. -->
</article><aside class="panel"><h3>Work with us</h3><p>Looking for steady labor work? Send your name, phone number and the kind of work you've done to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></aside></div></section>{cta()}"""
    page("/about", f"About Us | {BRAND}", f"{BRAND} supplies dependable, briefed laborers for construction, warehouse, moving and event work.", body,
         [crumbs([("Home", "/"), ("About", None)])])

def contact():
    tel = f'<p><b>Phone:</b> <a href="tel:{TEL}" data-ev="click_to_call">{TEL_DISPLAY}</a></p>' if TEL else ""
    body = f"""<section class="page-hero"><div class="wrap"><p class="crumbs"><a href="/">Home</a> / Contact</p><h1>Request a crew</h1><p class="lead">Tell us about the job and we'll reply with a written quote, usually within a couple of hours during business hours.</p></div></section>
<section class="section"><div class="wrap split">{quote_form()}
<aside class="panel"><h3>Contact details</h3>{tel}<p><b>Email:</b> <a href="mailto:{EMAIL}" data-ev="click_email">{EMAIL}</a></p><p><b>Hours:</b> {esc(HOURS)}</p></aside></div></section>"""
    page("/contact", f"Contact and Quotes | {BRAND}", "Request a labor crew or a quote. Tell us the job, the date and how many workers you need.", body,
         [crumbs([("Home", "/"), ("Contact", None)])])

def blog():
    posts = "".join(f'<a class="post-card" href="/blog/{p["slug"]}"><time datetime="{p["date"]}">{p["date"]}</time><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p></a>' for p in POSTS)
    body = f"""<section class="page-hero"><div class="wrap"><p class="crumbs"><a href="/">Home</a> / Guides</p><h1>Guides from the job site</h1><p class="lead">Practical advice on hiring labor, moving and keeping a site clean.</p></div></section>
<section class="section"><div class="wrap"><div class="posts">{posts}</div></div></section>"""
    page("/blog", f"Guides | {BRAND}", "Practical guides on hiring day laborers, labor-only moving and construction cleanup.", body,
         [crumbs([("Home", "/"), ("Guides", None)])])
    for p in POSTS:
        secs = "".join(f"<h2>{esc(h)}</h2>" + "".join(f"<p>{esc(x)}</p>" for x in paras) for h, paras in p["sections"])
        b = f"""<section class="page-hero"><div class="wrap narrow"><p class="crumbs"><a href="/">Home</a> / <a href="/blog">Guides</a></p><h1>{esc(p['title'])}</h1><p class="meta">By the {esc(SHORT)} team &middot; <time datetime="{p['date']}">{p['date']}</time></p></div></section>
<section class="section"><div class="wrap narrow"><article class="prose"><p class="lead">{esc(p['desc'])}</p>{secs}</article></div></section>{cta()}"""
        page(f"/blog/{p['slug']}", f"{p['title']} | {SHORT}", p["desc"], b,
             [crumbs([("Home", "/"), ("Guides", "/blog"), (p["title"], None)]),
              {"@type": "Article", "headline": p["title"], "description": p["desc"], "datePublished": p["date"],
               "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@id": DOMAIN + "/#business"},
               "mainEntityOfPage": f"{DOMAIN}/blog/{p['slug']}"}], og_type="article")

def legal():
    priv = f"""<section class="page-hero"><div class="wrap narrow"><h1>Privacy policy</h1></div></section><section class="section"><div class="wrap narrow prose">
<p>This policy explains how {esc(BRAND)} handles information collected through performancelaborllc.com.</p>
<h2>What we collect</h2><p>When you send a request through our form we receive your name, phone number, email address and the job details you give us. Forms are delivered to us by FormSubmit. We also use Google Analytics, which collects anonymous usage data through cookies.</p>
<h2>How we use it</h2><p>We use your details only to reply to your request, quote and schedule work. We don't sell or rent your information.</p>
<h2>Your choices</h2><p>To see, correct or delete the information we hold about you, email <a href="mailto:{EMAIL}">{EMAIL}</a>. You can block analytics cookies in your browser settings.</p>
<p>Last updated {LASTMOD}.</p></div></section>"""
    page("/privacy", f"Privacy Policy | {BRAND}", f"How {BRAND} collects and uses information.", priv)
    terms = f"""<section class="page-hero"><div class="wrap narrow"><h1>Terms of use</h1></div></section><section class="section"><div class="wrap narrow prose">
<p>By using performancelaborllc.com you agree to these terms.</p>
<h2>Quotes and bookings</h2><p>Information on this website is general. Rates, minimum hours and availability are confirmed in a written quote for each job, and the quote governs the work.</p>
<h2>Scope of work</h2><p>Our crews provide labor only. We do not perform licensed trade work, structural demolition or hazardous material removal.</p>
<h2>Liability</h2><p>We work hard to keep this site accurate but make no warranty that it is complete or current. Nothing on this site is professional advice.</p>
<p>Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>. Last updated {LASTMOD}.</p></div></section>"""
    page("/terms", f"Terms of Use | {BRAND}", f"Terms of use for the {BRAND} website.", terms)
    nf = """<section class="page-hero"><div class="wrap"><h1>Page not found</h1><p class="lead">That page has moved or never existed.</p><a class="btn btn-lg" href="/">Back to home</a></div></section>"""
    page("/404", f"Page not found | {BRAND}", "Page not found.", nf)

def static():
    for src, dst in [("assets", "assets"), ("_headers", "_headers"), ("_redirects", "_redirects"), ("README.md", "README.md")]:
        s = os.path.join(HERE, "static", src)
        d = os.path.join(OUT, dst)
        if os.path.isdir(s): shutil.copytree(s, d, dirs_exist_ok=True)
        else: shutil.copy(s, d)
    os.makedirs(os.path.join(OUT, "assets/img"), exist_ok=True)
    with open(os.path.join(OUT, "assets/img/logo.svg"), "w") as f:
        f.write(LOGO.replace('class="logo-mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ""))
    sm = "".join(f"<url><loc>{DOMAIN}{p}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for p in pages)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    svc = "\n".join(f"- [{s['name']}]({DOMAIN}/services/{s['slug']}): {s['short']}" for s in SERVICES)
    with open(os.path.join(OUT, "llms.txt"), "w") as f:
        f.write(f"# {BRAND}\n\n> {TAGLINE}. Hourly labor crews with a four-hour minimum and no long-term contracts.\n\n## Services\n{svc}\n\n## Contact\n- [Request a crew]({DOMAIN}/contact)\n- Email: {EMAIL}\n")

if __name__ == "__main__":
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    home(); services_index()
    for s in SERVICES: service(s)
    about(); contact(); blog(); legal(); static()
    print(f"Built {len(pages)} pages into {OUT}")
