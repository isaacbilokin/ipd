"""Page copy for devonjetwashing.com. UK English. No em dashes in copy.

Facts about the business itself (phone, hours, reviews, people) live in business.json.
This file only holds service copy, FAQs and cited sources.
"""

SOURCES = {
    "rhs": ("RHS: Algae, lichens, liverworts and mosses on hard surfaces",
            "https://www.rhs.org.uk/biodiversity/algae-lichens-liverworts-moss-hard-surfaces"),
    "he": ("Historic England: Control of biological growth on masonry",
           "https://historicengland.org.uk/whats-new/research/back-issues/control-of-biological-growth-on-masonry"),
    "gov": ("GOV.UK: Pollution prevention for businesses",
            "https://www.gov.uk/guidance/pollution-prevention-for-businesses"),
    "met": ("Met Office: Exeter Airport long-term averages (1991 to 2020)",
            "https://www.metoffice.gov.uk/research/climate/maps-and-data/location-specific-long-term-averages/gcj8ds2f5"),
}

# Short inline citation helper used in templates: [[rhs]] becomes a linked source.

SERVICES = [
    {
        "slug": "driveway-cleaning",
        "name": "Driveway cleaning",
        "kw": "Driveway cleaning in Exeter",
        "card": "Tarmac, concrete, resin and imprinted drives. Oil marks treated, weeds lifted, edges and gullies flushed clean.",
        "icon": "drive",
        "lead": ("Driveway cleaning in Exeter and across East Devon, done with the right pressure for the surface "
                 "rather than one setting for everything. We clean tarmac, brushed and imprinted concrete, and "
                 "resin-bound drives, pull the weeds and moss out of the joints and edges, and rinse the silt "
                 "away from your drains so it doesn't end up blocking them. You get a fixed quote from photos or "
                 "a quick visit before anything starts."),
        "who": "Homeowners getting a house ready to sell, landlords between tenants, and anyone whose drive has gone green, black or slippery over a wet Devon winter.",
        "included": [
            "Pre-sweep of loose grit, leaves and debris so the clean starts on the surface, not the mess",
            "Moss and weeds hand-raked or scraped out of joints, edges and along the kerb line",
            "Flat-surface rotary cleaner on the main area for an even finish with no stripes",
            "Lance work on steps, corners and around manhole covers where the rotary can't reach",
            "Oil and tyre-mark pre-treatment where you ask for it (some old stains fade rather than vanish)",
            "Final rinse that pushes silt to where it can be swept and bagged, not into the road gully",
        ],
        "signs": [
            "A green or black film that turns slippery after rain, especially on the shady side of the house",
            "Weeds and moss growing along the edges and around the drain cover",
            "Oil drips under where the car usually sits",
            "Imprinted concrete that has gone dull and grey where the colour used to be",
            "Resin-bound stones that look clogged and dark rather than open and bright",
        ],
        "process": [
            ("Photos and a fixed quote", "Send a few photos or we pop round. We tell you the price and roughly how long it will take before you agree to anything."),
            ("Prep and protect", "We move pots, cover nearby air bricks and low vents, check drain covers and agree where cars will be parked."),
            ("Clean", "Rotary cleaner on the open areas, lance on the awkward bits, pressure set for the surface in front of us."),
            ("Rinse and tidy", "Silt swept up and bagged, edges re-checked, and a walk round with you before we pack up."),
        ],
        "options_title": "Driveway surfaces we clean, and how they differ",
        "options": [
            ("Tarmac", "Medium pressure with a rotary head. Tarmac softens on hot days, so in summer we prefer mornings. Loose aggregate on older tarmac is swept back rather than blasted out."),
            ("Brushed concrete", "Takes a firm clean well. Rust and oil marks get a pre-treatment first, because pressure alone just spreads them."),
            ("Imprinted concrete", "Cleaned then, if you want it, resealed. The sealer is what brings the colour back; we'll tell you honestly if yours has worn through."),
            ("Resin-bound", "Low pressure only. High pressure can loosen the stones from the resin. We use a gentle wash and a treatment for the algae that lives in the pores."),
            ("Gravel", "We don't jet wash loose gravel. We can rake, weed and treat it, or suggest a top-up."),
        ],
        "pricing": [
            "Size of the drive and how much of it is open (rotary-friendly) versus edges, steps and corners",
            "Surface type, since resin-bound and imprinted concrete need slower, gentler work",
            "How much moss, weed and staining there is, and whether oil marks need treating",
            "Whether you want re-sanding (block paving) or resealing (imprinted concrete) afterwards",
            "Access for the van and a water supply. We'll tell you up front if we need to bring water.",
        ],
        "local": ("Exeter gets roughly 829 mm of rain in an average year (Met Office, Exeter Airport, 1991 to 2020) "
                  "[[met]], and the RHS notes that algae and moss build up most after wet winters in damp, shady "
                  "spots [[rhs]]. That is why north-facing drives in places like Pennsylvania, Pinhoe and Exwick "
                  "go green years before a sunny drive across the road. In coastal towns such as Exmouth and "
                  "Dawlish we also see salt and sand blown up onto drives, which we rinse off before treating."),
        "faqs": [
            ("Will jet washing damage my driveway?",
             "Not if the pressure suits the surface. Tarmac and brushed concrete take a firm clean. Resin-bound and older, crumbling surfaces get a low-pressure wash instead, and we'll tell you before we start if your drive isn't in a state to be pressure washed."),
            ("Can you get oil stains out?",
             "Fresh oil usually lifts well with a pre-treatment. Old stains that have soaked in for years often fade a lot rather than disappear. We'll show you a test patch rather than promise a miracle."),
            ("Do I need to be home?",
             "Not for the whole job. We need access to an outside tap or we bring water, and the cars need to be off the drive. Most people pop out and come back to a clean drive."),
            ("How long until the green comes back?",
             "It depends on shade and drainage. The RHS points out that pressure washing on its own is a temporary fix, so we offer a follow-up treatment that slows regrowth, and tips like cutting back overhanging shrubs."),
        ],
        "related": ["block-paving-cleaning", "patio-cleaning", "render-cleaning"],
    },
    {
        "slug": "patio-cleaning",
        "name": "Patio cleaning",
        "kw": "Patio cleaning in Exeter",
        "card": "Indian sandstone, porcelain, slate and concrete slabs. Black spot lichen treated, joints cleared, slabs left safe to walk on.",
        "icon": "patio",
        "lead": ("Patio cleaning in Exeter and East Devon for sandstone, limestone, porcelain, slate and concrete "
                 "slabs. We match the method to the stone: porcelain takes a firm clean, natural sandstone needs "
                 "a gentler hand, and those black dots that won't shift (usually lichen) need a treatment and "
                 "time, not more pressure. The aim is a patio that's clean, safe underfoot and not damaged in the process."),
        "who": "Anyone whose patio has gone slippery, green or spotty, and people getting a garden ready for summer, a party or a sale.",
        "included": [
            "Furniture and pots moved and put back where they were",
            "Weeds and moss raked out of joints before washing",
            "Rotary surface clean at a pressure that suits the stone",
            "Black spot lichen pre-treated where you want it gone (results build over the following weeks)",
            "Joints checked, and a re-pointing recommendation if the mortar is failing",
            "Silt and debris swept, bagged and taken away",
        ],
        "signs": [
            "Slabs that are slippery after rain, especially near the back door or steps",
            "Small black or grey dots that don't move when you scrub them",
            "Green film in the shade of a fence, hedge or north wall",
            "Weeds in every joint and mortar that crumbles when you touch it",
            "Sandstone that has darkened unevenly from its original colour",
        ],
        "process": [
            ("Identify the stone", "Natural sandstone, limestone, porcelain and concrete all behave differently. We check before choosing a method."),
            ("Clear and treat", "Joints raked, furniture moved, and any lichen treatment applied first so it can work."),
            ("Clean", "Rotary head for even results, low-pressure rinse on soft stone, lance only where it's safe."),
            ("Check the joints", "We tell you which joints need re-pointing and leave it swept and clear."),
        ],
        "options_title": "Patio stone types and how we treat them",
        "options": [
            ("Indian sandstone", "Soft-ish and porous. Medium-low pressure with a rotary head. Black spot lichen is common and needs a treatment, not a blast. Acid cleaners can stain it, so we don't use them."),
            ("Porcelain", "Dense and non-porous. Cleans up very well. Most of the dirt is in the joints, so that is where we spend the time."),
            ("Limestone", "Sensitive to acids and can etch. Gentle wash and pH-neutral products only."),
            ("Slate", "Takes a clean well, but riven slate can flake at the edges with high pressure. We go lighter on the edges."),
            ("Concrete slabs", "Robust. A firm clean usually brings them back to nearly new."),
        ],
        "pricing": [
            "Patio size and how many steps, walls and edges there are",
            "Stone type (soft natural stone takes longer to do safely)",
            "Whether you want black spot lichen treated",
            "How much weeding and joint-clearing is needed",
            "Re-pointing, if the joints need it (quoted separately so you can choose)",
        ],
        "local": ("Devon gardens are often sloped, shaded by hedges and boundary banks, and damp for much of the "
                  "year. The RHS links algae and moss to damp, shady spots with poor air flow, and notes that "
                  "they can make paths and steps slippery [[rhs]]. Patios tucked behind houses in older parts "
                  "of Exeter, like St Leonards and Heavitree, and terraced gardens in Teignmouth and Dawlish "
                  "tend to stay wet longest, which is where we see the worst slip risk."),
        "faqs": [
            ("What are the black spots on my patio?",
             "Most of the time it's lichen. It bonds tightly to the stone, so pressure alone won't remove it without damaging the surface. A lichen treatment breaks it down over a few weeks, and rain finishes the job."),
            ("Will jet washing wash out my patio joints?",
             "Sound mortar won't wash out. Mortar that's already cracked or crumbly can, which is why we check the joints first and tell you before we start."),
            ("Can you clean Indian sandstone without damaging it?",
             "Yes, with lower pressure, a rotary head held at the right height and no acid. Sandstone that has been blasted with a lance up close is what ends up looking etched and patchy."),
            ("How often should a patio be cleaned?",
             "For most Devon gardens, once a year in spring keeps it safe and tidy. Shady, damp patios may need a light maintenance wash in autumn too."),
        ],
        "related": ["driveway-cleaning", "decking-cleaning", "block-paving-cleaning"],
    },
    {
        "slug": "block-paving-cleaning",
        "name": "Block paving cleaning and re-sanding",
        "kw": "Block paving cleaning in Exeter",
        "card": "Deep clean, weeds out, fresh kiln-dried sand brushed into every joint, and an optional sealer to keep it that way.",
        "icon": "blocks",
        "lead": ("Block paving cleaning in Exeter and East Devon is really three jobs: getting the dirt, moss and "
                 "weeds out; putting the jointing sand back in; and, if you want it, sealing so it stays tidy for "
                 "longer. Skip the re-sanding and the blocks can start to move, and the weeds come straight back. "
                 "We do all three, and quote each part separately so you can choose."),
        "who": "Owners of block-paved drives and paths, especially on new-build estates where the paving is now ten or more years old.",
        "included": [
            "Weeds and moss scraped out of the joints",
            "Rotary clean of the whole area, lance on edges and steps",
            "Old, dirty sand flushed from the joints and swept up",
            "Kiln-dried jointing sand brushed in once the surface is dry",
            "Optional sealer applied on a dry day, which helps lock the sand and resist stains",
            "All waste swept, bagged and removed",
        ],
        "signs": [
            "Weeds and moss in almost every joint",
            "Blocks that rock or have dipped where cars turn",
            "Joints that look empty or are full of black silt",
            "Colour faded to a flat grey",
            "Ants and weeds coming back within weeks of a DIY wash",
        ],
        "process": [
            ("Clean", "Weeds out, rotary clean, and the old sand flushed out of the joints."),
            ("Dry", "Kiln-dried sand only works on a dry surface, so we wait. In damp weather that can mean coming back the next day."),
            ("Re-sand", "Fresh kiln-dried sand brushed in diagonally until the joints are full, then the surplus swept off."),
            ("Seal (optional)", "A sealer goes on once the sand has settled. Cars stay off it until it has cured, and we tell you how long."),
        ],
        "options_title": "Clean only, re-sand, or seal: what you get",
        "options": [
            ("Clean only", "Looks great on the day. Joints are left open, so weeds and moss come back quickest. Fine as a refresh between full treatments."),
            ("Clean and re-sand", "The one most people choose. Joints are full again, the blocks are better locked together, and weeds have less room to grow."),
            ("Clean, re-sand and seal", "Longest lasting. The sealer helps hold the sand, slows weed growth and makes oil spills easier to deal with. Needs dry weather to apply."),
        ],
        "pricing": [
            "Area in square metres, plus edges and steps",
            "Whether you want re-sanding, sealing, or both",
            "Weather: re-sanding and sealing need dry days, which sometimes means two visits",
            "Any loose or sunken blocks that should be lifted and re-laid first (quoted separately)",
        ],
        "local": ("Estates around Exeter such as Cranbrook, Pinhoe and parts of Alphington have a lot of block-paved "
                  "drives laid at the same time, so they tend to need re-sanding at the same time too. Devon's damp "
                  "weather is the main obstacle: kiln-dried sand must go into dry joints, and with Exeter "
                  "averaging around 829 mm of rain a year [[met]], we plan re-sanding around the forecast rather "
                  "than squeezing it into a wet afternoon."),
        "faqs": [
            ("Why does block paving need re-sanding after cleaning?",
             "Pressure washing flushes out dirty sand along with the moss and weeds. The sand is what keeps the blocks tight against each other, so it has to go back in once the surface is dry."),
            ("Is sealing block paving worth it?",
             "It helps the sand stay put, slows down weeds and makes spills easier to clean. It isn't permanent and will need redoing every few years. If you're on a budget, clean and re-sand is the part that matters most."),
            ("Can I park on it straight away?",
             "After clean and re-sand, yes, carefully. After sealing, you'll need to keep cars off until it has cured. We'll give you the time for the product we use and the weather on the day."),
            ("What if some blocks have sunk?",
             "We'll point them out. Lifting and re-laying sunken blocks is a separate job, and it's best done before re-sanding and sealing."),
        ],
        "related": ["driveway-cleaning", "patio-cleaning", "holiday-let-and-commercial-cleaning"],
    },
    {
        "slug": "decking-cleaning",
        "name": "Decking cleaning",
        "kw": "Decking cleaning in Exeter",
        "card": "Softwood, hardwood and composite decks cleaned along the grain, de-greened and made safe underfoot again.",
        "icon": "deck",
        "lead": ("Decking cleaning in Exeter and East Devon, done gently and along the grain so the boards come up "
                 "clean without going furry. Timber decks get a low-pressure wash and a wood-safe cleaner for the "
                 "green; composite decks get a wash suited to the board maker's advice. The goal is a deck that "
                 "isn't slippery, ready for oil or stain if you want to protect it."),
        "who": "Anyone with a green, slippery or grey deck, holiday-let owners before the season, and people planning to re-oil or stain.",
        "included": [
            "Furniture and planters moved off and put back",
            "Gaps between boards cleared of debris so water can drain",
            "Wood-safe cleaner for algae and green growth",
            "Low-pressure wash along the grain, with a wide fan or rotary head",
            "Rinse of steps, rails and the area beneath where it's reachable",
            "Advice on oiling or staining once the timber has dried",
        ],
        "signs": [
            "Boards that are slippery even in light rain",
            "A green or black film, often worst under trees and near the house",
            "Timber that has gone silver-grey and dry looking",
            "Debris packed between the boards so water sits on top",
        ],
        "process": [
            ("Check the boards", "Softwood, hardwood or composite. Any rotten or loose boards are pointed out before we start."),
            ("Treat", "A wood-safe cleaner goes on to loosen algae and grime."),
            ("Wash", "Low pressure, along the grain, never close-up with a pencil jet."),
            ("Dry and advise", "We leave it to dry and tell you when it's ready for oil or stain."),
        ],
        "options_title": "Deck types and how we clean them",
        "options": [
            ("Softwood (treated pine)", "The softest. Too much pressure raises the grain and leaves it furry. Low pressure and a cleaner do most of the work."),
            ("Hardwood", "Denser, so it handles a slightly firmer clean. Often worth oiling afterwards to bring the colour back."),
            ("Composite", "We follow the board maker's cleaning guidance. Usually a gentle wash and brush; high pressure can void some warranties."),
        ],
        "pricing": [
            "Deck size, plus steps, rails and balustrades",
            "How much green growth and staining there is",
            "Whether you want us to oil or stain it afterwards (on a later dry day)",
            "Access: raised decks and decks only reachable through the house take longer",
        ],
        "local": ("The RHS describes decking and steps among the surfaces that turn slippery with algae and moss, "
                  "and suggests chicken wire for grip on wooden surfaces in damp spots [[rhs]]. In Devon, decks "
                  "under trees or facing north rarely dry out between October and April. For holiday lets in "
                  "places like Sidmouth, Budleigh Salterton and Teignmouth, we book deck cleans before the season "
                  "starts so guests arrive to dry, safe boards."),
        "faqs": [
            ("Will pressure washing damage my decking?",
             "It can, if the pressure is too high or the nozzle too close. That's what causes furry, splintered boards. We use low pressure along the grain and let the cleaner do the heavy lifting."),
            ("Should I oil my deck after cleaning?",
             "If it's timber, oiling helps protect it and brings the colour back. It needs to be fully dry first, which in Devon can be a few days. We can come back to do it or leave it to you."),
            ("Can you clean composite decking?",
             "Yes. We follow the manufacturer's cleaning advice, which is usually a gentle wash, so the warranty isn't affected."),
            ("How long does a deck take?",
             "Most domestic decks are done in a morning. Large or raised decks with lots of steps and rails take longer, and we'll tell you when we quote."),
        ],
        "related": ["patio-cleaning", "holiday-let-and-commercial-cleaning", "render-cleaning"],
    },
    {
        "slug": "render-cleaning",
        "name": "Render soft washing",
        "kw": "Render cleaning in Exeter",
        "card": "Low-pressure soft washing for K-Rend, silicone, painted and pebble-dash walls. No blasting, no stripping the finish.",
        "icon": "house",
        "lead": ("Render cleaning in Exeter and across Devon is done by soft washing, not jet washing. A cleaning "
                 "solution is applied at low pressure, left to kill off the algae and staining, then rinsed. "
                 "High pressure on render can strip the finish, force water behind it, or blow out weak patches. "
                 "Soft washing gets the green and black streaks off the walls and leaves the render intact."),
        "who": "Homes with green or black streaks on rendered walls, particularly on north and west faces, and anyone with coloured through-render that has gone patchy.",
        "included": [
            "Survey of the render type and any cracks, hollow spots or failing patches",
            "Plants, windows and doors protected before we start",
            "Cleaning solution applied at low pressure from the ground or safe access",
            "Dwell time so the solution works rather than pressure",
            "Thorough rinse of walls, sills and the ground below",
            "Report of any repairs we spotted while up close",
        ],
        "signs": [
            "Green or black streaks running down from sills and under gutters",
            "A shady wall that has turned patchy green",
            "Orange or rust-coloured patches on coloured render",
            "White render that now looks grey from the road",
        ],
        "process": [
            ("Survey", "We check the render type and look for cracks and hollow spots. Damaged render is reported before we wash."),
            ("Protect", "Plants watered and covered, windows and doors checked, and the drainage plan agreed."),
            ("Apply and dwell", "Soft wash solution applied, left to work, and re-applied on stubborn areas."),
            ("Rinse", "Low-pressure rinse of the wall and everything below it."),
        ],
        "options_title": "Render types and what suits them",
        "options": [
            ("Through-coloured render (K-Rend type)", "Soft wash only. The colour runs through the render, so stripping the surface isn't the risk, but forcing water in is."),
            ("Silicone thin-coat render", "Soft wash. These finishes are designed to shed water and are easily scarred by high pressure."),
            ("Painted render and masonry", "Soft wash, gentle rinse. If the paint is flaking we'll say so: cleaning won't fix it and repainting may be the better spend."),
            ("Pebble-dash and roughcast", "Soft wash. Pressure can knock out the stones on older, weaker finishes."),
            ("Lime render on older and listed homes", "We're very cautious here and may advise against cleaning. Historic England warns that cleaning can damage historic fabric. For listed buildings, check with the council conservation team first."),
        ],
        "pricing": [
            "Wall area and height (single storey, two storey, gable ends)",
            "Access: whether it can be done from the ground with poles or needs access equipment",
            "Render type and how much staining there is",
            "Protection needed for conservatories, plants and neighbouring property",
        ],
        "local": ("Historic England notes that warmer, wetter weather is increasing algal greening on masonry, and "
                  "that high-pressure jets can roughen and damage surfaces [[he]]. That matches what we see in "
                  "Devon: rendered houses facing the prevailing south-westerly weather, from Exeter's newer estates "
                  "to seafront terraces in Exmouth, streak green within a few years. Older Devon cottages are "
                  "sometimes cob or stone with lime render, which needs a much lighter touch or no cleaning at all."),
        "faqs": [
            ("Why not just jet wash render?",
             "High pressure can strip coatings, force water behind the render and blow out weak spots. Soft washing kills the growth with a solution and rinses it off at low pressure, so the render stays intact."),
            ("How long does a soft wash last?",
             "It depends on shade, trees and which way the wall faces. A soft wash also kills the spores rather than just moving them, so it usually lasts longer than a pressure clean."),
            ("Is the cleaning solution safe for my plants?",
             "We water and cover plants before applying anything, and rinse well afterwards. If there's anything delicate up against the wall, tell us and we'll take extra care."),
            ("Can you clean a listed or cob building?",
             "We'll look and give an honest view, which may be to leave it alone. Historic and lime-rendered walls are easily damaged by cleaning, and listed buildings may need consent from the council."),
        ],
        "related": ["roof-moss-removal", "driveway-cleaning", "holiday-let-and-commercial-cleaning"],
    },
    {
        "slug": "roof-moss-removal",
        "name": "Roof moss removal",
        "kw": "Roof moss removal in Exeter",
        "card": "Moss scraped off by hand, gutters cleared, and a treatment to slow it coming back. No high-pressure blasting of tiles.",
        "icon": "roof",
        "lead": ("Roof moss removal in Exeter and East Devon done by hand-scraping and a follow-up treatment, not by "
                 "blasting the tiles with a pressure washer. Jet washing a roof can strip the surface off concrete "
                 "tiles, crack slates and push water under the laps. We remove the moss, clear it out of the "
                 "gutters it would otherwise block, and apply a treatment that slows it coming back."),
        "who": "Homes with thick moss on concrete tiles or slate, blocked gutters full of moss balls, and anyone preparing a house for sale.",
        "included": [
            "Roof checked for broken, slipped or missing tiles before work starts",
            "Moss scraped off by hand, working down the roof",
            "Gutters and downpipes cleared of the moss and debris that falls into them",
            "Moss and algae treatment applied to slow regrowth",
            "Ground below swept and all waste bagged and removed",
            "Photos of anything that needs a roofer's attention",
        ],
        "signs": [
            "Thick cushions of moss on the tiles, especially on the north side",
            "Moss balls in the garden or on the drive after windy weather",
            "Gutters overflowing during heavy rain",
            "Tiles that look lifted where moss has grown underneath the edges",
        ],
        "process": [
            ("Inspect", "We look for damaged tiles and decide on safe access before quoting."),
            ("Scrape", "Moss removed by hand, top to bottom, so tiles aren't scoured."),
            ("Clear gutters", "Everything that falls into the gutters comes out, and the downpipes are checked."),
            ("Treat", "A moss and algae treatment goes on to slow it coming back."),
        ],
        "options_title": "Roof types and what we will and won't do",
        "options": [
            ("Concrete interlocking tiles", "Hand-scrape and treat. High pressure strips the surface and shortens the tiles' life."),
            ("Natural slate", "Hand-scrape gently and treat. Slate can crack underfoot and under pressure, so we're careful about access."),
            ("Clay tiles", "Hand-scrape and treat. Older clay can be brittle, so we report anything fragile."),
            ("Flat roofs and garage roofs", "Moss and debris cleared and the outlets unblocked. We don't pressure wash felt or EPDM."),
        ],
        "pricing": [
            "Roof size and pitch",
            "Access: ladders, roof ladders or scaffold tower",
            "Amount of moss and how many gutters and downpipes",
            "Whether you want a treatment applied",
        ],
        "local": ("Moss needs moisture to grow, as the RHS explains [[rhs]], and Devon's long, damp winters give it "
                  "plenty. North-facing slopes and roofs under trees in Exeter, Crediton and the Exe Valley tend to "
                  "carry the thickest moss. When it falls, it ends up in gutters and downpipes, which is why we "
                  "always clear them as part of the job rather than leaving you with an overflowing gutter in "
                  "the next downpour."),
        "faqs": [
            ("Do you pressure wash roofs?",
             "No. Pressure washing can damage tiles and force water under them. We scrape the moss off by hand and treat the roof instead."),
            ("Is roof moss actually a problem?",
             "Thick moss holds water against the tiles and can lift tile edges. When it washes off it blocks gutters and downpipes, which is often the bigger nuisance."),
            ("Will you fix broken tiles?",
             "We'll photograph and report anything we find. Repairs are a job for a roofer, and we can point you to one."),
            ("How long will the roof stay clear?",
             "A treatment slows regrowth. Shady roofs under trees will always grow moss faster than open, sunny ones."),
        ],
        "related": ["render-cleaning", "driveway-cleaning", "holiday-let-and-commercial-cleaning"],
    },
    {
        "slug": "holiday-let-and-commercial-cleaning",
        "name": "Holiday let and commercial cleaning",
        "kw": "Commercial jet washing in Exeter",
        "card": "Holiday lets, shopfronts, car parks, bin stores and forecourts. Booked around changeovers and opening hours.",
        "icon": "shop",
        "lead": ("Commercial jet washing in Exeter and across East Devon for holiday lets, shops, offices, pubs and "
                 "small car parks. We fit around changeover days and opening hours, keep paths open where people "
                 "need to get through, and handle the washwater properly so dirty water doesn't go into surface "
                 "drains. Regular clean schedules are available so you don't have to remember to book."),
        "who": "Holiday-let owners and managers, landlords, shops and hospitality businesses, and managing agents looking after shared areas.",
        "included": [
            "Paths, patios, terraces and parking areas cleaned",
            "Bin stores washed and de-greased",
            "Chewing gum and staining treated on shopfront paving",
            "Decks and outdoor furniture areas made safe before guests arrive",
            "Work timed around changeovers, opening hours or quiet days",
            "Optional quarterly or seasonal visits on a fixed schedule",
        ],
        "signs": [
            "Slippery paths or steps that guests and customers use",
            "Bin stores that smell and attract pests",
            "Gum, grime and stains on the paving outside your door",
            "Reviews or guest comments about tired-looking outdoor areas",
        ],
        "process": [
            ("Walk the site", "We see the site, agree the areas and note any drains, footfall and access issues."),
            ("Schedule", "Booked around your changeovers or quiet hours, with paths kept usable where needed."),
            ("Clean", "Rotary and lance work, bin store de-greasing, gum treatment."),
            ("Report", "Before and after photos sent over, so owners and managers who aren't on site can see the result."),
        ],
        "options_title": "One-off cleans or a schedule",
        "options": [
            ("One-off clean", "Good for a seasonal refresh, a new tenant or before a sale."),
            ("Seasonal (spring and autumn)", "Our suggestion for most holiday lets: ready before the season, tidied after the leaves fall."),
            ("Quarterly", "For busy commercial frontages, bin stores and shared areas with heavy footfall."),
        ],
        "pricing": [
            "Area and type of surfaces",
            "Time-of-day restrictions (early starts, after-hours work)",
            "Washwater handling: whether it can go to a foul drain or needs collecting",
            "Frequency: scheduled visits are priced per visit and agreed in advance",
        ],
        "local": ("GOV.UK guidance is clear that surface water drains discharge directly to the environment, that "
                  "only clean water should go into them, and lists yard cleaning among activities that produce "
                  "contaminated water [[gov]]. With the Exe estuary, East Devon rivers and bathing beaches all "
                  "downstream, we plan washwater for every commercial site: to a foul drain where there is one, "
                  "or collected and taken away where there isn't."),
        "faqs": [
            ("Can you clean on changeover day?",
             "Yes, that's usually the best time. Tell us your changeover times and we'll work around the cleaners and guests."),
            ("What happens to the dirty water?",
             "Surface water drains go straight to the environment, so dirty washwater shouldn't go into them. We direct it to a foul drain where possible, or collect it and take it away. We'll agree the plan when we see the site."),
            ("Can you send photos if I'm not on site?",
             "Yes. Before and after photos are sent over after every visit."),
            ("Do you offer regular contracts?",
             "We offer scheduled visits (seasonal or quarterly) at an agreed price per visit. No long tie-ins."),
        ],
        "related": ["decking-cleaning", "block-paving-cleaning", "patio-cleaning"],
    },
]

