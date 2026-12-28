# All copy for ruralresidentialliving.com.au. Rebuild with: python3 build.py
UPDATED = "2026-12-27"
S = {  # sources, reused across guides
 'enhealth': ("Guidance on the use of rainwater tanks, enHealth", "https://www.cdc.gov.au/system/files/2025-10/enhealth-guidance-the-use-of-rainwater-tanks.pdf"),
 'nswrain': ("Rainwater tanks, NSW Health", "https://www.health.nsw.gov.au/environment/water/Pages/rainwater.aspx"),
 'yhrain': ("Rainwater, Your Home (Australian Government)", "https://www.yourhome.gov.au/water/rainwater"),
 'yhapp': ("Appliances and technology, Your Home (Australian Government)", "https://www.yourhome.gov.au/energy/appliances"),
 'nswmeter': ("Measuring your energy use, NSW Climate and Energy Action", "https://www.energy.nsw.gov.au/households/guides-and-helpful-advice/being-more-energy-efficient/measuring-your-usage/discover"),
 'dmo': ("Default Market Offer 2026-27 rates by network, Energy Bill Guide", "https://energybillguide.com.au/default-market-offer-2026-27/"),
 'buy': ("Before you buy rural property, NSW Government", "https://www.nsw.gov.au/regional-and-primary-industries/farm-management/before-you-buy-rural-property"),
 'singleton': ("On-site sewage management, Singleton Council", "https://www.singleton.nsw.gov.au/Development/Land-Environment-and-Heritage/On-site-Sewage-Management"),
 'hornsby': ("Septic tank and absorption trench manual, Hornsby Shire Council (PDF)", "https://www.hornsby.nsw.gov.au/__data/assets/pdf_file/0005/146957/Septic-Tank-and-Absorbtion-Trench-Manual-2020.pdf"),
 'wff': ("Wildlife friendly fencing, NSW Government", "https://www.nsw.gov.au/regional-and-primary-industries/natural-resource-management/biodiversity-on-farms/wildlife-friendly-fencing"),
 'wires': ("Wildlife friendly fencing, WIRES", "https://www.wires.org.au/wildlife-information/wildlife-friendly-fencing"),
 'lfw': ("Fencing wildlife habitat, Land for Wildlife note, Platt and Temby 1999 (PDF)", "https://www.swifft.net.au/resources/29_fencing%20wildlife%20habitat.pdf"),
 'wafence': ("Fencing for beginners, WA Department of Primary Industries", "https://www.agric.wa.gov.au/small-landholders-western-australia/fencing-beginners"),
 'lafence': ("Fences: your rights and obligations, Legal Aid NSW", "https://www.legalaid.nsw.gov.au/my-problem-is-about/my-neighbour/fences/your-rights-and-obligations"),
 'lafaq': ("Fences, boundaries and retaining walls FAQs, Legal Aid NSW", "https://www.legalaid.nsw.gov.au/lawprompt/legal-topics/neighbours/fences-boundaries-and-retaining-walls/fences-boundaries-and-retaining-walls-faqs"),
 'ncat': ("Dividing fences orders, NCAT", "https://ncat.nsw.gov.au/case-types/housing-and-property/dividing-fences/dividing-fences-orders.html"),
 'schn': ("Poisonous or harmful plants, Sydney Children's Hospitals Network", "https://www.schn.health.nsw.gov.au/fact-sheets/poisonous-or-harmful-plants"),
 'pic': ("Poisonous plants factsheet, NSW Poisons Information Centre", "https://www.poisonsinfo.nsw.gov.au/Factsheets/Poisonous-Plants-Factsheet.aspx"),
 'stockplants': ("Poisonous plants and livestock, NSW Government", "https://www.nsw.gov.au/regional-and-primary-industries/livestock/health-diseases/poisonous-plants"),
 'qldplants': ("Toxic plant species and symptoms, Business Queensland", "https://www.business.qld.gov.au/industries/farms-fishing-forestry/agriculture/rural-disaster-recovery/disaster-recovery-livestock/poison/toxic-plants"),
 'fireweed': ("Fireweed, NSW WeedWise", "https://weeds.dpi.nsw.gov.au/Weed/fireweed"),
 'rfs1050': ("10/50 vegetation clearing, NSW RFS", "https://www.rfs.nsw.gov.au/plan-and-prepare/1050-vegetation-clearing"),
 'rfsprop': ("Prepare your property factsheet, NSW RFS (PDF)", "https://www.rfs.nsw.gov.au/__data/assets/pdf_file/0006/187467/CE-2024-Factsheet-8-Prepare-Your-Property-V2-DIGI.pdf"),
 'rfsfarm': ("Guide to Farm Firewise, NSW RFS (PDF)", "https://www.rfs.nsw.gov.au/__data/assets/pdf_file/0019/9451/Guide-to-Farm-Firewise.pdf"),
 'rfssingle': ("Guidelines for single dwelling development applications, NSW RFS (PDF)", "https://www.rfs.nsw.gov.au/__data/assets/pdf_file/0017/4355/Guidelines-for-Single-Dwelling-Development-Applications.pdf"),
 'nswfire': ("Prepare your home for bushfire season, NSW Government", "https://www.nsw.gov.au/emergency/bushfire/prepare/prepare-your-home"),
 'llsfire': ("Managing native vegetation and bushfire emergencies, NSW Government", "https://www.nsw.gov.au/regional-and-primary-industries/native-vegetation-land-management/resources-and-guides/managing-native-vegetation-and-bushfire-emergencies"),
 'actsnake': ("Snakes, ACT Government", "https://www.act.gov.au/environment/animals-and-plants/animals/wildlife-management/snakes"),
 'vicsnake': ("Living with snakes, Victorian Government (PDF)", "https://www.wildlife.vic.gov.au/__data/assets/pdf_file/0034/549178/Living-with-snakes-fact-sheet.pdf"),
 'hdsnake': ("Snake bites, healthdirect", "https://www.healthdirect.gov.au/snake-bites"),
 'bccfox': ("Building a fox proof poultry pen, Brisbane City Council", "https://www.brisbane.qld.gov.au/clean-green/natural-environment-water/biodiversity-brisbane/wildlife-brisbane/pest-animals-invasive-species/european-red-fox/building-fox-proof-poultry-pen"),
 'pestsmart': ("Fencing for fox control, PestSmart", "https://pestsmart.org.au/toolkit-resource/fencing-for-fox-control/"),
 'lpic': ("Apply for a Property Identification Code, Local Land Services", "https://www.nsw.gov.au/departments-and-agencies/local-land-services/payments-and-permits/apply-for-a-property-identification-code"),
 'stocking': ("Stocking rates, NSW Government", "https://www.nsw.gov.au/regional-and-primary-industries/livestock/production/stocking-rates"),
 'handbook': ("Rural Living Handbook 2014, Local Land Services and councils (PDF)", "https://www.bathurst.nsw.gov.au/files/assets/public/v/1/council/natural-environment/2014_rural_living_handbook_lls_updated.pdf"),
 'blr': ("Basic landholder rights, WaterNSW", "https://www.waternsw.com.au/customer-services/water-licensing/basic-landholder-rights"),
 'damloc': ("Harvestable rights dams: where can they be built, WaterNSW (PDF)", "https://www.waternsw.com.au/documents/publications/customer-services/water-licensing/harvestable-rights-dams-where-can-they-be-built-factsheet.pdf"),
}
TOPICS = [
 ('start', "Buying and settling in"), ('water', "Water and waste"), ('energy', "Energy"),
 ('fences', "Fences and neighbours"), ('land', "Weeds and plants"), ('fire', "Bushfire"), ('animals', "Animals, wild and otherwise"),
]
# slug, topic, map feature, title, short name, dek, meta, answer, body, sources
G = []
def guide(**k): G.append(k)

