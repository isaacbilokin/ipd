import os,shutil,json,html,re,datetime
from content import *; import mapart
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/site'; D='https://ruralresidentialliving.com.au'; NAME='Rural Residential Living'
by={g['slug']:g for g in G}; T=dict(TOPICS); e=html.escape
os.makedirs(OUT,exist_ok=True)
for p in os.listdir(OUT): 
    q=f'{OUT}/{p}'; shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
for p in('guides','assets/css','assets/js','assets/fonts','assets/img/guides'): os.makedirs(f'{OUT}/{p}')
for f in('overpass','sourceserif4'): shutil.copy(f'{HERE}/src/fonts/{f}.woff2',f'{OUT}/assets/fonts/')
shutil.copy(HERE+'/src/styles.css',OUT+'/assets/css/styles.css'); shutil.copy(HERE+'/src/main.js',OUT+'/assets/js/main.js')
if os.path.isdir(HERE+'/src/img'): shutil.copytree(HERE+'/src/img',OUT+'/assets/img',dirs_exist_ok=True)
LOGO='<svg viewBox="0 0 40 40" width="38" height="38" aria-hidden="true"><path d="M20 1.5 38.5 20 20 38.5 1.5 20z" fill="#F4BE1A" stroke="#17272B" stroke-width="2.4" stroke-linejoin="round"/><path d="M11 21l9-8 9 8M14 19.5V27h12v-7.5" fill="none" stroke="#17272B" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/></svg>'
open(OUT+'/assets/img/favicon.svg','w').write(LOGO.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '))
NAV=[('/guides','Guides'),('/calculators','Calculators'),('/calendar','Calendar'),('/glossary','Glossary'),('/about','About')]
def date(s): d=datetime.date.fromisoformat(s); return f'{d.day} {d:%B %Y}'
def page(path,title,meta,body,ld=(),og='og.jpg',typ='website',index=True):
    url=D+path; graph=[{"@type":"WebSite","@id":D+"/#site","name":NAME,"url":D+"/","inLanguage":"en-AU"},*ld]
    nav=''.join(f'<a href="{h}"{" aria-current=page" if path==h or path.startswith(h+"/") else ""}>{t}</a>' for h,t in NAV)
    h=f'''<!DOCTYPE html>
<html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(meta)}">
{f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(meta)}"><meta property="og:url" content="{url}"><meta property="og:type" content="{typ}"><meta property="og:locale" content="en_AU"><meta property="og:site_name" content="{NAME}"><meta property="og:image" content="{D}/assets/img/{og}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml"><link rel="preload" href="/assets/fonts/overpass.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/css/styles.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)}</script></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="logo" href="/">{LOGO}<span>Rural Residential Living</span></a><nav aria-label="Main">{nav}</nav></div></header>
<main id="main">{body}</main>
<footer><div class="wrap"><div><p class="fname">{NAME}</p><p>Independent guides for people living on a few acres in Australia. General information, not legal, veterinary or medical advice. Rules change, so check with your council or the agency linked in each guide.</p></div>
<nav aria-label="Footer"><a href="/guides">All guides</a><a href="/calculators">Calculators</a><a href="/calendar">Yearly calendar</a><a href="/glossary">Glossary</a><a href="/about">About this site</a><a href="/privacy">Privacy</a></nav>
<p class="em"><strong>Emergency</strong> <a href="tel:000">000</a><br><strong>Poisons</strong> <a href="tel:131126">13 11 26</a><br><strong>NSW fire information</strong> <a href="tel:1800679737">1800 679 737</a></p></div></footer>
<script src="/assets/js/main.js" defer></script></body></html>'''
    f=OUT+('/index.html' if path=='/' else path+'.html'); open(f,'w').write(h)
def crumbs(*items):
    li=[{"@type":"ListItem","position":i+1,"name":n,**({"item":D+u} if u else {})} for i,(n,u) in enumerate(items)]
    return '<nav class="crumbs" aria-label="Breadcrumb">'+' <span aria-hidden="true">/</span> '.join(f'<a href="{u}">{e(n)}</a>' if u else f'<span aria-current="page">{e(n)}</span>' for n,u in items)+'</nav>',{"@type":"BreadcrumbList","itemListElement":li}
def num(i,l,v,u,step=1,mn=0,mx=''): return f'<label for="{i}">{l}<span class="in"><input id="{i}" type="number" inputmode="decimal" value="{v}" min="{mn}" max="{mx}" step="{step}"><i>{u}</i></span></label>'
MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
CALC={
'tank':'''<form class="calc" data-calc="tank"><h3>Tank size calculator</h3><div class="fields">'''+num('t-roof','Roof area that drains to the tank',300,'m²')+num('t-people','People in the house',3,'people',1,1)+num('t-use','Water each person uses',130,'L a day',5)+num('t-size','Tank size to test',45000,'L',1000)+num('t-eff','Share of rain that reaches the tank',85,'%',1,1,100)+'''<label for="t-town">Rainfall pattern<select id="t-town"><option value="61.9,60.4,63.9,34.2,40,44.1,39.6,39,34.7,49.4,76,72.5">Scone NSW, 616 mm</option><option value="62.3,85.6,66.3,58.5,27.9,65.8,23.9,29.5,37.8,45,76.7,72.4">Singleton NSW, 652 mm</option><option value="84,82.4,53.7,52.6,62.5,65.3,88.2,93.6,79,78.2,76,78.8">Orange NSW, 894 mm</option><option value="33,32.2,36,41.4,54.8,61,56.4,58.6,54.1,52.4,37.4,33.1">Bendigo Vic, 550 mm</option></select></label></div>
<details><summary>Use your own monthly rainfall</summary><div class="months">'''+''.join(f'<label for="t-m{i}">{m}<input id="t-m{i}" type="number" min="0" step="0.1" inputmode="decimal"></label>' for i,m in enumerate(MON))+'''</div></details><div class="out" aria-live="polite"></div><div class="chart" aria-hidden="true"></div><noscript><p>The calculator needs JavaScript. By hand: roof area in m² × yearly rainfall in mm × 0.85 = litres caught in a year. People × litres a day × 365 = litres used.</p></noscript></form>''',
'power':'''<form class="calc" data-calc="power"><h3>Appliance running cost</h3><div class="fields"><label for="p-pre">Start from<select id="p-pre"><option value="100,24,365">Something that never turns off, 100 W</option><option value="2400,4,120">Plug-in heater, 2,400 W</option><option value="1100,1.5,365">Pressure pump, 1,100 W</option><option value="1000,6,180">Pool pump, 1,000 W</option><option value="2000,1,100">Clothes dryer, 2,000 W</option></select></label>'''+num('p-w','Power it draws',100,'W')+num('p-h','Hours a day',24,'hours',.25,0,24)+num('p-d','Days a year',365,'days',1,0,366)+num('p-c','Your electricity price',35,'c per kWh',.01)+'''</div><div class="out" aria-live="polite"></div><p class="note">The starting figures are examples. Use the number on the appliance's label, or better, one you've measured.</p><noscript><p>The calculator needs JavaScript. By hand: watts ÷ 1000 × hours a day × days a year × price per kWh.</p></noscript></form>''',
'stock':'''<form class="calc" data-calc="stock"><h3>Stocking calculator</h3><div class="fields">'''+num('s-ha','Grazing land, not counting house and yards',2,'hectares',.1)+num('s-cap','What your land carries',5,'DSE a hectare',.5)+num('s-wether','Wethers or dry ewes or does',0,'head')+num('s-ewe','Ewes or does with one young',3,'head')+num('s-weaner','Weaner cattle',0,'head')+num('s-cow','Cows',0,'head')+'''</div><div class="out" aria-live="polite"></div><p class="note">Five DSE a hectare is only a starting number so the sum works. Get the real figure for your district and season from Local Land Services. One acre is 0.4 hectares.</p><noscript><p>The calculator needs JavaScript. By hand: hectares × DSE a hectare gives your limit. Add up each animal × its DSE and compare.</p></noscript></form>'''}
CNAME={'tank':('Tank size','How much your roof catches, how much you use, and whether a tank gets you through a dry spell.'),'power':('Appliance running cost','What anything with a plug costs in a year at your own price.'),'stock':('Stocking','Whether the animals you want fit the grass you have.')}
def item(g,h='h3'): return f'<li><a href="/guides/{g["slug"]}"><img src="/assets/img/guides/{g["slug"]}.webp" alt="" width="960" height="480" loading="lazy"><span><{h}>{e(g["title"])}</{h}><p>{e(g["dek"])}</p></span></a></li>'
art=mapart.draw()
def mapsvg(lbl=True,vb='0 0 1200 700'): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" class="map" role="{"group" if lbl else "img"}" aria-label="Map of a small rural property. Each label opens a guide.">{"<g aria-hidden=true>".replace("=true","=%strue%s"%(chr(34),chr(34)))}{art}</g>{mapart.labels(G) if lbl else ""}</svg>'
# guides
for g in G:
    body=g['body'].replace('{{CALC}}',CALC.get(g.get('calc'),''))
    heads=[]
    def anchor(m):
        t=re.sub('<[^>]+>','',m[1]); i=re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-'); heads.append((i,t)); return f'<h2 id="{i}">{m[1]}</h2>'
    body=re.sub(r'<h2>(.*?)</h2>',anchor,body).replace('<table>','<div class="tw" tabindex="0" role="region" aria-label="Table"><table>').replace('</table>','</table></div>')
    c,cl=crumbs(('Home','/'),('Guides','/guides'),(g['name'],None))
    src=''.join(f'<li><a href="{(S[s] if isinstance(s,str) else s)[1]}" rel="noopener">{e((S[s] if isinstance(s,str) else s)[0])}</a></li>' for s in g['src'])
    b=f'''<article class="wrap art"><header>{c}<h1>{e(g['title'])}</h1><p class="dek">{e(g['dek'])}</p><p class="by">{e(g['scope'])}. Checked <time datetime="{UPDATED}">{date(UPDATED)}</time></p></header>
<img class="crop" src="/assets/img/guides/{g['slug']}.webp" alt="" width="960" height="480" fetchpriority="high">
<aside class="toc"><nav aria-label="On this page"><p>On this page</p><ol>{''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in heads)}</ol></nav></aside>
<div class="prose"><div class="answer"><p class="lbl">The short answer</p><p>{e(g['answer'])}</p></div>{body}
<section class="src"><h2 id="sources">Where this comes from</h2><ul>{src}</ul><p class="note">All sources read in December 2026. If one has changed since, trust the source.</p></section></div></article>
<section class="band"><div class="wrap"><h2>Read next</h2><ul class="list three">{''.join(item(by[r]) for r in g['rel'])}</ul></div></section>'''
    page('/guides/'+g['slug'],g['seo'],g['meta'],b,[{"@type":"Article","headline":g['title'],"description":g['meta'],"image":f"{D}/assets/img/guides/{g['slug']}.jpg","datePublished":UPDATED,"dateModified":UPDATED,"inLanguage":"en-AU","mainEntityOfPage":f"{D}/guides/{g['slug']}","author":{"@type":"Organization","name":NAME,"url":D+"/about"},"publisher":{"@type":"Organization","name":NAME,"url":D+"/"}},cl],f"guides/{g['slug']}.jpg",'article')
# calendar
def month(i,h='h2'):
    m,n,j=CAL[i]; return f'<{h}>{m}</{h}><p class="sn">{n}</p><ul class="check">'+''.join(f'<li><a href="/guides/{s}">{e(t)}</a></li>' for t,s in j)+'</ul>'
months=''.join(f'<section class="month" id="{CAL[i][0].lower()}">{month(i)}</section>' for i in range(12))
topics=''.join(f'<section class="topic" id="{k}"><h2>{t}</h2><ul class="list">{"".join(item(g) for g in G if g["topic"]==k)}</ul></section>' for k,t in TOPICS)
home=f'''<section class="hero"><div class="wrap"><h1>Got a few acres? Here's how to look after them.</h1><p>Water, waste, fences, weeds, fire and animals, explained for people who didn't grow up on a farm. Pick something on the map to start.</p></div>
<div class="mapwrap">{mapsvg()}</div></section>
<section class="wrap now"><div><h2>Jobs for this month</h2><p>A small acreage has a rhythm. These are timed for south-eastern Australia.</p><p><a class="btn" href="/calendar">See the whole year</a></p></div><div class="card">{''.join(f'<div data-month="{i}"{"" if i==11 else " hidden"}>{month(i,"h3")}</div>' for i in range(12))}</div></section>
<section class="band"><div class="wrap"><h2>Do the sums first</h2><ul class="calcs">{''.join(f'<li><a href="/calculators#{k}"><h3>{n}</h3><p>{d}</p></a></li>' for k,(n,d) in CNAME.items())}</ul></div></section>
<div class="wrap"><h2 class="big">All the guides</h2>{topics}</div>'''
page('/','Rural Residential Living: guides for small acreage',"Plain guides for living on a few acres in Australia: tank water, septic, fences, weeds, bushfire, animals and power, with calculators and a yearly job list.",home)
c,cl=crumbs(('Home','/'),('Guides',None))
page('/guides','All guides for acreage living | Rural Residential Living',"Every guide on the site, by topic: buying, tank water and septic, power bills, fences and neighbours, weeds, bushfire and animals on a small acreage.",f'<div class="wrap pg"><header>{c}<h1>All guides</h1><p class="jump">{"".join(f"<a href=#{k}>{t}</a>" for k,t in TOPICS)}</p></header>{topics}</div>',[cl])
c,cl=crumbs(('Home','/'),('Calculators',None))
page('/calculators','Acreage calculators: tank size, power, stocking',"Three free calculators for acreage homes: rainwater tank size by month, appliance running costs, and how many sheep or cattle your land can carry.",f'<div class="wrap pg narrow"><header>{c}<h1>Calculators</h1><p class="dek">Rough sums that will stop you buying the wrong size of something. Nothing you type leaves your browser.</p></header>'+''.join(f'<section id="{g["calc"]}">{CALC[g["calc"]]}<p>How it works and what it leaves out: <a href="/guides/{g["slug"]}">{e(g["title"])}</a></p></section>' for g in G if g.get('calc'))+'</div>',[cl])
c,cl=crumbs(('Home','/'),('Calendar',None))
page('/calendar','A year of jobs on a small acreage: monthly calendar',"A month-by-month job list for a small acreage in south-eastern Australia: gutters, fire prep, weeds, fences, septic, tanks and animals. Prints on paper.",f'<div class="wrap pg"><header>{c}<h1>A year of jobs on a small acreage</h1><p class="dek">Four jobs a month. Timed for south-eastern Australia, so shift it to suit your district. It prints neatly if you want it on the shed wall.</p></header><div class="year">{months}</div></div>',[cl])
c,cl=crumbs(('Home','/'),('Glossary',None))
gl=''.join(f'<div id="{re.sub("[^a-z0-9]+","-",t.lower()).strip("-")}"><dt>{e(t)}</dt><dd>{e(d)}{f" <a href=/guides/{s}>{by[s]["name"]} guide</a>" if s else ""}</dd></div>' for t,d,s in GLOSSARY)
page('/glossary','Rural property glossary: terms in plain English',"Plain meanings for the words you meet when you live on acreage in Australia: APZ, AWTS, DSE, PIC, harvestable right, dwelling entitlement and more.",f'<div class="wrap pg narrow"><header>{c}<h1>Glossary</h1><p class="dek">The words councils, agents and fencers assume you already know.</p></header><dl class="gl">{gl}</dl></div>',[cl])
c,cl=crumbs(('Home','/'),('About',None))
page('/about','About this site | Rural Residential Living',"Who this site is for, how the guides are put together, and how it relates to the older Guide to Rural Residential Living that used this address.",f'''<div class="wrap pg narrow prose"><header>{c}<h1>About this site</h1></header>
<p>Rural Residential Living is for people on anything from half a hectare up to a small farm, especially those who have moved from town and are finding out what came with the house.</p>
<h2>How the guides are made</h2><p>Each guide is put together from published advice by governments, councils, fire services, health services and wildlife groups. The sources are listed at the bottom of each one so you can check them. Where we couldn't find a reliable figure, we say so and leave it out.</p>
<p>Many of the rules are for New South Wales. Each guide says at the top how far it applies. If you live somewhere else, the practical advice mostly carries over, but the law doesn't.</p>
<h2>The earlier guide at this address</h2><p>This address used to hold the Guide to Rural Residential Living, published around 2011 by HCCREMS, a regional environmental program. That guide is no longer here. This is a new, independent site covering similar ground. <strong>It isn't run by, or connected with, HCCREMS or any council or government agency,</strong> and all the text is new.</p>
<p>If you followed an old link to a fact sheet, we've sent you to the closest guide we have. For the original documents, try the agency that wrote them.</p>
<h2>What this site isn't</h2><p>It's general information. For a snake bite, a sick animal, a contract or a fire, talk to the people whose job it is.</p></div>''',[cl])
page('/privacy','Privacy | Rural Residential Living',"What this site collects about visitors, which is very little: no accounts, no forms that send data, no advertising and no tracking cookies.",'''<div class="wrap pg narrow prose"><h1>Privacy</h1><p>This site has no accounts, no contact forms, no advertising and no analytics. It doesn't set cookies.</p><p>The calculators run in your browser. What you type into them isn't sent or saved anywhere.</p><p>Like any website, the company that hosts it may keep short-term technical logs, such as IP addresses, for security and to keep the site running.</p><p>Links to other sites are covered by those sites' own policies.</p><p>Last updated 27 December 2026.</p></div>''')
page('/404','Page not found | Rural Residential Living',"That page isn't here.",'''<div class="wrap pg narrow prose"><h1>That gate doesn't lead anywhere</h1><p>The page you wanted isn't here. It may have been part of the older guide at this address.</p><p><a class="btn" href="/guides">See all guides</a></p></div>''',index=False)
urls=['/','/guides','/calculators','/calendar','/glossary','/about','/privacy']+['/guides/'+g['slug'] for g in G]
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{D}{u}</loc><lastmod>{UPDATED}</lastmod></url>' for u in urls)+'</urlset>')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {D}/sitemap.xml\n')
open(OUT+'/_redirects','w').write('''# Sections of the old guide, sent to the closest new page. Specific rules first.
/introduction/glossary.html /glossary 301
/introduction/* /about 301
/weeds/* /guides/poisonous-garden-plants 301
/saving_energy/* /guides/cut-power-bill-acreage 301
/fencing/resource_downloads/DEC* /guides/dividing-fences-nsw 301
/fencing/* /guides/wildlife-friendly-fencing 301
/neighbours/* /guides/dividing-fences-nsw 301
/bushfires/* /guides/bushfire-prep-acreage 301
/legal_issues/* /guides/buying-rural-property-checklist 301
/pests/* /guides 301
/printer_friendly/printer16.pdf /guides/wildlife-friendly-fencing 301
/printer_friendly/* /guides 301
''')
open(OUT+'/_headers','w').write('''/*
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()
  Content-Security-Policy: default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; form-action 'self'; frame-ancestors 'self'

/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/assets/img/*
  Cache-Control: public, max-age=604800
''')
open(HERE+'/src/map.svg','w').write(mapsvg(False))
