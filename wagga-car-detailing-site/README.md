# Wagga Wagga Car Detailing & Ceramic Coating: website

A static site for https://waggacardetailing.com.au. It has 23 pages: home, a services index plus 8 service pages, a service-areas index plus 8 suburb pages, About, Contact, Privacy, Terms and a 404 page. It is ready for Cloudflare Pages.

The page URLs match the current site (`/services/...`, `/areas/...`), so existing rankings carry over. `/privacy-policy` redirects to `/privacy` with a 301.

## 1. Deploy

```bash
npx wrangler login
npx wrangler pages deploy ./wagga-car-detailing-site --project-name=wagga-car-detailing
```

The first deploy creates the project. To connect the domain, go to **Pages → wagga-car-detailing → Custom domains** and add `waggacardetailing.com.au` as the primary domain. Then add `www.waggacardetailing.com.au`, or set up a Cloudflare Bulk Redirect from www to the apex.

The domain currently points at Hostinger. Switch it only once the new site has been checked on its `*.pages.dev` URL.

## 2. Lead form (FormSubmit)

Every form posts to `https://formsubmit.co/ajax/hello@waggacardetailing.com.au`.

1. **Activate it before launch.** The first submission sends an "Activate" email to hello@waggacardetailing.com.au. Leads are only delivered after you click that link. Send a test lead from the live site and confirm it arrives.
2. No CC or BCC address is configured. If you add one later with a hidden `_cc` input, note that FormSubmit has no true BCC, so the recipient will see the CC address.
3. Optional hardening: after activation, FormSubmit emails you a hashed form URL. Swap `hello@waggacardetailing.com.au` in each form's `action` for that hash so the address isn't visible to scrapers.

## 3. Google Analytics

Every page's `<head>` contains the placeholder `G-XXXXXXXXXX`. Replace it with the real GA4 measurement ID: either edit `GA4` in `../wagga-car-detailing-build/content.py` and rebuild, or find and replace across the site.

The site sends these events: `generate_lead`, `click_to_call`, `click_email` and `view_service_page`.

## 4. Remaining TODOs (search the HTML for `TODO`)

- **Reviews:** every reviews block is a placeholder. Paste in 3 genuine Google or Facebook reviews, each with name, star rating, exact wording and source. Never write or edit reviews.
- **Photos:** add real job photos as WebP, under 400 KB for the hero and under 200 KB for others, with descriptive file names such as `ceramic-coating-wagga-wagga.webp`. The images on the old site were left out on purpose. They are AI-generated and show a branded workshop, which suggests premises the business doesn't have.
- **About page:** add the owner's real story: name, start date, training, the products used, and a photo.
- **Footer:** add the ABN if wanted, and regular hours if the business keeps set hours (currently shown as "By appointment").
- **Terms:** confirm the cancellation and deposit policy.
- **Old blog:** the old site had `/blog` ("Car care guides"). Add a 301 in `_redirects` for each old post URL.
- **Suburb pages:** copy is deliberately conservative. Have the owner read each `/areas/*` page and add genuine local detail, such as jobs done in that suburb.
- **Address:** the site shows `70 Coleman Street, Turvey Park NSW 2650` with "Mobile service. Visits by prior arrangement only.", copied from the old site. Make sure it matches the Google Business Profile exactly, character for character.

## 5. Editing

The pages are generated from `../wagga-car-detailing-build/`:

```bash
python3 ../wagga-car-detailing-build/build.py ./wagga-car-detailing-site
python3 ../wagga-car-detailing-build/check.py ./wagga-car-detailing-site
```

- `content.py` holds all copy, business details, services and suburbs.
- `build.py` holds the templates, and also writes `sitemap.xml` and `robots.txt`.
- `check.py` verifies the following and lists every remaining TODO:
  - title and meta lengths
  - one H1 per page
  - canonical, OG and Twitter tags
  - JSON-LD validity
  - the header `tel:` link and the mobile CTA bar
  - internal links
  - no em dashes and no leftover placeholders

`assets/*` is cached for a year (`_headers`). After changing CSS or JS, rename the file (e.g. `styles.v2.css`) and update the reference.

## 6. Post-launch checklist

- [ ] Send a test lead end to end, after FormSubmit activation
- [ ] Google Search Console: verify the domain and submit `https://waggacardetailing.com.au/sitemap.xml`
- [ ] URL Inspection → Request indexing for `/` and the top service pages
- [ ] Link the site from the Google Business Profile, with name, address and phone matching exactly
- [ ] Rich Results Test on `/` and `/services/ceramic-coating`
- [ ] PageSpeed Insights (target 90+ on mobile)
- [ ] Replace the review placeholders and add real job photos
