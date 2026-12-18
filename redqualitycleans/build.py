#!/usr/bin/env python3
"""Build the redqualitycleans.com static site into ./site from business.json + content.py.

Usage: python3 build.py
"""
import datetime
import html
import json
import os
import re
import shutil

from content import (HOME_FAQS, POSTS, REVIEW_THEMES, REVIEWS, ROOMS, SERVICES, SOURCES)

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
B = json.load(open(os.path.join(ROOT, "business.json")))
BASE = f"https://{B['domain']}"
TODAY = datetime.date.today().isoformat()
SVC = {s["slug"]: s for s in SERVICES}
e = html.escape

FONTS = ("https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800"
         "&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=Aguafina+Script&display=swap")

# ---------------------------------------------------------------- icons
I = {
    "home": '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 9.8V20h13V9.8"/><path d="M10 20v-5.5h4V20"/>',
    "sparkle": '<path d="M12 3c.7 4.3 2.7 6.3 7 7-4.3.7-6.3 2.7-7 7-.7-4.3-2.7-6.3-7-7 4.3-.7 6.3-2.7 7-7z"/><path d="M19 16.5c.3 1.6 1 2.3 2.5 2.5-1.5.3-2.2 1-2.5 2.5-.3-1.5-1-2.2-2.5-2.5 1.5-.2 2.2-.9 2.5-2.5z"/>',
    "box": '<path d="M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/>',
    "hammer": '<path d="M14.5 5.5 18 9l-2 2-3.5-3.5"/><path d="M12.5 7.5 4 16a1.8 1.8 0 0 0 2.5 2.5l8.5-8.5"/><path d="M13 4l2-1 5 5-1 2"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3M18 5l2 2"/>',
    "building": '<path d="M4 21V5l8-2v18M12 8l8 2.5V21"/><path d="M7 8h2M7 12h2M7 16h2M15 13h2M15 17h2M2.5 21h19"/>',
    "phone": '<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "leaf": '<path d="M5 19c0-9 5-14 15-14 0 10-5 15-14 15"/><path d="M5 19 13 11"/>',
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.8 3.2 8.2 7.5 9.5 4.3-1.3 7.5-4.7 7.5-9.5V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "star": '<path d="m12 3.5 2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "card": '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',
    "drop": '<path d="M12 3.5s6 6.4 6 10.8A6 6 0 0 1 6 14.3C6 9.9 12 3.5 12 3.5z"/>',
    "paw": '<circle cx="7" cy="10" r="1.8"/><circle cx="17" cy="10" r="1.8"/><circle cx="10" cy="6.5" r="1.8"/><circle cx="14" cy="6.5" r="1.8"/><path d="M12 12.5c-3 0-5 3.6-5 5.3 0 1.6 1.6 2 2.6 1.6 1-.4 1.6-.6 2.4-.6s1.4.2 2.4.6c1 .4 2.6 0 2.6-1.6 0-1.7-2-5.3-5-5.3z"/>',
}


def icon(name, cls=""):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>')


LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23" fill="#E0262F"/>'
        '<path d="M24 9c1.2 7.4 4.6 10.8 12 12-7.4 1.2-10.8 4.6-12 12-1.2-7.4-4.6-10.8-12-12 7.4-1.2 10.8-4.6 12-12z" fill="#fff"/>'
        '<path d="M35 31c.5 2.6 1.6 3.7 4.2 4.2-2.6.5-3.7 1.6-4.2 4.2-.5-2.6-1.6-3.7-4.2-4.2 2.6-.5 3.7-1.6 4.2-4.2z" fill="#FFC94A"/></svg>')

HERO_ART = '''<svg viewBox="0 0 500 520" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Illustration of a bright, freshly cleaned Miami living room with a palm tree outside the window">
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD8F0"/><stop offset=".7" stop-color="#D8F3F6"/><stop offset="1" stop-color="#FFE7C6"/></linearGradient>
 <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2FB7B0"/><stop offset="1" stop-color="#1A8F95"/></linearGradient>
 <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9C9A6"/><stop offset="1" stop-color="#D9AE85"/></linearGradient>
 <clipPath id="win"><path d="M140 70a110 110 0 0 1 220 0v220H140z"/></clipPath>
</defs>
<rect width="500" height="520" fill="#FFF3EC"/>
<rect y="380" width="500" height="140" fill="url(#floor)"/>
<path d="M0 392h500" stroke="#C9976B" stroke-width="2" opacity=".5"/>
<path d="M30 440h120M200 470h170M60 500h90M330 430h140" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".55"/>
<g clip-path="url(#win)">
 <rect x="140" y="-40" width="220" height="330" fill="url(#sky)"/>
 <circle cx="300" cy="80" r="26" fill="#FFD66B"/>
 <rect x="140" y="215" width="220" height="80" fill="url(#sea)"/>
 <path d="M140 230c30-6 60 6 90 0s60-6 90 0 30 4 40 2" stroke="#fff" stroke-width="3" fill="none" opacity=".6"/>
 <path d="M140 255h220v40H140z" fill="#F5DDB0"/>
 <path d="M205 290c2-60 8-110 22-150" stroke="#8A5A3A" stroke-width="8" fill="none" stroke-linecap="round"/>
 <g fill="#2E9E6A"><path d="M227 140c-30-18-62-14-80 6 28-8 52-4 80-6z"/><path d="M227 140c-18-28-48-38-74-30 26 4 50 14 74 30z"/><path d="M227 140c12-30 40-44 70-38-26 6-48 18-70 38z"/><path d="M227 140c30-10 62 0 78 22-26-12-50-16-78-22z"/><path d="M227 140c-4-28 8-52 30-62-14 18-22 38-30 62z"/></g>
</g>
<path d="M140 70a110 110 0 0 1 220 0v220H140z" fill="none" stroke="#fff" stroke-width="12"/>
<path d="M250 -40v330M140 180h220" stroke="#fff" stroke-width="6"/>
<rect x="126" y="288" width="248" height="14" rx="5" fill="#fff"/>
<g transform="translate(70 300)">
 <rect x="0" y="40" width="300" height="70" rx="24" fill="#E0262F"/>
 <rect x="16" y="0" width="268" height="60" rx="22" fill="#F0444C"/>
 <rect x="-14" y="30" width="44" height="80" rx="18" fill="#C81F28"/>
 <rect x="270" y="30" width="44" height="80" rx="18" fill="#C81F28"/>
 <rect x="40" y="20" width="62" height="46" rx="14" fill="#FFC94A" transform="rotate(-8 70 43)"/>
 <rect x="196" y="18" width="62" height="46" rx="14" fill="#fff" transform="rotate(7 227 41)"/>
 <path d="M10 110v18M290 110v18" stroke="#6B3B2A" stroke-width="7" stroke-linecap="round"/>
</g>
<ellipse cx="225" cy="470" rx="170" ry="26" fill="#fff" opacity=".45"/>
<g transform="translate(400 300)">
 <path d="M10 110h50l-8 60H18z" fill="#fff" stroke="#1C1416" stroke-width="3"/>
 <g fill="#2E9E6A"><path d="M35 112c-20-30-34-60-28-96 12 30 20 60 28 96z"/><path d="M35 112c4-40 16-76 40-92-12 34-22 62-40 92z"/><path d="M35 112c-30-14-50-34-56-62 22 22 38 40 56 62z"/></g>
</g>
<g transform="translate(40 120)">
 <rect width="70" height="90" rx="6" fill="#fff" stroke="#1C1416" stroke-width="3"/>
 <path d="M10 70l18-26 14 16 10-12 10 22z" fill="#16A99C"/><circle cx="48" cy="28" r="9" fill="#FFC94A"/>
</g>
<g class="spark" fill="#fff">
 <path d="M410 90c1.5 9 5.5 13 14.5 14.5-9 1.5-13 5.5-14.5 14.5-1.5-9-5.5-13-14.5-14.5 9-1.5 13-5.5 14.5-14.5z"/>
 <path d="M90 400c1 6 3.5 8.5 9.5 9.5-6 1-8.5 3.5-9.5 9.5-1-6-3.5-8.5-9.5-9.5 6-1 8.5-3.5 9.5-9.5z" fill="#FFC94A"/>
 <path d="M340 450c1.2 7 4.3 10 11.3 11.3-7 1.2-10 4.3-11.3 11.3-1.2-7-4.3-10-11.3-11.3 7-1.2 10-4.3 11.3-11.3z"/>
</g>
<g transform="translate(330 404) rotate(-8)">
 <rect x="0" y="22" width="34" height="56" rx="10" fill="#16A99C"/>
 <rect x="8" y="6" width="18" height="18" fill="#fff" stroke="#1C1416" stroke-width="2.5"/>
 <path d="M8 8h-12l-6 6" stroke="#1C1416" stroke-width="2.5" fill="none" stroke-linecap="round"/>
 <rect x="6" y="40" width="22" height="16" rx="3" fill="#fff"/>
</g>
</svg>'''


