# Content for Wagga Wagga Car Detailing & Ceramic Coating
# Rule: no em dashes, no invented stats/reviews. Cited facts only.

DOMAIN = "https://waggacardetailing.com.au"
BRAND = "Wagga Wagga Car Detailing & Ceramic Coating"
SHORT = "Wagga Car Detailing"
PHONE = "(02) 5940 8128"
TEL = "+61259408128"
EMAIL = "hello@waggacardetailing.com.au"
STREET = "70 Coleman Street"
LOCALITY = "Turvey Park"
POSTCODE = "2650"
STATE = "NSW"
ADDRESS = f"{STREET}, {LOCALITY} {STATE} {POSTCODE}"
ADDRESS_NOTE = "Mobile service. Visits by prior arrangement only."
FACEBOOK = "https://www.facebook.com/profile.php?id=61595440040376"
SAME_AS = [
    FACEBOOK,
    "https://www.hotfrog.com.au/company/AaEcR4gpcwKIx9tJ5_N2DA/wagga-wagga-car-detailing-ceramic-coating/turvey-park/auto-detailing-aesthetics",
    "https://www.brownbook.net/business/55577367/wagga-wagga-car-detailing-ceramic-coating",
    "https://www.provenexpert.com/wagga-wagga-car-detailing-ceramic-coating/",
    "https://www.bark.com/en/au/company/wagga-wagga-car-detailing-amp-ceramic-coating/Lev2aK/",
    "https://www.storeboard.com/waggawaggacardetailingandceramiccoating",
]
GA4 = "G-XXXXXXXXXX"  # TODO: replace with real GA4 measurement ID
FORM_EMAIL = EMAIL
CTA = "Get a Free Quote"

# Cited sources
SRC_BOM = ("Bureau of Meteorology, Climate of Wagga Wagga", "https://www.bom.gov.au/nsw/wagga/climate.shtml")
SRC_RW = ("Riverina Water, Where your water comes from", "https://rwcc.nsw.gov.au/your-water/water-supply/yourwater")
SRC_UV = ("Bureau of Meteorology, UV Index forecasts", "https://www.bom.gov.au/uv/")

def cite(src):
    return f'<a href="{src[1]}" rel="noopener" target="_blank">{src[0]}</a>'

BOM_FACT = f"The Bureau of Meteorology notes that summer maximum temperatures in Wagga Wagga average between 29°C and 32°C ({cite(SRC_BOM)})."
RW_FACT = f"Wagga Wagga's town water is drawn from both the Murrumbidgee River and groundwater bores ({cite(SRC_RW)}), and any mains water left to dry on paint can leave mineral spots behind."
UV_FACT = f"The Bureau of Meteorology publishes a daily UV Index forecast for Wagga Wagga, and in summer the forecast regularly sits in the very high to extreme range ({cite(SRC_UV)})."

SUBURBS = [
    ("turvey-park", "Turvey Park"),
    ("kooringal", "Kooringal"),
    ("lake-albert", "Lake Albert"),
    ("glenfield-park", "Glenfield Park"),
    ("estella", "Estella"),
    ("boorooma", "Boorooma"),
    ("gobbagombalin", "Gobbagombalin"),
    ("bourkelands", "Bourkelands"),
]

# Shared pillars (each 60 to 100 words, each anchored to a verifiable fact)
PILLARS = [
    ("We come to you, anywhere in Wagga Wagga",
     "This is a mobile service, so the detail happens at your home or workplace rather than a drop-off bay. Before the appointment we confirm parking, shade, access and whether water and power are available on site, so the day runs to plan. Our base is in Turvey Park, which puts every suburb on this site within easy reach. You keep your day; your car gets the attention."),
    ("A written quote before any work begins",
     "We do not publish package prices that ignore your car's condition. Instead we ask about the vehicle, how it is used and what you want fixed, then give you a quote that sets out the scope, the expected result and the cost. If a mark is too deep for polishing or a stain is permanent, we say so before you book. No surprises on the day and no upsell at the kerb."),
    ("Honest results, explained in plain English",
     "Detailing can do a lot, but not everything. Ceramic coating is not scratch-proof and it still needs washing. Paint correction removes defects in the clear coat but cannot fix chips that go through to the primer. We explain what each service can and cannot achieve for your vehicle, so the result you see on the day matches the result you were told to expect."),
]

