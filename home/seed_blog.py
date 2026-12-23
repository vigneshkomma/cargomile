"""Blog content for the demo. Fictional stories, genuinely useful advice."""

CATEGORIES = [
    {"name": "Moving guides", "slug": "moving-guides", "panel_color": "orange", "description": "Practical, no-fluff advice for packing, planning and move day."},
    {"name": "Austin locally", "slug": "austin-locally", "panel_color": "green", "description": "Neighborhood know-how, traffic timing and the streets we know by heart."},
    {"name": "Business & freight", "slug": "business-freight", "panel_color": "clay", "description": "Pallets, office moves, restocks and freight for small businesses."},
    {"name": "Crew notes", "slug": "crew-notes", "panel_color": "butter", "description": "Stories from the road, written by the people under the caps."},
]

AUTHORS = [
    {"name": "Ray Delgado", "role": "Founder & head dispatcher", "photo": "mover-smile",
     "bio": "Ray started Cargomile with one truck in 2016. He still drives on busy Saturdays and answers the dispatch line when it rings twice.",
     "favorite_load": "A 1920s upright piano from a third-floor walk-up. Never again. (He says that every time.)"},
    {"name": "Nia Brooks", "role": "Operations lead", "photo": "ops-clipboard",
     "bio": "Nia keeps 12 trucks, 23 crew members and a few hundred weekly bookings pointed in the same direction. She writes about planning, pricing and the things nobody tells you before move day.",
     "favorite_load": "Neatly labeled boxes, color-coded by room. A girl can dream."},
    {"name": "Marcus Reed", "role": "Fleet lead", "photo": "mover-warehouse",
     "bio": "Marcus has 14 years behind the wheel and runs our fleet, maintenance and freight lane planning. If it has a loading dock or a liftgate, he's probably moved it.",
     "favorite_load": "A full 53-foot trailer of Austin-made hot sauce headed to Houston. Smelled amazing."},
]


def h2(text, anchor):
    return ("heading", {"text": text, "level": "h2", "anchor": anchor})


def h3(text, anchor=""):
    return ("heading", {"text": text, "level": "h3", "anchor": anchor})


def p(html):
    return ("paragraph", html)


def tip(title, text):
    return ("callout", {"title": title, "text": text, "style": "tip"})


def note(title, text):
    return ("callout", {"title": title, "text": text, "style": "note"})


def warn(title, text):
    return ("callout", {"title": title, "text": text, "style": "warning"})


def check(title, items):
    return ("checklist", {"title": title, "items": items})


def quote(text, name="", detail=""):
    return ("quote", {"quote": text, "name": name, "detail": detail})

POSTS = []