def map_svg():
    pts = {"Aventura": (25.956, -80.139), "North Miami": (25.890, -80.186), "Miami Lakes": (25.909, -80.309),
           "Hialeah": (25.857, -80.278), "Miami Beach": (25.790, -80.130), "Doral": (25.819, -80.355),
           "Miami": (25.781, -80.215), "Brickell": (25.760, -80.192), "Coral Gables": (25.721, -80.268),
           "Coconut Grove": (25.728, -80.243), "Key Biscayne": (25.693, -80.163), "South Miami": (25.707, -80.293),
           "Pinecrest": (25.667, -80.308), "Kendall": (25.675, -80.365), "Cutler Bay": (25.578, -80.337),
           "Homestead": (25.468, -80.477)}
    W, H = 560, 520
    side = {"Aventura": "end", "North Miami": "end", "Miami Lakes": "start", "Hialeah": "start",
            "Miami Beach": "start", "Doral": "end", "Miami": "start", "Brickell": "start", "Coral Gables": "end",
            "Coconut Grove": "start", "Key Biscayne": "start", "South Miami": "end", "Pinecrest": "start",
            "Kendall": "end", "Cutler Bay": "start", "Homestead": "start"}
    nudge = {"Coconut Grove": 6, "Coral Gables": -4, "South Miami": 4, "Pinecrest": 6, "Brickell": 2}

    def xy(lat, lng):
        return round((lng + 80.56) / 0.52 * W), round((26.0 - lat) / 0.58 * H)
    coast = [(26.0, -80.118), (25.90, -80.122), (25.84, -80.150), (25.77, -80.180), (25.73, -80.225),
             (25.69, -80.255), (25.62, -80.300), (25.56, -80.325), (25.50, -80.330), (25.42, -80.330)]
    cpath = "M" + " L".join(f"{x},{y}" for x, y in (xy(*p) for p in coast))
    sea = cpath + f" L{W},{H} L{W},0 Z"
    beach = [xy(26.0, -80.118), xy(26.0, -80.108), xy(25.77, -80.122), xy(25.765, -80.135), xy(25.85, -80.128)]
    bpath = "M" + " L".join(f"{x},{y}" for x, y in beach) + " Z"
    kb = xy(25.693, -80.160)
    dots = ""
    for i, (name, (lat, lng)) in enumerate(pts.items()):
        x, y = xy(lat, lng)
        anchor = side[name]
        dx = -10 if anchor == "end" else 10
        main = name == "Miami"
        dots += (f'<g><circle cx="{x}" cy="{y}" r="{9 if main else 5.5}" fill="{"#E0262F" if main else "#1C1416"}" stroke="#fff" stroke-width="2.5"/>'
                 f'<text x="{x+dx}" y="{y+4+nudge.get(name,0)}" text-anchor="{anchor}" font-family="Outfit,sans-serif" font-weight="{800 if main else 600}" font-size="{16 if main else 13}" fill="#1C1416" paint-order="stroke" stroke="#F7EBDD" stroke-width="3">{e(name)}</text></g>')
    return f'''<svg viewBox="0 0 {W} {H}" role="img" aria-label="Map of Miami-Dade neighborhoods served by Red Quality Cleans">
<rect width="{W}" height="{H}" fill="#F7EBDD" rx="20"/>
<path d="{sea}" fill="#9EDCD6"/>
<path d="{cpath}" fill="none" stroke="#fff" stroke-width="4"/>
<path d="{bpath}" fill="#F7EBDD" stroke="#fff" stroke-width="3"/>
<ellipse cx="{kb[0]}" cy="{kb[1]}" rx="7" ry="14" fill="#F7EBDD" stroke="#fff" stroke-width="3"/>
<text x="{W-24}" y="{H-24}" text-anchor="end" font-family="Outfit,sans-serif" font-weight="700" font-size="13" fill="#0b6d64" letter-spacing="2">ATLANTIC OCEAN</text>
<text x="{xy(25.62,-80.25)[0]}" y="{xy(25.62,-80.25)[1]}" font-family="Outfit,sans-serif" font-weight="700" font-size="11" fill="#0b6d64" letter-spacing="1.5">BISCAYNE BAY</text>
{dots}
</svg>'''