SERVICES = [
 {
  "slug": "car-detailing-wagga-wagga",
  "name": "Professional Car Detailing",
  "kw": "Professional Car Detailing",
  "card": "Not sure which detail you need? Start here for an overview of every option.",
  "title": "Car Detailing Services in Wagga Wagga | Wagga Car Detailing",
  "meta": "Professional car detailing in Wagga Wagga, done at your home or work. Interior, exterior, paint correction and ceramic coating. Call (02) 5940 8128.",
  "intro": [
    "Professional car detailing in Wagga Wagga is about more than a wash: it is a planned clean, refinement and protection of your vehicle, matched to its condition and the way you use it. Wagga Wagga Car Detailing & Ceramic Coating brings that work to your driveway or workplace anywhere across Wagga and surrounding suburbs.",
    "This page explains each detailing option we offer, how they differ and how to choose. If you already know what you need, jump to the service page. If not, call us and we will help you pick the right scope for your car and your budget.",
  ],
  "included": [
    "An inspection of paint, wheels, glass, trim and interior before anything is quoted",
    "Interior detailing: vacuuming, upholstery and carpet cleaning, hard surfaces, glass",
    "Exterior detailing: safe wash, wheels and tyres, decontamination, glass and trim",
    "Paint refinement: cut and polish or multi-stage paint correction",
    "Paint protection: ceramic coating applied to properly prepared paint",
    "Aftercare advice so the result lasts between visits",
  ],
  "signs": [
    ("The paint looks dull or hazy", "Oxidation and fine scratches scatter light, so the colour looks flat even when the car is clean. Polishing, not washing, is what brings gloss back."),
    ("Water no longer beads on the paint", "When water sheets and clings instead of beading, any wax or sealant has worn off and the clear coat is exposed."),
    ("The cabin smells or feels grimy", "Food, sweat, pets and dust build up in carpets, seat seams and vents where a quick vacuum cannot reach."),
    ("You are selling or trading in", "Presentation affects how buyers and dealers judge a car's condition, so a thorough detail before photos or an inspection helps you show the vehicle at its best."),
    ("You have just bought a new or new-to-you car", "This is the best time to remove any dealer-applied swirls and protect the paint before the first summer."),
  ],
  "process": [
    ("Enquire", "Tell us the vehicle, your suburb and the service you are considering, by phone or the quote form."),
    ("Discuss", "We talk through the condition, your priorities and practical location requirements such as shade, water and power."),
    ("Quote", "You receive a written quote that sets out the scope, expected result and price before you commit."),
    ("Detail", "We arrive at the agreed time and location and complete the agreed work."),
    ("Walk-through", "We show you the result and explain aftercare so the finish lasts."),
  ],
  "options": (["Service", "Best for", "Typical focus"], [
    ["Interior detailing", "Family cars, work utes, pet owners", "Carpets, seats, plastics, glass"],
    ["Exterior detailing", "Regular upkeep and presentation", "Wash, wheels, decontamination, protection"],
    ["Full detail", "A reset inside and out", "Interior and exterior together"],
    ["Cut and polish", "Dull paint with light marks", "Gloss restoration in one polishing stage"],
    ["Paint correction", "Swirls and scratches in the clear coat", "Multi-stage machine polishing"],
    ["Ceramic coating", "Long-term gloss and easier washing", "Prepared paint plus a bonded coating"],
  ]),
  "pricing": [
    "Vehicle size: a small hatch takes less time than a dual-cab ute or seven-seat SUV.",
    "Condition: heavy soiling, pet hair, mould, sap or tar adds time.",
    "Scope: interior only, exterior only or a full detail.",
    "Paint work: the number of polishing stages needed before protection.",
    "Coating choice: the product and how many layers are applied.",
    "Location: whether water, power and shade are available on site.",
  ],
  "local": f"{BOM_FACT} Heat and strong sun are hard on paint, rubber seals and dashboards, so protection matters more here than in milder climates. {RW_FACT} That is why we dry vehicles fully and, where practical, plan exterior work for cooler parts of the day.",
  "faq": [
    ("How do I know which car detailing service I need?", "Tell us what bothers you most about the car, inside or out, and we will recommend a scope. Many people start with a full detail, then add paint correction or ceramic coating if the paint needs it."),
    ("How long does a professional car detail take?", "It depends on the vehicle, its condition and the scope. An interior or exterior detail takes less time than a full detail, and paint correction or coating work can take a full day or more. We give you a time estimate with your quote."),
    ("Do you detail at my home or workplace?", "Yes. This is a mobile service across Wagga Wagga and surrounding areas. We confirm access, parking and any water or power requirements before booking."),
    ("Do you publish fixed prices?", "No. Every car is different, so we quote for the work your vehicle actually needs after we understand its size and condition."),
  ],
  "related": ["full-detail", "mobile-car-detailing", "ceramic-coating", "paint-correction"],
 },
 {
  "slug": "mobile-car-detailing",
  "name": "Mobile Car Detailing",
  "kw": "Mobile Car Detailing",
  "card": "Professional detailing at your home or workplace. No drop-off, no waiting room.",
  "title": "Mobile Car Detailing in Wagga Wagga | Wagga Car Detailing",
  "meta": "Mobile car detailing in Wagga Wagga at your home or work. Interior, exterior and paint protection without the drop-off. Call (02) 5940 8128 for a quote.",
  "intro": [
    "Mobile car detailing in Wagga Wagga means the detail comes to you: we bring the equipment and products to your home or workplace and work on your car while you get on with your day. There is no drop-off, no lift to arrange and no waiting room.",
    "Every service we offer is delivered as a mobile service, from a focused interior clean to paint correction and ceramic coating. Some of the more involved paint work needs particular conditions, and we talk through those with you before the appointment.",
  ],
  "included": [
    "Travel to your home or workplace in Wagga Wagga and surrounding suburbs",
    "Professional detailing equipment and products brought to site",
    "A pre-visit check of parking, access, shade, water and power",
    "Any of our services: interior, exterior, full detail, cut and polish, paint correction or ceramic coating",
    "A clean work area when we leave",
  ],
  "signs": [
    ("You cannot spare half a day without your car", "Mobile detailing lets you keep working, studying or looking after the kids while the car is done outside."),
    ("You have more than one vehicle", "Detailing two cars at one address in a single visit saves you two trips."),
    ("Your car is used for work", "Utes and work vehicles can be detailed on site at the depot or job yard, by arrangement."),
    ("You just want it done properly without the hassle", "A professional detail at home avoids the queues and rushed finish of a drive-through wash."),
  ],
  "process": [
    ("Tell us your location", "Share your suburb and where the car will be parked, such as a driveway, garage, carport or work car park."),
    ("Confirm the setup", "We check permission, access, space around the car, shade and whether water and power are available."),
    ("Receive your quote", "You get a written quote with the scope, timing and price."),
    ("We arrive and detail", "We set up, complete the agreed work and pack down."),
    ("Handover", "We walk you through the result and any aftercare."),
  ],
  "options": (["Location", "Works well for", "Things to confirm"], [
    ["Home driveway or garage", "All services", "Space to open doors, shade for exterior work"],
    ["Carport", "All services, especially coatings", "Overhead cover and access"],
    ["Workplace car park", "Interior and exterior details", "Permission from the property manager"],
    ["Apartment or unit block", "Interior details", "Strata rules, visitor parking, water access"],
  ]),
  "pricing": [
    "The service you choose and the size of the vehicle.",
    "The condition of the interior and paint.",
    "Whether water and power are available on site.",
    "Travel to locations outside Wagga Wagga's suburbs.",
    "Multiple vehicles at one address in a single visit.",
  ],
  "local": f"{BOM_FACT} Working on hot panels in direct sun causes products to dry too fast and can leave streaks, so for mobile work we plan around shade and the cooler parts of the day where we can. {RW_FACT} We finish every exterior with a full dry for the same reason.",
  "faq": [
    ("Do I need to provide water and power?", "Tell us what is available when you enquire. We confirm the setup for your location before booking, so you know exactly what is needed on the day."),
    ("Do I need to be home during the detail?", "Not always. We need safe access to the vehicle and keys at the agreed time. We arrange the details with you when you book."),
    ("Can you detail my car at work?", "Often, yes, as long as the property owner or manager allows it and there is room to work safely around the vehicle."),
    ("Can ceramic coating be done as a mobile service?", "It can, but coating needs clean, dry, shaded conditions. We discuss whether your location is suitable before booking coating work."),
    ("Which suburbs do you cover?", "Wagga Wagga and surrounding suburbs including Turvey Park, Kooringal, Lake Albert, Glenfield Park, Estella, Boorooma, Gobbagombalin and Bourkelands. Ask us about other nearby areas."),
  ],
  "related": ["full-detail", "interior-detailing", "exterior-detailing", "car-detailing-wagga-wagga"],
 },
 {
  "slug": "full-detail",
  "name": "Full Car Detail",
  "kw": "Full Car Detailing",
  "card": "A coordinated interior and exterior detail, with the scope agreed upfront.",
  "title": "Full Car Detailing in Wagga Wagga | Wagga Car Detailing",
  "meta": "Full car detailing in Wagga Wagga: interior and exterior detailed at your home or work. Scope agreed upfront, written quote first. Call (02) 5940 8128.",
  "intro": [
    "A full car detailing service in Wagga Wagga covers the inside and outside of your vehicle in one coordinated visit. It is the reset most cars need once or twice a year, or before a sale, a long trip or a new season of school runs.",
    "We agree the scope with you first, because a full detail on a tidy commuter is a very different job from a full detail on a family SUV that has done a summer of footy and beach trips. Then we come to you and do the work.",
  ],
  "included": [
    "Thorough vacuum of carpets, seats, boot and crevices",
    "Upholstery or leather cleaning suited to the material",
    "Dashboard, console, door cards and vents cleaned and dressed",
    "Interior and exterior glass",
    "Safe hand wash with pre-wash and two-bucket method",
    "Wheels, tyres and arches cleaned",
    "Paint decontamination where needed, then a protective sealant",
    "Exterior trim and tyres dressed",
  ],
  "signs": [
    ("Both the inside and outside need attention", "If you would book an interior and an exterior detail anyway, a full detail is simpler and better coordinated."),
    ("The car is going on the market", "A clean, fresh-smelling car photographs well and gives buyers confidence in how it has been kept."),
    ("It has been more than six months since a proper clean", "Grime that builds up slowly is easy to overlook until the car is properly cleaned and you see the difference."),
    ("You are planning paint correction or coating", "A full detail is often the first step before deeper paint work."),
  ],
  "process": [
    ("Inspection", "We walk around the car with you and note stains, marks and any areas of concern."),
    ("Interior first", "Dry soil and dust are removed before wet cleaning so it is not spread onto clean paint."),
    ("Exterior wash", "Wheels first, then a pre-wash and careful hand wash."),
    ("Decontamination and protection", "Bonded contaminants are removed where needed and a protective layer is applied."),
    ("Final check", "Glass, trim and door shuts are finished and we walk you through the result."),
  ],
  "options": (["Option", "What it adds", "When it makes sense"], [
    ["Full detail", "Interior and exterior reset", "Annual or biannual care"],
    ["Full detail plus cut and polish", "One-stage gloss enhancement", "Dull paint with light marks"],
    ["Full detail plus paint correction", "Multi-stage defect removal", "Visible swirls and scratches"],
    ["Full detail plus ceramic coating", "Long-term protection", "New cars or freshly corrected paint"],
  ]),
  "pricing": [
    "Vehicle size, from small hatch to people mover or dual-cab ute.",
    "How soiled the interior is, including pet hair and stains.",
    "Whether paint decontamination is needed.",
    "Any add-ons such as cut and polish or ceramic coating.",
  ],
  "local": f"Riverina driving brings its own mess: fine dust on gravel roads, bugs on highway trips and grass seeds in carpets after country weekends. {BOM_FACT} Summer heat bakes in spills and can dry out unprotected trim, which is why a full detail finishes with protection inside and out.",
  "faq": [
    ("How long does a full car detail take?", "It depends on the size and condition of the vehicle. We give you a time estimate with your quote so you can plan your day."),
    ("Is a full detail the same as a cut and polish?", "No. A full detail cleans and protects the interior and exterior. A cut and polish is a machine polishing step for the paint and can be added to a full detail."),
    ("Can you remove pet hair?", "Yes. Pet hair takes extra time, so let us know when you enquire and we will include it in the quote."),
    ("How often should I get a full detail?", "Many owners book one or two full details a year, with exterior details or careful washing in between."),
  ],
  "related": ["interior-detailing", "exterior-detailing", "cut-and-polish", "ceramic-coating"],
 },
 {
  "slug": "interior-detailing",
  "name": "Interior Detailing",
  "kw": "Interior Car Detailing",
  "card": "Careful cleaning for seats, carpets, mats and the surfaces you touch every day.",
  "title": "Interior Car Detailing in Wagga Wagga | Wagga Car Detailing",
  "meta": "Interior car detailing in Wagga Wagga: seats, carpets, mats, dash and glass cleaned at your home or work. Honest advice on stains. Call (02) 5940 8128.",
  "intro": [
    "Interior car detailing in Wagga Wagga is a deep clean of the cabin you sit in every day: seats, carpets, mats, the dashboard, door cards, vents and glass. It removes the dust, crumbs, spills and grime that build up in places a servo vacuum cannot reach.",
    "We match the method to the material. Cloth, leather, Alcantara and soft-touch plastics all need different care, and we would rather tell you a stain is permanent than damage a seat trying to remove it.",
  ],
  "included": [
    "Full vacuum including under seats, seat rails, boot and spare wheel well",
    "Floor mats removed and cleaned",
    "Cloth upholstery and carpet cleaning, with extraction where suitable",
    "Leather cleaning and conditioning",
    "Dashboard, console, cup holders, door cards and vents detailed",
    "Steering wheel, gear selector and touch points cleaned",
    "Interior glass and mirrors",
    "Non-greasy protectant on plastics and vinyl",
  ],
  "signs": [
    ("The cabin has a lingering smell", "Odours usually come from spills and organic matter trapped in carpets and seat foam, not the air."),
    ("Seats look stained or patchy", "Food, drink and sweat marks build up gradually, especially on lighter fabrics."),
    ("Dust settles back on the dash days after wiping", "Dust lives in vents, seams and carpets and keeps resurfacing until it is properly removed."),
    ("Kids, pets or work gear ride with you", "Grass seeds, sand, crumbs and hair work deep into carpet pile and seat stitching."),
    ("The steering wheel feels sticky or shiny", "Skin oils and sunscreen build up on touch points over time."),
  ],
  "process": [
    ("Inspection", "We check materials, stains and problem areas and agree what is realistic."),
    ("Dry clean", "Loose debris, sand and hair are removed with vacuums, brushes and compressed air."),
    ("Wet clean", "Fabrics, carpets, leather and hard surfaces are cleaned with products suited to each material."),
    ("Dry and protect", "Surfaces are dried and protected so the cabin stays fresher for longer."),
    ("Glass and final check", "Glass is cleaned streak-free and we go over the cabin with you."),
  ],
  "options": (["Material", "Our approach", "Watch-outs"], [
    ["Cloth seats and carpet", "Agitation and extraction", "Must dry fully to avoid odours"],
    ["Leather", "Gentle cleaner, then conditioner", "Harsh products can dry and crack it"],
    ["Alcantara and suede-like trims", "Specialist cleaner and soft brush", "Over-wetting can flatten the nap"],
    ["Plastics and vinyl", "Clean then protect", "Greasy dressings cause glare and attract dust"],
  ]),
  "pricing": [
    "Cabin size and number of seat rows.",
    "Level of soiling, stains and odours.",
    "Pet hair removal.",
    "Seat material and whether extraction is needed.",
    "Whether you add an exterior detail at the same time.",
  ],
  "local": f"{UV_FACT} Strong sun through the windscreen heats dashboards and leather and fades unprotected surfaces, so we finish interior plastics and leather with protection rather than a greasy shine. Dust from Riverina roads and paddocks also finds its way through vents and door seals, so we pay particular attention to air vents and carpets.",
  "faq": [
    ("Can you get all stains out?", "Many stains lift with the right method, but some, such as old dye transfer or bleached fabric, are permanent. We tell you what is realistic during the inspection."),
    ("How long do seats take to dry?", "Drying time depends on the material, the weather and how much extraction was needed. We leave the car as dry as practical and give you advice for the rest of the day."),
    ("Do you clean leather seats?", "Yes. We use a dedicated leather cleaner and conditioner rather than all-purpose products."),
    ("Can you remove smells?", "We remove the source of most odours by cleaning carpets, seats and vents. Some smells, such as smoke that has soaked into the headlining, may need more than one treatment, and we will say so upfront."),
  ],
  "related": ["full-detail", "exterior-detailing", "mobile-car-detailing", "car-detailing-wagga-wagga"],
 },
 {
  "slug": "exterior-detailing",
  "name": "Exterior Detailing",
  "kw": "Exterior Car Detailing",
  "card": "Safe washing, wheels, decontamination and protection for a well-presented finish.",
  "title": "Exterior Car Detailing in Wagga Wagga | Wagga Car Detailing",
  "meta": "Exterior car detailing in Wagga Wagga: safe hand wash, wheels, decontamination and paint protection at your home or work. Call (02) 5940 8128 for a quote.",
  "intro": [
    "Exterior car detailing in Wagga Wagga is a careful, thorough clean of everything you see from the outside: paint, wheels, tyres, glass and trim, finished with a layer of protection. It is the safe way to clean a car without adding the swirl marks that brushes and rushed washes leave behind.",
    "An exterior detail suits regular upkeep, a car that has come back from a country trip covered in dust and bugs, or a vehicle that needs to look its best for an event or sale.",
  ],
  "included": [
    "Wheels, tyres and wheel arches cleaned first",
    "Pre-wash foam to loosen dirt before contact",
    "Two-bucket hand wash with clean wash media",
    "Bug, tar and sap removal where present",
    "Clay or chemical decontamination as needed",
    "Thorough drying, including mirrors, badges and door shuts",
    "Spray sealant or wax for gloss and protection",
    "Exterior glass cleaned and tyres dressed",
  ],
  "signs": [
    ("Paint feels rough to the touch after washing", "That roughness is bonded contamination such as industrial fallout and tree sap. Washing alone will not remove it."),
    ("Bugs and bird droppings have been left on the paint", "Both can etch the clear coat if left in the heat, so they should be removed carefully and promptly."),
    ("Wheels are coated in brake dust", "Brake dust bakes on over time and can pit wheel finishes."),
    ("Water spots remain after washing", "Mineral spots form when water dries on the paint, especially in hot weather."),
  ],
  "process": [
    ("Wheels first", "Wheels and arches are cleaned first so grime does not splash onto clean paint."),
    ("Pre-wash", "Snow foam or a pre-wash softens dirt and lifts grit before the paint is touched."),
    ("Hand wash", "A two-bucket wash with clean media keeps grit away from the paint."),
    ("Decontaminate", "Bonded contaminants are removed where needed so the paint is smooth again."),
    ("Dry and protect", "The car is dried thoroughly and finished with a sealant or wax."),
  ],
  "options": (["Protection", "Feel and look", "Durability"], [
    ["Spray sealant", "Slick, glossy", "Short term"],
    ["Wax", "Warm gloss", "Short term in hot weather"],
    ["Ceramic coating", "Hard, glassy finish", "Long term with proper care"],
  ]),
  "pricing": [
    "Vehicle size and height, for example a 4WD or van.",
    "Amount of bugs, tar, sap and road grime.",
    "Whether clay decontamination is needed.",
    "Choice of protection.",
  ],
  "local": f"Highway trips along the Sturt and Olympic highways leave bugs on the bonnet and mirrors, and country roads coat lower panels in dust. {BOM_FACT} Hot panels make bug and bird residue harder to remove, so prompt, careful cleaning matters. {RW_FACT} We dry every panel fully to prevent spotting.",
  "faq": [
    ("Will an exterior detail remove scratches?", "No. Washing and decontamination remove dirt and contamination. Scratches and swirls need machine polishing, such as a cut and polish or paint correction."),
    ("Is a hand wash really better than an automatic wash?", "A careful hand wash with clean wash media reduces the risk of new swirl marks compared with brushes or rushed washing."),
    ("How long does the protection last?", "Spray sealants and waxes are short-term protection, especially in hot weather. For long-term protection, consider a ceramic coating."),
    ("Can you clean my 4WD or ute after a trip?", "Yes. Let us know about heavy mud or dust when you enquire so we can allow enough time."),
  ],
  "related": ["interior-detailing", "full-detail", "cut-and-polish", "ceramic-coating"],
 },
 {
  "slug": "ceramic-coating",
  "name": "Ceramic Coating",
  "kw": "Ceramic Coating",
  "card": "A protective finish with enhanced gloss, water beading and easier washing.",
  "title": "Ceramic Coating in Wagga Wagga | Wagga Car Detailing",
  "meta": "Ceramic coating in Wagga Wagga applied to properly prepared paint for gloss and easier washing. Honest advice, written quote first. Call (02) 5940 8128.",
  "intro": [
    "Ceramic coating in Wagga Wagga gives your paint a hard, glossy protective layer that bonds to the clear coat. It enhances gloss, makes water bead and run off, and makes routine washing much easier, because dirt and grime have less to grip.",
    "A coating is only as good as the paint underneath it. It locks in whatever is there, swirls included, so preparation is part of every coating job. We inspect your paint, explain what preparation it needs and give you a quote before any work starts.",
  ],
  "included": [
    "Paint inspection and discussion of preparation needed",
    "Thorough wash and full decontamination",
    "Machine polishing to the level agreed (from enhancement to full correction)",
    "Panel wipe to remove polishing oils so the coating can bond",
    "Ceramic coating applied panel by panel under suitable conditions",
    "Curing time and aftercare instructions",
    "Optional coating of wheels, glass and trim, by arrangement",
  ],
  "signs": [
    ("You have a new car", "New paint is the ideal base for a coating, often with only light polishing needed to remove dealer swirls."),
    ("You want washing to be quicker and easier", "Coated paint releases dirt more easily and dries faster, which makes routine washing simpler."),
    ("Your car lives outside", "Cars parked outdoors face constant sun, dust, sap and bird droppings. A coating adds a sacrificial, easier-to-clean layer."),
    ("You have just had paint correction", "Protecting freshly corrected paint helps keep the finish you paid for."),
  ],
  "process": [
    ("Inspect", "We assess the paint with you and agree the level of preparation."),
    ("Wash and decontaminate", "All dirt, tar and bonded contamination is removed."),
    ("Polish", "Machine polishing removes the defects agreed in the quote."),
    ("Prep wipe", "Panels are wiped down so the coating bonds to bare clear coat."),
    ("Coat and cure", "The coating is applied and levelled under controlled conditions, then left to cure."),
    ("Aftercare handover", "We explain how to wash a coated car and what to avoid while the coating cures."),
  ],
  "options": (["Protection", "Gloss and slickness", "Longevity", "Maintenance"], [
    ["Wax", "Warm gloss", "Short term", "Frequent reapplication"],
    ["Paint sealant", "Slick, reflective", "Months", "Regular top-ups"],
    ["Ceramic coating", "Hard, glassy gloss", "Years with correct care", "Gentle washing, periodic check-ups"],
  ]),
  "pricing": [
    "Vehicle size and number of panels.",
    "The level of paint correction needed before coating.",
    "The coating product and number of layers.",
    "Extra surfaces such as wheels, glass and plastic trim.",
    "Whether your location provides the shade and conditions coating requires.",
  ],
  "local": f"{BOM_FACT} {UV_FACT} Long hot summers and strong sun are hard on unprotected clear coat, and a coating adds a durable layer on top. {RW_FACT} Coated paint is easier to dry and less likely to hold spots, but it still needs to be washed and dried properly.",
  "faq": [
    ("Does ceramic coating make my car scratch-proof?", "No. A coating adds a hard, slick layer that resists light marring and makes cleaning easier, but it can still be scratched and stone chips can still happen."),
    ("Do I still need to wash a coated car?", "Yes. A coating makes washing easier, not unnecessary. Gentle, regular washing keeps it performing."),
    ("How long does a ceramic coating last?", "It depends on the product, the preparation and how the car is used and maintained. We explain the expected life of the coating we recommend when we quote."),
    ("Does my paint need correcting first?", "A coating locks in whatever is under it, so most cars need at least some polishing first. We inspect the paint and recommend the level of preparation."),
    ("Can you apply a coating at my home?", "Often, yes. Coating needs a clean, dry, shaded space, so we confirm your location is suitable before booking."),
  ],
  "related": ["paint-correction", "cut-and-polish", "exterior-detailing", "full-detail"],
 },
 {
  "slug": "paint-correction",
  "name": "Paint Correction",
  "kw": "Paint Correction",
  "card": "Machine polishing to reduce swirls, light scratches and oxidation.",
  "title": "Paint Correction in Wagga Wagga | Wagga Car Detailing",
  "meta": "Paint correction in Wagga Wagga: multi-stage machine polishing to reduce swirls, scratches and oxidation. Honest inspection first. Call (02) 5940 8128.",
  "intro": [
    "Paint correction in Wagga Wagga is the careful machine polishing of your car's clear coat to reduce swirl marks, light scratches, water spot etching and oxidation. Removing those defects lets light reflect evenly again, which is what restores depth, clarity and gloss.",
    "Correction works within the clear coat, so the approach is always guided by an inspection of your paint. We focus on a safe, realistic improvement and tell you upfront which marks can be corrected and which need a different repair.",
  ],
  "included": [
    "Inspection under suitable lighting to map defects",
    "Wash, decontamination and clay treatment",
    "Masking of trim, rubbers and badges",
    "Test section to choose the right pad and polish combination",
    "Multi-stage machine polishing: compounding then refining",
    "Panel wipe to reveal the true finish",
    "Protection with a sealant or ceramic coating",
  ],
  "signs": [
    ("Circular swirl marks show in the sun", "Swirls are fine scratches, often from automatic car washes or poor washing technique, that show as spider webs in direct light."),
    ("The paint looks cloudy or faded", "Oxidation and fine marring dull the clear coat, especially on darker colours and cars that live outside."),
    ("There are etched marks from bird droppings or water spots", "Some etching sits in the clear coat and can be reduced or removed by polishing."),
    ("A light scratch does not catch your fingernail", "Scratches that stay in the clear coat are often correctable. Deeper damage may need paint repair."),
  ],
  "process": [
    ("Inspect and measure", "We assess the defects and the condition of the paint before we start."),
    ("Wash and decontaminate", "The paint must be completely clean and smooth before polishing."),
    ("Test section", "A small area is polished to find the safest combination that gives the agreed result."),
    ("Compound", "A cutting stage removes the bulk of the defects."),
    ("Refine", "A finishing polish removes haze from the cutting stage and maximises gloss."),
    ("Protect", "The corrected paint is protected with a sealant or ceramic coating."),
  ],
  "options": (["Level", "What it does", "Suits"], [
    ["Gloss enhancement (one stage)", "Improves gloss, reduces light marring", "Newer cars, light defects"],
    ["Two-stage correction", "Removes most swirls, then refines", "Daily drivers with visible swirls"],
    ["Multi-stage correction", "Maximum safe defect removal", "Prestige cars, show finishes, coating prep"],
  ]),
  "pricing": [
    "Vehicle size and number of panels.",
    "Paint hardness and the depth of defects.",
    "The level of correction agreed.",
    "Whether you add a ceramic coating afterwards.",
    "Conditions at your location, as polishing needs shade and a clean environment.",
  ],
  "local": f"{BOM_FACT} {UV_FACT} Cars that spend summer parked outside often show faded, oxidised clear coat, and water spots and bird droppings bake on quickly in the heat. Correction can restore much of that gloss, but protecting it afterwards matters just as much.",
  "faq": [
    ("Can all scratches be polished out?", "No. Scratches in the clear coat can often be reduced or removed. Scratches through to the primer or metal need paint repair, and we will tell you which is which."),
    ("Does paint correction remove clear coat?", "Yes, a very small amount, which is why we use test sections and the least aggressive method that achieves the agreed result."),
    ("What is the difference between paint correction and a cut and polish?", "A cut and polish is usually a single polishing stage for gloss. Paint correction uses multiple stages to remove as many defects as is safe."),
    ("Should I coat my car after correction?", "It is the best way to protect the result. Without protection, washing habits and the sun will gradually bring defects back."),
  ],
  "related": ["ceramic-coating", "cut-and-polish", "exterior-detailing", "full-detail"],
 },
 {
  "slug": "cut-and-polish",
  "name": "Cut and Polish",
  "kw": "Cut and Polish",
  "card": "A polishing service to restore gloss and reduce minor surface defects.",
  "title": "Cut and Polish in Wagga Wagga | Wagga Car Detailing",
  "meta": "Cut and polish in Wagga Wagga to restore gloss and reduce light swirls and oxidation, done at your home or work. Written quote first. Call (02) 5940 8128.",
  "intro": [
    "A cut and polish in Wagga Wagga is a machine polishing service that restores gloss to tired paint and reduces light swirls, marring and oxidation. It is a step up from a wash and wax, and a lighter, more affordable option than multi-stage paint correction.",
    "It suits cars whose paint looks flat or hazy but does not have deep scratches. We inspect the paint first and recommend paint correction instead if a single stage will not deliver the result you are after.",
  ],
  "included": [
    "Wash and decontamination",
    "Masking of sensitive trim and rubbers",
    "Single-stage machine polish chosen for your paint",
    "Wipe-down to reveal the finish",
    "Sealant or wax for protection",
    "Exterior glass and tyres finished",
  ],
  "signs": [
    ("The colour looks flat compared with when it was new", "Fine marring and oxidation dull the paint over time."),
    ("The car is being prepared for sale", "A one-stage polish lifts presentation without the time of full correction."),
    ("Light swirls are visible only in strong sun", "Light defects often respond well to a single polishing stage."),
    ("Wax does not seem to bring the shine back", "Wax adds gloss on top of the paint, but polishing refines the paint itself."),
  ],
  "process": [
    ("Inspect", "We look at the paint with you and confirm a cut and polish is the right fit."),
    ("Wash and decontaminate", "Clean, smooth paint is essential before any polishing."),
    ("Mask", "Trim, rubbers and badges are protected."),
    ("Polish", "A single stage of machine polishing restores gloss and reduces light defects."),
    ("Protect", "A sealant or wax is applied to protect the refreshed finish."),
  ],
  "options": (["Service", "Stages", "Result"], [
    ["Cut and polish", "One", "Restored gloss, light defects reduced"],
    ["Paint correction", "Two or more", "Most correctable defects removed"],
    ["Add ceramic coating", "After polishing", "Long-term protection of the result"],
  ]),
  "pricing": [
    "Vehicle size.",
    "Paint condition and colour (dark colours show more).",
    "Whether decontamination is needed.",
    "Choice of protection afterwards.",
  ],
  "local": f"{BOM_FACT} Long hot summers and outdoor parking gradually dull clear coat, particularly on darker colours and horizontal panels like the roof and bonnet. A cut and polish is often enough to bring back the gloss on a daily driver, and a protective layer afterwards helps it last through the next summer.",
  "faq": [
    ("Is a cut and polish the same as paint correction?", "No. A cut and polish is a single polishing stage focused on gloss. Paint correction uses multiple stages to remove more defects."),
    ("Will a cut and polish remove scratches?", "It reduces light swirls and marring. Deeper scratches may need paint correction or paint repair."),
    ("How long does the shine last?", "That depends on how the car is washed and stored and the protection used. A ceramic coating is the longest-lasting option."),
    ("Can you do a cut and polish at my home?", "Yes, provided there is shade and enough room to work around the car."),
  ],
  "related": ["paint-correction", "ceramic-coating", "exterior-detailing", "full-detail"],
 },
]