POSTS.append({
    "slug": "what-fits-in-a-16-foot-box-truck",
    "title": "What actually fits in a 16-foot box truck? A room-by-room reality check",
    "eyebrow": "Moving guides",
    "category": "moving-guides", "author": "Nia Brooks", "image": "boxes-sunroom",
    "date": "2026-12-18", "featured": True, "read_time": 6,
    "excerpt": "The 16-footer is our most-booked truck — and the one people most often get wrong. Here's exactly how much apartment fits inside, with room for the dog crate.",
    "hero_intro": "The 16-footer is our most-booked truck. It's also the one people most often get wrong — usually by either paying for a 26-footer they don't need or stuffing a 16-footer like it's a game of Tetris. Here's the honest room-by-room answer.",
    "body": [
        p("<p>Every week someone calls dispatch and asks, “Will a 16-foot truck fit my apartment?” The unsatisfying answer is: it depends on your couch. The more useful answer is this guide. Grab a tape measure and a rough idea of your biggest pieces, and you'll know in about two minutes.</p>"),
        h2("The short version", "short-version"),
        p("<p>A 16-foot box truck holds about <strong>800 cubic feet</strong> — roughly the contents of a one-bedroom apartment, packed tightly and loaded with a little strategy. Think: one sofa, one queen bed, a dresser, a desk, a TV, and 25–35 medium boxes. A studio with a lot of furniture fits comfortably. A two-bedroom fits only if you're ruthless about what comes along.</p>"),
        check("The 16-footer starter list", [
            "One sofa up to 7 feet (stand it on end to save floor space)",
            "One queen or full bed set — disassemble the frame",
            "One dresser, one desk, one bookshelf (or two, if they're slim)",
            "25–35 medium moving boxes and a few odd-shaped items",
            "A vacuum, two fans, a floor lamp and the cat tree",
        ]),
        h2("Room by room", "room-by-room"),
        h3("Living room"),
        p("<p>Your sofa is the big variable. A standard three-seater takes up roughly a third of the truck floor if laid flat, or less if stood on its end and wrapped. Recliners and sectionals are where a 16-footer starts to feel tight. Measure the longest section before you book; if it's over eight feet, size up to the 26-footer or ask us about a two-trip plan.</p>"),
        h3("Bedroom"),
        p("<p>Disassemble the bed frame and tape the hardware to a rail or bag it with a label. Mattresses should go in bags, and box springs are awkward no matter what — they ride best standing on edge at the front of the truck. A queen bedroom usually takes about a quarter of the box, including clothes and boxes.</p>"),
        h3("Kitchen"),
        p("<p>Kitchen stuff is heavy and small — that's a good thing for a 16-footer. Pack dishes vertically like records, put the heavy stuff in small boxes, and leave the microwave and air fryer to the crew. Empty the fridge the night before and toss anything that's been in the back since Halloween.</p>"),
        h3("The garage and the “we'll figure it out” pile"),
        p("<p>Here's where most moves go off the rails. Bikes, kayaks, golf clubs, a second couch you're “pretty sure” fits at the new place — those items eat space fast. If your garage pile is bigger than a coat closet, either plan a donation run before move day or book the 26-footer. It's cheaper than a second trip.</p>"),
        tip("A packing trick that buys you two feet", "Load boxes to the ceiling at the very front of the truck, then slide tall furniture in on its side along the wall. Leave the last three feet for mattresses and odd shapes. Our crews do this automatically, but it helps to know why your boxes are disappearing into a wall of cardboard."),
        h2("When to size up to the 26-footer", "size-up"),
        p("<p>Book the bigger truck if you have any of these: a three-seat sectional, more than two bedrooms' worth of stuff, a piano, a home gym, or a garage full of tools going to a new workshop. The 26-footer costs more per hour, but it almost always beats paying for a second trip — and it means one less thing to worry about on a day that already has enough moving parts.</p>"),
        quote("We booked the 16-footer for our one-bedroom and it was perfect. The crew had everything loaded in 90 minutes and there was still room for the plants.", "Maya R.", "Hyde Park · 2-bed apartment (downsized)"),
        p("<p>Still not sure? Use the instant estimate on our <a href='/book/'>booking page</a> — pick the 16-footer and check the truck details. If it turns out you need more room, call dispatch before move day and we'll swap it, no penalty.</p>"),
    ],
})