guide(slug='buying-rural-property-checklist', topic='start', feat='gate', name="Before you buy", scope="NSW checks, useful anywhere",
 title="What to check before you buy a few acres",
 seo="Buying rural property: the checks to do first",
 meta="A working checklist for buying rural residential land: dwelling entitlement, legal access, water, septic, weeds, contamination and what to ask the council.",
 dek="A house in town comes with sewer, mains water and a street out the front. On acreage each of those is a question.",
 answer="Before exchange, confirm five things in writing: you can live there (dwelling entitlement), you can legally get there, where the water comes from, that the septic is approved, and what the land has been used for. Everything else can be fixed with money or time. Those five sometimes can't.",
 body='''
<h2>The five that can sink a purchase</h2>
<h3>1. Are you allowed to have a house on it?</h3>
<p>Not every rural lot carries the right to build a home. If the block is vacant, ask the council to confirm its <strong>dwelling entitlement</strong> in writing. If there is already a house, ask whether it was approved, along with the sheds and the granny flat. Work done without approval becomes your problem at settlement.</p>
<h3>2. Can you legally drive in?</h3>
<p>A track that everyone has used for thirty years is not the same as a right to use it. Ask your solicitor to check for rights of carriageway and easements, and whether the block touches a public road at all. While you're there, look for covenants and conservation agreements on the title. They stay with the land.</p>
<h3>3. Where does the water come from?</h3>
<p>Ask about tank capacity, dams, bores and any licences. Then do the sums for your own household with our <a href="/guides/rainwater-tank-size">tank size calculator</a>. If a dam is part of the appeal, read up on <a href="/guides/farm-dam-rules-nsw">what a dam is allowed to hold</a>.</p>
<h3>4. Where does the waste go?</h3>
<p>Most acreage homes treat sewage on site. Ask to see the current approval to operate and the pump-out or service records. Some councils, Singleton among them, will inspect the system for a buyer or a seller for a fee. It's cheap next to replacing a failed trench. Our <a href="/guides/septic-tank-care">septic guide</a> lists the signs of trouble you can spot yourself on inspection day.</p>
<h3>5. What was here before?</h3>
<p>Old cattle dips, farm rubbish dumps, chemical residues and mine shafts are real things on real blocks, and the seller may not be legally required to mention them. In NSW you can request a property information enquiry from Local Land Services covering rates, levies and chemical residue or disease restrictions. MinView shows mining history.</p>
<h2>What to look at when you walk it</h2>
<ul class="check">
<li>The fences. Walk the boundary, not just the house yard. Note who the neighbours are and what they run.</li>
<li>Weeds. Look for yellow flowers in winter and spring (<a href="/guides/fireweed-control">fireweed</a>), and for blackberry and lantana along the creek. Ask the council about any outstanding weed notices.</li>
<li>Rabbit diggings, fox scats and other signs of pests.</li>
<li>Erosion, bare ground, and wet patches downhill of the septic.</li>
<li>Bush close to the house, the slope below it, and whether a fire truck could get in, turn around and get out.</li>
<li>Phone signal. Stand at the kitchen bench and make a call.</li>
<li>Noise, dust and smell. Visit on a weekday as well as a Sunday. Quarries, sheds and trucks tend to rest on weekends.</li>
</ul>
<h2>What to ask the council</h2>
<ul class="check">
<li>The Section 10.7 planning certificate, and anything in it you don't understand.</li>
<li>Zoning, and whether what you want to do (horses, a home business, a second dwelling) is allowed there.</li>
<li>Whether the land is mapped as flood prone or bush fire prone.</li>
<li>Development applications nearby, including approved projects that haven't started.</li>
<li>The septic approval and its inspection history.</li>
</ul>
<h2>Put your plans in the contract</h2>
<p>The NSW Government's advice is that the contract should state your intended use and let you walk away if inquiries or tests turn up something unacceptable. That is a job for a solicitor or conveyancer who does rural work regularly. Ask how many acreage purchases they handled last year.</p>
<h2>Then be honest about time</h2>
<p>Mowing, weeds, fences, gutters and animals take a regular share of most weekends. Have a look at <a href="/calendar">a year of jobs on a small acreage</a> before you sign. If that list reads like fun, you'll probably be happy out here.</p>
''', src=['buy','singleton'], rel=['septic-tank-care','rainwater-tank-size','how-many-animals'])

guide(slug='rainwater-tank-size', topic='water', feat='tank', name="Tank size", scope="Australia-wide", calc='tank',
 title="How big should your rainwater tank be?",
 seo="Rainwater tank size calculator for acreage homes",
 meta="Work out what size rainwater tank an acreage home needs with a month-by-month calculator. Uses your roof area, rainfall and household size.",
 dek="One millimetre of rain on one square metre of roof is one litre. The rest is working out how long you need it to last.",
 answer="Your roof and your rainfall decide how much water you can ever have. Tank size only decides how much of it you can carry through a dry spell. Work out the yearly catch first: if your roof catches less than you use, no tank is big enough.",
 body='''
<h2>Work out yours</h2>
{{CALC}}
<h2>How the sum works</h2>
<p>Take a 200 square metre roof in a place that gets 650 mm a year. That's 200 × 650 = 130,000 litres. Some of it never reaches the tank: it wets the roof, blows off, spills over the gutter or goes out through the first flush diverter. The calculator starts by assuming 85 per cent makes it, which leaves about 110,000 litres.</p>
<p>Now the other side. enHealth, the national environmental health body, puts indoor use in homes on mains water at roughly 100 to 200 litres per person per day. Four people at 150 litres use 219,000 litres a year, about double what that roof can catch. They'd need a bigger roof, a lighter habit, or carted water.</p>
<p>That is the most common surprise in tank water, and it's why the calculator shows catch and use side by side before it says anything about tank size.</p>
<h2>Three ways to close the gap</h2>
<ol>
<li><strong>Add roof.</strong> Sheds count. A 100 square metre shed in the same district adds about 55,000 litres a year, usually for the price of gutters and pipe.</li>
<li><strong>Use less indoors.</strong> Showers, the washing machine and leaking toilets are the usual places to look. Households on tanks tend to get careful quickly.</li>
<li><strong>Split your water.</strong> Keep tank water for the house and use dam or bore water for the garden, stock and firefighting.</li>
</ol>
<h2>Leave some for fire</h2>
<p>If you're building in a bush fire prone part of NSW, you may need a dedicated reserve on top of household supply. The RFS guideline for new single dwellings is 10,000 litres on lots between 1,000 square metres and one hectare, and 20,000 litres on anything larger. The <a href="/guides/bushfire-prep-acreage">bushfire guide</a> covers the fittings.</p>
<h2>What the calculator can't tell you</h2>
<p>It uses average months, and droughts are not average. Open the monthly rainfall, cut every month by a third and see what happens. If the answer frightens you, find out who carts water in your area and what they charge before you need them. Local rainfall also varies over short distances, so use the nearest <a href="https://www.bom.gov.au/climate/data/">Bureau of Meteorology station</a> to your place, not the nearest city.</p>
''', src=['yhrain','enhealth','rfssingle',("Climate averages for Singleton STP, Scone Airport, Orange Airport and Bendigo Prison, Bureau of Meteorology","https://www.bom.gov.au/climate/data/")], rel=['safe-tank-water','farm-dam-rules-nsw','bushfire-prep-acreage'])