# Suburb pages. Copy is deliberately conservative: only broadly verifiable facts.
AREAS = {
 "turvey-park": {
   "lead": "Turvey Park is home base for Wagga Wagga Car Detailing & Ceramic Coating, so it is the easiest suburb for us to reach and a natural place to start.",
   "local": "Turvey Park sits on the southern side of central Wagga Wagga, a short drive from the CBD. It is an established suburb, so many homes have driveways, carports or garages that work well for mobile detailing. Where cars park under trees or on the street, sap, leaf litter and bird droppings are the usual culprits, and they are best removed before summer heat bakes them onto the paint.",
   "tip": "If your car lives under a tree, an exterior detail with a sealant, or a ceramic coating, makes sap and droppings much easier to remove safely.",
   "siblings": ["kooringal", "lake-albert"],
 },
 "kooringal": {
   "lead": "We bring mobile car detailing to Kooringal, a short trip from our Turvey Park base.",
   "local": "Kooringal is an established suburb in south-east Wagga Wagga, and home to Kooringal Mall. Family cars here do the school run, the sport run and the weekly shop, which shows up as crumbs, spills and sand in the cabin long before the outside looks bad. An interior detail or a full detail deals with exactly that.",
   "tip": "For family cars, an interior detail every few months keeps spills from setting into seats and carpets.",
   "siblings": ["lake-albert", "turvey-park"],
 },
 "lake-albert": {
   "lead": "We provide mobile car detailing across Lake Albert, on Wagga Wagga's southern edge.",
   "local": "Lake Albert takes its name from the lake on the suburb's edge, which is popular for walking, cycling and water sports. Cars parked near open water and parkland tend to collect more bird droppings, and droppings can etch clear coat if left in the heat. Boating weekends also mean wet gear, sand and towels in the boot.",
   "tip": "Remove bird droppings promptly with a dedicated detailing spray and a soft microfibre cloth, and consider a ceramic coating for easier cleaning.",
   "siblings": ["kooringal", "bourkelands"],
 },
 "glenfield-park": {
   "lead": "Our mobile detailing service covers Glenfield Park in Wagga Wagga's south.",
   "local": "Glenfield Park is a residential suburb on Wagga Wagga's southern side, within easy reach of our Turvey Park base. Utes, 4WDs and family SUVs are common, and vehicles used on gravel roads or rural blocks pick up fine dust in door seals, vents and carpets. An exterior detail with decontamination, paired with an interior clean, deals with both sides of that problem.",
   "tip": "Let us know if your vehicle has been off the bitumen, so we can allow time for door shuts, arches and vents.",
   "siblings": ["bourkelands", "turvey-park"],
 },
 "estella": {
   "lead": "We bring mobile car detailing and ceramic coating to Estella, north of the Murrumbidgee.",
   "local": "Estella is one of Wagga Wagga's newer suburbs, north of the Murrumbidgee River. Newer homes often mean double garages and wide driveways, which suit longer jobs such as paint correction and ceramic coating, where shade and a clean work area matter. Many Estella residents also have newer vehicles, and new paint is the ideal time to protect a car.",
   "tip": "If your car is new, ask about a light polish and ceramic coating before its first summer outdoors.",
   "siblings": ["gobbagombalin", "boorooma"],
 },
 "boorooma": {
   "lead": "Our mobile car detailing service covers Boorooma in north Wagga Wagga.",
   "local": "Boorooma sits north of the Murrumbidgee River, next to Charles Sturt University's Wagga Wagga campus. That means a mix of family homes, rentals and student households. For rentals and shared houses, we confirm parking and permission before booking. Cars that make regular highway trips home can come back with bugs and road grime that are best removed quickly.",
   "tip": "Renting? Check you can use the driveway and outside tap, or tell us when you enquire and we will plan around it.",
   "siblings": ["estella", "gobbagombalin"],
 },
 "gobbagombalin": {
   "lead": "We provide mobile car detailing in Gobbagombalin, in Wagga Wagga's northern growth area.",
   "local": "Gobbagombalin is one of the newer residential areas north of the Murrumbidgee River, alongside Estella and Boorooma. Larger blocks and newer homes are common, along with family SUVs, utes and work vehicles. Vehicles that travel the highways out of Wagga regularly benefit from an exterior detail and a durable protective layer to make bugs and grime easier to clean off.",
   "tip": "A ceramic coating makes bugs and road grime easier to wash off after highway trips.",
   "siblings": ["estella", "boorooma"],
 },
 "bourkelands": {
   "lead": "Our mobile detailing service reaches Bourkelands on Wagga Wagga's southern side.",
   "local": "Bourkelands is a residential suburb on Wagga Wagga's southern side. Family homes with garages and driveways make it straightforward to arrange a mobile detail. Interior detailing suits busy family cars, and paint protection suits newer vehicles that are parked outside.",
   "tip": "Book interior and exterior work together as a full detail to cover the whole car in one visit.",
   "siblings": ["lake-albert", "glenfield-park"],
 },
}

