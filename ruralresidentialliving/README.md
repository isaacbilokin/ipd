# ruralresidentialliving.com.au

Static home and acreage blog. 22 pages: home, 14 guides, guides index, 3 calculators, yearly calendar, glossary, about, privacy, 404.

## Old site
The domain held the "Guide to Rural Residential Living" (HCCREMS, about 2011) and was later injected with spam text.
web.archive.org was blocked where this was built, so nothing was restored. The old section names came from backlink data, and all copy is new.
The about page says the site is independent of HCCREMS. Keep that: people arrive from old links expecting a government guide.

## Edit and rebuild
- `content.py`: all guides, sources, glossary, calendar
- `mapart.py`: the property map. Guide pictures are crops of it.
- `src/`: CSS, JS, fonts, generated images
- `python3 build.py` rebuilds `site/`. `sh images.sh` also redraws images (needs Playwright and Pillow).
- Change `UPDATED` in content.py only after re-checking the sources.

## Deploy (Cloudflare Pages)
`npx wrangler pages deploy ./site --project-name=ruralresidentialliving`
Then add ruralresidentialliving.com.au as the custom domain, and www redirecting to it. Submit sitemap.xml in Search Console.

## Redirects
`_redirects` sends the old sections (weeds, fencing, neighbours, bushfires, saving_energy, legal_issues, pests, introduction, printer_friendly) to the closest new guide. The one that matters most is the poisonous plants PDF, linked from ABC News.

## Not included
Contact address, analytics, author names, ads. If you add analytics or a form, update /privacy and the CSP in `_headers`.