# ---------------------------------------------------------------- helpers
def cite(text):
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
    return f'<aside class="sources"><h2 class="h4">Sources</h2><ul>{items}</ul></aside>'


def tel_btn(cls="btn", label=None):
    return f'<a class="{cls}" href="tel:{B["phone_e164"]}">{icon("phone")} {label or B["phone_display"]}</a>'


def stars(n=5):
    return '<span class="stars" aria-hidden="true">' + "★" * n + "</span>"


def business_node():
    return {
        "@type": "LocalBusiness",
        "additionalType": "https://en.wikipedia.org/wiki/Maid_service",
        "@id": f"{BASE}/#business",
        "name": B["brand"],
        "description": B["tagline"],
        "url": f"{BASE}/",
        "image": f"{BASE}/assets/img/og.png",
        "logo": f"{BASE}/assets/img/favicon.svg",
        "telephone": B["phone_e164"],
        "email": B["email"],
        "priceRange": "$$",
        "paymentAccepted": ", ".join(B["payments"]),
        "address": {"@type": "PostalAddress", "addressLocality": B["base_city"], "addressRegion": B["region"], "addressCountry": "US"},
        "areaServed": [{"@type": "City", "name": f"{a}, FL"} for a in B["areas"]],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": B["hours"]["days"],
                                       "opens": B["hours"]["opens"], "closes": B["hours"]["closes"]}],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": B["rating"]["value"], "reviewCount": B["rating"]["count"], "bestRating": 5},
        "sameAs": [B["gbp_url"]],
        "foundingDate": str(B["since"]),
    }


def faq_node(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faqs]}