POSTS.append({
    "slug": "moving-across-austin-without-losing-your-mind",
    "title": "Moving across Austin without losing your mind (or your deposit)",
    "eyebrow": "Austin locally",
    "category": "austin-locally", "author": "Ray Delgado", "image": "hero-move",
    "date": "2026-12-11", "featured": False, "read_time": 7,
    "excerpt": "I-35 closures, alley parking, elevator reservations and the September heat. A dispatcher's guide to moving in the city we've driven for ten years.",
    "hero_intro": "I've driven a box truck through every corner of this city — usually during a road closure I didn't know about until I was already on the ramp. A few things we've learned about moving in Austin, so your day goes smoother than my first year.",
    "body": [
        p("<p>Moving across town looks simple on a map. Then you add a UT home game, a crane on Guadalupe, a five-point turn in a Hyde Park alley and 104 degrees in the back of a truck. None of it is rocket science, but a little local know-how saves a lot of sweat.</p>"),
        h2("Pick your day and time like a local", "timing"),
        p("<p>I-35 is a parking lot from about 3:30 to 6:30 on weekdays, and MoPac isn't much better. If you're crossing the river or heading north, start early — an 8 am window gets you across town before the afternoon mess. Avoid the first weekend of Longhorn home games if your route touches campus, and check for ACL, SXSW and F1 weekend before locking in a date downtown.</p>"),
        tip("The magic window", "For most local moves, a 8–10 am start is the sweet spot: cooler temperatures, easier parking near coffee shops, and plenty of daylight if something runs long. We'll book afternoon windows too, but morning is your friend from May through September."),
        h2("Parking is half the battle", "parking"),
        p("<p>Before move day, walk outside and look at your street like a truck driver. Is there a clear 35 feet for a 16-footer (or 50 feet for a 26-footer)? Are there low tree branches or power lines? Is it a permit-only block, an alley, or a gated lot with a height bar? Most Central Austin neighborhoods have residential permit parking — put the temporary permit in your window before the crew arrives, or ask us and we'll tell you what we've seen work on your block.</p>"),
        check("A quick parking checklist", [
            "Reserve a freight elevator or loading zone with your building manager — get the rule in writing",
            "Check for street sweeping, trash pickup and construction signs the day before",
            "Give the crew the gate code, buzzer instructions and any alley quirks in your booking notes",
            "If you're in a gated community, add the driver to the guest list (our drivers can show ID)",
            "In older neighborhoods, warn us about narrow alleys and overhanging live oaks",
        ]),
        h2("Watch the heat — and the afternoon storms", "weather"),
        p("<p>July and August afternoons in Central Texas are no joke. Our crews hydrate and rotate, and we try to knock out the heavy lifting before noon. Keep a cooler with water bottles near the door — for you, your crew and anyone helping. Spring brings sudden hailstorms too, so if there's a chance of severe weather, plan for a 30-minute pause to get the truck backed close to the door.</p>"),
        h2("Get your deposit back", "deposit"),
        p("<p>Most Austin leases require a professional clean or charge a fee for it, and move-out photos make a difference. Do a walkthrough with your landlord or property manager before you hand over the keys, take dated photos of every room after it's empty, and keep your move-out receipt. If you're moving out on the last day of the month, book your truck at least two weeks early — everyone else in Austin is moving that day too.</p>"),
        note("Renting in a high-rise?", "Book the freight elevator first, then book the truck. Elevator slots often fill up faster than trucks do, especially on weekends. Once you have your elevator window, send it to us in the booking notes and we'll schedule the crew around it."),
        p("<p>Need a hand planning your route or not sure how much truck you need? Call dispatch at <a href='tel:+15125550184'>(512) 555-0184</a> — we've seen your street before, and we're happy to talk it through.</p>"),
    ],
})

