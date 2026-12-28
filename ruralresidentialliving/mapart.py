# The property map. One drawing: labelled on the homepage, cropped for each guide.
import random, math
C=dict(ink='#17272B',grass='#A9BF7C',grass2='#9DB56F',paddock='#C3C98A',dry='#D3CB91',bush='#5E7F54',bush2='#4C6C48',bush3='#7A9763',
 water='#3F7F9A',water2='#6CA5B8',road='#8C8B84',gravel='#DCCFB0',roof='#B9C4C6',roof2='#9FADB0',roof3='#D3DADA',earth='#A98A5F',white='#FBFCF8',yellow='#F4BE1A',red='#B5432A',timber='#7A5C3E')
FEAT={ # key: (label, label x, y, target x, y, crop cx, cy)
 'bush':("Bushfire prep",330,46,330,96,330,120),'bushfence':("Wildlife fencing",640,46,640,140,640,140),
 'dam':("Dam rules",160,352,215,290,235,250),'garden':("Poisonous plants",418,248,428,290,425,320),
 'solar':("Power bills",575,222,575,300,580,335),'tank':("Tank size",765,262,745,318,740,335),
 'tap':("Drinking tank water",611,452,640,398,640,390),'woodpile':("Snakes",902,328,902,276,890,240),
 'sharedfence':("Who pays for a fence",1080,366,1092,330,1085,290),'coop':("Fox-proof coop",452,545,452,505,455,480),
 'septic':("Septic care",800,560,790,505,770,490),'fireweed':("Fireweed",1000,470,985,515,985,540),
 'stock':("How many animals",222,452,222,500,225,530),'gate':("Before you buy",626,596,502,630,480,600)}
