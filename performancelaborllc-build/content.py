# Content for performancelaborllc.com
# Every TODO is a fact only the owner can supply. Don't invent phone numbers,
# addresses, licence numbers, years in business or reviews.

DOMAIN = "https://performancelaborllc.com"
BRAND = "Performance Labor LLC"
SHORT = "Performance Labor"
TAGLINE = "Reliable crews for construction, warehouse and general labor"
EMAIL = "info@performancelaborllc.com"
TEL = ""          # TODO: real phone, e.g. "+1-555-555-0100". Left blank so no fake number goes live.
TEL_DISPLAY = ""  # TODO: e.g. "(555) 555-0100"
CITY = ""         # TODO: home city, e.g. "Dallas"
STATE = ""        # TODO: e.g. "TX"
GA4 = "G-XXXXXXXXXX"
HOURS = "Mon to Sat, 6am to 6pm. Same-day requests taken until noon."

SERVICES = [
    {
        "slug": "general-labor",
        "name": "General Labor",
        "title": "General Labor Crews On Demand",
        "short": "Hard-working hands for loading, unloading, site cleanup and the jobs nobody else wants.",
        "intro": "When a job needs more bodies than your payroll has, we send a crew that shows up on time, in the right gear, ready to work. Book one laborer for a morning or a dozen for a month.",
        "points": [
            "Loading and unloading trucks, containers and trailers",
            "Site and yard cleanup, debris removal and haul-off prep",
            "Material handling and stocking",
            "Landscaping support, digging and grading by hand",
            "Event setup and teardown",
        ],
        "body": [
            "General labor is the backbone of almost every project, and it is also where schedules fall apart first. A crew that arrives late, or without gloves and boots, costs you the whole morning. Every Performance Labor worker gets a job brief before they leave: the address, the site contact, the start time, the PPE required and what the work looks like.",
            "You only pay for hours worked. There are no long-term contracts and no minimum headcount. If a worker isn't the right fit, tell us before lunch and we'll replace them the same day where we can.",
        ],
        "faqs": [
            ("What's the shortest booking you take?", "A four-hour minimum per worker. That covers travel time and keeps good people willing to take short jobs."),
            ("Do workers bring their own tools?", "Each laborer arrives with gloves, safety glasses, hi-vis and steel-toe boots. Specialist tools and equipment are supplied by the site unless we agree otherwise when you book."),
        ],
    },
    {
        "slug": "construction-labor",
        "name": "Construction Labor",
        "title": "Construction Labor and Site Helpers",
        "short": "Carpenter helpers, demo crews, concrete laborers and site cleanup for contractors.",
        "intro": "Contractors call us when a pour moves up, a framing crew is short or the final clean has to happen before the walkthrough. We supply experienced site laborers who know their way around a job site.",
        "points": [
            "Carpenter and framing helpers",
            "Interior demolition and strip-outs",
            "Concrete laborers for pours and finishing support",
            "Drywall hanging help and board carrying",
            "Rough and final construction cleanup",
        ],
        "body": [
            "Construction work moves fast and the people on it need to know the basics without being told: watch the edges, keep the walkways clear, stay out from under the load. We match workers to the job by experience, so a demo day gets people who have swung a hammer before, and a pour gets people who have pushed a wheelbarrow of mud.",
            "Tell us what trade the crew will support, the PPE your site requires and whether workers need OSHA 10 cards, and we'll send people who meet the brief.",
        ],
        "faqs": [
            ("Are your construction workers OSHA trained?", "Many hold OSHA 10 cards. If your site requires it, say so when you book and we will only send carded workers."),
            ("Can you supply skilled trades?", "We focus on laborers and helpers. For licensed trade work such as electrical or plumbing, use a licensed contractor; our crews can support them."),
        ],
    },
    {
        "slug": "warehouse-staffing",
        "name": "Warehouse Staffing",
        "title": "Warehouse and Distribution Staffing",
        "short": "Pickers, packers, loaders and inventory crews for peak seasons and big shipments.",
        "intro": "Inbound surges, inventory counts and holiday peaks all need extra hands for a few days or weeks. We staff warehouses and distribution centers with workers who can get up to speed quickly.",
        "points": [
            "Order picking and packing",
            "Container unloading and palletizing",
            "Shipping and receiving support",
            "Cycle counts and full physical inventory",
            "Line work and light assembly",
        ],
        "body": [
            "Warehouse work rewards consistency. We keep a regular group of workers on repeat placements with the same clients, so the person who learned your racking layout last month is the one who comes back next month.",
            "Need certified forklift operators? Tell us when you book. We'll check that their certification is current, but you should still run your own site-specific evaluation before they operate your equipment.",
        ],
        "faqs": [
            ("Can you cover a full season?", "Yes. We staff single shifts, multi-week projects and seasonal peaks, and can scale the crew up or down with a day's notice."),
            ("Do you provide forklift operators?", "We can supply workers with current forklift certification on request. Your site must still evaluate them on your equipment."),
        ],
    },
    {
        "slug": "moving-labor",
        "name": "Moving Labor",
        "title": "Moving Labor for Homes and Offices",
        "short": "Strong, careful movers to load, unload and rearrange. You rent the truck, we bring the muscle.",
        "intro": "Renting a truck or a container is the cheap part of a move. Lifting everything into it is the hard part. Our moving labor crews load, unload and place furniture so you don't have to call in favors.",
        "points": [
            "Loading and unloading rental trucks and PODS-style containers",
            "In-home furniture moves and rearranging",
            "Office moves and furniture installs",
            "Stairs, tight hallways and heavy items",
            "Packing help and wrapping furniture",
        ],
        "body": [
            "Labor-only moving gives you control of your budget and your schedule. You hire the truck or container, we send two or more movers with dollies, straps and moving blankets. They load it tight so nothing shifts on the road.",
            "For offices, we'll work after hours or over a weekend so your team walks in on Monday to a desk that's already set up.",
        ],
        "faqs": [
            ("Do you drive the truck?", "No. We supply labor only. You rent and drive the truck or container, and our crew loads and unloads it."),
            ("How many movers do I need?", "Two movers suit most studio and one-bedroom moves. Plan on three or more for a family home or anything with lots of stairs."),
        ],
    },
    {
        "slug": "demolition-cleanup",
        "name": "Demolition and Cleanup",
        "title": "Light Demolition and Cleanout Crews",
        "short": "Interior tear-outs, junk cleanouts and post-construction cleanup, ready for the next trade.",
        "intro": "Before the new kitchen goes in, the old one has to come out. Our crews handle light interior demolition and cleanouts so your trades can start on a clean, empty space.",
        "points": [
            "Cabinet, countertop and fixture removal",
            "Flooring and carpet tear-outs",
            "Non-structural drywall demolition",
            "Estate, garage and rental cleanouts",
            "Dumpster loading and debris sorting",
        ],
        "body": [
            "We stick to non-structural work. If a wall might be load-bearing, or if the building is old enough to contain asbestos or lead paint, it needs testing and a licensed contractor before anyone swings a hammer. We'll tell you when a job crosses that line.",
            "Every crew sweeps and clears the work area before it leaves, and debris goes where you tell us: your dumpster, a hauler's trailer or sorted for recycling.",
        ],
        "faqs": [
            ("Do you haul away debris?", "We load your dumpster or hauler. If you need us to arrange haul-off, ask when you book and we'll quote it separately."),
            ("Can you remove load-bearing walls?", "No. Structural work needs an engineer and a licensed contractor. We do non-structural demo and cleanup only."),
        ],
    },
    {
        "slug": "event-staffing",
        "name": "Event Staffing",
        "title": "Event Setup and Teardown Crews",
        "short": "Stage, tent, seating and booth setup for festivals, trade shows and private events.",
        "intro": "Events run on tight load-in windows. Our crews set up tables, chairs, staging, tents and booths, then pack it all out again after the last guest leaves.",
        "points": [
            "Tables, chairs and staging",
            "Tent and canopy setup",
            "Trade show booth load-in and load-out",
            "Venue changeovers between sessions",
            "Overnight and weekend shifts",
        ],
        "body": [
            "Events are about timing. We confirm every crew the day before, send a crew lead for larger teams and keep a backup list for no-shows, so your load-in starts when it's meant to.",
            "Send us your run sheet and floor plan, and we'll size the crew for the window you have.",
        ],
        "faqs": [
            ("Can you work overnight?", "Yes. Overnight and early-morning load-ins are common, and we schedule crews for them regularly."),
            ("Will there be someone in charge of the crew?", "For crews of five or more we send a crew lead, who is your single point of contact on site."),
        ],
    },
]

