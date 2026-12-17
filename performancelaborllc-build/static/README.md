# Performance Labor LLC: website

A new static site for https://performancelaborllc.com: home, a services index plus 6 service pages, About, Contact (quote form), a Guides index plus 3 articles, Privacy, Terms and a 404 page. 16 pages, ready for Cloudflare Pages.

## Why a new design and not a Wayback restore

The Wayback Machine has 2024 to 2025 captures of the homepage, but the old site was a client-rendered Next.js app. The captured HTML is only a loading spinner, and the JavaScript chunks that held the content were never archived (they return the registrar's `/lander` parking page). The old homepage also loaded a third-party script from `cdn.jsdelivr.net/gh/CodexRob/emailcdn`, which is not carried over. There was nothing to restore, so this is a fresh build around the brand name.

## Deploy

```bash
npx wrangler login
npx wrangler pages deploy ./performancelaborllc-site --project-name=performancelaborllc
```

Then in **Workers & Pages → performancelaborllc → Custom domains** add `performancelaborllc.com` and `www.performancelaborllc.com`.

## Before launch (search content.py for TODO)

- **Phone, city and state:** `TEL`, `TEL_DISPLAY`, `CITY`, `STATE` are blank, and the site hides them until filled.
- **Insurance claim:** the home FAQ says workers have workers' comp and the company carries general liability. Remove it if untrue.
- **Form:** posts to FormSubmit at info@performancelaborllc.com. The first submission sends an activation email there, so the address needs a working mailbox (Cloudflare Email Routing to Gmail works).
- **GA4:** replace `G-XXXXXXXXXX`.
- **About page:** owner name, start date and a photo.

## Editing

Edit `performancelaborllc-build/content.py`, then from the repo root run:

```bash
python3 performancelaborllc-build/build.py performancelaborllc-site
```
