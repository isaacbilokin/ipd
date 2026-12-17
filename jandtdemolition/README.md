# jandtdemolition.com respin

New static lead-gen site for **jandtdemolition.com** (Portland, OR interior demolition), branded **Rose City Teardown**.

## Why a new site and not a Wayback restore
- The domain is unregistered (Verisign RDAP 404 on 2026-12-17).
- Wayback has only a handful of homepage captures (Nov 2024 to Jan 2025). It was the site of a real, separate business, J&T Demolition LLC, with its own phone, Oregon CCB license number and named customer reviews. Republishing that would impersonate a real company and reuse their reviews, so the content was not restored. Only the niche (Portland demolition) and service mix carry over.
- The brand is deliberately not "J&T" so it isn't confused with that LLC.

## Layout
- `business.json` holds every business fact (phone, email, lead email, CCB license, hours, areas). Edit it, then rebuild.
- `content.py` holds page copy (7 services, FAQs, cited sources).
- `build.py` renders everything into `site/`: `python3 build.py`
- `site/` is the deploy folder (13 pages + sitemap, robots, _headers, _redirects).

## TODO before launch
1. `business.json`: real phone (currently the fictional 503-555-0123), `lead_email` (FormSubmit recipient), `email`, GA4 ID.
2. `ccb_license`: Oregon requires a CCB number on contractor advertising. Add it, or keep the site lead-gen only and route leads to a licensed partner.
3. `insured`: add a "Bonded and insured" badge only if true.
4. Real job photos (placeholders in the home hero, each service page, about page).
5. Real owner/crew story on the about page; real reviews once collected.
6. Rebuild, then send a test lead. FormSubmit emails an "Activate" link on the first submission.

## Deploy (Cloudflare Pages)
```
npx wrangler login
npx wrangler pages deploy ./site --project-name=jandtdemolition
```
Then Pages > project > Custom domains > add `jandtdemolition.com` (apex as primary) and `www`.

## Design recipe
Palette "Diner counter": bg #FFF8EC, alt #E3F1EF, ink #1E1E24, primary cherry #B8282B, accent teal #17605C, pop butter #F3C969.
Fonts: Alfa Slab One + Work Sans, Caveat for notes. Hero: arch window with sticker. Images: arch frames. Shape: soft. Dividers: straight edges with dot and gingham bands. Buttons: press. Reveals: fade-up and draw. Quirks: footer sign-off, ticket-stub steps, dog-eared form corner. Signature: spray-painted demo "X" marks beside headings, plus a caution-tape band above the footer.

## Sources cited on the site
- City of Portland deconstruction requirements: https://www.portland.gov/bps/garbage-recycling/decon/deconstruction-requirements
- Oregon DEQ asbestos for homeowners: https://www.oregon.gov/deq/Hazards-and-Cleanup/Pages/Asbestos-for-Homeowners.aspx
- EPA RRP (lead): https://www.epa.gov/lead/renovation-repair-and-painting-program