POSTS = [
    {
        "slug": "how-to-hire-day-laborers",
        "title": "How to Hire Day Laborers Without the Headaches",
        "desc": "A practical checklist for hiring day laborers: writing the brief, safety gear, pay, insurance and what to do on the first morning.",
        "date": "2026-11-12",
        "sections": [
            ("Start with a clear job brief", [
                "Most problems with temporary labor start before anyone arrives. Write down the address, the site contact's name and phone number, the start time, how long the job should take and what the work actually involves. 'Help on site' is not a brief. 'Carry drywall from the driveway to the second floor, roughly 120 sheets' is.",
                "Include the PPE you require. If your site needs steel-toe boots, hard hats and hi-vis, say so up front so workers can turn up ready.",
            ]),
            ("Decide between a staffing company and hiring direct", [
                "Hiring a day laborer directly makes you the employer. That means payroll, tax withholding and making sure you're covered if someone gets hurt. A labor company carries the payroll and workers' compensation, so you get one invoice and fewer forms.",
                "Direct hiring can be cheaper on paper. Once you add your time and your risk, it rarely is for jobs under a few weeks.",
            ]),
            ("Check insurance before work starts", [
                "Ask any labor provider for a certificate of insurance showing general liability and workers' compensation. A legitimate company will send one the same day.",
            ]),
            ("Run a five-minute site induction", [
                "On the first morning, walk the crew around the site. Show them where the bathroom is, where to put debris, what is off limits and who to ask if they are unsure. Five minutes here saves an hour of confusion later.",
            ]),
            ("Give feedback the same day", [
                "If a worker is great, tell the labor company so they can send that person back. If someone isn't working out, say so before lunch so a replacement can still make a difference to the day.",
            ]),
        ],
    },
    {
        "slug": "labor-only-moving-guide",
        "title": "Labor-Only Moving: When It Saves Money and When It Doesn't",
        "desc": "Labor-only moving can cut the cost of a move. Here is how it works, what to budget, and when a full-service mover is the better call.",
        "date": "2026-10-28",
        "sections": [
            ("What labor-only moving means", [
                "With a labor-only move you rent the truck or portable container yourself and hire a crew just to load and unload it. You do the driving. The crew brings the dollies, straps and blankets.",
            ]),
            ("Where the savings come from", [
                "Full-service movers bundle the truck, fuel, the crew's travel time and insurance into one price. Splitting the truck from the labor lets you shop each part separately, and you only pay movers for the hours they're actually lifting.",
            ]),
            ("When it makes sense", [
                "Labor-only works best for local moves, for moves into portable storage containers, and when you're comfortable driving a large truck. It also suits partial moves, such as getting a piano down the stairs or moving furniture into storage.",
            ]),
            ("When to book a full-service mover", [
                "For long-distance moves, high-value antiques or when you can't drive the truck yourself, full service is usually worth it. Labor-only crews are not responsible for what happens on the road.",
            ]),
            ("How to prepare", [
                "Have boxes packed and sealed before the crew arrives, clear a path from the door to the truck and reserve a parking spot close to the entrance. Every minute the crew spends waiting is a minute you're paying for.",
            ]),
        ],
    },
    {
        "slug": "construction-cleanup-checklist",
        "title": "Post-Construction Cleanup Checklist",
        "desc": "A room-by-room checklist for rough and final construction cleanup, so the site is ready for the walkthrough.",
        "date": "2026-09-30",
        "sections": [
            ("Rough clean: after the trades leave", [
                "Remove all debris, offcuts and packaging. Sweep and vacuum every floor, including closets. Pull any stickers and tape you can reach, and empty the dumpster before it overflows onto the drive.",
            ]),
            ("Final clean: before the walkthrough", [
                "Dust from top to bottom: light fixtures, vents, door frames, then baseboards. Wipe every cabinet inside and out. Clean the glass on both sides, including the tracks. Vacuum the HVAC registers, because fine drywall dust collects there and blows back out the first time the system runs.",
            ]),
            ("Bathrooms and kitchens", [
                "Remove the manufacturer's film from appliances, polish the fixtures and check for paint or grout haze on tile. Run the taps to clear debris from the aerators.",
            ]),
            ("Outside", [
                "Rake the yard for nails and screws, sweep the drive and sidewalks, and clear the gutters if roofing was part of the job.",
            ]),
            ("Book it early", [
                "Cleanup always gets squeezed at the end of a project. Book the crew when you book the final inspection so the date is locked in.",
            ]),
        ],
    },
]

INDUSTRIES = ["General contractors", "Warehouses and 3PLs", "Property managers", "Event companies", "Homeowners", "Retail and fulfillment"]

HOME_FAQS = [
    ("How fast can you send a crew?", "Same-day crews are often available when you call before noon. For crews of five or more, give us 24 to 48 hours."),
    ("How do you charge?", "By the hour, per worker, with a four-hour minimum. You'll get a written quote before anyone is dispatched."),
    ("Are your workers insured?", "Workers are covered by workers' compensation, and we carry general liability insurance. We'll send a certificate of insurance on request."),
    ("What if a worker doesn't work out?", "Tell us before lunch and we'll replace them the same day where we can. You don't pay for hours that didn't help you."),
]