guide(slug='safe-tank-water', topic='water', feat='tap', name="Drinking tank water", scope="Australia-wide",
 title="Keeping tank water safe to drink",
 seo="Is tank water safe to drink? Upkeep and treatment",
 meta="How to keep rainwater safe to drink: gutters, first flush, screens and sludge, how much chlorine to add, who should boil it, and what to do after a bushfire.",
 dek="Most of the work happens on the roof and in the gutters, well before the water reaches a glass.",
 answer="Rainwater that is clear and has little taste or smell is probably safe for most people, according to NSW Health. Keep the roof and gutters clean, throw away the first run-off, and screen every opening. Very young children, older people and anyone with a weakened immune system should be more careful.",
 body='''
<h2>Who should take extra care</h2>
<p>NSW Health advises elderly people and very young children to use only boiled or bottled water. People with a weakened immune system, including those having cancer treatment or dialysis and transplant recipients, should talk to their doctor before drinking rainwater. If someone in the house gets an upset stomach you can't explain, boil the water until you know more.</p>
<h2>The upkeep that matters</h2>
<table><thead><tr><th>Job</th><th>How often</th></tr></thead><tbody>
<tr><td>Empty the first flush diverter</td><td>After every rain</td></tr>
<tr><td>Clear gutters and roof, trim overhanging branches</td><td>Every 3 to 4 months</td></tr>
<tr><td>Check the tank for sludge</td><td>Every 6 to 12 months</td></tr>
<tr><td>Check screens on inlets and overflows</td><td>Clean regularly, inspect at least yearly</td></tr>
<tr><td>Replace the UV lamp, if you have one</td><td>Usually every 9 to 12 months</td></tr>
</tbody></table>
<p>For an average roof, enHealth suggests sending the first 20 to 25 litres to waste. That first run-off carries most of the dust, leaves and droppings. Screens should be insect-proof, with mesh of about 1 mm, on overflows as well as inlets.</p>
<p><strong>Don't climb into the tank to clean it.</strong> People have died in tanks. Hire a professional.</p>
<h2>Look at the roof itself</h2>
<p>Lead flashing without a coating, tar-based coatings, exposed treated timber and lead paint should not drain to a drinking tank. If you have an asbestos roof, leave it undisturbed and never pressure clean it. In the house, take drinking water from the cold tap only, because hot water picks up more metal from the plumbing.</p>
<h2>If you need to disinfect</h2>
<p>The published dose for 1,000 litres of water is either of these:</p>
<ul><li><strong>40 mL</strong> of liquid sodium hypochlorite (12.5 per cent), or</li><li><strong>7 g</strong> of granular calcium hypochlorite (65 to 75 per cent).</li></ul>
<p>So a tank holding 20,000 litres needs 800 mL of the liquid. Dose for the water in the tank today, not its full size. Mix in a plastic bucket outdoors, always adding chlorine to water and never the reverse. Stir it through and let it stand for at least two hours. A pool test kit should show at least 0.5 mg/L of free chlorine 30 minutes after dosing. NSW Health suggests waiting 24 hours before using the water if you can.</p>
<p>Check the label before you buy. <strong>Stabilised pool chlorine is not suitable</strong> for tanks.</p>
<p>A UV unit is the hands-off choice. Get one with a sensor that tells you the lamp is working, and put a filter in front of it.</p>
<h2>Fires, crop dusting and dead birds</h2>
<p>Disconnect the downpipe when there's fire nearby or spraying next door. Afterwards, get the ash off the roof and let the first rain go to waste before you reconnect. If you find dead birds on the roof, don't handle them bare-handed. Call the Emergency Animal Disease Hotline on <a href="tel:1800675888">1800 675 888</a>.</p>
''', src=['nswrain','enhealth'], rel=['rainwater-tank-size','bushfire-prep-acreage','septic-tank-care'])

guide(slug='septic-tank-care', topic='water', feat='septic', name="Septic care", scope="NSW rules, care tips anywhere",
 title="Looking after a septic system so it lasts",
 seo="Septic tank maintenance: a plain guide for owners",
 meta="How to look after a septic tank or aerated system: when to pump it out, what kills it, warning signs in the yard, and the council approval you need in NSW.",
 dek="If you've moved from town, this is the most expensive thing on the block that nobody showed you how to use.",
 answer="Have the tank checked every year or two and pumped out every three to five years. Spread your washing over the week, keep fat and wipes out of it, and keep vehicles and animals off the trench. In NSW you also need a council approval to operate the system.",
 body='''
<h2>What is actually buried out there</h2>
<p>In a standard septic system, solids settle in a tank and the liquid runs out to a trench, where soil finishes the job. An aerated system (AWTS) adds air and disinfection, then usually waters a set patch of garden. The soil is doing half the work in both, so where you park and what you plant matters as much as what you flush.</p>
<h2>The routine</h2>
<ul class="check">
<li><strong>Septic tank:</strong> inspect every one to two years, pump out every three to five. A big family on a small tank is at the short end.</li>
<li><strong>Aerated system:</strong> serviced every three to four months by someone your council approves. Leave the power on, even when you go away.</li>
<li><strong>Trench or irrigation area:</strong> mow it and take the clippings off.</li>
</ul>
<p>Don't wait for a problem before you pump. Once solids have washed out and clogged the trench, emptying the tank may not bring it back.</p>
<h2>What kills a system</h2>
<ul>
<li><strong>Washing day.</strong> Three or four loads in quick succession can flood the tank and trench. One load a day is much kinder.</li>
<li><strong>Fat and oil</strong> down the sink.</li>
<li><strong>Wipes, tampons, paper towel, condoms and cat litter.</strong> None of it breaks down, and you pay to pump it out.</li>
<li><strong>A running toilet.</strong> It sends water through day and night.</li>
<li><strong>Weight on the trench.</strong> No cars, no horses, no paving, no pile of topsoil.</li>
<li><strong>Thirsty trees.</strong> Hornsby Council suggests keeping small trees at least 5 metres away and large ones 20 metres.</li>
</ul>
<h2>Warning signs</h2>
<p>Look for a rotten egg smell, soggy ground, a strip of suspiciously lush dark grass below the trench, or toilets that drain slowly. If water is pooling, keep kids and pets away and call a licensed plumber. Covering the wet patch with soil hides it and makes it worse.</p>
<h2>The paperwork in NSW</h2>
<p>You need council approval to install a system and a separate <strong>approval to operate</strong> it. How long it lasts depends on the council: Hornsby renews every three years, while Singleton issues approvals for one year and extends them if there are no issues. Inspections depend on risk. At Singleton, high-risk systems are looked at yearly and low-risk ones every five years or more.</p>
<p>If you've just bought, ring the council and ask whether your system is registered. Running an unregistered one can bring a fine, and the council will often have a plan showing where the tank and trench are. Print it out and keep it with the house papers.</p>
''', src=['hornsby','singleton'], rel=['buying-rural-property-checklist','safe-tank-water','poisonous-garden-plants'])

guide(slug='farm-dam-rules-nsw', topic='water', feat='dam', name="Dam rules", scope="NSW only",
 title="Do you need a licence for a dam in NSW?",
 seo="Farm dam rules in NSW: when you need a licence",
 meta="NSW landholders can catch 10% of run-off in a dam without a licence. How the harvestable right works, where dams can go, and how to keep dam water clean.",
 dek="You can usually catch some of the rain that falls on your place. How much, and where, is set by law.",
 answer="In most of NSW you can hold up to 10 per cent of your land's average yearly run-off in dams without a licence. It applies to all your dams added together, and they can't sit on or within 40 metres of a larger stream. The council may still want a say.",
 body='''
<h2>The harvestable right in plain terms</h2>
<p>NSW gives landholders a <strong>harvestable right</strong>. In coastal and central inland catchments it covers up to 10 per cent of the average run-off from your land, for any purpose. In the Western Division it covers all of it. Your limit is called the <em>maximum harvestable right dam capacity</em>, and WaterNSW has an <a href="https://mhrcalculator.waternsw.com.au/main.jsp">online calculator</a> that works it out for your address.</p>
<p>Two points catch people out:</p>
<ul>
<li><strong>The limit is on capacity, not on water.</strong> A dam that has never filled still counts at its full size.</li>
<li><strong>Existing dams come off the total.</strong> If your limit is 2 megalitres and there's already a 1.5 megalitre dam, you have half a megalitre left.</li>
</ul>
<p>To give a sense of scale, WaterNSW's own worked example is a 60 hectare property with a limit of 7.8 megalitres. A small residential block will come out at a small fraction of that.</p>
<h2>Where a dam can go</h2>
<p>Hillsides, gullies and minor streams that don't flow permanently are fine. You can't build on, or within 40 metres of, a third-order stream or larger, or within 3 kilometres upstream of a listed Ramsar wetland.</p>
<p>Stream order sounds technical but it's just counting. A gully at the top of a catchment is first order. Two of those meeting make a second-order stream. Two second-order streams meeting make a third-order one, and that's where you have to stop.</p>
<h2>When you do need approval</h2>
<ul>
<li>Your dams together go over the limit. You'll need a licence for the extra volume and an approval for the dam.</li>
<li>You want a bore. Taking groundwater for the house and stock doesn't need a licence, but constructing the bore does need an approval first.</li>
<li>The council requires consent for the earthworks. Ask before you book the excavator.</li>
</ul>
<p>Call WaterNSW on <a href="tel:1300662077">1300 662 077</a> if you've bought a place with dams and don't know where you stand.</p>
<h2>Looking after the one you have</h2>
<ul class="check">
<li>Fence stock out and water them from a trough. The banks hold together and the water stays cleaner.</li>
<li>Leave an unfertilised grass strip where run-off enters. It helps keep blue-green algae down.</li>
<li>Keep grass growing on the spillway.</li>
<li><strong>Don't plant trees on the dam wall.</strong> Put native plants around the rest of the edge instead.</li>
<li>Don't drink it untreated.</li>
</ul>
<p>If you have small children, fence the dam before you do anything else on this list.</p>
''', src=['blr','damloc','handbook'], rel=['rainwater-tank-size','how-many-animals','bushfire-prep-acreage'])