def draw():
    r=random.Random(7); o=[]
    a=o.append
    a(f'<rect width="1200" height="700" fill="{C["grass2"]}"/>')
    # neighbours
    a(f'<path d="M1092 0H1200V700H1092z" fill="{C["dry"]}"/><path d="M0 0H92V700H0z" fill="{C["dry"]}"/>')
    for x in (1112,1134,1156,1178,12,34,56,78): a(f'<path d="M{x} 150V640" stroke="#C2BA7E" stroke-width="5"/>')
    # paddocks
    a(f'<path d="M92 160L1092 140V642H92z" fill="{C["grass"]}"/>')
    a(f'<path d="M92 400H366V642H92z" fill="{C["paddock"]}"/><path d="M890 400H1092V642H890z" fill="{C["paddock"]}"/><path d="M92 160L366 155V400H92z" fill="#B4C582"/>')
    # mown stripes in house yard
    for i in range(9):
        x=378+i*58; a(f'<path d="M{x} 160h29V640h-29z" fill="#B3C886" opacity=".55"/>')
    # grass ticks
    for _ in range(170):
        x,y=r.uniform(100,1085),r.uniform(175,632)
        a(f'<path d="M{x:.0f} {y:.0f}l3-7 2 7" fill="none" stroke="#7F9A57" stroke-width="1.4"/>')
    # creek and dam
    a(f'<path d="M150 0C170 60 120 110 175 160S225 190 232 205" fill="none" stroke="{C["water2"]}" stroke-width="11" stroke-linecap="round"/>')
    a(f'<path d="M150 236C168 190 245 182 296 208S338 290 290 312 190 322 162 300 138 266 150 236z" fill="{C["earth"]}"/>')
    a(f'<path d="M162 240C180 202 244 196 286 218S322 282 282 299 196 308 172 291 152 262 162 240z" fill="{C["water"]}"/>')
    a(f'<path d="M186 246C202 222 246 218 270 234S290 272 266 281 210 286 196 276 178 260 186 246z" fill="{C["water2"]}" opacity=".7"/><path d="M212 250h26M230 262h30" stroke="#fff" stroke-width="2.5" stroke-linecap="round" opacity=".8"/>')
    for x,y in((160,214),(170,204),(182,197),(302,216),(312,226),(150,300)): a(f'<path d="M{x} {y+8}v-13m-4 13l-2-10m10 10l2-10" stroke="{C["bush2"]}" stroke-width="2.4"/>')
    # road + drive
    a(f'<path d="M0 654H1200V700H0z" fill="{C["road"]}"/><path d="M0 677H1200" stroke="#F4F1E4" stroke-width="3" stroke-dasharray="26 20"/>')
    a(f'<path d="M498 660C498 590 548 560 600 520S700 440 690 380 780 290 880 262" fill="none" stroke="#B9A985" stroke-width="32"/><path d="M498 660C498 590 548 560 600 520S700 440 690 380 780 290 880 262" fill="none" stroke="{C["gravel"]}" stroke-width="27"/>')
    # fences
    def fence(pts,col=C['timber'],step=30):
        d='M'+'L'.join(f'{x} {y}' for x,y in pts); a(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.2"/>')
        for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
            n=max(1,int(math.hypot(x2-x1,y2-y1)//step))
            for i in range(n+1): a(f'<circle cx="{x1+(x2-x1)*i/n:.0f}" cy="{y1+(y2-y1)*i/n:.0f}" r="3.4" fill="{C["ink"]}"/>')
    # house
    a('<g>'
      f'<path d="M486 300h190v104H486z" fill="{C["ink"]}" opacity=".18" transform="translate(7 8)"/>'
      f'<path d="M480 292h200v112H480z" fill="#CDB48C"/><path d="M480 292h200v112H480z" fill="none" stroke="{C["timber"]}" stroke-width="2"/>'
      f'<path d="M492 304h176l-46 44h-84z" fill="{C["roof3"]}"/><path d="M492 392h176l-46-44h-84z" fill="{C["roof2"]}"/><path d="M492 304v88l46-44z" fill="{C["roof"]}"/><path d="M668 304v88l-46-44z" fill="#AAB6B8"/>'
      f'<path d="M538 348h84" stroke="{C["white"]}" stroke-width="3"/>')
    for i in range(4): a(f'<path d="M{540+i*21} 309h18v28h-18z" fill="#22485E" stroke="#8FB3C4" stroke-width="1.4"/><path d="M{549+i*21} 309v28M{540+i*21} 323h18" stroke="#8FB3C4" stroke-width=".8"/>')
    a('</g>')
    # tap
    a(f'<path d="M632 412v-10h14v10M639 402v-6M633 396h12" fill="none" stroke="{C["water"]}" stroke-width="4" stroke-linecap="round"/><circle cx="632" cy="420" r="3.5" fill="{C["water"]}"/>')
    # tank
    a(f'<circle cx="750" cy="340" r="34" fill="{C["ink"]}" opacity=".18"/><circle cx="744" cy="334" r="34" fill="#5F8776" stroke="{C["ink"]}" stroke-width="2"/><circle cx="744" cy="334" r="25" fill="none" stroke="#83A795" stroke-width="2"/><circle cx="744" cy="334" r="15" fill="none" stroke="#83A795" stroke-width="2"/><circle cx="744" cy="334" r="6" fill="{C["ink"]}"/><path d="M680 334h30" stroke="{C["white"]}" stroke-width="4"/>')
    # garden
    a(f'<path d="M388 288h76v70h-76z" fill="#8A6B47"/>')
    for i in range(3):
        for j in range(5):
            col=r.choice(['#C94F7C','#F2F2EA','#C94F7C','#8E5BA6']); x=398+j*14; y=299+i*23
            a(f'<circle cx="{x}" cy="{y}" r="8" fill="{C["bush"]}"/><circle cx="{x+r.uniform(-2,2):.1f}" cy="{y+r.uniform(-2,2):.1f}" r="3.6" fill="{col}"/>')
    # shed + woodpile
    a(f'<path d="M846 180h150v66H846z" fill="{C["ink"]}" opacity=".18" transform="translate(6 7)"/><path d="M846 180h150v33H846z" fill="#A9584A"/><path d="M846 213h150v33H846z" fill="#8E463A"/>')
    for i in range(1,10): a(f'<path d="M{846+i*15} 180v66" stroke="#7B3A30" stroke-width="1" opacity=".6"/>')
    for i in range(6):
        a(f'<path d="M{884+i*8} 258v24" stroke="{C["timber"]}" stroke-width="6.5" stroke-linecap="round"/><circle cx="{884+i*8}" cy="256" r="3" fill="#D9BE93"/>')
    a('<path d="M938 286c8-9 14 6 22-2s12 7 20 0" fill="none" stroke="#5C4526" stroke-width="4.5" stroke-linecap="round"/><circle cx="981" cy="283" r="3.4" fill="#5C4526"/>')
    # coop
    a(f'<path d="M410 448h94v58h-94z" fill="#C9A877"/><path d="M410 448h94v58h-94z" fill="none" stroke="{C["ink"]}" stroke-width="2.4"/>')
    for i in range(1,9): a(f'<path d="M{410+i*10.4:.0f} 448v58" stroke="{C["white"]}" stroke-width=".9" opacity=".75"/>')
    for i in range(1,6): a(f'<path d="M410 {448+i*9.7:.0f}h94" stroke="{C["white"]}" stroke-width=".9" opacity=".75"/>')
    a(f'<path d="M412 450h32v54h-32z" fill="{C["red"]}"/><path d="M428 450v54" stroke="#8E3320" stroke-width="2"/>')
    for x,y,c in((458,466,'#fff'),(474,488,'#7A4A2A'),(490,470,'#fff'),(462,494,'#2B2B2B')): a(f'<ellipse cx="{x}" cy="{y}" rx="6.5" ry="4.6" fill="{c}"/><circle cx="{x+6}" cy="{y-2}" r="2.6" fill="{C["red"]}"/>')
    # septic
    a(f'<rect x="712" y="452" width="40" height="26" rx="4" fill="#B8B7AE" stroke="{C["ink"]}" stroke-width="2"/><circle cx="723" cy="465" r="5" fill="#8C8B84"/><circle cx="741" cy="465" r="5" fill="#8C8B84"/>')
    for i in range(3): a(f'<path d="M752 465C770 465 768 {480+i*18} 786 {480+i*18}H868" fill="none" stroke="#6E9148" stroke-width="8" stroke-linecap="round" opacity=".85"/><path d="M786 {480+i*18}H868" stroke="#fff" stroke-width="1.6" stroke-dasharray="3 7"/>')
    # stock
    for x,y,f,c in((150,520,1,'#3A2A22'),(205,585,-1,'#8A4B2C'),(300,545,1,'#3A2A22')):
        a(f'<g transform="translate({x} {y}) scale({f} 1)"><ellipse cx="3" cy="4" rx="25" ry="12" fill="{C["ink"]}" opacity=".18"/><rect x="-23" y="-11" width="44" height="22" rx="10" fill="{c}"/><ellipse cx="28" cy="0" rx="9" ry="6.5" fill="{c}"/><path d="M-4 -11h13v22H-4z" fill="#fff" opacity=".85"/><path d="M24-6l-3-6M24 6l-3 6" stroke="{c}" stroke-width="3.4"/></g>')
    for x,y in((255,498),(280,512),(262,524),(120,590),(142,604),(328,604)): a(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="7.5" fill="#F6F4EA"/><ellipse cx="{x+11}" cy="{y}" rx="4.6" ry="3.4" fill="#3B3A36"/>')
    a(f'<rect x="318" y="418" width="36" height="14" rx="3" fill="{C["water2"]}" stroke="{C["ink"]}" stroke-width="2"/>')
    # fireweed
    for _ in range(95):
        t=r.random(); x=905+r.random()*172; y=500+(r.random()**.7)*130
        a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#7E9A4C"/><circle cx="{x:.0f}" cy="{y-1:.0f}" r="{r.uniform(2.6,4):.1f}" fill="{C["yellow"]}"/>')
    # trees
    def tree(x,y,s,pal=(C['bush'],C['bush2'],C['bush3'])):
        c=r.choice(pal); a(f'<circle cx="{x+s*.14:.0f}" cy="{y+s*.18:.0f}" r="{s:.0f}" fill="{C["ink"]}" opacity=".2"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{s:.0f}" fill="{c}"/>')
        for k in range(4):
            t=r.uniform(0,6.28); a(f'<circle cx="{x+math.cos(t)*s*.45:.0f}" cy="{y+math.sin(t)*s*.45:.0f}" r="{s*.34:.0f}" fill="#fff" opacity=".10"/>')
    for _ in range(105):
        x=r.uniform(-10,1210); y=r.uniform(-10,104)
        if abs(x-150)<26: continue
        tree(x,y,r.uniform(17,31))
    for x,y,s in((388,400,20),(815,185,24),(790,215,17),(1050,185,26),(1035,225,18),(340,180,22),(110,190,18),(560,190,18),(600,186,15),(870,610,20),(350,618,18),(650,600,24),(690,618,17),(1066,430,16),(108,425,17)): tree(x,y,s)
    # fences on top
    fence([(92,642),(92,160),(1092,140)]); fence([(1092,140),(1092,642)]); fence([(92,642),(474,642)]); fence([(524,642),(1092,642)])
    fence([(366,155),(366,642)]); fence([(92,400),(366,400)]); fence([(890,642),(890,400),(1092,400)])
    # kangaroo at the top fence
    a(f'<g fill="#8A6A4A" transform="translate(690 158)"><ellipse rx="13" ry="7"/><circle cx="14" cy="-4" r="4.6"/><path d="M-12 1c-10 1-16 6-22 5" fill="none" stroke="#8A6A4A" stroke-width="4" stroke-linecap="round"/><path d="M16-8l1-6M13-8l-2-6" stroke="#8A6A4A" stroke-width="2.4"/></g>')
    # gate, sign, mailbox
    a(f'<path d="M474 642l42-24" stroke="{C["white"]}" stroke-width="6"/><path d="M474 642l42-24" stroke="{C["ink"]}" stroke-width="1.6"/><circle cx="474" cy="642" r="6" fill="{C["ink"]}"/><circle cx="524" cy="642" r="6" fill="{C["ink"]}"/>')
    a(f'<path d="M420 616v26M448 616v26" stroke="{C["ink"]}" stroke-width="3"/><rect x="411" y="596" width="46" height="26" fill="{C["white"]}" stroke="{C["ink"]}" stroke-width="2"/><path d="M417 604h34M417 612h24" stroke="{C["red"]}" stroke-width="3.4"/>')
    # neighbour house
    a(f'<path d="M1130 230h70v92h-70z" fill="{C["ink"]}" opacity=".18" transform="translate(-5 7)"/><path d="M1130 230h70v92h-70z" fill="#B7805F"/><path d="M1130 230l35 46-35 46z" fill="#A06C4E"/><path d="M1165 276h35" stroke="#fff" stroke-width="2"/>')
    return ''.join(o)
def labels(guides):
    o=[]
    for g in guides:
        l,x,y,tx,ty,_,_=FEAT[g['feat']]; w=len(l)*8.9+26
        o.append(f'<a href="/guides/{g["slug"]}" class="pin"><title>{g["title"].replace("&","&amp;")}</title><path class="lead" d="M{x} {y}L{tx} {ty}"/><circle class="dot" cx="{tx}" cy="{ty}" r="6"/><rect x="{x-w/2:.0f}" y="{y-17}" width="{w:.0f}" height="34" rx="5"/><text x="{x}" y="{y+6}" text-anchor="middle">{l}</text></a>')
    return ''.join(o)