HOME_FAQS = [
    ("How much does jet washing cost in Exeter?",
     "It depends on the size of the area, the surface and how much moss and staining there is. We give a fixed price from photos or a quick visit before we start, so there are no surprises on the day."),
    ("What's the difference between jet washing and soft washing?",
     "Jet washing uses pressure to lift dirt from hard surfaces like drives and patios. Soft washing uses a cleaning solution at low pressure, which is the right method for render, painted walls and roofs where high pressure would do damage."),
    ("Do you bring your own water?",
     "We normally use an outside tap. If there isn't one, or the flow is too low, tell us when you book and we'll bring water."),
    ("Is it safe for pets and plants?",
     "We cover and water plants before using any treatment and rinse well afterwards. Keep pets indoors while we work and until treated surfaces have dried."),
    ("What happens to the dirty water and moss?",
     "Solid waste like moss, weeds and silt is swept up, bagged and taken away. We keep dirty washwater out of road gullies and surface water drains, because they run straight to streams and rivers."),
    ("Which areas do you cover?",
     "Exeter and the surrounding towns, including Topsham, Exmouth, Sidmouth, Budleigh Salterton, Ottery St Mary, Honiton, Cranbrook, Cullompton, Tiverton, Crediton, Dawlish, Teignmouth and Newton Abbot. If you're nearby and not on the list, ask."),
]