guide(slug='cut-power-bill-acreage', topic='energy', feat='solar', name="Power bills", scope="Australia-wide", calc='power',
 title="Finding what's really running up your power bill",
 seo="Cut your power bill: appliance running cost calculator",
 meta="Find out what each appliance costs to run with a simple calculator, see where household energy goes, and learn which acreage extras to check first.",
 dek="Acreage homes run things that town houses don't: pressure pumps, bore pumps, septic aerators, electric fences and a second fridge in the shed.",
 answer="Heating and cooling take about 40 per cent of household energy, so start there. Then measure the things that never switch off. A steady 100 watts costs around $300 a year at typical regional NSW rates.",
 body='''
<h2>Cost any appliance</h2>
{{CALC}}
<h2>Where the energy goes</h2>
<p>Your Home, the Australian Government's housing guide, gives these averages for household energy use:</p>
<div class="bars" role="img" aria-label="Share of household energy use: heating and cooling 40 per cent, all appliances and equipment 25 per cent, fridges and freezers 7 per cent, TVs and entertainment 5 per cent, standby power 3 per cent">
<div style="--v:40"><span>Heating and cooling</span><b>40%</b></div><div style="--v:25"><span>All appliances and equipment</span><b>25%</b></div><div style="--v:7"><span>Fridges and freezers</span><b>7%</b></div><div style="--v:5"><span>TVs and entertainment</span><b>5%</b></div><div style="--v:3"><span>Standby power</span><b>3%</b></div></div>
<p class="note">Fridges, TVs and standby sit inside or overlap the appliances figure, so these don't add up to 100.</p>
<p>A pool pump can take up to 18 per cent in homes that have one, and a clothes dryer up to 10 per cent with heavy use.</p>
<h2>The acreage extras</h2>
<ul>
<li><strong>The shed fridge.</strong> A 2-star 400 litre fridge uses about 540 kWh a year against 320 for a 4-star one. Old ones in hot sheds can do worse. Do you need it on all year?</li>
<li><strong>The pressure pump.</strong> If it kicks in when nobody is using water, you have a leak. You're paying for the power as well as losing the water.</li>
<li><strong>The septic aerator.</strong> It has to stay on. Know what it costs so you stop suspecting it.</li>
<li><strong>Bore and dam pumps.</strong> Run them in the middle of the day if you have solar, or off peak if you're on time of use.</li>
</ul>
<h2>How to measure it</h2>
<p>A plug-in power meter can cost as little as $20. Leave it on a fridge for at least 24 hours, because the motor cycles on and off. For everything else, read your main meter before bed and again when you get up. What was used overnight is what your house costs to do nothing.</p>
<h2>Cheap fixes, roughly in order</h2>
<ol>
<li>Wash clothes in cold water. It cuts the energy by about half in a front loader and more in a top loader.</li>
<li>Give the fridge room to breathe. Poor airflow behind it can add 15 per cent or more. Each degree colder than you need adds about 5 per cent.</li>
<li>Switch off what's on standby at the wall. It makes up about 6 per cent of household electricity.</li>
<li>Hang the washing out. You have the room.</li>
<li>Check what tariff you're on, then ask your retailer for a better one.</li>
</ol>
<h2>If the power goes out</h2>
<p>With no mains water, no power means no pump, so no taps, no toilets and no fire hose. Work out now how you'd get water from the tank. A petrol pump or a low tap on the tank both do it.</p>
<p>Prices used here: the 2026-27 default offer caps, including GST, are 35.01 cents per kWh on Essential Energy's network, which covers most of regional NSW, and 33.14 cents on Ausgrid's. Your own bill will show your rate.</p>
''', src=['yhapp','nswmeter','dmo'], rel=['rainwater-tank-size','septic-tank-care','bushfire-prep-acreage'])

guide(slug='wildlife-friendly-fencing', topic='fences', feat='bushfence', name="Wildlife fencing", scope="Australia-wide",
 title="Fences that hold stock and let wildlife through",
 seo="Wildlife friendly fencing for kangaroos and stock",
 meta="How to build or fix a rural fence that holds stock without trapping kangaroos, gliders and owls: wire choice, heights, gaps and cheap retrofits.",
 dek="Barbed wire on the top strand is the part that does the damage, and it's also the easiest part to change.",
 answer="Use plain wire on at least the top two strands and the bottom one. Leave a gap underneath, keep the top low enough to jump, and make the top wire easy to see at night. More than 75 Australian species regularly get caught in fences.",
 body='''
<h2>Start with what the fence is for</h2>
<p>Holding cattle, keeping a dog in and marking a boundary are three different fences. Cattle push much harder than sheep, so they need a stronger build. Along a bush edge with no stock, you may not need a fence at all. WIRES suggests a line of native trees can do the job.</p>
<h2>A design that works</h2>
<table><thead><tr><th>Part</th><th>What the NSW Government suggests</th></tr></thead><tbody>
<tr><td>Wire</td><td>Five or six strands of plain high-tensile wire</td></tr>
<tr><td>Barbs</td><td>None. If you must, keep them off the top two strands</td></tr>
<tr><td>Bottom wire</td><td>Loose, about 30 cm off the ground</td></tr>
<tr><td>Height</td><td>About 90 cm</td></tr>
<tr><td>Posts</td><td>About 5 m apart</td></tr>
</tbody></table>
<p>The same page has a video that shows a taller version, about 1.25 metres with a 50 cm gap underneath so wombats and echidnas can pass. Low enough to jump and high enough to crawl under is the principle. Your stock decide where in that range you land. An electric wire can hold animals that would lean on a plain one.</p>
<h2>Fixing the fence you already have</h2>
<ol>
<li><strong>Find the hot spots.</strong> Look for fur, feathers and bent wire. Ridge lines, water, feed trees and the gaps between patches of bush are the usual places.</li>
<li><strong>Swap the top two strands and the bottom one for plain wire.</strong> This is the cheapest lasting fix.</li>
<li><strong>Cover what you can't swap.</strong> Split poly pipe clips over barbs. It suits short sections and won't last forever.</li>
<li><strong>Make it visible.</strong> Put metal or reflective tags on the top wire at least every 30 cm, or run white electric tape or sighter wire. Gliders and owls hit fences because they can't see them.</li>
</ol>
<h2>Building it to last</h2>
<ul>
<li>Keep lines straight. Every corner needs its own strainer assembly, which is where the money goes.</li>
<li>Set end posts at least a metre in the ground.</li>
<li>Don't thread wire through the holes in steel posts, because it strips the galvanising. Tie it on.</li>
<li>Along a creek, run the fence with the flow and set it well back. About 20 metres each side is a good minimum if you have the land.</li>
<li>Take the old wire away. Loose coils in long grass catch animals and slashers.</li>
</ul>
<h2>If you find an animal caught</h2>
<p>Don't try to pull it free. Keep people and dogs back and ring WIRES on <a href="tel:1300094737">1300 094 737</a> at any hour, or your local rescue group. <strong>Never touch a flying-fox.</strong></p>
<p>Sharing the fence with someone next door? Read <a href="/guides/dividing-fences-nsw">who pays for a dividing fence</a> before you order wire.</p>
''', src=['wff','wires','lfw','wafence'], rel=['dividing-fences-nsw','how-many-animals','fox-proof-chicken-coop'])

