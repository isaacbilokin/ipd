# primebuildroofingconstruction.com rebuild

New static site for **Prime Build Roofing & Construction**, Sydney NSW. Rebuilt from the old WordPress site (Wayback Machine copy, 27 Jan 2025) because the live domain no longer resolves (DNS lookup failed on 18 Dec 2026).

## What it's based on
- **Old site (Wayback, Jan 2025):** phone 0406 031 009, email pk2871053@gmail.com, "Sydney, surrounding areas, Australia", services list, one full testimonial (Jane Lamming, used word for word) and one cut-off testimonial naming Parveen (not used as a quote).
- **Google Maps listing:** service-area business (pin hidden). Linked in schema `sameAs`. Rating and reviews could not be read from here, so no rating is shown.
- The old theme's junk pages (`/services/laminate/`, `/shop/` etc.) are 301'd in `_redirects`.

## Layout
- `business.json`: every business fact. Edit, then `python3 build.py`.
- `content.py`: service copy, FAQs, cited NSW sources.
- `build.py`: renders into `site/` (13 pages, sitemap, robots, _headers, _redirects).

## Pages
Home, 7 services (roof restoration and repairs, gutters and downpipes, Colorbond and tile roof installation, bathroom and kitchen renovations, house renovations and remodelling, porches and pergolas, landscaping), about, contact, privacy (APPs), terms (ACL + Home Building Act), 404. No suburb doorway pages.

## TODO before launch
1. **Domain:** primebuildroofingconstruction.com does not resolve. Check if it's lapsed and re-register it (or renew/fix DNS if still owned).
2. **NSW contractor licence number** (`business.json > licence`). NSW requires the licence number on advertising for licensed residential work. Add ABN too.
3. **Lead email:** forms post to pk2871053@gmail.com (the address on the old site). Change `form_email` if leads should go elsewhere, rebuild. First submission sends a FormSubmit "Activate" email, click it, then send a test lead.
4. Hours, insurance, GST status, owner story (Parveen is named only from a client review; confirm before saying more).
5. Real photos: hero (currently an SVG house illustration), team photo, one job photo per service (styled placeholders marked `TODO`).
6. Regions in the service-area cloud are a starting guess for "Sydney and surrounding areas"; confirm.
7. Process statements (photos with every quote, written quotes) are written as defaults; confirm they match how the business works.
8. GA4 ID in `business.json > ga4`.

## Deploy (Cloudflare Pages)
```
npx wrangler login
npx wrangler pages deploy ./site --project-name=primebuildroofing
```
Pages > project > Custom domains > add `primebuildroofingconstruction.com` (apex primary) and `www`.
After launch: Search Console sitemap, update the Google Business Profile website link, Rich Results Test, PageSpeed Insights. FormSubmit has no BCC; an optional hardening step is swapping to the hashed-token form URL after activation.

Reviews: ask every customer with the Google review link, no incentives, no telling them what to write.

## Design recipe
- Palette "Red dirt": bg #FAF2EA, alt #F1E1D0, ink #2A1B14, primary ochre #9A3A1C, accent billabong #255C6E, pop spinifex #E7A54A, steel #4A5A5E.
- Fonts: Bricolage Grotesque 800 + Nunito Sans, Caveat for handwritten notes.
- Hero: big friendly headline with a hand-drawn squiggle under "done properly", house illustration in a blob, quote form offset over it with a chunky shadow.
- Images: polaroids with tape. Shape: soft (22px radius, soft shadows). Buttons: press (hard offset shadow, squish on click). Reveals: fade up with stagger + draw (squiggle).
- Quirks: handwritten margin notes, squiggled H1 word, ticket-stub "how a job runs" cards, gingham reviews band, "Built with care in Sydney, NSW" sign-off.
- Signature: a Colorbond gutter run as the section divider, with a downpipe at the end; a raindrop runs down it when it scrolls into view.

## Sources cited on the site
NSW Government licensing (general building, kitchen/bathroom/laundry, licence check, contracts), icare HBCF, NSW asbestos safety, SafeWork NSW (heights, SWMS), NSW Planning exempt shade structures and decks, BlueScope COLORBOND Ultra, SteelSelect marine guidance. Standards referenced by name only: AS/NZS 3500.3, AS 2050, AS 3740.
