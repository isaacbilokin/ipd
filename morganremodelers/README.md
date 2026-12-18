# morganremodelers.com rebuild

High-effort static site for **Morgan Remodelers** (Morgan Way Solutions LLC), a remodeling contractor in west Phoenix serving the West Valley.

## Source data (checked 2026-12-18)
- Legal name: Morgan Way Solutions LLC, AZ LLC formed 2023-05-22, member/manager **Erik Pastor Morgan** (Arizona Corporation Commission data via bizprofile.net).
- Address: 4435 N 84th Ave, Phoenix, AZ 85037 (ACC principal address, same pin as the Google listing).
- Phone: (602) 733-8374 (designingidea.com, Manta).
- AZ ROC license **#345413, CR-61 Carpentry, Remodeling & Repairs**, active, expires 2027-06-30 (per designingidea.com; verify on azroc.gov).
- Services named in listings: kitchen and bath remodeling, home additions, concrete, flooring, siding. "16+ years of experience" comes from the business's own directory description.
- Rating: 4.9 stars from 35 Google reviews (per topphx.com, undated). Two review snippets were visible: "The entire process of working with Morgan Way was great! I first spoke with Eric..." and "Miguel did a great job...".
- The old morganremodelers.com did not respond, and the Wayback Machine is blocked from this sandbox, so nothing was restored from the old site. Google Maps, Facebook and Nextdoor could not be read either.

## Layout
- `business.json`: every business fact (phone, address, ROC, rating, lead email, GA4 ID, areas). Edit, then rebuild.
- `content.py`: 7 services, FAQs, permit-checker rules, review snippets, 3 blog posts with sources, area blurbs.
- `build.py`: renders into `site/`: `python3 build.py`
- `static/`: CSS, JS and og.png, copied into `site/assets/`.
- `site/`: the deploy folder. 19 pages + 404, sitemap, robots, llms.txt, _headers, _redirects.

## Pages
Home, 7 service pages (kitchen, bathroom, flooring, concrete/patios, additions & conversions, siding & exterior, whole-home), service areas, about, FAQ, contact, guides index + 3 guides (checking an AZ contractor license, Phoenix remodel permits, pouring concrete in heat), privacy, terms, 404.

## TODO before launch
1. `lead_email` in business.json: inbox for estimate requests (FormSubmit sends an "Activate" link on the first submission).
2. `ga4_id`: real GA4 ID, or remove the tag.
3. Confirm the 4.9 / 35 review numbers on the live Google profile and swap the two snippets for full reviews (with the customers' OK).
4. Confirm ROC scope: CR-61 is a remodel/repair class. Check that additions and flat concrete work fit it, or drop those service pages.
5. Confirm "16+ years" and add Erik's own story, photo and a quote in his words (TODO comments on home and about).
6. Real job photos. Hero and before/after are SVG illustrations.
7. Hours (none were found) and whether to show the street address (it's on the Google listing, so it's shown now; set `show_street` to false to hide it).

## Deploy (Cloudflare Pages)
```
npx wrangler pages deploy ./site --project-name=morganremodelers
```
Then add `morganremodelers.com` and `www` as custom domains. Don't change DNS without the owner's go-ahead.

## Design recipe
Palette "Sonoran blueprint": bg #F6EFE4, alt #EDE4D3, ink #1E2A2F, terracotta #B5482A, slate #2E5361, sun #E7A43A, sage #6E8B6B, blueprint #E6EEF2.
Fonts: Fraunces + Manrope, Caveat for notes. Hero: kitchen elevation that draws itself in on a blueprint grid, then colors in, with an ROC sticker and a taped pencil note. Signature: scrolling tape-measure band with service labels, dimension-line underlines under headings, drag before/after bathroom slider, City of Phoenix permit checker. Buttons: lift and press. Quirks: tilted owner card with tape, dog-eared form corner, footer sign-off "Measured twice. Built the Morgan way."

## Sources cited on the site
- AZ ROC Before You Hire: https://azroc.gov/before-hire
- AZ ROC Recovery Fund: https://azroc.gov/recovery-fund
- A.R.S. 32-1132: https://www.azleg.gov/ars/32/01132.htm
- City of Phoenix residential permits: https://phoenix.gov/pdd/development/permits/residential/general-information
- City of Phoenix additions & remodels: https://www.phoenix.gov/pdd/development/permits/residential/residential-additions-remodels
- NRMCA CIP 12 Hot Weather Concreting: https://www.nrmca.org/wp-content/uploads/2021/01/12pr.pdf
- ACI 305R-20: https://www.concrete.org/publications/internationalconcreteabstractsportal/m/details/id/51728285
