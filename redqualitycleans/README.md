# redqualitycleans.com rebuild

High-effort static rebuild for **Red Quality Cleans**, an eco-friendly house cleaning company in Miami, FL. Built 2026-12-18 from the Google Business Profile, the 2025 WordPress site (Wayback Machine capture of 2025-07-13) and the Thumbtack listing.

## Source data
- Google profile: 4.8 stars, 48 reviews (46 five-star, 2 one-star), house cleaning service, open 7 days 9 am to 7 pm, (786) 998-3085, service-area business (no street address shown, so none is published).
- Old site (Wayback): info@redqualitycleans.com, eco-friendly / non-toxic products, Miami and surrounding neighborhoods, recurring, deep, move-out, post-construction and Airbnb cleaning, 24-hour re-clean promise, 24-hour cancellation notice, supplies included. Copy was reworked, not copied. The old site had a template leftover ("Seaborne Cleaning Co.") which is gone.
- Thumbtack: offices too, add-ons (inside fridge, oven, interior windows, laundry), pets OK, payments by credit card / Apple Pay / Google Pay, special prices for recurring service.
- The live redqualitycleans.com did not load on 2026-12-18.
- Reviews on the site are **summaries** of two public Google reviews (Juan G. about Heather, Valentina P. about Andrés), not quotes.

## Layout
- `business.json`: every business fact (phone, email, hours, areas, rating, GBP link, lead inbox, GA4 ID).
- `content.py`: all copy (6 services, room checklist data, FAQs, review summaries, 3 blog posts with cited sources).
- `static/`: CSS, JS, favicon, OG image, `_headers`, `_redirects` (old WordPress URLs 301 to new pages).
- `build.py`: renders everything into `site/`: `python3 build.py`

## Pages (19)
Home, 6 service pages (recurring, deep, move-in/move-out, post-construction, Airbnb & vacation rental, office), service areas, reviews, about, FAQ, contact, blog + 3 posts (Florida deposit law / move-out, Miami humidity & mildew, Airbnb turnover checklist), privacy, terms, 404. Plus sitemap.xml, robots.txt, llms.txt. LocalBusiness, Service, FAQPage, BreadcrumbList and BlogPosting schema.

## TODO before launch
1. FormSubmit: the first form submission sends an "Activate" email to info@redqualitycleans.com. Click it, or change `lead_email`.
2. `ga4_id`: add a GA4 measurement ID, or leave blank (no tag).
3. Confirm the service-area list in `business.json` (old FAQ only says "Miami and surrounding neighborhoods"; Thumbtack also lists Tallahassee; old footer mentioned Massachusetts "Q2 2025", left out).
4. Owner name/story for the About page (Thumbtack background check is in the name Patricia Vazquez; not published).
5. Real job photos. The hero is an SVG illustration. The old site had 6 photos in /wp-content/uploads/2024/08/ and GBP has 48.
6. Licensing/insurance: not stated anywhere, so the site does not claim it. Add if they have it.
7. Swap review summaries for exact quotes only with the reviewers' OK.

## Deploy (Cloudflare Pages)
Upload `site/` (or the zip in project files) as a new Pages project `redqualitycleans`, then add `redqualitycleans.com` and `www` as custom domains. Don't change DNS without the owner's go-ahead.

## Design recipe
Palette "Biscayne Sparkle": cream #FFF9F4, blush #FDEBE6, ink #1C1416, brand red #E0262F / deep #A8121B, aqua #16A99C, sun #FFC94A. Fonts: Outfit (headings), DM Sans (body), Aguafina Script (kept from the old brand). Signature: hero window "squeegee wipe" that clears a fog layer on load, floating bubbles, spinning 24h re-clean sticker, red tilted ticker, room-by-room checklist (standard / deep / move-out), 3-tap "which clean do I need" picker that prefills the form, Miami-Dade map. Buttons: 3D press with shine sweep. Footer sign-off "Clean as a Miami sunrise."