POSTS.append({
    "slug": "what-hiring-a-truck-really-costs-in-austin",
    "title": "What hiring a truck really costs in Austin right now",
    "eyebrow": "Moving guides",
    "category": "moving-guides", "author": "Nia Brooks", "image": "boxes-living",
    "date": "2026-12-04", "featured": False, "read_time": 6,
    "excerpt": "Rental counter versus full-service crew, with real numbers. A transparent look at what you're paying for — and three places people accidentally overspend.",
    "hero_intro": "“How much should this cost?” is the most common question we get, and the industry's favorite answer is “it depends.” Fair enough — but here are actual numbers, so you can tell when a quote is reasonable and when someone's padding it.",
    "body": [
        p("<p>Let's compare the three ways most Austinites move: renting a truck and doing it yourself, hiring a full-service moving company by the hour, and booking a truck + driver like Cargomile with a flat upfront quote. Prices below are typical for a local move of about 10 miles in the Austin metro.</p>"),
        h2("Option 1: Rent a truck and DIY", "diy"),
        p("<p>A 15-foot rental truck runs about $40–$70 for a local day before fuel, insurance, taxes and mileage. Add $25–$40 in fuel, $20–$35 for a dolly and blankets, and the real cost lands around <strong>$160–$260</strong>. That's before pizza and favors for the friends who help you lift. And you're driving a 12,000-pound truck through Austin traffic for the first time.</p>"),
        h2("Option 2: A traditional full-service mover", "full-service"),
        p("<p>Most Austin moving companies charge hourly: a two-person crew and truck usually runs $150–$220 per hour with a 2–3 hour minimum, plus fees for fuel, stairs, packing materials and card payments. A typical one-bedroom move ends up around <strong>$500–$800</strong>; a three-bedroom home can hit $1,400 or more. The work is real — but so is the open-ended clock.</p>"),
        h2("Option 3: Truck + crew with a flat quote", "flat-quote"),
        p("<p>This is what we do. You enter two ZIP codes, choose a truck and extras, and get a flat price. A 16-foot truck with two helpers for a 10-mile one-bedroom move is usually around <strong>$400–$520 all-in</strong>; a studio with a cargo van and one helper often comes in under $300. The truck, driver, fuel, blankets and mileage are all included. You know the number before you book.</p>"),
        check("A sample one-bedroom move (9 miles, 2 flights of stairs, 2 helpers)", [
            "16 ft box truck base rate with 15 miles included: $139",
            "Additional mileage (none on this route): $0",
            "Two helpers for a 2.5-hour loading/unloading window: $225",
            "Stairs (2 flights, $15 each): $30",
            "Starter supply kit (10 boxes, tape, wrap): $39",
            "All-in total: $433 · deposit to confirm: $87",
        ]),
        h2("Three places people overspend", "overspend"),
        p("<p><strong>1. Booking the biggest truck “just in case.”</strong> A 26-footer costs more per mile and can be a nightmare to park on older streets. Use our truck guide, or call and describe your place — we'd rather right-size you than upsell you.<br><strong>2. Paying rush fees for a mid-week move.</strong> Tuesdays through Thursdays are the quietest days on our board. If your lease allows a weekday move, you'll often get a better slot and sometimes a same-day opening.<br><strong>3. Buying boxes you don't need.</strong> Liquor stores and coffee shops around town often give away sturdy boxes. Use those for books and kitchen stuff, and save your budget for the TV box and mattress bag.</p>"),
        warn("Watch for hourly quotes that don't include everything", "If you get an hourly quote, ask what's billed beyond labor: fuel surcharge, truck fee, stairs, packing materials, credit-card fee, tolls, “long carry.” Those add-ons can turn a $140/hour quote into $210/hour by the time the invoice arrives."),
        p("<p>Want a number for your actual move? The <a href='/book/'>instant estimate</a> takes about 30 seconds and breaks down every line. No email required to see your price.</p>"),
    ],
})

