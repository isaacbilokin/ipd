import os, re, sys, json, glob
from html.parser import HTMLParser
ROOT = sys.argv[1]
files = sorted(glob.glob(ROOT + "/**/*.html", recursive=True))
def exists(href):
    p = href.split("#")[0].split("?")[0]
    if p in ("", "/"): return os.path.exists(ROOT + "/index.html")
    if p.startswith("/assets/"): return os.path.exists(ROOT + p)
    return os.path.exists(ROOT + p + ".html")
titles, descs, problems, todos = {}, {}, [], []
class T(HTMLParser):
    def __init__(s): super().__init__(); s.inmain=False; s.skip=0; s.words=0
    def handle_starttag(s,t,a):
        if t=="main": s.inmain=True
        if t in("script","style","form"): s.skip+=1
    def handle_endtag(s,t):
        if t=="main": s.inmain=False
        if t in("script","style","form"): s.skip-=1
    def handle_data(s,d):
        if s.inmain and not s.skip: s.words+=len(d.split())
for f in files:
    rel = f[len(ROOT):]
    h = open(f).read()
    def bad(m): problems.append(f"{rel}: {m}")
    t = re.search(r"<title>(.*?)</title>", h).group(1).replace("&amp;","&")
    d = re.search(r'<meta name="description" content="(.*?)"', h).group(1).replace("&amp;","&")
    if len(t) >= 60: bad(f"title {len(t)} chars: {t}")
    if not 140 <= len(d) <= 160: bad(f"meta desc {len(d)} chars")
    if t in titles: bad(f"duplicate title with {titles[t]}")
    if d in descs: bad(f"duplicate desc with {descs[d]}")
    titles[t] = rel; descs[d] = rel
    if len(re.findall(r"<h1[ >]", h)) != 1: bad("h1 count != 1")
    for tag in ['rel="canonical"', 'og:title', 'og:image', 'og:locale', 'twitter:card', 'id="mobile-cta"', 'lang="en-AU"']:
        if tag not in h: bad("missing " + tag)
    hdr = h.split('<header class="site-header">')[1].split("</header>")[0]
    if 'href="tel:+61259408128"' not in hdr: bad("no tel in header")
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try: json.loads(m)
        except Exception as e: bad("bad JSON-LD " + str(e))
    for href in re.findall(r'href="(/[^"]*)"', h):
        if not exists(href): bad("broken link " + href)
    text = re.sub(r"<[^>]+>", " ", h)
    if "—" in h: bad("em dash")
    if "–" in text: bad("en dash")
    if "{{" in h: bad("unreplaced placeholder")
    for m in re.findall(r"<!-- (TODO[^>]*?)-->", h): todos.append(f"{rel}: {m.strip()[:90]}")
    p = T(); p.feed(h)
    print(f"{rel:45s} words(main, excl forms)={p.words:5d}  title={len(t)} desc={len(d)}")
print("\nPROBLEMS:" if problems else "\nNo problems found.")
for x in problems: print(" -", x)
print("\nUnique TODOs:")
for x in sorted(set(re.sub(r"^.*?: ", "", y) for y in todos)): print(" -", x)
