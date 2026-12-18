# devonjetwashing.com rebuild

New static site for **Devon Jet Washing** (Zak), Exeter. Built from the business's own Google Business Profile details after the domain lapsed.

## What it's based on
- **Google Business Profile** (checked 18 Dec 2026): name, 17 Excalibur Close, Exeter EX4 8LH, "Open 24 hours", website devonjetwashing.com, 5.0 from 2 reviews. Both reviews are reproduced word for word.
- **Old site (Wayback, Nov 2024):** a GoDaddy builder site with a contact page (phone 07466 255095, devonjetwashing@outlook.com), a blog index and booking/login pages. Nothing worth restoring. Old paths are 301'd in `_redirects`.
- **Domain:** unregistered on 18 Dec 2026 (Verisign RDAP 404). It needs re-registering before deploy.

## Layout
- `business.json`: every business fact (NAP, hours, reviews, owner). Edit, then rebuild.
- `content.py`: service copy, FAQs and cited sources.
- `build.py`: renders everything into `site/`: `python3 build.py`
- `site/`: deploy folder (13 pages, sitemap, robots, _headers, _redirects).

## Pages
Home, 7 services (driveway, patio, block paving + re-sanding, decking, render soft washing, roof moss removal, holiday let & commercial), about, contact, privacy (UK GDPR), terms (Consumer Rights Act), 404.
No town-by-town doorway pages: towns are covered in the homepage service-area section.

## TODO before launch
1. Re-register devonjetwashing.com.
2. Confirm with Zak: hours (Google says 24h; realistic hours might be better on both GBP and site), whether to publish the street address (if it's his home, set `address` to null and switch GBP to service-area), insurance (set `insured`).
3. Real photos: Zak + van (about page and homepage), one real job per service page (placeholders marked `TODO`). The GBP already has 14 photos that could be used.
4. Zak's short story for the about page (`people.story`), Facebook URL, VAT status (terms + service pages), payment methods (terms).
5. GA4 ID in `business.json`.
6. Cookie consent banner if GA4 stays (UK PECR).
7. FormSubmit: the first form submission sends an "Activate" email to devonjetwashing@outlook.com. Click it, then send a test lead.

## Deploy (Cloudflare Pages)
```
npx wrangler login
npx wrangler pages deploy ./site --project-name=devonjetwashing
```
Pages > project > Custom domains > add `devonjetwashing.com` (apex primary) and `www`.

After launch: submit sitemap in Search Console, check the GBP website link resolves, Rich Results Test on home + one service page, PageSpeed Insights.

Reviews: ask every customer with the GBP review link, no incentives, no telling them what to write.

## Design recipe
- Palette "Red earth & gorse": bg #F5F0E6, alt #E4EBE3, surface #FFFCF6, ink #22201C, primary terracotta #A84D2A (Devon red soil), accent moss #3F5F4F, pop gorse #E8B83F.
- Fonts: Fraunces 800 (SOFT 100) + Nunito, Caveat for handwritten notes.
- Hero: postcard with stamp (EXETER · DEVON) and postmark. Images: arch frames. Shape: enamel badge (double inset border). Dividers: zigzag ric-rac. Buttons: ink sweep. Reveals: slide in alternating + fade up.
- Quirks: spray-line squiggle under "all over Devon", hand-lettered headings ("What the neighbours say"), footer sign-off "Made with care in Exeter, Devon".
- Signature: the jet-wash stripe, a grubby green paving band that a nozzle wipes clean as it scrolls into view. Service illustrations are half grubby, half clean with a clean diagonal edge.

## Sources cited on the site
- RHS, algae/lichens/moss on hard surfaces: https://www.rhs.org.uk/biodiversity/algae-lichens-liverworts-moss-hard-surfaces
- Historic England, biological growth on masonry: https://historicengland.org.uk/whats-new/research/back-issues/control-of-biological-growth-on-masonry
- GOV.UK, pollution prevention for businesses: https://www.gov.uk/guidance/pollution-prevention-for-businesses
- Met Office, Exeter Airport 1991 to 2020 averages: https://www.metoffice.gov.uk/research/climate/maps-and-data/location-specific-long-term-averages/gcj8ds2f5
