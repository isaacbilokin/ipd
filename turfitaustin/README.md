# turfitaustin.com respin

High-effort static rebuild for **TURFit**, an artificial turf installer in Austin / Travis County / Central Texas, built from the business's current Google Business Profile (checked 2026-12-18).

## Source data (from the Google profile)
- Name: TURFit · Phone: (512) 522-0663 · Open 24 hours, 7 days
- Service area: Central Texas and Travis County (no street address shown, so none is published)
- Description: locally owned, native Texans; patchy yards and muddy dog runs; fast response, honest pricing, quick installs; water-saving turf
- 5.0 stars from 8 Google reviews (Cassie B., Michael H., Joseph A., Chris L., Kenzie C., Caigon C., Forrest S., Jordan C.). Reviews are shown as **summaries**, not quotes. Swap in exact wording with the customers' OK.
- The old turfitaustin.com did not load (DNS/connection failure from two networks) and no Wayback content was pulled, so nothing was restored from the old site.

## Layout
- `business.json` holds every business fact (phone, hours, areas, rating, GBP links, lead email, GA4 ID). Edit it, then rebuild.
- `content.py` holds the copy: 5 services, home FAQs, 8 review summaries, 3 blog posts with cited sources.
- `build.py` renders into `site/`: `python3 build.py`
- `site/` is the deploy folder: 17 pages + 404, sitemap, robots, llms.txt, _headers, _redirects.

## Pages
Home, 5 service pages (artificial grass, pet turf & dog runs, problem yards, putting greens, play areas & patio turf), service areas, reviews, about, FAQ, contact, blog index + 3 posts (Texas HOA law, Austin watering rules, pet turf care), privacy, terms, 404.

## TODO before launch
1. `business.json` > `lead_email`: the inbox for quote requests (FormSubmit). FormSubmit emails an "Activate" link on the first submission.
2. `ga4_id`: real GA4 measurement ID, or remove the tag.
3. Confirm the service list. Putting greens and play areas / patio turf were added as typical turf services; the GBP only names yards and dog runs. Delete from `SERVICES` in `content.py` if TURFit doesn't do them.
4. Confirm the service-area town list in `business.json`.
5. Real job photos. The hero and before/after slider are SVG illustrations. GBP has photos; get originals from the owner.
6. Owner name / story on the about page (TODO comment in `build.py`).
7. Rebuild and send a test lead.

## Deploy (Cloudflare Pages)
```
npx wrangler pages deploy ./site --project-name=turfitaustin
```
Then add `turfitaustin.com` and `www` as custom domains. Don't change DNS without the owner's go-ahead.

## Design recipe
Palette "Hill Country Sunday": bg #FBF7EE, alt sage #EAF1E3, ink #17251B, turf #2F7D3B, deep #1F5A2A, sun #E8743B, butter #F4B860.
Fonts: Bricolage Grotesque + DM Sans, Caveat for notes. Hero: arched backyard illustration (live oak, fence, wagging dog) with sticker and review card. Signature: grass-blade edge on green bands, scrolling ticker, drag before/after slider, lawn-water calculator. Buttons: lift and press. Reveals: fade-up, highlighter draw on the headline. Quirks: tilted review cards, dog-eared form corner, footer sign-off "Made in Texas, watered never."

## Sources cited on the site
- Texas Property Code § 202.007: https://texas.public.law/statutes/tex._prop._code_section_202.007
- Austin Water drought response: https://www.austintexas.gov/water/austin-water-drought-response
- Austin Water watering day: https://www.austintexas.gov/department/find-your-watering-day