guide(slug='dividing-fences-nsw', topic='fences', feat='sharedfence', name="Who pays for a fence", scope="NSW only",
 title="Who pays for the fence between you and next door?",
 seo="Dividing fences in NSW: who pays and what to do",
 meta="In NSW neighbours usually split the cost of a dividing fence. How fencing notices work, what counts as sufficient, and what to do if you can't agree.",
 dek="In NSW the usual answer is half each. The arguments start over half of what.",
 answer="Neighbours normally split the cost of a fence that is good enough for the place, called a sufficient dividing fence. If you want something better, you usually pay the difference. Get agreement in writing, or serve a fencing notice, before any work starts.",
 body='''
<h2>What counts as sufficient</h2>
<p>There's no set design. It depends on the fence that's there now, how both properties are used, what's normal in the area, privacy, and council rules. A sufficient fence between two paddocks might be stock wire. Between two house yards, it probably isn't.</p>
<p>If your neighbour runs cattle and you want to keep a dog in, you may each have a different fence in mind. The simplest deal is usually to agree on the basic fence, split that, and have whoever wants the extra pay for the extra.</p>
<h2>When it isn't half each</h2>
<ul>
<li><strong>You want better than sufficient.</strong> You pay the difference.</li>
<li><strong>Somebody broke it.</strong> Whoever damaged it, on purpose or by carelessness, usually pays to fix it.</li>
<li><strong>Your neighbour is a public authority.</strong> Councils and other public authorities don't have to contribute. That matters if you back onto a reserve.</li>
<li><strong>You already built it.</strong> If you went ahead without agreement or an order, you generally can't send a bill afterwards. Urgent repairs are the exception.</li>
</ul>
<h2>How to go about it</h2>
<ol>
<li><strong>Talk first.</strong> Walk the line together. Take a quote with you.</li>
<li><strong>Write it down.</strong> An email covering the type, height, position, cost and who pays what will do.</li>
<li><strong>If that fails, serve a fencing notice.</strong> It should set out where the fence will go, what kind it will be or what repairs are needed, the estimated cost and each side's share. Attach the quote.</li>
<li><strong>Wait a month.</strong> Use it. Your neighbour can get their own quote, and mediation is an option.</li>
<li><strong>Apply for an order.</strong> If a month passes without agreement, either of you can go to NCAT or the Local Court. They can decide the line, the type of fence, who pays, and when it has to be done.</li>
</ol>
<h2>Not sure where the boundary is?</h2>
<p>Rural fences wander, and an old one is no proof of the line. If you can't agree, one of you can serve a boundary notice. The other then has seven days to peg the line or hire a registered surveyor. Survey costs are usually shared. On a long rural boundary, sorting this out before the strainers go in is much cheaper than after.</p>
<h2>Trees on the line</h2>
<p>Trees can be trimmed or removed to clear a fence line, but if more than half of a tree is on the neighbour's side you need their consent. Check for council tree protection first. For clearing native vegetation on rural land, ask Local Land Services as well.</p>
<p class="note">This is general information about NSW, not legal advice. Every other state has its own fencing law. Legal Aid NSW can point you to help.</p>
''', src=['lafence','lafaq','ncat','llsfire'], rel=['wildlife-friendly-fencing','buying-rural-property-checklist','bushfire-prep-acreage'])

guide(slug='poisonous-garden-plants', topic='land', feat='garden', name="Poisonous plants", scope="Australia-wide",
 title="Garden plants that are poisonous to people and animals",
 seo="Poisonous garden plants in Australia: people and stock",
 meta="Common Australian garden plants that can poison children, adults, horses and cattle, what to do if someone eats one, and why clippings are a risk to stock.",
 dek="Old country gardens are full of them. Most are fine to keep once you know which they are and who can reach them.",
 answer="If someone may have eaten a poisonous plant, call the Poisons Information Centre on 13 11 26 straight away and don't wait for symptoms. If they collapse, can't breathe properly or have a seizure, call 000. For stock, the biggest risk is garden clippings thrown over the fence.",
 body='''
<div class="alert"><h2>If someone has eaten or touched one</h2>
<ul><li><strong>Swallowed:</strong> take any pieces out of the mouth, rinse it with water, and ring <a href="tel:131126">13 11 26</a>.</li>
<li><strong>On the skin:</strong> wash gently under running water.</li>
<li><strong>In the eye:</strong> flush with running water. The Poisons Information Centre says 20 minutes.</li>
<li><strong>Trouble breathing, collapse or a seizure:</strong> ring <a href="tel:000">000</a>.</li></ul>
<p>Keep a piece of the plant or take a photo, so you can describe it.</p></div>
<h2>Plants to know in the garden</h2>
<table><thead><tr><th>Plant</th><th>What's dangerous</th></tr></thead><tbody>
<tr><td>Pink oleander</td><td>All parts are highly toxic. Affects people and stock</td></tr>
<tr><td>Yellow oleander</td><td>All parts, and the smoke if you burn it</td></tr>
<tr><td>Angel's trumpet</td><td>All parts</td></tr>
<tr><td>Foxglove</td><td>All parts. Can affect the heart</td></tr>
<tr><td>Castor oil plant</td><td>All parts, seeds worst if chewed or crushed</td></tr>
<tr><td>White cedar</td><td>All parts. The berries are the main risk to stock</td></tr>
<tr><td>Deadly nightshade</td><td>All parts</td></tr>
<tr><td>Euphorbias, including poinsettia and crown of thorns</td><td>Milky sap causes severe pain and can injure eyes</td></tr>
<tr><td>Peace lily, dumb cane, devil's ivy, caladium</td><td>Crystals that cause pain and swelling in the mouth</td></tr>
<tr><td>Rhubarb</td><td>The leaves. Cooked stems are fine</td></tr>
<tr><td>Rhus tree and some grevilleas</td><td>Skin reactions from touching them</td></tr>
</tbody></table>
<p>This list is not complete, and neither is anyone else's. If a plant isn't on it, that doesn't make it safe. The same goes for wild mushrooms: safe and deadly ones can't be reliably told apart by looking.</p>
<h2>Plants that kill stock</h2>
<ul>
<li><strong>Oleander.</strong> As few as five leaves can kill a cow.</li>
<li><strong>Yew.</strong> Sudden death from heart failure in cattle, sheep, pigs and horses.</li>
<li><strong>Green cestrum.</strong> All parts poison cattle, sheep, horses, pigs, poultry, pets and people. It's often found along creeks and around old house sites.</li>
<li><strong>Mother-of-millions.</strong> Affects livestock and dogs, mostly when it flowers from May to October.</li>
<li><strong>Prunus species and sugar gum.</strong> These can release cyanide. Prunus includes plum, peach and cherry.</li>
<li><strong>Lantana.</strong> Causes jaundice and severe sunburn in stock.</li>
<li><strong>Rhododendrons and azaleas.</strong> Gut and breathing trouble.</li>
</ul>
<p>In the paddock, look for <a href="/guides/fireweed-control">fireweed</a>, Paterson's curse and St John's wort too.</p>
<h2>The clippings problem</h2>
<p>Animals often leave a poisonous shrub alone while it's growing. Cut it and let it wilt, and some kinds get both tastier and more toxic. That's how a tidy-up on a Sunday kills a horse on Monday. Never feed out clippings you can't name, ask your neighbours not to either, and keep hungry stock away from garden fences.</p>
<h2>Do you have to pull them out?</h2>
<p>Usually not. Move the risky ones out of reach of toddlers, dogs and paddocks. Wear gloves and eye protection to prune them. Bag the waste, and <strong>don't burn oleander</strong>. Some of them, green cestrum included, are also weeds you may have to control. Check your duties on <a href="https://weeds.dpi.nsw.gov.au/">NSW WeedWise</a>.</p>
<p>Stuck on what something is? Take a branch with leaves, flowers or fruit to a local nursery, in a sealed bag.</p>
''', src=['schn','pic','stockplants','qldplants'], rel=['fireweed-control','how-many-animals','snakes-around-the-house'])

