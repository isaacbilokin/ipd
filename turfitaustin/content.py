"""Page copy for turfitaustin.com. Business facts live in business.json."""

# Reviews: paraphrased from TURFit's 8 five-star Google reviews (checked 2026-12-18).
# Shown as summaries, not quotes. Swap in the customers' exact words with their OK.
REVIEWS = [
    ("Cassie B.", "Simple from start to finish. They walked us through the turf options, answered fast, and the finished lawn looks great."),
    ("Michael H.", "Professional, quick crew. Emails came back within the hour, and our dog finally has a yard he can use all year."),
    ("Joseph A.", "Clear communication and on time. Neighbors keep asking who did our lawn."),
    ("Chris L.", "Our side yard used to flood every time it rained. Their layout fixed it."),
    ("Kenzie C.", "Patchy yard to a dog-friendly space in two days."),
    ("Caigon C.", "Professional and local, and the turf barely needs any upkeep."),
    ("Forrest S.", "Responsive, knowledgeable, and they actually care about their customers."),
    ("Jordan C.", "About a week from the first call to a finished install."),
]

SERVICES = [
    {
        "slug": "artificial-grass-installation",
        "name": "Artificial Grass Installation",
        "short": "Front yards and backyards that stay green through August without a sprinkler.",
        "icon": "lawn",
        "title": "Artificial Grass Installation in Austin, TX | TURFit",
        "desc": "Full artificial grass installs for Austin and Central Texas homes: excavation, compacted base, weed barrier, seamed turf and infill. Call TURFit at (512) 522-0663.",
        "h1": "Artificial grass installation for Austin yards",
        "lede": "Austin summers are hard on St. Augustine and Bermuda. We pull out the tired lawn, build a proper base, and lay turf that looks like a lawn in its best week, every week.",
        "sections": [
            ("Why the base matters more than the turf", [
                "Most turf that ripples, sinks or puddles failed underneath, not on top. Central Texas soil swings between expansive clay that heaves when it's wet and thin caliche over limestone, and each one needs its own prep.",
                "On every install we dig out the existing grass and roots, grade for drainage away from the house, lay and compact a crushed-rock base in lifts, and add a weed barrier before the turf goes down. Seams are glued and nailed, edges are staked, and infill is brushed in so the blades stand up.",
            ]),
            ("Picking a turf that suits your yard", [
                "Blade shape, pile height and backing all change how turf looks and how hot it gets in the sun. We bring samples to the walkthrough so you can feel them on your own lawn, in your own light, rather than choosing from a photo.",
                "If the yard is mostly for looks, a softer, taller pile reads like a fresh-cut lawn. If kids and dogs are on it daily, a shorter, denser pile holds up better and is easier to rinse.",
            ]),
            ("What a typical install looks like", [
                "Most residential yards take one to three days once materials are on site. We mark sprinkler heads and utility lines first, cap or convert irrigation zones you no longer need, and haul off the old sod and spoils when we leave.",
            ]),
        ],
        "includes": ["Free on-site walkthrough and measured quote", "Sod and root removal with haul-off", "Graded, compacted crushed-rock base", "Weed barrier fabric", "Glued and nailed seams, staked edges", "Infill brushed in and final grooming", "Irrigation zones capped or converted"],
        "faqs": [
            ("How long does artificial grass last in Texas sun?", "Good residential turf usually lasts many years, but heat, foot traffic and pets all shorten that. We'll tell you the manufacturer's warranty on the exact product we quote so you're comparing like with like."),
            ("Will artificial grass get hot?", "Yes. Any synthetic surface gets warmer than living grass in direct summer sun. Lighter-colored infills, a quick rinse before play and some afternoon shade all help, and we'll talk through options at the walkthrough."),
            ("Do I need to keep my sprinkler system?", "Not for the turf itself. Most customers keep a zone or two for beds and trees and cap the zones that watered grass. We handle that during the install."),
        ],
    },
    {
        "slug": "pet-turf-dog-runs",
        "name": "Pet Turf & Dog Runs",
        "short": "No more muddy paws. Drainable turf built for dogs who use the yard hard.",
        "icon": "paw",
        "title": "Pet Turf and Dog Run Installation in Austin | TURFit",
        "desc": "Dog-friendly artificial turf and dog runs for Austin homes. Fast-draining backing, pet infill and a base built to rinse clean. TURFit, (512) 522-0663.",
        "h1": "Pet turf and dog runs that drain and rinse clean",
        "lede": "A dog wears a path along the fence, digs by the gate and turns every rain into mud on the couch. Pet turf fixes the mud. Building it to drain is what keeps it from smelling.",
        "sections": [
            ("Built to drain, not just to look green", [
                "Pet turf only works if liquid goes straight through. We use turf with a fully permeable backing, a clean open-graded base that lets water move, and grading that sends runoff away from the house and patio.",
                "Where dogs go most often, usually along the fence and near the back door, we pay extra attention to slope so those spots flush out with a hose instead of holding moisture.",
            ]),
            ("Infill and odor", [
                "Infill sits between the blades, keeps them upright and adds weight. For dog yards we recommend an infill made for pets that resists odor and doesn't hold heat as much as plain rubber crumb. We'll show you the options and what each costs.",
            ]),
            ("Dog runs and side yards", [
                "Narrow side yards are where dogs pace and where grass gives up first. We can turf the run, add a clean border at the fence line so there's nothing to dig under, and leave a hose bib within reach for quick rinses.",
            ]),
        ],
        "includes": ["Permeable, pet-rated turf", "Open-graded base for fast drainage", "Pet-specific infill options", "Fence-line edging to discourage digging", "Slope toward drains or beds, away from the house", "Simple care guide for your dog's yard"],
        "faqs": [
            ("Will pet turf smell?", "Solid waste gets picked up like on grass. Liquid drains through the backing and base, and a weekly rinse in summer keeps most yards fresh. A pet enzyme cleaner handles the busiest spots."),
            ("Can my dog dig through it?", "Turf is much harder to dig than dirt, and we stake the edges and secure the perimeter so there's no loose edge to pull at."),
            ("Is it safe for dogs' paws in summer?", "Turf gets hot in direct afternoon sun, like a patio does. Rinsing it, choosing a cooler infill and leaving a shaded area all help. We plan for that with you."),
        ],
    },
    {
        "slug": "drainage-problem-yards",
        "name": "Problem Yards: Mud, Shade & Drainage",
        "short": "Side yards that flood, shady spots grass won't grow in, slopes that wash out.",
        "icon": "drop",
        "title": "Turf for Muddy, Shady and Flooding Yards in Austin | TURFit",
        "desc": "TURFit fixes Austin yards where grass won't grow: flooded side yards, deep shade under live oaks and washed-out slopes. Graded base and drainage built in.",
        "h1": "Turf for the yard grass gave up on",
        "lede": "Every yard has that spot: the side yard that turns into a pond, the patch under the live oak where nothing grows, the slope that washes into the driveway. That's the work we like best.",
        "sections": [
            ("Side yards that flood", [
                "Water collects where the ground has settled or slopes the wrong way. Before any turf goes down we regrade, and where the ground needs more help we can add a gravel trench or route water to an existing drain. Then the turf and base let rain soak through instead of sitting on top.",
            ]),
            ("Shade under trees", [
                "Grass needs sun that big Austin shade trees don't leave behind. Turf doesn't. We work around roots carefully instead of cutting through them, keep the base shallow near the trunk, and leave mulch rings where the tree needs them.",
            ]),
            ("Slopes and washouts", [
                "On grades we step and compact the base so it doesn't creep downhill, and we anchor the turf more closely so heavy storms don't lift the edges.",
            ]),
        ],
        "includes": ["Site check for where water comes from and where it should go", "Regrading and base built for drainage", "Gravel trenches or drain tie-ins where needed", "Root-aware layout around trees", "Extra anchoring on slopes"],
        "faqs": [
            ("Does turf fix drainage on its own?", "No. Turf drains water through it, but the ground underneath still has to slope the right way. Grading and the base do the drainage work, so we plan those first."),
            ("Will turf hurt my tree?", "We keep heavy excavation and compaction away from the root zone and leave the trunk area open. If a tree is valuable to you, tell us and we'll design around it."),
        ],
    },
    {
        "slug": "putting-greens",
        "name": "Backyard Putting Greens",
        "short": "A short-game practice green that fits your yard, from one cup to a full chipping area.",
        "icon": "flag",
        "title": "Backyard Putting Green Installation in Austin | TURFit",
        "desc": "Custom backyard putting greens in Austin and Central Texas with contoured bases, real cups and fringe turf. Free walkthrough from TURFit.",
        "h1": "Backyard putting greens in Austin",
        "lede": "A green you can walk out to after dinner. We shape the base for real breaks, set cups where they make sense, and blend the fringe into the rest of your lawn.",
        "sections": [
            ("Shaped for real putts", [
                "A flat green gets boring fast. We contour the base with gentle breaks so you can practice uphill, downhill and side-hill putts, then compact it tight so the ball rolls true.",
            ]),
            ("Sized to your space", [
                "Some greens are a single cup by the patio. Others have several cups, a fringe of longer turf, and room to chip from the lawn. We'll mark it out on site so you can see the footprint before we dig.",
            ]),
        ],
        "includes": ["Contoured, compacted base", "Putting-surface turf and fringe", "Cups and flags", "Seamless blend into surrounding turf"],
        "faqs": [
            ("Can you add a green to an existing turf lawn?", "Often yes. We cut in the green area, rebuild the base for it and blend the edges. We'll check your existing turf at the walkthrough."),
        ],
    },
    {
        "slug": "play-areas",
        "name": "Play Areas & Patio Turf",
        "short": "Soft, clean ground under swing sets, around pools and between pavers.",
        "icon": "sun",
        "title": "Playground, Pool and Patio Turf in Austin | TURFit",
        "desc": "Artificial turf for play areas, pool surrounds and paver gaps in Austin homes. Optional cushion pad under swing sets. TURFit, (512) 522-0663.",
        "h1": "Turf for play areas, pool decks and patios",
        "lede": "Mulch gets tracked inside and grass under a swing set turns to dirt in a month. Turf stays put and stays green.",
        "sections": [
            ("Under swings and play sets", [
                "For play areas we can add a cushion pad under the turf to soften falls. Ask us about pad thickness for your play set's height, and check your equipment maker's guidance too.",
            ]),
            ("Around pools and between pavers", [
                "Turf strips between pavers and around pool decks keep things looking finished without weeds or dead grass. We cut each piece to fit and secure the edges so nothing curls.",
            ]),
        ],
        "includes": ["Optional cushion underlay", "Custom-cut turf for paver joints", "Pool-surround edging", "Clean transitions to patios and beds"],
        "faqs": [
            ("Is turf OK next to a pool?", "Yes. It drains, doesn't turn to mud, and keeps grass clippings out of the water. Chlorinated splash out is fine; rinse it occasionally."),
        ],
    },
]