def crumbs_node(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{BASE}{u}"} for i, (n, u) in enumerate(items)]}


def crumbs_html(items):
    parts = []
    for i, (n, u) in enumerate(items):
        parts.append(e(n) if i == len(items) - 1 else f'<a href="{u}">{e(n)}</a>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>"


def faq_html(faqs):
    return '<div class="faq">' + "".join(
        f'<details class="rv-up"><summary>{e(q)}</summary><p>{cite(a)}</p></details>' for q, a in faqs) + "</div>"


def analytics():
    gid = B.get("ga4_id")
    if not gid:
        return ""
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{gid}');</script>")


# ---------------------------------------------------------------- layout
def nav(current):
    def a(href, label):
        cur = ' aria-current="page"' if current == href else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    svc_links = "".join(f'<a href="/services/{s["slug"]}">{e(s["name"])}</a>' for s in SERVICES)
    return f'''<nav class="nav" id="nav" aria-label="Main">
<div class="dd"><button type="button" aria-expanded="false">Services ▾</button><div class="dd-menu">{svc_links}</div></div>
{a("/service-areas", "Areas")}{a("/reviews", "Reviews")}{a("/about", "About")}{a("/faq", "FAQ")}{a("/blog", "Tips")}{a("/contact", "Contact")}
</nav>'''


def layout(path, title, desc, body, schema=None, current=None, robots="index,follow"):
    url = f"{BASE}{path}"
    graph = [business_node()] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    svc_foot = "".join(f'<li><a href="/services/{s["slug"]}">{e(s["name"])}</a></li>' for s in SERVICES)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(B["brand"])}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#E0262F">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/css/styles.css">
<script type="application/ld+json">{ld}</script>
{analytics()}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="container">
<span><i class="dot" aria-hidden="true"></i>{e(B["hours"]["label"])}<span class="hide-s"> · Eco-friendly products · Supplies included</span></span>
<span><a href="mailto:{B["email"]}" class="hide-s">{B["email"]}</a> <span class="hide-s">·</span> <a href="tel:{B["phone_e164"]}">{B["phone_display"]}</a></span>
</div></div>
<header class="site-header"><div class="container">
<a class="logo" href="/" aria-label="{e(B["brand"])} home">{LOGO}<span><b>Red Quality</b><span>Cleans</span></span></a>
{nav(current or path)}
<a class="header-call" href="tel:{B["phone_e164"]}">{B["phone_display"]}</a>
<a class="btn btn-sm" href="/contact#quote">Free estimate</a>
<button class="menu-btn" type="button" aria-label="Open menu" aria-controls="nav" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="container">
<div class="f-grid">
<div><a class="logo" href="/">{LOGO}<span><b>Red Quality</b><span>Cleans</span></span></a>
<p style="margin-top:16px">Eco-friendly house, move-out, post-construction and vacation rental cleaning across Miami. A clean space is more than looks: it is a healthier, calmer place to live and work.</p>
<p class="signoff">Clean as a Miami sunrise.</p></div>
<div><h4>Services</h4><ul>{svc_foot}</ul></div>
<div><h4>Company</h4><ul><li><a href="/about">About us</a></li><li><a href="/reviews">Reviews</a></li><li><a href="/service-areas">Service areas</a></li><li><a href="/faq">FAQ</a></li><li><a href="/blog">Cleaning tips</a></li><li><a href="/contact">Contact</a></li></ul></div>
<div><h4>Get in touch</h4><ul>
<li><a href="tel:{B["phone_e164"]}">{B["phone_display"]}</a></li>
<li><a href="mailto:{B["email"]}">{B["email"]}</a></li>
<li>{e(B["hours"]["label"])}</li>
<li>Serving Miami-Dade, FL</li>
<li><a href="{B["gbp_url"]}" rel="noopener" target="_blank">★ {B["rating"]["value"]} on Google ({B["rating"]["count"]} reviews)</a></li>
</ul></div>
</div>
<div class="f-bottom"><span>© <span data-year>{datetime.date.today().year}</span> {e(B["brand"])}. All rights reserved.</span><span><a href="/privacy">Privacy</a> · <a href="/terms">Terms</a></span></div>
</div></footer>
<div class="callbar"><a class="btn btn-dark" href="tel:{B["phone_e164"]}">{icon("phone")} Call</a><a class="btn" href="/contact#quote">Free estimate</a></div>
<script src="/assets/js/main.js" defer></script>
</body>
</html>'''


# ---------------------------------------------------------------- blocks
def service_cards(exclude=None, limit=None):
    items = [s for s in SERVICES if s["slug"] != exclude][:limit]
    return '<div class="svc-grid">' + "".join(
        f'<a class="svc-card rv-up d{i%3+1}" href="/services/{s["slug"]}"><span class="ic">{icon(s["icon"])}</span>'
        f'<h3>{e(s["name"])}</h3><p>{e(s["short"])}</p><span class="more">See what is included</span></a>'
        for i, s in enumerate(items)) + "</div>"


def checklist_block():
    rooms = "".join(
        f'<button class="cl-room" type="button" role="tab" data-room="{e(r)}" aria-selected="{"true" if i == 0 else "false"}">{e(r)}<em>{len(v)}</em></button>'
        for i, (r, v) in enumerate(ROOMS.items()))
    data = json.dumps(ROOMS).replace("</", "<\\/")
    return f'''<div class="checklist rv-up" data-checklist>
<script type="application/json">{data}</script>
<div class="cl-side" role="tablist" aria-label="Rooms"><small>Pick a room</small>{rooms}</div>
<div class="cl-main">
<div class="cl-levels" role="group" aria-label="Type of clean">
<button class="cl-level" type="button" data-level="1" aria-pressed="true">Standard clean</button>
<button class="cl-level" type="button" data-level="2" aria-pressed="false">Deep clean</button>
<button class="cl-level" type="button" data-level="3" aria-pressed="false">Move-out clean</button>
</div>
<ul class="cl-list" aria-live="polite"></ul>
<div class="cl-foot"><span data-count></span><a class="btn btn-sm" href="/contact#quote">Get a quote for this clean</a></div>
</div></div>'''


def picker_block():
    info = {s["slug"]: {"name": s["name"], "short": s["short"], "url": f'/services/{s["slug"]}'} for s in SERVICES}

    def opt(k, v, label, sub):
        return f'<button class="pk-opt" type="button" data-k="{k}" data-v="{v}">{label}<small>{sub}</small></button>'
    return f'''<div class="picker rv-up" data-picker>
<script type="application/json">{json.dumps(info)}</script>
<div class="pk-progress" aria-hidden="true"><i></i></div>
<div class="pk-q on"><h3>What are we cleaning?</h3><div class="pk-opts">
{opt("space","home","My home","House, condo or apartment")}{opt("space","rental","A vacation rental","Airbnb, VRBO or guest unit")}{opt("space","office","An office","Office, studio or small business")}</div></div>
<div class="pk-q"><h3>How is it looking right now?</h3><div class="pk-opts">
{opt("state","ok","Pretty good","Just needs regular upkeep")}{opt("state","months","It has been a while","Baseboards, grout, built-up grime")}{opt("state","moving","We are moving","Moving in or moving out")}{opt("state","reno","Just renovated","Dust everywhere after work")}</div></div>
<div class="pk-q"><h3>How often would you like us?</h3><div class="pk-opts">
{opt("often","once","Just once","A one-time clean")}{opt("often","regular","Regularly","Weekly, biweekly or monthly")}</div></div>
<div class="pk-q pk-result"><h3>We recommend: <span data-rname></span></h3><p data-rshort></p>
<div class="btn-row"><a class="btn" href="/contact#quote">Get my free estimate</a><a class="btn btn-ghost" data-rlink href="/">See what is included</a>
<button class="pk-opt" type="button" data-restart style="padding:10px 14px">Start over</button></div></div>
</div>'''


def quote_form(source="contact"):
    opts = "".join(f'<option>{e(s["name"])}</option>' for s in SERVICES)
    return f'''<form class="quote rv-up" id="quote" data-quote="{source}" action="https://formsubmit.co/ajax/{B["lead_email"]}" method="POST">
<h2 style="font-size:1.7rem">Request a free estimate</h2>
<p class="meta">Tell us a little about the space. We reply quickly, 7 days a week.</p>
<input type="hidden" name="_subject" value="New cleaning estimate request from the website">
<input type="hidden" name="_template" value="table">
<div class="hp" aria-hidden="true"><label>Leave empty <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
<div class="fgrid">
<div class="f"><label for="q-name">Full name</label><input id="q-name" name="name" autocomplete="name" required></div>
<div class="f"><label for="q-phone">Phone</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div class="f full"><label for="q-email">Email</label><input id="q-email" name="email" type="email" autocomplete="email" required></div>
<div class="f"><label for="q-service">Type of clean</label><select id="q-service" name="service">{opts}<option>Not sure yet</option></select></div>
<div class="f"><label for="q-often">How often</label><select id="q-often" name="frequency"><option>One time</option><option>Weekly</option><option>Every 2 weeks</option><option>Monthly</option><option>Between guests</option></select></div>
<div class="f"><label for="q-beds">Bedrooms</label><select id="q-beds" name="bedrooms"><option>Studio</option><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5+</option><option>Office / commercial</option></select></div>
<div class="f"><label for="q-baths">Bathrooms</label><select id="q-baths" name="bathrooms"><option>1</option><option selected>2</option><option>3</option><option>4+</option></select></div>
<div class="f full"><label for="q-zip">ZIP code or neighborhood</label><input id="q-zip" name="area" autocomplete="postal-code"></div>
<div class="f full"><label for="q-notes">Anything we should know?</label><textarea id="q-notes" name="notes" placeholder="Pets, preferred day, access, add-ons like inside the oven or fridge..."></textarea></div>
</div>
<p class="consent">By sending this form you agree that {e(B["brand"])} may contact you by phone, text or email about your request. Message and data rates may apply. You can opt out at any time.</p>
<button class="btn" type="submit" style="width:100%">Get my free estimate</button>
<p class="form-msg" role="status" aria-live="polite"></p>
</form>'''


def contact_cards():
    return f'''<div class="contact-cards">
<a class="cc" href="tel:{B["phone_e164"]}"><i>{icon("phone")}</i><span><small>Call or text</small><b>{B["phone_display"]}</b></span></a>
<a class="cc" href="mailto:{B["email"]}"><i>{icon("mail")}</i><span><small>Email</small><b>{B["email"]}</b></span></a>
<div class="cc"><i>{icon("clock")}</i><span><small>Hours</small><b>{e(B["hours"]["label"])}</b></span></div>
<div class="cc"><i>{icon("card")}</i><span><small>We accept</small><b>{e(", ".join(B["payments"]))}</b></span></div>
</div>'''


def cta_band(title="Ready for a spotless, stress-free home?", text="Get a free, no-pressure estimate. Tell us about your space and we will get back to you quickly."):
    return f'''<section class="sec-tight"><div class="container"><div class="cta-band rv-up">
<div><h2>{e(title)}</h2><p>{e(text)}</p></div>
<div class="btn-row"><a class="btn" href="/contact#quote">Get my free estimate</a>{tel_btn("btn btn-dark")}</div>
</div></div></section>'''


def review_cards():
    return '<div class="rv-grid">' + "".join(
        f'''<article class="rv rv-up d{i+1}">{stars()}<p style="margin-top:12px">{e(r["text"])}</p>
<div class="who"><span class="av">{e(r["name"][0])}</span><span><b>{e(r["name"])}</b><small>{e(r["where"])} · cleaned by {e(r["who"])}</small></span></div>
<p class="note">Summary of a public Google review.</p></article>''' for i, r in enumerate(REVIEWS)) + "</div>"


# ---------------------------------------------------------------- pages
def page_home():
    ticker_items = ["Eco-friendly, non-toxic products", "All supplies included", "24-hour re-clean promise",
                    "Open 7 days, 9 am to 7 pm", "Pet and kid safe", "4.8 stars on Google", "Recurring discounts"]
    tick = "".join(f"<span>{e(t)}</span>" for t in ticker_items) * 2
    areas = "".join(f"<li>{e(a)}</li>" for a in B["areas"])
    body = f'''
<section class="hero"><div class="container">
<div>
<span class="eyebrow">Miami house cleaning service</span>
<h1>Say goodbye to mess. Hello to a <span class="wipe">spotless</span> home.</h1>
<p class="lede">Reliable, detail-focused cleaning for Miami homes, rentals and offices. Eco-friendly products, every supply included, and a team that treats your space like their own.</p>
<div class="btn-row"><a class="btn" href="/contact#quote">Get a free estimate</a>{tel_btn("btn btn-ghost")}</div>
<ul class="hero-facts">
<li>{stars()} <b>{B["rating"]["value"]}</b>&nbsp;from {B["rating"]["count"]} Google reviews</li>
<li>{icon("leaf")} Eco-friendly products</li>
<li>{icon("clock")} Open 7 days</li>
</ul>
</div>
<div class="hero-art">
<div class="frame">{HERO_ART}<div class="fog" aria-hidden="true"></div><div class="squeegee" aria-hidden="true"></div><div data-bubbles style="position:absolute;inset:0;overflow:hidden"></div></div>
<div class="float-card fc-eco"><i>{icon("leaf")}</i><span><b>Non-toxic</b><br>safe for kids &amp; pets</span></div>
<div class="float-card fc-review">{stars()}<br><b>"Spotless and smelled fresh."</b><br><small class="meta">Juan G., Google</small></div>
<div class="sticker"><div><span>24h</span>re-clean<br>promise</div></div>
</div>
</div></section>
<div class="ticker" aria-hidden="true"><div class="ticker-track">{tick}</div></div>

<section class="sec" id="services"><div class="container">
<div class="sec-head"><span class="eyebrow">What we clean</span><h2>Cleaning services for every kind of Miami space</h2>
<p class="lede">From weekly upkeep to the post-renovation dust storm, we tailor every clean to the home and the people in it.</p></div>
{service_cards()}
</div></section>

<section class="sec sec-blush"><div class="container">
<div class="sec-head center center"><span class="eyebrow">See exactly what you get</span><h2>Room by room, nothing skipped</h2>
<p class="lede">Pick a room and a type of clean. Tasks light up as you go deeper.</p></div>
{checklist_block()}
</div></section>

<section class="sec"><div class="container split">
<div class="rv-up">
<span class="eyebrow">Why Miami picks us</span>
<h2>A cleaner home, and a healthier one</h2>
<p class="lede">We are a Miami cleaning company with one simple idea: a clean space should make you healthier and calmer, not leave a chemical smell behind.</p>
<ul class="ticks">
<li><span><b>Eco-friendly, non-toxic products.</b> Biodegradable cleaners that are safe for kids, pets and people with allergies.</span></li>
<li><span><b>Everything included.</b> We bring every supply and tool. Prefer your own products? Just tell us.</span></li>
<li><span><b>Plans built around you.</b> One-time deep clean or a weekly visit, we fit your schedule and your home.</span></li>
<li><span><b>Clear, fair quotes.</b> Priced on your space and the services you need, with special rates for recurring visits.</span></li>
</ul>
<div class="btn-row"><a class="btn" href="/about">More about us</a></div>
</div>
<div class="promise rv-up d2">
<span class="eyebrow" style="color:#fff">The Red Quality promise</span>
<div class="big">24<small> hours</small></div>
<h3>Not happy? We come back.</h3>
<p>If anything is not right, tell us within 24 hours of your clean and we will re-clean the area at no extra cost. Your satisfaction is the whole job.</p>
<span class="script">Spotless, every time.</span>
</div>
</div></section>

<section class="sec sec-blush"><div class="container">
<div class="sec-head center"><span class="eyebrow">How it works</span><h2>Clean home in three easy steps</h2></div>
<div class="steps">
<div class="step rv-up d1"><h3>Tell us about your space</h3><p>Call, text or send the form. Size, type of clean, how often, and anything special like pets or add-ons.</p></div>
<div class="step rv-up d2"><h3>Get a clear quote</h3><p>We send a personalized price based on your home and pick a day that suits you, any day of the week.</p></div>
<div class="step rv-up d3"><h3>Come home to clean</h3><p>Our team arrives with everything needed. Be home or give us access. Not right? We re-clean within 24 hours.</p></div>
</div>
</div></section>

<section class="sec"><div class="container">
<div class="sec-head center"><span class="eyebrow">Not sure what to book?</span><h2>Find your clean in 3 taps</h2></div>
{picker_block()}
</div></section>

<section class="sec sec-ink"><div class="container">
<div class="rating-big rv-up"><span class="num">{B["rating"]["value"]}</span><div>{stars()}<h2 style="margin:6px 0 0">Rated {B["rating"]["value"]} on Google by {B["rating"]["count"]} customers</h2></div></div>
<div class="themes">{"".join(f'<div class="theme rv-up d{i+1}"><h3>{e(t)}</h3><p>{e(x)}</p></div>' for i,(t,x) in enumerate(REVIEW_THEMES))}</div>
<div class="btn-row" style="margin-top:30px"><a class="btn" href="/reviews">Read reviews</a><a class="btn btn-ghost" href="{B["gbp_url"]}" rel="noopener" target="_blank">See us on Google</a></div>
</div></section>

<section class="sec"><div class="container split">
<div class="rv-up"><span class="eyebrow">Where we clean</span><h2>Proudly cleaning across Miami-Dade</h2>
<p class="lede">Based in Miami and serving the neighborhoods around it, from Aventura to Homestead.</p>
<ul class="chips">{areas}</ul>
<p style="margin-top:20px"><a href="/service-areas">See all service areas →</a></p></div>
<div class="area-map rv-up d2">{map_svg()}</div>
</div></section>

<section class="sec sec-blush"><div class="container quote-wrap">
<div class="rv-up"><span class="eyebrow">Free estimate</span><h2>Get started with Red Quality Cleans today</h2>
<p class="lede">Join the Red Quality Cleans family. Every space is unique, so we quote on your size and the services you need, with no pressure and no surprises.</p>
{contact_cards()}</div>
{quote_form("home")}
</div></section>

<section class="sec"><div class="narrow">
<div class="sec-head center"><span class="eyebrow">Questions</span><h2>Frequently asked questions</h2></div>
{faq_html(HOME_FAQS[:6])}
<p class="center" style="margin-top:24px"><a href="/faq">All FAQs →</a></p>
</div></section>
'''
    return layout("/", "House Cleaning Service in Miami, FL | Red Quality Cleans",
                  "Eco-friendly house cleaning in Miami: recurring, deep, move-out, post-construction and Airbnb cleaning. 4.8 stars on Google. Open 7 days. Call (786) 998-3085.",
                  body, [faq_node(HOME_FAQS[:6]), {"@type": "WebSite", "@id": f"{BASE}/#website", "url": f"{BASE}/", "name": B["brand"]}])


def page_service(s):
    path = f'/services/{s["slug"]}'
    crumbs = [("Home", "/"), ("Services", "/#services"), (s["name"], path)]
    secs = "".join(f'<h2>{e(h)}</h2><p>{cite(t)}</p>' for h, t in s["body"])
    keys = used_sources(*[t for _, t in s["body"]], *[a for _, a in s["faqs"]])
    inc = "".join(f"<li>{e(x)}</li>" for x in s["includes"])
    body = f'''
<section class="page-hero"><div class="container">
{crumbs_html(crumbs)}
<div class="ph-grid"><div><span class="eyebrow">{e(s["name"])} · Miami</span><h1>{e(s["h1"])}</h1><p class="lede">{e(s["lede"])}</p>
<div class="btn-row"><a class="btn" href="/contact#quote">Get a free estimate</a>{tel_btn("btn btn-ghost")}</div></div>
<div class="ph-badge">{icon(s["icon"])}</div></div>
</div></section>
<section class="sec-tight"><div class="container svc-layout">
<div>
<h2 class="rv-up">What is included</h2>
<ul class="inc-grid rv-up">{inc}</ul>
<div class="prose rv-up" style="margin-top:20px">{secs}</div>
{sources_block(keys)}
</div>
<aside class="aside-card"><h3>Book your {e(s["name"].lower())}</h3>
<ul><li>Eco-friendly, non-toxic products</li><li>All supplies included</li><li>24-hour re-clean promise</li><li>{e(B["hours"]["label"])}</li></ul>
<a class="btn" href="/contact#quote">Free estimate</a><a class="phone" href="tel:{B["phone_e164"]}">{B["phone_display"]}</a></aside>
</div></section>
<section class="sec sec-blush"><div class="container">
<div class="sec-head center"><span class="eyebrow">Room by room</span><h2>See the full checklist</h2></div>
{checklist_block()}
</div></section>
<section class="sec"><div class="narrow"><div class="sec-head center"><span class="eyebrow">Questions</span><h2>{e(s["name"])} FAQs</h2></div>{faq_html(s["faqs"])}</div></section>
<section class="sec-tight"><div class="container"><div class="sec-head"><span class="eyebrow">Other services</span><h2>More ways we can help</h2></div>{service_cards(exclude=s["slug"], limit=3)}</div></section>
{cta_band()}
'''
    svc_node = {"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"],
                "provider": {"@id": f"{BASE}/#business"}, "areaServed": {"@type": "City", "name": "Miami, FL"}, "url": f"{BASE}{path}"}
    return layout(path, s["title"], s["desc"], body, [svc_node, faq_node(s["faqs"]), crumbs_node(crumbs)], current="services")


def page_areas():
    crumbs = [("Home", "/"), ("Service areas", "/service-areas")]
    chips = "".join(f"<li>{e(a)}</li>" for a in B["areas"])
    body = f'''
<section class="page-hero"><div class="container">{crumbs_html(crumbs)}
<span class="eyebrow">Service areas</span><h1>House cleaning across Miami-Dade</h1>
<p class="lede">We are based in Miami and clean homes, rentals and offices in the neighborhoods around it. If your area is not listed, call or text and ask: we often can.</p></div></section>
<section class="sec-tight"><div class="container split">
<div class="area-map rv-up">{map_svg()}</div>
<div class="rv-up d2"><h2>Neighborhoods we serve</h2><ul class="chips">{chips}</ul>
<div class="prose" style="margin-top:26px">
<h3>Condos and high-rises</h3><p>From Brickell and Downtown towers to Miami Beach and Aventura condos, we are used to building access rules, service elevators and parking. Let us know the building's requirements when you book.</p>
<h3>Family homes</h3><p>In Coral Gables, Pinecrest, Kendall, Doral and Miami Lakes we clean larger family homes on weekly and biweekly schedules, with kid and pet safe products.</p>
<h3>Vacation rentals</h3><p>Miami Beach, Brickell and Key Biscayne rentals get turnover cleaning timed to your checkouts, seven days a week.</p>
</div>
<div class="btn-row"><a class="btn" href="/contact#quote">Check my area</a>{tel_btn("btn btn-ghost")}</div></div>
</div></section>
{cta_band()}'''
    return layout("/service-areas", "Cleaning Service Areas in Miami-Dade | Red Quality Cleans",
                  "Red Quality Cleans cleans homes, rentals and offices across Miami-Dade: Miami Beach, Brickell, Coral Gables, Doral, Kendall, Aventura, Homestead and more.",
                  body, [crumbs_node(crumbs)])


def page_reviews():
    crumbs = [("Home", "/"), ("Reviews", "/reviews")]
    body = f'''
<section class="page-hero"><div class="container">{crumbs_html(crumbs)}
<span class="eyebrow">Reviews</span><h1>What our clients say</h1>
<div class="rating-big"><span class="num">{B["rating"]["value"]}</span><div>{stars()}<p style="margin:4px 0 0"><b>{B["rating"]["count"]} reviews on Google.</b> {B["rating"]["count"]-2} of them five stars.</p></div></div>
</div></section>
<section class="sec-tight"><div class="container">
{review_cards()}
<div class="sec-ink" style="border-radius:28px;padding:40px;margin-top:50px"><h2>What comes up again and again</h2><div class="themes">{"".join(f'<div class="theme"><h3>{e(t)}</h3><p>{e(x)}</p></div>' for t,x in REVIEW_THEMES)}</div></div>
<div class="btn-row" style="margin-top:34px;justify-content:center"><a class="btn" href="{B["gbp_url"]}" rel="noopener" target="_blank">Read all reviews on Google</a><a class="btn btn-ghost" href="{B["gbp_url"]}" rel="noopener" target="_blank">Leave us a review</a></div>
</div></section>
{cta_band("Join our happy clients", "Book a clean and see why Miami gives us 4.8 stars.")}'''
    return layout("/reviews", "Reviews | Red Quality Cleans Miami",
                  f"Red Quality Cleans is rated {B['rating']['value']} stars from {B['rating']['count']} Google reviews. See what Miami clients say about our house cleaning.",
                  body, [crumbs_node(crumbs)])


def page_about():
    crumbs = [("Home", "/"), ("About", "/about")]
    body = f'''
<section class="page-hero"><div class="container">{crumbs_html(crumbs)}
<span class="eyebrow">About us</span><h1>Advocates for healthier, spotless spaces</h1>
<p class="lede">Red Quality Cleans has been cleaning Miami homes and businesses since {B["since"]}. We bring an energetic, detail-obsessed approach to every job, and we do it with products that are safe for your family, your pets and the planet.</p></div></section>
<section class="sec-tight"><div class="container split">
<div class="prose rv-up">
<h2>Our mission</h2>
<p>To redefine what clean means: spaces that look great and are genuinely healthier to live and work in. That means fewer harsh chemicals, more care, and results that last past the day we leave.</p>
<h2>Committed to sustainability</h2>
<p>A pristine home should not cost the planet. We use biodegradable, non-toxic products, so your space sparkles without a chemical smell, residue on the counters or fumes in a closed, air-conditioned home.</p>
<h2>The people who clean your home</h2>
<p>Our clients name our cleaners in their reviews, and that is how we like it. When you book recurring service, we aim to send the same team every time so they learn your home and how you like it.</p>
</div>
<div class="rv-up d2">
<div class="promise"><span class="eyebrow" style="color:#fff">Why choose us</span>
<ul class="ticks" style="margin-top:10px">
<li><span><b>Health and safety first.</b> Environmentally friendly products for a safe, healthy home.</span></li>
<li><span><b>Real expertise.</b> A trained team with a careful, consistent process.</span></li>
<li><span><b>Cleaner home, healthier life.</b> We remove dust, allergens and grime, not just what shows.</span></li>
<li><span><b>Tailored to you.</b> Custom plans for every home and schedule.</span></li>
</ul><span class="script">With love, from Miami.</span></div>
</div>
</div></section>
<section class="sec sec-blush"><div class="container"><div class="sec-head center"><span class="eyebrow">Services</span><h2>How we can help</h2></div>{service_cards()}</div></section>
{cta_band()}'''
    return layout("/about", "About Red Quality Cleans | Eco-Friendly Cleaning in Miami",
                  "Red Quality Cleans is a Miami cleaning company using eco-friendly, non-toxic products for healthier homes, rentals and offices. Learn about our mission.",
                  body, [crumbs_node(crumbs)])


def page_faq():
    crumbs = [("Home", "/"), ("FAQ", "/faq")]
    allf = HOME_FAQS + [q for s in SERVICES for q in s["faqs"][:1]]
    body = f'''
<section class="page-hero"><div class="container">{crumbs_html(crumbs)}
<span class="eyebrow">FAQ</span><h1>Frequently asked questions</h1><p class="lede">Everything people usually ask before booking. Still wondering about something? Call or text {B["phone_display"]}.</p></div></section>
<section class="sec-tight"><div class="narrow">{faq_html(allf)}</div></section>
{cta_band()}'''
    return layout("/faq", "Cleaning FAQ | Red Quality Cleans Miami",
                  "Answers about Red Quality Cleans: service areas, eco-friendly products, supplies, cancellation policy, our 24-hour re-clean promise and payment.",
                  body, [faq_node(allf), crumbs_node(crumbs)])


def page_contact():
    crumbs = [("Home", "/"), ("Contact", "/contact")]
    body = f'''
<section class="page-hero"><div class="container">{crumbs_html(crumbs)}
<span class="eyebrow">Contact</span><h1>Let's get your space spotless</h1><p class="lede">Request a free estimate below or reach us directly. We answer 7 days a week, 9 am to 7 pm.</p></div></section>
<section class="sec-tight"><div class="container quote-wrap">
<div class="rv-up"><h2>Talk to us</h2><p>The fastest way to get a quote is to call or text. Prefer email or the form? We will reply the same day during business hours.</p>{contact_cards()}
<div class="area-map" style="margin-top:24px">{map_svg()}</div></div>
{quote_form("contact")}
</div></section>
<section class="sec"><div class="container"><div class="sec-head center"><span class="eyebrow">Not sure what to book?</span><h2>Find your clean in 3 taps</h2></div>{picker_block()}</div></section>'''
    return layout("/contact", "Contact & Free Estimate | Red Quality Cleans Miami",
                  "Request a free cleaning estimate from Red Quality Cleans in Miami. Call or text (786) 998-3085 or email info@redqualitycleans.com. Open 7 days.",
                  body, [crumbs_node(crumbs), {"@type": "ContactPage", "url": f"{BASE}/contact"}])


POST_ICONS = ["box", "drop", "key"]


def page_blog():
    crumbs = [("Home", "/"), ("Cleaning tips", "/blog")]
    cards = "".join(
        f'<a class="post-card rv-up d{i+1}" href="/blog/{p["slug"]}"><div class="pc-art">{icon(POST_ICONS[i])}</div><div class="b"><small>{p["read"]}</small><h3>{e(p["title"])}</h3><p class="meta">{e(p["desc"])}</p></div></a>'
        for i, p in enumerate(POSTS))
    body = f'''
<section class="page-hero"><div class="container">{crumbs_html(crumbs)}
<span class="eyebrow">Cleaning tips</span><h1>Advice from the Red Quality team</h1><p class="lede">Practical guides for Miami renters, homeowners and hosts.</p></div></section>
<section class="sec-tight"><div class="container"><div class="post-cards">{cards}</div></div></section>
{cta_band()}'''
    return layout("/blog", "Cleaning Tips for Miami Homes | Red Quality Cleans",
                  "Cleaning guides from Red Quality Cleans: Florida move-out deposits, Miami humidity and mildew, and an Airbnb turnover checklist.",
                  body, [crumbs_node(crumbs)])


def page_post(p, i):
    path = f'/blog/{p["slug"]}'
    crumbs = [("Home", "/"), ("Cleaning tips", "/blog"), (p["title"], path)]
    secs = ""
    texts = []
    for h, paras in p["sections"]:
        secs += f"<h2>{e(h)}</h2>" + "".join(f"<p>{cite(t)}</p>" for t in paras)
        texts += paras
    keys = used_sources(*texts)
    nice = datetime.date.fromisoformat(p["date"]).strftime("%B %-d, %Y")
    body = f'''
<section class="page-hero"><div class="narrow">{crumbs_html(crumbs)}
<span class="eyebrow">Cleaning tips</span><h1 style="font-size:clamp(2rem,4.4vw,3.2rem)">{e(p["title"])}</h1>
<p class="meta">By the {e(B["brand"])} team · {nice} · {p["read"]}</p><p class="lede">{e(p["intro"])}</p></div></section>
<article class="sec-tight"><div class="narrow prose">{secs}{sources_block(keys)}
<div class="aside-card" style="position:static;margin-top:40px"><h3>Rather we did it for you?</h3><p>We handle move-out, deep and vacation rental cleaning across Miami, with eco-friendly products and a 24-hour re-clean promise.</p><a class="btn" href="/contact#quote">Get a free estimate</a><a class="phone" href="tel:{B["phone_e164"]}">{B["phone_display"]}</a></div>
</div></article>'''
    art = {"@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": p["date"],
           "dateModified": p["date"], "author": {"@type": "Organization", "name": B["brand"]},
           "publisher": {"@id": f"{BASE}/#business"}, "mainEntityOfPage": f"{BASE}{path}", "image": f"{BASE}/assets/img/og.png"}
    return layout(path, f'{p["title"]} | Red Quality Cleans', p["desc"], body, [art, crumbs_node(crumbs)], current="/blog")


def legal(path, title, h1, sections):
    body = f'''<section class="page-hero"><div class="narrow"><span class="eyebrow">Legal</span><h1>{e(h1)}</h1><p class="meta">Last updated {TODAY}</p></div></section>
<section class="sec-tight"><div class="narrow prose">{"".join(f"<h2>{e(h)}</h2><p>{e(t)}</p>" for h, t in sections)}</div></section>'''
    return layout(path, f"{title} | Red Quality Cleans", f"{title} for {B['brand']}.", body)


PRIVACY = [
    ("What we collect", "When you request an estimate we collect the details you give us: your name, phone number, email, the type of clean, the size of your space, your area and any notes. If analytics are turned on, we also collect anonymous usage data such as pages visited."),
    ("How we use it", "We use your details to reply to your request, quote and schedule your cleaning, send service updates and, occasionally, offers from us. You can opt out of marketing messages at any time by replying STOP or emailing us."),
    ("How the form works", "Estimate requests are delivered to our inbox through FormSubmit, a form-forwarding service. We do not sell your information or share it with anyone except as needed to run our business or when the law requires it."),
    ("Text messages", "By submitting the form you agree to be contacted by phone, text or email about your request. Message and data rates may apply. Reply STOP to opt out of texts."),
    ("Your choices", f"To see, correct or delete the information we hold about you, email {B['email']} or call {B['phone_display']}."),
]
TERMS = [
    ("Estimates", "Quotes are based on the information you give us about the size and condition of the space. If the job on the day is very different, we will talk with you before continuing."),
    ("Cancellations", "Please give at least 24 hours notice to cancel or reschedule. Cancellations with less than 24 hours notice may be subject to a fee."),
    ("Satisfaction", "If you are not happy with any part of your clean, contact us within 24 hours and we will return to re-clean the area at no additional cost."),
    ("Access and safety", "Please secure valuables and let us know about pets, alarms, fragile items or areas we should not enter. We do not move very heavy furniture or work at unsafe heights."),
    ("Payment", "Payment is due on completion unless agreed otherwise. We accept " + ", ".join(B["payments"]) + "."),
    ("Website", "Information on this site is general and may change. Blog articles are general guidance, not legal advice."),
]


def page_404():
    body = f'''<section class="sec center"><div class="narrow"><span class="eyebrow">404</span><h1>We cleaned so well, this page disappeared.</h1>
<p class="lede">The page you are looking for is not here. Try one of these instead.</p>
<div class="btn-row" style="justify-content:center"><a class="btn" href="/">Home</a><a class="btn btn-ghost" href="/#services">Services</a><a class="btn btn-ghost" href="/contact">Contact</a></div></div></section>'''
    return layout("/404", "Page not found | Red Quality Cleans", "Page not found.", body, robots="noindex")


# ---------------------------------------------------------------- write
def write(rel, content):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "static"), OUT)
    urls = ["/"]
    write("index.html", page_home())
    for s in SERVICES:
        write(f'services/{s["slug"]}.html', page_service(s))
        urls.append(f'/services/{s["slug"]}')
    for name, fn in [("service-areas", page_areas), ("reviews", page_reviews), ("about", page_about),
                     ("faq", page_faq), ("contact", page_contact), ("blog", page_blog)]:
        write(f"{name}.html", fn())
        urls.append(f"/{name}")
    for i, p in enumerate(POSTS):
        write(f'blog/{p["slug"]}.html', page_post(p, i))
        urls.append(f'/blog/{p["slug"]}')
    write("privacy.html", legal("/privacy", "Privacy Policy", "Privacy policy", PRIVACY))
    write("terms.html", legal("/terms", "Terms of Service", "Terms of service", TERMS))
    urls += ["/privacy", "/terms"]
    write("404.html", page_404())
    sm = "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    svc_lines = "\n".join(f'- [{s["name"]}]({BASE}/services/{s["slug"]}): {s["short"]}' for s in SERVICES)
    write("llms.txt", f"""# {B["brand"]}

> {B["tagline"]} Rated {B["rating"]["value"]} stars from {B["rating"]["count"]} Google reviews. {B["hours"]["label"]}. Phone {B["phone_display"]}, email {B["email"]}.

## Services
{svc_lines}

## Key pages
- [Service areas]({BASE}/service-areas)
- [Reviews]({BASE}/reviews)
- [FAQ]({BASE}/faq)
- [Contact and free estimate]({BASE}/contact)
""")
    print(f"Built {len(urls)+1} pages into {OUT}")


if __name__ == "__main__":
    main()