guide(slug='fireweed-control', topic='land', feat='fireweed', name="Fireweed", scope="NSW focus",
 title="Getting on top of fireweed",
 seo="Fireweed control on small acreage: what works when",
 meta="How to identify and control fireweed on a small acreage: hand pulling, when to slash, when to spray, which animals it harms, and your duties in NSW.",
 dek="A few yellow daisies this winter can be a paddock full in two years. On a small block, you can still win by hand.",
 answer="Pull it by hand while there's not much, wearing gloves, and bag every plant because pulled flowers still set seed. Do it before it flowers if you can. Over the long run, thick pasture in autumn does more than anything you spray.",
 body='''
<h2>Is it fireweed?</h2>
<ul>
<li>10 to 60 cm tall and well branched.</li>
<li>Bright green, narrow, fleshy leaves that clasp the stem.</li>
<li>Small yellow daisies, 1 to 2 cm across, with up to 15 petals.</li>
<li>Usually 21 small green bracts in the cup under the flower. Counting them is the test worth doing.</li>
</ul>
<p>There is a native lookalike, variable groundsel, that tends to grow in undisturbed bush where fireweed usually doesn't. If yours is in the bush and not the paddock, get it identified before you pull it. Your council weeds officer will usually help.</p>
<h2>Why it gets away from you</h2>
<p>One plant can make up to 18,000 seeds. Seedlings can flower six to ten weeks after they come up. About 15 per cent of the seed can lie dormant for more than ten years. On the other hand, most seed drops within 5 metres of the plant, and seed buried deeper than 2 cm rarely comes up. So the patch you clear and keep covered with grass does stay mostly clear.</p>
<h2>What to do, by season</h2>
<table><thead><tr><th>When</th><th>What works</th></tr></thead><tbody>
<tr><td>Late summer to autumn</td><td>Rest paddocks and get grass cover up before seedlings arrive</td></tr>
<tr><td>Late autumn</td><td>The best time to spray, when most seedlings are up and small</td></tr>
<tr><td>Winter</td><td>Walk the paddock every couple of weeks and pull. Spraying works less well by late winter</td></tr>
<tr><td>Early spring</td><td>Slash only if fewer than a quarter of plants are flowering, and repeat</td></tr>
<tr><td>Late spring</td><td>Don't slash. It can make plants regrow and survive summer. Pull and bag instead</td></tr>
</tbody></table>
<p>Keep stock off slashed areas for two weeks. If you use a herbicide, follow the label and its withholding period. WeedWise lists which products are registered and what each one does to your clover.</p>
<h2>What it does to animals</h2>
<p>Fireweed contains alkaloids that damage the liver, and the damage can't be undone. Horses are the worst affected, then cattle. Sheep and goats cope with far more, but not with an endless supply. Most animals avoid it when there's something better to eat, so the danger comes with bare paddocks, hungry or new stock, and <strong>hay</strong>. They can't pick it out of a bale, so ask where hay was cut before you buy it.</p>
<h2>Your legal duty</h2>
<p>Everyone in NSW has a general duty to deal with weed risks they know about, and fireweed can't be sold or traded. Some regions go further. In the Central West and Riverina, and most of the Central Tablelands, you're expected to eradicate it and tell the local weeds authority if you find it. Look up your region on WeedWise.</p>
<h2>A plan for a small block</h2>
<ol>
<li>Clear the driveway, gate and yards first. Those spread it.</li>
<li>Work from the clean end of the paddock toward the bad patch.</li>
<li>Carry a feed bag and gloves whenever you check the animals.</li>
<li>Feed new hay in one spot and watch what grows there.</li>
<li>Do it again next year. It gets easier.</li>
</ol>
''', src=['fireweed'], rel=['poisonous-garden-plants','how-many-animals','buying-rural-property-checklist'])

guide(slug='bushfire-prep-acreage', topic='fire', feat='bush', name="Bushfire prep", scope="NSW rules, prep anywhere",
 title="Getting an acreage ready for bushfire season",
 seo="Bushfire preparation for acreage: a working list",
 meta="How to prepare a small acreage for bushfire: around the house, water and pumps, access for trucks, animals, and what you can clear under the 10/50 rule.",
 dek="You have more to protect than a house in town, more ways to do it, and a longer wait for the truck.",
 answer="Clear around the house, make sure your water works without mains power, make it easy for a fire truck to get in and turn around, and pick a paddock for the animals. Then write down when you'll leave. Do it before spring.",
 body='''
<div class="alert"><p><strong>In an emergency call <a href="tel:000">000</a>.</strong> For fire information in NSW, use Hazards Near Me or ring the RFS on <a href="tel:1800679737">1800 679 737</a>. This page is for the months before.</p></div>
<h2>Around the house</h2>
<ul class="check">
<li>Clean the gutters, and fit metal guards if trees are near.</li>
<li>Fix broken or missing tiles, and close gaps in walls and around doors.</li>
<li>Put fine metal mesh on windows, doors and vents.</li>
<li>Enclose the space under the house and verandah, or keep it empty.</li>
<li>Keep the grass short, and prune whatever hangs over the roof.</li>
<li>Move firewood, mulch, doormats and outdoor furniture away from walls.</li>
<li>Point gas bottle outlets away from the house.</li>
</ul>
<h2>Water that works when the power doesn't</h2>
<p>Expect to lose power. A pressure pump that runs on mains won't help you then. You want stored water, a petrol or diesel pump, and hoses that reach the front and back of the house. Run the pump every month through summer and make sure everyone at home can start it.</p>
<p>For new homes in bush fire prone areas, the RFS guideline gives a useful target even if yours is old:</p>
<ul><li>10,000 litres in reserve on lots from 1,000 square metres to a hectare, and 20,000 litres above that.</li>
<li>A 65 mm Storz outlet with a metal ball valve, on the side away from the bush, so a truck can connect.</li>
<li>Metal pipes and taps above ground. Plastic ones melt.</li></ul>
<p>If you have a tank, dam or pool a crew could use, put a Static Water Supply (SWS) sign at the gate.</p>
<h2>Can a truck get in?</h2>
<p>Drive in and imagine you're four metres tall and can't see much. The RFS guideline is a road 4 metres wide with 4 metres clear overhead, and somewhere to turn around. Check the gate, the culvert, the branches and the low power line. Mark soft ground and the septic. Number your gate clearly.</p>
<h2>Animals</h2>
<p>Choose a refuge paddock now: bare or well grazed, with good fences, water and shade, and easy to reach. If you'll be away on a Total Fire Ban day, move stock into it the night before. Practise loading horses before you need to do it in smoke.</p>
<h2>What you're allowed to clear</h2>
<p>In NSW, if your address is in a <strong>10/50 area</strong>, you can clear without approval:</p>
<ul><li>trees within 10 metres of your home, and</li><li>shrubs and other vegetation, but not trees, within 50 metres.</li></ul>
<p>There are real limits. It doesn't apply on slopes over 18 degrees without a geotechnical report, within 10 metres of larger creeks and lakes, or where certain protected plants, heritage or Aboriginal sites are mapped. It doesn't cover burning, or using a dozer. <strong>Run the RFS online check on the day you clear and keep a copy,</strong> because the maps change.</p>
<p>In some rural areas there is also a Rural Boundary Clearing Code that allows clearing up to 25 metres along a property boundary. The RFS has a separate online tool for it.</p>
<h2>Machinery starts fires</h2>
<p>Slash early in the season and not on hot, windy afternoons. Carry a 9 litre water extinguisher or a 16 litre knapsack when you mow, grind or weld in dry grass, and check the rules on Total Fire Ban days.</p>
<h2>Write the plan down</h2>
<p>Decide what will make you leave, who takes which animals, which way you'll go and where you'll meet. Put it on the fridge. The RFS has a free template at <a href="https://www.myfireplan.com.au/">myfireplan.com.au</a>. Your local brigade knows your road better than any website, so ask them to come and look.</p>
''', src=['nswfire','rfsprop','rfsfarm','rfssingle','rfs1050','llsfire'], rel=['rainwater-tank-size','safe-tank-water','cut-power-bill-acreage'])