POSTS.append({
    "slug": "pallets-liftgates-freight-class-small-business-guide",
    "title": "Pallets, liftgates and freight class: a small-business guide to booking a truck",
    "eyebrow": "Business & freight",
    "category": "business-freight", "author": "Marcus Reed", "image": "loading-dock",
    "date": "2026-11-20", "featured": False, "read_time": 8,
    "excerpt": "Everything a maker, shop owner or ops manager needs to know before shipping their first pallet — in plain English, not freight-broker jargon.",
    "hero_intro": "The first time I shipped a pallet, I spent 40 minutes on hold with a freight broker only to learn I needed a “class 70 liftgate residential delivery.” Nobody explained what any of that meant. Here's the plain-English version.",
    "body": [
        p("<p>If you run a small shop, roastery, brewery or online brand, there's a good chance you'll need to ship a pallet at some point. It's less intimidating than the freight industry makes it sound. You need four numbers and a clear idea of how the receiver is set up.</p>"),
        h2("The four numbers to have ready", "numbers"),
        check("Before you ask for a quote", [
            "Pallet count: how many 48×40-inch pallets are we moving?",
            "Dimensions: length × width × height of each loaded pallet, in inches",
            "Total weight: weigh it at a feed store, UPS Store or your warehouse scale",
            "Access: dock or ground level at pickup and delivery? Liftgate needed?",
        ]),
        p("<p>That's genuinely enough to quote a box truck or full truckload. Freight class matters when a shipment travels through a less-than-truckload (LTL) carrier network, which prices by density and how easy your goods are to handle. If you're booking a dedicated truck from us, we care much more about weight, dimensions and access.</p>"),
        h2("What is a liftgate, and do you need one?", "liftgate"),
        p("<p>A liftgate is a platform on the back of the truck that lowers your pallet to the ground. If the pickup or delivery site doesn't have a loading dock or forklift, you need one — otherwise the driver is stuck with a pallet at dock height and no way down. Tell us up front. It's a small add-on at booking and a big problem if discovered on arrival.</p>"),
        tip("Residential or trade-show delivery?", "Ask for liftgate plus a pallet jack, and confirm the street can fit the truck. A 26-foot box truck needs about 35 feet of clear space plus room to open the liftgate. If the delivery is inside a convention center, ask the venue about dock reservations and material-handling rules before booking."),
        h2("Box truck or 53-foot dry van?", "truck-size"),
        p("<p><strong>26 ft box truck:</strong> best for one to six pallets around Austin, San Antonio, Houston or DFW, especially when you need a liftgate or residential delivery. It's easy to unload and often cheaper for smaller loads.<br><strong>53 ft dry van:</strong> best for full truckloads (roughly 24–26 standard pallets), long-haul lanes or recurring over-the-road freight. Dock-height trailer, loaded from the back with a pallet jack.</p>"),
        h2("Packaging that survives the road", "packaging"),
        p("<p>Stretch-wrap your pallet tightly from bottom to top, including the pallet itself. Put heavy boxes on the bottom, don't let anything overhang the edges, and top the load with a piece of cardboard before the final wrap. Label two sides with your company name, destination and pallet number (“1 of 3”). If the load is top-heavy or crushable, tell us — we'll strap it and note “do not stack.”</p>"),
        h2("How delivery confirmation works", "pod"),
        p("<p>Every freight job gets a proof of delivery: a signed job sheet, photos of the pallets at delivery and the receiver's printed name. We send it by email as soon as the truck leaves the site. For recurring routes, we set you up with a simple weekly summary and one invoice.</p>"),
        quote("Cargomile has been our Thursday truck for over a year. Same driver most weeks, knows our dock and how we like pallets turned. It's one less thing I think about.", "Marisol G.", "East Austin · boutique restock route"),
        p("<p>Shipping your first pallet? Call dispatch at <a href='tel:+15125550184'>(512) 555-0184</a> or use the <a href='/contact/?topic=business'>business enquiry form</a>. We're happy to talk it through before you book.</p>"),
    ],
})

