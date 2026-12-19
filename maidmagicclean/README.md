# maidmagicclean.com rebuild

Fresh static site for **Magic Clean Maids**, a house cleaning company serving South Florida (Boca Raton, Delray Beach) and New York City. Built 2026-12-19.

## Source data
- Google Business Profile (checked 2026-12-19): 5.0 stars from 51 reviews, house cleaning service, Mon to Sat 9 am to 5 pm, +1 347-620-0803, website maidmagicclean.com, identifies as Black-owned and Latino-owned. Service-area business, no street address published.
- Reviews mention Boca Raton, Delray Beach, Miami, Brooklyn and NYC; same-day bookings, online booking, monthly plans with retainer discount, event clean-ups, post-renovation dust, laundry, cabinet organising, vent dusting, fridge deep clean.
- maidmagicclean.com did not resolve and the .com registry had no record on 2026-12-19. Wayback could not be reached from the build sandbox, so no old copy was reused.

## Layout
- `content.py`: business facts (`BUSINESS`), regions, 7 services, add-ons, review excerpts, FAQs, 3 blog posts with sources.
- `static/`: CSS, JS, favicon, OG image, `_headers`, `_redirects`.
- `build.py`: renders everything into `site/` with `python3 build.py`.

## Pages (20)
Home, 7 service pages, service areas (South Florida / NYC tabs), reviews, about, FAQ, contact, blog + 3 posts, privacy, terms, 404. Plus sitemap.xml, robots.txt, llms.txt. LocalBusiness, Service, FAQPage, BreadcrumbList, BlogPosting schema.

## TODO before / after launch
1. Email: `hello@maidmagicclean.com` is a placeholder. Set up Cloudflare Email Routing for the domain, then submit a test quote and click FormSubmit's activation email.
2. `ga4_id` in `content.py`: add a GA4 ID or leave blank.
3. Confirm the town lists in `REGIONS`.
4. Real photos; the hero is an SVG illustration with a drag-to-clean canvas.
5. Review excerpts are short quotes from public Google reviews, first name + initial.

## Design recipe
Palette "Midnight Sparkle": cream #FFFCF6, ink #1E1440, plum #3A1F7A, violet #6C3BF5, lilac #F1ECFF, mint #22C9A0, gold #FFC845. Fonts: Fraunces (headings), Manrope (body), Caveat (script accent). Signature: hero window (Boca palms on one half, NYC skyline on the other) under a grime layer that a wand sweep clears and visitors can wipe by dragging; sparkle cursor trail; sparkle burst on button hover; review marquee; quote builder with bedroom/bathroom steppers and add-on chips; conic rainbow border on the form; region tabs.