HOME_FAQ = [
  ("Do you offer mobile car detailing in Wagga Wagga?", "Yes. Every service is mobile. We come to your home or workplace in Wagga Wagga and surrounding suburbs, and we confirm access, parking and any water or power needs before booking."),
  ("How much will my detail cost?", "It depends on the vehicle's size, its condition and the service. We do not publish package prices that ignore your car's condition; instead we give you a written quote before any work starts."),
  ("Which service is right for my vehicle?", "Tell us what bothers you about the car, inside or out. Interior and exterior details clean, a cut and polish or paint correction refines the paint, and a ceramic coating protects it. We will recommend a scope that fits."),
  ("Does ceramic coating make a car scratch-proof?", "No. A ceramic coating adds gloss, water beading and easier washing, but it can still be scratched and it still needs regular washing."),
  ("Can all paint scratches be polished out?", "No. Scratches within the clear coat can often be reduced or removed. Scratches through to primer or metal need paint repair, and we will tell you which is which."),
  ("Can I visit a showroom?", "No. We are a mobile service. Our base is in Turvey Park, and visits are by prior arrangement only. We bring the detail to you."),
  ("Do you detail 4WDs, utes and work vehicles?", "Yes. We detail daily drivers, family SUVs, 4WDs, utes, work vehicles and prestige cars. Let us know about heavy mud, dust or pet hair so we can allow enough time."),
]