guide(slug='snakes-around-the-house', topic='animals', feat='woodpile', name="Snakes", scope="Australia-wide",
 title="Living with snakes around the house",
 seo="Snakes around the house: how to deter them, first aid",
 meta="How to make a yard less attractive to snakes, what to do when you see one, and the right first aid for a snake bite in Australia.",
 dek="You will see one eventually. Most of the time the right thing to do is step back and let it leave.",
 answer="Keep the grass short and get rid of what feeds and hides them: mice, wood piles, sheets of iron. If you see one, move people and pets away and leave it alone. If someone is bitten, call 000, keep them still and bandage the whole limb firmly.",
 body='''
<div class="alert"><h2>If someone is bitten</h2>
<ol><li>Move away from the snake. Keep the person <strong>still</strong> and calm.</li>
<li>Call <a href="tel:000">000</a>. If a mobile won't connect, try 112.</li>
<li>Bandage over the bite. Then use a second firm bandage from the fingers or toes up the whole limb.</li>
<li>Splint it so it can't move.</li>
<li>Write down the time of the bite, and mark the spot on the bandage.</li>
<li>Stay with them. Start CPR if they're unresponsive and not breathing normally.</li></ol>
<p><strong>Don't</strong> wash the bite, cut it, suck it or use a tourniquet. <strong>Don't</strong> try to catch or kill the snake. Treat every bite as serious even if it doesn't hurt.</p></div>
<h2>How worried should you be?</h2>
<p>Careful, not terrified. Australia has 20 of the world's 25 most venomous snakes, and brown snakes account for about a third of hospital visits for bites. Even so, about 5 in 100 people bitten are given antivenom, and one to four people a year die. Knowing the first aid is a big part of why that number is low.</p>
<h2>Make the yard less interesting</h2>
<ul class="check">
<li>Mow around the house, and keep paths and the way to the shed clear.</li>
<li>Stack firewood and iron off the ground, away from the house. Use gloves to move it.</li>
<li>Go after mice. Store feed in sealed bins, enclose the compost, and clean up under the aviary and the chook pen.</li>
<li>Take pet food and water bowls in, or move them away from the back door.</li>
<li>Screen doors and windows, and close gaps under the house and doors.</li>
</ul>
<h2>When you see one</h2>
<p>If you're close and it's reared up, freeze until it moves off. Otherwise back away. Take the kids and dogs inside and give it an hour. Snakes are mostly passing through.</p>
<p>If it's in the house, close internal doors, put a towel along the gap, leave an outside door open and call a licensed snake catcher. Find one now and save the number. Snakes are protected, so killing one is illegal in most places, and trying is a good way to get bitten.</p>
<h2>Dogs</h2>
<p>Dogs investigate with their noses. Keep them away from long grass in warm weather. If you think your dog has been bitten, keep it still, carry it to the car, and ring the vet on the way. Go even if it seems to recover.</p>
<h2>Worth having</h2>
<ul>
<li>Two or three wide elastic pressure bandages in the house, the car and the shed. Crepe isn't firm enough.</li>
<li>Boots and long trousers for slashing, fencing and moving timber.</li>
<li>A charged phone when you work alone, and your street address written where a visitor could read it to 000.</li>
</ul>
''', src=['hdsnake','actsnake','vicsnake'], rel=['fox-proof-chicken-coop','poisonous-garden-plants','bushfire-prep-acreage'])

guide(slug='fox-proof-chicken-coop', topic='animals', feat='coop', name="Fox-proof coop", scope="Australia-wide",
 title="Building a chook pen a fox can't get into",
 seo="Fox proof chicken coop: mesh, apron and height",
 meta="How to build a fox proof chicken coop: which mesh, how deep to bury it, how wide the apron should be, how high the fence, and the gaps people miss.",
 dek="Foxes dig, climb, squeeze and chew. A pen only has to fail at one of them once.",
 answer="Bury the mesh at least 450 mm or lay a 300 to 600 mm apron outward on the ground. Put a full roof on small pens, or an outward overhang on tall ones. Use wire thicker than 0.9 mm and shut the birds in every night.",
 body='''
<h2>The four ways in</h2>
<table><thead><tr><th>A fox can</th><th>So you need</th></tr></thead><tbody>
<tr><td>Dig</td><td>Netting buried at least 450 mm, or a flat apron 300 to 600 mm wide pinned to the ground on the outside</td></tr>
<tr><td>Jump and climb</td><td>A roof, or a fence about 1.8 m high with a floppy overhang facing out. Foxes can clear a standard 900 mm fence</td></tr>
<tr><td>Squeeze</td><td>Mesh no bigger than 40 to 50 mm, and no gaps at the door, corners or roof line</td></tr>
<tr><td>Chew</td><td>Wire thicker than 0.9 mm. Foxes can bite through light chicken wire</td></tr>
</tbody></table>
<h2>For most backyards: a small pen with everything closed</h2>
<p>If you keep half a dozen hens, build a fully enclosed pen with a mesh roof. It's simpler than a tall fence, and it also keeps hawks and wild birds out. Mesh across the floor, or a concrete base, solves digging for good.</p>
<p>Use 10 mm mouse wire around the lower part and the feed area if you can. It keeps out mice, and mice bring <a href="/guides/snakes-around-the-house">snakes</a>.</p>
<h2>The apron is easier than the trench</h2>
<p>Digging a 450 mm trench around a pen in shale or clay is a miserable day. An apron does the same work. Lay netting flat on the outside, join it firmly to the wall, and pin it down or weigh it with rocks. Grass will grow through and hide it. A fox digs where the wall meets the ground, hits wire, and rarely thinks to back up.</p>
<h2>The bits people miss</h2>
<ul class="check">
<li>The gap under the gate. Put in a sill of timber, concrete or buried mesh.</li>
<li>A latch that can't be nosed or shaken open.</li>
<li>Corners. They're easiest to climb, so add extra netting there.</li>
<li>Timber posts on the outside, which make a ladder. Steel is harder to climb.</li>
<li>A tree or water tank next to the fence.</li>
<li>Joins in the netting. Overlap them and tie them closely.</li>
</ul>
<h2>Electric wire</h2>
<p>A hot wire outside the pen, near the ground, teaches a fox to stay away. It isn't enough by itself, because it stops working when grass shorts it or the battery dies. Use it to back up a good pen.</p>
<h2>Don't let them watch</h2>
<p>Brisbane City Council suggests a 600 mm strip of tin or shade cloth around the bottom of the pen. The birds stay calmer, and a fox that can't see them has less reason to work at it.</p>
<h2>Shut the door</h2>
<p>Most of this is undone by one forgotten evening. Shut them in at dusk, every night, and get a neighbour to do it when you're away. An automatic door helps if you're often late. Check that everyone is inside before you trust it.</p>
<p>Keeping 100 birds or more in NSW? You need a <a href="/guides/how-many-animals">property identification code</a>. Check your council's rules on numbers and distances from houses too.</p>
''', src=['pestsmart','bccfox','lpic'], rel=['snakes-around-the-house','how-many-animals','wildlife-friendly-fencing'])

guide(slug='how-many-animals', topic='animals', feat='stock', name="How many animals", scope="NSW rules, sums anywhere", calc='stock',
 title="How many animals can your acreage carry?",
 seo="How many sheep or cows per acre? Work out yours",
 meta="Work out how many sheep, goats or cattle a small acreage can carry with a simple DSE calculator, plus water needs and the property code you need in NSW.",
 dek="Fewer than you'd like, usually. The grass gets the final say.",
 answer="Farmers count animals in dry sheep equivalents, or DSE. A wether is 1, a ewe with a lamb 2.5 and a cow about 10. Divide what your land can carry by that number. Ask your Local Land Services office what a hectare in your district carries, because it varies enormously.",
 body='''
<h2>Do the sum</h2>
{{CALC}}
<h2>How DSE works</h2>
<p>One DSE is the feed one dry sheep needs, which NSW advice puts at about 1.1 kg of dry feed a day. Every other animal is a multiple of it.</p>
<table><thead><tr><th>Animal</th><th>DSE each</th></tr></thead><tbody>
<tr><td>Wether, or dry ewe or doe</td><td>1</td></tr><tr><td>Ewe or doe in late pregnancy</td><td>1.5</td></tr><tr><td>Ram or buck</td><td>2</td></tr><tr><td>Ewe or doe with one lamb or kid</td><td>2.5</td></tr><tr><td>Weaner cattle</td><td>6</td></tr><tr><td>Cow</td><td>10</td></tr><tr><td>Kangaroo (they eat too)</td><td>0.75</td></tr></tbody></table>
<p>So a cow eats like ten sheep. On two hectares that carry 5 DSE each, your budget is 10 DSE: one cow, or four ewes with lambs. And one cow by herself is an unhappy cow.</p>
<h2>Horses are different</h2>
<p>The NSW table doesn't list horses, so we've left them out of the calculator and won't guess. Horses graze some patches to the dirt and leave others, and small blocks usually can't feed one on grass alone. Plan on hay all year, a yard to rest the paddock, and an hour a week with a manure fork. Your Local Land Services office or vet can give you a figure for your district.</p>
<h2>Watch the ground, not the calendar</h2>
<p>The working rule in the NSW Rural Living Handbook is to keep at least <strong>70 per cent ground cover</strong> all year. Look straight down as you walk and estimate how much is plant or litter and how much is bare soil. If you're near the line, take animals off now. Bare ground lets in <a href="/guides/fireweed-control">fireweed</a> and washes into the dam.</p>
<p>Two or three small paddocks that you rotate will carry more than one big one, because each gets time to recover.</p>
<h2>They drink a lot</h2>
<table><thead><tr><th>Animal</th><th>Least water a year</th></tr></thead><tbody><tr><td>Horse</td><td>12,000 litres</td></tr><tr><td>Beef cattle</td><td>13,500 litres</td></tr><tr><td>Pig</td><td>9,000 litres</td></tr><tr><td>Sheep</td><td>1,230 litres</td></tr></tbody></table>
<p>A cow in milk can drink up to 100 litres a day. If that's coming out of the house tank, put it in the <a href="/guides/rainwater-tank-size">tank calculator</a> first.</p>
<h2>The code you need, even for one pet sheep</h2>
<p>In NSW, any property with livestock needs a <strong>property identification code (PIC)</strong>. It applies to any number of sheep, cattle, goats, pigs, horses, donkeys, deer, alpacas or llamas, including pets and animals on agistment. For poultry it starts at 100 birds, and for emus and ostriches at 10. Ring Local Land Services on <a href="tel:1300795299">1300 795 299</a> to apply. Sort it out before the animals arrive, because cattle, sheep and goats have to be recorded when they move between properties.</p>
''', src=['stocking','handbook','lpic'], rel=['wildlife-friendly-fencing','fireweed-control','farm-dam-rules-nsw'])