POSTS.append({
    "slug": "the-6pm-furniture-pickup-a-90-minute-rescue",
    "title": "The 6 pm furniture pickup: how we got a sofa from Round Rock to East Austin in 90 minutes",
    "eyebrow": "Crew notes",
    "category": "crew-notes", "author": "Ray Delgado", "image": "couch-street",
    "date": "2026-11-13", "featured": False, "read_time": 4,
    "excerpt": "A seller who was leaving town, a buyer with a narrow stairwell and a rainstorm on the radar. A short story about why we love same-day work.",
    "hero_intro": "Some jobs are straightforward. Some are a little puzzle with a couch in the middle. This one came in at 4:48 pm on a Thursday, and it's still one of my favorite afternoons of the year.",
    "body": [
        p("<p>The booking landed in dispatch with a note that made Nia laugh out loud: <em>“Seller is moving to Florida tomorrow morning. Please don't let this sofa go to Florida.”</em> The buyer, Daniel, had found a green velvet sofa on Facebook Marketplace — the same one in half the photos on our site, if we're being honest — and needed it picked up in Round Rock and brought to his place off South Congress. By 6 pm.</p>"),
        h2("4:52 pm — sizing it up", "sizing-up"),
        p("<p>The seller sent us a photo. A three-seat sofa, about 84 inches long, with a chaise on one end. Daniel's building had a narrow stairwell and a 90-degree turn at the landing. A cargo van would have been tight; the 16-foot box truck had room to spare and a liftgate if the chaise was heavier than it looked. We quoted it from the booking form, confirmed by text, and rolled at 5:10.</p>"),
        h2("5:38 pm — load-in", "load-in"),
        p("<p>Marcus and Luis got to Round Rock, wrapped the sofa in two moving blankets, and had it strapped and rolling by 5:46. The seller's dog supervised from the porch. Total time on site: eight minutes. This is the part customers never see, and the part we're quietly proud of.</p>"),
        h2("6:14 pm — the stairwell", "stairwell"),
        p("<p>Here's where it could have gone sideways. The chaise had to come off — four bolts, one Allen wrench, and a label on each piece — so the sofa could pivot around the landing without dragging on the wall. Daniel held the door, Luis spotted from below, and Marcus called out the turns. Four minutes later, it was in the living room, standing exactly where Daniel wanted it. We put the chaise back on and tightened the bolts.</p>"),
        tip("What made this work", "The buyer put the stairwell and seller's deadline in the booking notes. We called the seller before we left the yard. And we brought the right truck. A little information up front saves a whole lot of sweating later."),
        p("<p>Daniel tipped the crew $40 and left us a five-star review before we'd even backed out of the alley. The sofa did not go to Florida. We consider that a win.</p>"),
    ],
})

POSTS.append({
    "slug": "do-you-need-to-tip-movers",
    "title": "Do you need to tip movers? An honest answer from people who lift couches",
    "eyebrow": "Moving guides",
    "category": "moving-guides", "author": "Nia Brooks", "image": "sofa-inside",
    "date": "2026-11-06", "featured": False, "read_time": 4,
    "excerpt": "How much is normal, when it's okay not to, and what our crews actually appreciate more than cash. No guilt trips — just the norms.",
    "hero_intro": "People ask us this every single week, usually in a whisper at the end of a move. Here's the real answer: tipping is appreciated, never expected, and you should never feel awkward about it either way.",
    "body": [
        p("<p>Unlike restaurant servers, movers in Texas are paid at least minimum wage (ours start well above it), so a tip isn't making up for a sub-minimum paycheck. It's a thank-you for a job that's physically demanding and often done in 100-degree heat. In the US, the common range for a good local move is <strong>10–20% of the total</strong>, split among the crew, or roughly <strong>$20–$40 per mover</strong> for a smaller delivery job.</p>"),
        h2("What's normal, by job size", "how-much"),
        check("A rough guide — adjust for your situation", [
            "Single-item delivery (van, 1–2 people, under 2 hours): $10–$25 per crew member",
            "Studio or one-bedroom move: $20–$40 per mover, or 10–15% of the total split among the crew",
            "Two-to-three-bedroom home: $40–$80 per mover, or 15–20% of the total",
            "Office move with a larger crew: a flat $20–$50 per person is common, or 10% of the invoice",
            "If something went wrong and was fixed well: a little extra goes a long way",
        ]),
        h2("When it's okay not to tip", "when-not"),
        p("<p>If the crew showed up late without warning, damaged something and brushed it off, or was unfriendly, you don't owe a tip. Tell the dispatcher instead — we'd much rather hear about it and make it right than have you quietly stop recommending us. A tip should be a thank-you, not a toll gate.</p>"),
        h2("How to tip, if you want to", "how"),
        p("<p>Cash is the simplest — hand it to the crew lead and say “this is for the whole crew.” Most of our vans and trucks also carry a card reader that lets you add a tip when you pay the balance. If you booked through a business account and want to tip the crew, tell dispatch and we'll add it to payroll for that job.</p>"),
        h2("What crews appreciate even more than cash", "more-than-cash"),
        p("<p>Honestly? A cold water bottle, a clear path to the door, and a five-star review with your crew's names in it. Our crew leads get a small bonus for every review that names them — and it helps future customers know who they're getting. If you had a good experience, that review is worth more than a few extra dollars to us.</p>"),
        quote("They worked around nap time like pros, were sweet to our kids, and didn't leave a scratch on anything. We tipped well and left a review naming both guys.", "Tom & Ellie B.", "Travis Heights · 3-bed home move"),
        p("<p>Whatever you decide, we're just glad you trusted us with your stuff. Not sure who your crew is before move day? Ask dispatch when you confirm — we'll tell you their names.</p>"),
    ],
})