HOME_FAQS = [
    ("What areas does TURFit serve?", "We're based in the Austin area and work across Travis County and Central Texas, including Round Rock, Cedar Park, Pflugerville, Georgetown, Leander, Lakeway and Dripping Springs. If you're nearby and not on the list, call us."),
    ("How fast can you install?", "Most residential yards take one to three days on site. Customers have told us it was about a week from first call to finished yard, depending on materials and weather."),
    ("How much does artificial turf cost?", "It depends on square footage, how much prep the ground needs, access to the yard and the turf you choose. We measure on site and give you a written quote, with no pressure to book."),
    ("Does my HOA have to allow artificial turf?", "Texas law stops HOAs from banning drought-resistant landscaping and water-conserving natural turf, but that section doesn't clearly cover synthetic grass. Most HOAs still need a plan submitted, so we'll give you a layout and product sheet for your application."),
    ("When can I call?", "Any time. Our line is open 24 hours a day, 7 days a week."),
]

POSTS = [
    {
        "slug": "artificial-turf-hoa-texas",
        "title": "Artificial turf and your Texas HOA: what the law says",
        "desc": "Can a Texas HOA stop you from putting in artificial grass? What Property Code 202.007 covers, what it doesn't, and how to get your turf plan approved.",
        "date": "2026-12-18",
        "body": [
            ("p", "If you live in one of Austin's many HOA neighborhoods, the first question about turf usually isn't which product to pick. It's whether the HOA will let you."),
            ("h2", "What Texas law protects"),
            ("p", "Section 202.007 of the Texas Property Code says a property owners' association can't include or enforce a rule that prohibits or restricts an owner from using drought-resistant landscaping or water-conserving natural turf. A rule that does is void."),
            ("p", "The same section lets the HOA require you to submit a description or plan for approval, so the result stays reasonably consistent with the neighborhood. The HOA can't unreasonably deny that plan or unreasonably call it aesthetically incompatible."),
            ("h2", "The catch: \"natural\" turf"),
            ("p", "The statute's turf wording is about water-conserving natural turf. It doesn't expressly name synthetic grass. Whether artificial turf counts as drought-resistant landscaping is something your HOA's documents and, if it comes to that, a lawyer would decide. Don't assume the law guarantees approval."),
            ("h2", "How to get a turf plan approved"),
            ("ul", ["Read your deed restrictions and architectural guidelines for anything about turf, front yards or landscaping materials.",
                    "Submit before you install. Include a site plan, the turf product sheet (color, pile height, backing) and photos of a sample.",
                    "Front yards get more scrutiny than backyards. Many HOAs that are strict out front are relaxed about backyards hidden by a fence.",
                    "Keep beds, trees and borders in the plan. Turf framed by plants reads as landscaping, not a carpet."]),
            ("p", "We put together the layout and product sheets for customers' HOA applications at no extra charge."),
        ],
        "sources": [("Texas Property Code § 202.007", "https://texas.public.law/statutes/tex._prop._code_section_202.007")],
    },
    {
        "slug": "austin-watering-rules-and-turf",
        "title": "Austin's watering rules and what they mean for your lawn",
        "desc": "Austin limits automatic sprinklers to one assigned day a week. Here's why lawns struggle under that schedule and how turf fits in.",
        "date": "2026-12-18",
        "body": [
            ("p", "Austin Water's drought plan limits automatic irrigation to a once-per-week schedule year-round, on an assigned day. When Highland Lakes storage drops, stricter stages can kick in. As of September 2025 the city was in its Conservation Stage."),
            ("h2", "Why once a week is tough on lawns"),
            ("p", "Turfgrass in full Texas sun can dry out well before its next watering day in July and August. Homeowners end up choosing between brown patches and hand-watering in the heat."),
            ("h2", "How much water is a lawn using?"),
            ("p", "One inch of water over one square foot is about 0.62 gallons. A 1,500 sq ft lawn that gets an inch a week uses roughly 935 gallons every watering day. Over a 26-week growing season, that's more than 24,000 gallons. Try your own numbers with the calculator on our home page."),
            ("h2", "Where turf fits"),
            ("p", "Turf doesn't need irrigation, though you'll rinse it now and then, especially with pets. Many customers keep drip lines for trees and beds and switch only the lawn zones off. Trees still need deep watering in drought, so don't turn everything off."),
            ("p", "Check your current stage and your assigned day on Austin Water's site before you change your controller."),
        ],
        "sources": [("Austin Water drought response", "https://www.austintexas.gov/water/austin-water-drought-response"),
                    ("Austin Water: Find your watering day", "https://www.austintexas.gov/department/find-your-watering-day")],
    },
    {
        "slug": "pet-turf-care-guide",
        "title": "Pet turf care: keeping a dog yard fresh in Texas heat",
        "desc": "A simple weekly and monthly routine for dog owners with artificial turf in Austin: rinsing, cleaners, infill and summer heat.",
        "date": "2026-12-18",
        "body": [
            ("p", "Pet turf is low maintenance, not no maintenance. A few minutes a week keeps it clean, cool and odor-free, even in an Austin August."),
            ("h2", "Every day"),
            ("ul", ["Pick up solid waste the way you would on grass.", "On hot afternoons, rinse a play area before letting the dog out to cool the surface."]),
            ("h2", "Every week in summer"),
            ("ul", ["Hose down the spots your dog uses most, working the water toward the drain side.", "Use a pet-safe enzyme cleaner on those spots if you notice any smell."]),
            ("h2", "Every month or two"),
            ("ul", ["Rake or power-broom the turf against the grain to lift matted blades.", "Top up infill in high-traffic areas if blades start lying flat.", "Clear leaves so they don't break down on the surface."]),
            ("h2", "When to call us"),
            ("p", "If water pools after rinsing, or an edge lifts where a dog digs, give us a call. Pooling usually means the base needs attention at that spot, and it's a quick fix if it's caught early."),
        ],
        "sources": [],
    },
]