PROBLEMS = [
  ("Swirl marks and light scratches", "Fine circular scratches show up as spider webs in direct sun. They usually sit in the clear coat, which means machine polishing can often reduce or remove them.", "paint-correction"),
  ("Faded, oxidised paint", f"{BOM_FACT} Long hot summers and outdoor parking dull clear coat over time, and polishing restores gloss by refining the paint surface.", "cut-and-polish"),
  ("Bird droppings, bugs and tree sap", "Organic residue can etch the clear coat if it is left to bake in the heat. Prompt, careful removal and a protective layer make a real difference.", "exterior-detailing"),
  ("Water spots", RW_FACT, "exterior-detailing"),
  ("Dust and grime from country roads", "Fine dust from gravel roads and paddocks works into door seals, vents and carpets. It takes vacuums, brushes and compressed air to remove it properly.", "full-detail"),
  ("Stains, spills and odours", "Food, drink and pet accidents soak into seat foam and carpet. We clean the source rather than masking the smell, and we tell you upfront if a stain is permanent.", "interior-detailing"),
  ("Sun-damaged interior trim", f"{UV_FACT} Dashboards and leather that sit in that sun every day benefit from cleaning and a non-greasy UV protectant.", "interior-detailing"),
]

VEHICLES = [
  ("Daily drivers and commuters", "The car that does the most work usually gets the least care. An interior or exterior detail on a regular schedule keeps it fresh without a big time commitment."),
  ("Family SUVs and people movers", "Multiple seat rows, child seats and boot space take longer to detail properly. We quote for the size of the vehicle rather than a one-size price."),
  ("4WDs and utes", "Mud, dust, tray grime and work gear call for extra time on arches, door shuts and carpets. Tell us how the vehicle has been used and we will plan for it."),
  ("New cars", "New paint is the best base for protection. A light polish to remove any dealer-applied swirls, followed by a ceramic coating, helps keep it looking new."),
  ("Prestige and performance cars", "Soft paints and delicate finishes need careful technique and the right products. We use test sections before machine polishing and discuss every step."),
  ("Cars being sold or traded in", "Presentation shapes how buyers and dealers see a car. A full detail, and possibly a cut and polish, before photos and inspections helps the vehicle show at its best."),
]