POSTS.append({
    "slug": "five-questions-to-ask-before-you-book-a-truck",
    "title": "Five questions to ask before you book a truck (from a dispatcher who's heard it all)",
    "eyebrow": "Moving guides",
    "category": "moving-guides", "author": "Marcus Reed", "image": "delivery-van",
    "date": "2026-10-28", "featured": False, "read_time": 5,
    "excerpt": "Not just for Cargomile — use these five questions on any moving company or truck booking service, including us.",
    "hero_intro": "I've worked dispatch for moving companies on and off for 14 years. These are the questions I'd ask before handing my couch — and my credit card — to any truck crew, including ours.",
    "body": [
        p("<p>Most moving-day horror stories start with a vague quote and a rushed booking. You don't need to become a moving expert to avoid them. Ask these five questions, listen to how they're answered, and you'll know a lot about who you're dealing with.</p>"),
        h2("1. Is this quote all-in, or will extras show up on the day?", "all-in"),
        p("<p>Ask specifically about fuel, mileage, stairs, long carries, blankets, dollies, ramp fees and card processing. A reputable company can list exactly what's included and what triggers an extra charge. If the answer is “we'll see once we get there,” that's not a quote — that's an opening bid. At Cargomile, the number you see at checkout includes truck, driver, fuel, mileage, blankets, straps and dollies.</p>"),
        h2("2. Who actually shows up — employees or subcontractors?", "employees"),
        p("<p>Both models can work, but you should know which one you're getting. Ask if drivers are background-checked, whether helpers are employees or day labor, and whether the truck is theirs or a rental. Our drivers go through MVR checks, background checks and ride-along training, and our helpers are W-2 employees. We own all 12 trucks.</p>"),
        h2("3. What insurance covers my belongings while they're in the truck?", "insurance"),
        p("<p>“Fully insured” is not an answer. Ask for the cargo coverage limit, whether the company is licensed and bonded, and what the process is if something breaks. Every Cargomile truck carries $2 million in cargo and liability coverage, and we're licensed and bonded in Texas (TxDMV #0068421, USDOT #3184772).</p>"),
        h2("4. What happens if my plans change or the truck is late?", "changes"),
        p("<p>Life happens — leases fall through, sellers reschedule. Ask about the reschedule and cancellation policy before you pay anything, and ask what a company does if they're running late. We offer free reschedules up to 24 hours out, and if we miss your arrival window by more than two hours without a heads-up, we credit 10% of the labor back to you.</p>"),
        h2("5. How do I reach a real person on move day?", "contact"),
        p("<p>Test the phone number before you book. Does a human answer, or do you get a phone tree? Can you text your crew lead directly? Is there someone at the office after hours? Our dispatch line is answered by a person in Austin during business hours, and your crew lead texts you their name and ETA the morning of your move.</p>"),
        warn("If any answer is “don't worry about it”", "A legitimate operator can answer all five questions without a script. “Don't worry about it” or pressure to pay a large cash deposit up front are two of the biggest red flags in this business. Walk away and call the next company."),
        p("<p>Want to run those five questions by us? Call dispatch at <a href='tel:+15125550184'>(512) 555-0184</a> or email <a href='mailto:hello@cargomile.com'>hello@cargomile.com</a>. We'd rather answer now than have you wonder later.</p>"),
    ],
})