GLOSSARY = [
("10/50 rule","A NSW scheme that lets people in mapped areas clear trees within 10 metres of a home and other vegetation within 50 metres, with conditions.","bushfire-prep-acreage"),
("Agistment","Paying to keep your animals on someone else's land, or being paid to have theirs on yours.",None),
("Approval to operate","The council approval you need to run a septic or other on-site sewage system in NSW.","septic-tank-care"),
("Asset protection zone (APZ)","Managed ground between a building and the bush, kept low in fuel so a fire has less to burn.","bushfire-prep-acreage"),
("AWTS","Aerated wastewater treatment system. Treats sewage with air and disinfection, then usually irrigates a set area. Needs regular servicing.","septic-tank-care"),
("BAL","Bushfire attack level. A rating of how exposed a building site is to embers, heat and flame. It sets the building standard.",None),
("Bore","A drilled hole that brings up groundwater. Building one in NSW needs an approval.","farm-dam-rules-nsw"),
("Covenant","A condition attached to the title that limits what can be done with the land. It passes to each new owner.","buying-rural-property-checklist"),
("Desludge","To pump the settled solids out of a septic tank or rainwater tank.","septic-tank-care"),
("Dividing fence","The fence between two owners' land, usually on the boundary.","dividing-fences-nsw"),
("DSE","Dry sheep equivalent. The feed one dry sheep needs, used to compare different animals.","how-many-animals"),
("Dwelling entitlement","The right to build a house on a lot. Not every rural lot has it.","buying-rural-property-checklist"),
("Easement","A right for someone else to use part of your land for something, such as a power line, pipe or driveway.","buying-rural-property-checklist"),
("First flush diverter","A pipe that catches the first dirty run-off from the roof so it doesn't reach the tank.","safe-tank-water"),
("General biosecurity duty","The duty everyone in NSW has to prevent or reduce biosecurity risks they know about, such as weeds and pests.","fireweed-control"),
("Harvestable right","The share of run-off a NSW landholder can catch in dams without a licence.","farm-dam-rules-nsw"),
("Local Land Services (LLS)","The NSW agency that helps rural landholders with livestock, pests, pasture and native vegetation.",None),
("Megalitre","One million litres. A full 20,000 litre tank is one fiftieth of a megalitre.","farm-dam-rules-nsw"),
("PIC","Property identification code. Needed in NSW for any property with livestock.","how-many-animals"),
("Potable","Fit to drink.","safe-tank-water"),
("R5 and RU5","NSW planning zones. R5 is large lot residential and RU5 is rural village. The council's plan says what's allowed in each.",None),
("Right of carriageway","A legal right to drive across someone else's land.","buying-rural-property-checklist"),
("Riparian","The land along a creek or river.",None),
("Section 10.7 certificate","A council planning certificate showing the zoning and other limits on a property in NSW.","buying-rural-property-checklist"),
("Static water supply (SWS)","Stored water firefighters can use, such as a tank, dam or pool. Marked with a sign at the gate.","bushfire-prep-acreage"),
("Strainer post","The heavy post at the end or corner of a fence that takes the pull of the wires.","wildlife-friendly-fencing"),
("Sufficient dividing fence","The standard of fence neighbours have to share the cost of in NSW.","dividing-fences-nsw"),
("Withholding period","The time you must keep stock off, or not harvest, after using a chemical. It's on the label.","fireweed-control"),
]
CAL = [ # month, season note, jobs
("January","Heat and fire",[("Test the fire pump and hoses","bushfire-prep-acreage"),("Check trough water every day in the heat","how-many-animals"),("Top up shade and bedding for the chooks","fox-proof-chicken-coop"),("Read the overnight power use while the air conditioner is off","cut-power-bill-acreage")]),
("February","Storms and snakes",[("Empty the first flush after each storm","safe-tank-water"),("Mow around the house and shed","snakes-around-the-house"),("Check the dam spillway has grass on it","farm-dam-rules-nsw"),("Rest a paddock ready for autumn","fireweed-control")]),
("March","Grass counts now",[("Let pasture thicken before weed seedlings arrive","fireweed-control"),("Check ground cover is above 70 per cent","how-many-animals"),("Order hay and ask where it was cut","fireweed-control"),("Look for wet patches around the septic trench","septic-tank-care")]),
("April","Gutters",[("Clean gutters and roof","safe-tank-water"),("Look in the tank for sludge","safe-tank-water"),("Stack firewood off the ground and away from the house","snakes-around-the-house"),("Walk every fence line","wildlife-friendly-fencing")]),
("May","Weed seedlings",[("Find and treat young fireweed","fireweed-control"),("Watch for mother-of-millions flowering","poisonous-garden-plants"),("Compare power plans before winter","cut-power-bill-acreage"),("Book the septic check if it's due","septic-tank-care")]),
("June","Quiet month",[("Fix fences while the ground is soft","wildlife-friendly-fencing"),("Talk to the neighbour about the boundary","dividing-fences-nsw"),("Pull fireweed every couple of weeks","fireweed-control"),("Check for draughts and what the heater costs","cut-power-bill-acreage")]),
("July","Fire planning",[("Write or update the bushfire plan","bushfire-prep-acreage"),("Run the 10/50 check before clearing","bushfire-prep-acreage"),("Cut back branches over the roof","safe-tank-water"),("Count animals against the grass you have left","how-many-animals")]),
("August","Last of the cold",[("Clean gutters again","safe-tank-water"),("Get the fire pump serviced","bushfire-prep-acreage"),("Check pressure bandages in the house, car and shed","snakes-around-the-house"),("Mend the chook pen before cubs need feeding","fox-proof-chicken-coop")]),
("September","Things wake up",[("Watch for the first snakes","snakes-around-the-house"),("Clear long grass from around buildings","bushfire-prep-acreage"),("Pull and bag flowering fireweed","fireweed-control"),("Keep clippings away from stock","poisonous-garden-plants")]),
("October","Growth",[("Slash early, before it dries","bushfire-prep-acreage"),("Stop slashing fireweed that's in flower","fireweed-control"),("Rotate paddocks while the grass is growing","how-many-animals"),("Clean tank screens and overflows","safe-tank-water")]),
("November","Ready for summer",[("Set up the refuge paddock","bushfire-prep-acreage"),("Clean gutters a third time","safe-tank-water"),("Work out how many weeks of water you have","rainwater-tank-size"),("Trim the driveway to 4 metres wide and high","bushfire-prep-acreage")]),
("December","Visitors",[("Spread the washing out when guests stay","septic-tank-care"),("Show visitors the fire plan and the pump","bushfire-prep-acreage"),("Ask someone to shut the chooks in if you go away","fox-proof-chicken-coop"),("Leave the septic aerator switched on","septic-tank-care")]),
]