PROBLEMS = [
    ("Green algae film", "The slippery green layer on shady drives, paths and decks. It needs moisture to grow and builds up most after wet winters [[rhs]]. A clean removes it; better drainage and more light keep it away."),
    ("Black spot lichen", "Tiny black or grey dots, common on sandstone patios. It bonds to the stone, so we treat it and let it break down over a few weeks instead of blasting it."),
    ("Moss in joints and on roofs", "Holds water, lifts tile edges and blocks gutters when it falls. Hand-scraped from roofs, raked from joints."),
    ("Oil, rust and tyre marks", "Pre-treated before washing. Fresh marks usually lift; old ones fade. We'll show you a test patch first."),
    ("Weeds in block paving", "A sign the jointing sand has gone. Cleaning gets them out; re-sanding stops them coming straight back."),
    ("Green streaks on render", "Algae on rendered walls, worst on north and west faces. Soft washed, never blasted."),
]

SURFACES = [
    ("Drives", "Tarmac, concrete, imprinted concrete and resin-bound.", "driveway-cleaning"),
    ("Patios", "Sandstone, porcelain, limestone, slate and concrete slabs.", "patio-cleaning"),
    ("Block paving", "Cleaned, re-sanded and sealed if you want it.", "block-paving-cleaning"),
    ("Decking", "Softwood, hardwood and composite.", "decking-cleaning"),
    ("Render and walls", "K-Rend, silicone, painted and pebble-dash.", "render-cleaning"),
    ("Roofs and gutters", "Concrete tile, slate and clay. Moss off by hand.", "roof-moss-removal"),
]
