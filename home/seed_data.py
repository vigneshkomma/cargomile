"""Hand-written demo copy for Cargomile. Everything here is fictional."""

SERVICES = [
    {
        "slug": "home-moves", "title": "Home moves", "service_key": "home_move", "icon": "home",
        "card_image": "boxes-sunroom", "hero_image": "sofa-inside", "popular": True, "sort_order": 1,
        "eyebrow": "Home moves",
        "hero_title": "Your whole place, moved in a day — not a week of favors.",
        "hero_intro": "From a studio on South First to a four-bedroom in Round Rock, we bring the truck, the blankets, the straps and the muscle. You pack the toothbrushes; we handle the heavy part.",
        "short_description": "Apartments, condos and family homes — loaded, strapped, protected and set down exactly where you want it.",
        "starting_price": 139, "price_unit": "starting · truck + driver", "price_note": "Most 2-bedroom Austin moves land between $420 and $640 all-in.",
        "features": "Right-sized truck: cargo van, 16 ft or 26 ft box truck\nBlankets, straps, dollies and floor protection at no extra cost\nOptional helpers from $40/hr — strong, careful, on our payroll\nFree 24-hour reschedule\nText updates from your crew lead on move day",
        "cta_note": "Flat quote before we roll. No card needed to book.",
        "body": [
            ("heading", {"text": "What's included on every home move", "level": "h2", "anchor": "included"}),
            ("paragraph", "<p>Every home move starts with a real truck sized to your place and a driver who has navigated everything from a third-floor walk-up on West Campus to a gated driveway in Westlake. We pad and shrink-wrap furniture before it leaves the room, stack boxes so nothing gets crushed, and put things down where you'll actually use them.</p>"),
            ("checklist", {"title": "We bring", "items": ["Heavy-duty moving blankets and shrink wrap", "Ratchet straps and E-track tie-downs", "Furniture dollies and a hand truck", "Floor runners for wet or muddy days", "A good attitude, even at 7 am"]}),
            ("callout", {"title": "How early should you book?", "text": "Weekend slots in May–September usually fill 10–14 days out. Mid-week moves can often be booked with 24–48 hours' notice — sometimes same day.", "style": "tip"}),
            ("heading", {"text": "Packing help, without the hard sell", "level": "h2", "anchor": "packing"}),
            ("paragraph", "<p>Some folks want us to carry boxes; others want us to pack them too. We don't upcharge for a 'full service' package you didn't ask for. Add our starter or full supply kit when you book, or call dispatch if you'd like a packing crew the day before.</p>"),
            ("heading", {"text": "Old apartment, tight stairwell? Tell us.", "level": "h2", "anchor": "stairs"}),
            ("paragraph", "<p>Add the number of stair flights when you book and we'll bring extra hands if it makes sense. We'll never surprise you with a cash 'stairs fee' on the day — that's just not how we do business.</p>"),
        ],
    },
    {
        "slug": "furniture-delivery", "title": "Furniture & store delivery", "service_key": "delivery", "icon": "sofa",
        "card_image": "delivery-van", "hero_image": "loading-van", "popular": False, "sort_order": 2,
        "eyebrow": "Furniture & store delivery",
        "hero_title": "That Marketplace sofa isn't going to carry itself.",
        "hero_intro": "Found the perfect credenza on Facebook? Bought a floor model at the showroom? We pick it up, wrap it, bring it in and put it in the right room — usually the same day.",
        "short_description": "Facebook Marketplace finds, showroom floor models and one big thing that won't fit in your Subaru.",
        "starting_price": 99, "price_unit": "starting · cargo van + driver", "price_note": "A typical single-item pickup across town runs $150–$230 all-in.",
        "features": "Single-item and multi-stop pickups\nBlanket wrap and shrink wrap included\nHelp carrying it up stairs or around tight corners\nPhoto confirmation when we pick up\nSame-day slots when the board allows",
        "cta_note": "Tell us the item and the two ZIPs — we'll price it before you pay.",
        "body": [
            ("heading", {"text": "Built for the 'can you make it fit?' moments", "level": "h2", "anchor": "fit"}),
            ("paragraph", "<p>Most furniture delivery jobs are two people, one van and a not-enough-doorway problem. We measure before we lift, take doors off their hinges if needed (and put them back), and bring the right straps so your new dresser doesn't arrive looking like it lost a fight.</p>"),
            ("checklist", {"title": "Good fits for this service", "items": ["Couch, sectional or loveseat from a marketplace seller", "Mattress or adjustable bed base", "Dining table and chairs", "Washer, dryer or fridge (we'll confirm hookups first — we don't plumb or wire)", "A marketplace haul from two or three sellers in one run"]}),
            ("callout", {"title": "Not sure it'll fit?", "text": "Text photos and approximate dimensions to dispatch at (512) 555-0184 before you book. If the cargo van won't swallow it, we'll quote the 16 ft truck instead so there are no surprises in the driveway.", "style": "note"}),
            ("heading", {"text": "Stores and showrooms", "level": "h2", "anchor": "stores"}),
            ("paragraph", "<p>We do regular delivery routes for a handful of East Austin furniture makers and vintage shops. If you're a retailer who needs a reliable white-glove last mile, <a href='/contact/?topic=business'>talk to us about a weekly route</a>.</p>"),
        ],
    },
    {
        "slug": "office-moves", "title": "Office moves", "service_key": "office_move", "icon": "desk",
        "card_image": "office-leaving", "hero_image": "office-packing", "popular": False, "sort_order": 3,
        "eyebrow": "Office moves",
        "hero_title": "Move the office over a weekend. Open Monday like nothing happened.",
        "hero_intro": "Desks, monitors, filing cabinets, the espresso machine and the five plants nobody wants to kill. We'll label by department, work after hours, and keep your team's Monday morning boring.",
        "short_description": "Small offices, studios and clinics — moved after hours or over a weekend, labeled and ready to work.",
        "starting_price": 139, "price_unit": "starting · 16 ft box truck + driver", "price_note": "Most 8–15 person offices run $650–$1,150 depending on truck count and after-hours timing.",
        "features": "Free walkthrough for jobs over 15 people\nLabeling by department or desk number\nAfter-hours and weekend scheduling at no weird surcharge\nMonitor and electronics blanket-wrap\nCOI sent to your property manager on request",
        "cta_note": "Business account? We can invoice net-15 after the first job.",
        "body": [
            ("heading", {"text": "A move plan your team can actually follow", "level": "h2", "anchor": "plan"}),
            ("paragraph", "<p>Office moves go sideways when nobody knows which box goes where. Before move day we send a one-page plan: who packs what, how boxes are labeled, which loading dock or freight elevator we've reserved, and who signs off at the new place. Your office manager gets a single point of contact — not a rotating cast of dispatchers.</p>"),
            ("checklist", {"title": "We coordinate with your building", "items": ["Freight elevator reservations", "Loading dock and parking permits", "Building COI and move-in paperwork", "After-hours security check-in lists", "Old-office sweep before we pull away"]}),
            ("heading", {"text": "What we don't move", "level": "h2", "anchor": "exclusions"}),
            ("paragraph", "<p>For safety and licensing reasons, we don't move hazardous materials, firearms, cash or high-value jewelry, and we ask that IT decommission servers and wipe drives before move day. We're happy to move workstations, monitors and printers once they're powered down and boxed.</p>"),
            ("callout", {"title": "Free 15-minute walkthrough", "text": "For offices of 15+ people, a quick video call or site walk saves everyone time. We'll send a written truck count and flat quote within one business day.", "style": "tip"}),
        ],
    },
    {
        "slug": "pallets-and-freight", "title": "Pallets & freight", "service_key": "freight", "icon": "pallet",
        "card_image": "forklift", "hero_image": "semi-dusk", "popular": False, "sort_order": 4,
        "eyebrow": "Pallets & freight",
        "hero_title": "Freight that gets there without a broker in the middle.",
        "hero_intro": "One pallet to a trade show or a full 53-foot dry van to Dallas. We quote it, load it, and tell you when it's delivered — no freight broker roulette.",
        "short_description": "Palletized goods, dock-height deliveries and recurring routes for small businesses and makers.",
        "starting_price": 199, "price_unit": "starting · 26 ft box truck", "price_note": "Liftgate, residential delivery and inside placement available — tell us on the quote.",
        "features": "Pallet jack and liftgate available on request\nDock-height and residential deliveries\nPOD uploaded with photos\nRecurring weekly and monthly routes\nCross-state full truckloads in 53 ft dry vans",
        "cta_note": "Weight, dimensions and freight class get confirmed before pickup.",
        "body": [
            ("heading", {"text": "From one pallet to a full truckload", "level": "h2", "anchor": "options"}),
            ("paragraph", "<p>If you can fit your shipment on a standard 48×40 pallet, our 26 ft box truck is usually the simplest and cheapest answer around Austin and San Antonio. Shipping further — Houston, DFW, El Paso or out of state — a 53 ft dry van gives you the best per-pallet rate.</p>"),
            ("checklist", {"title": "What to have ready when you book", "items": ["Pallet count, dimensions and total weight", "Whether you need a liftgate at pickup or delivery", "Dock or ground-level access at both ends", "Appointment windows (if the receiver requires one)", "Whether the shipment is stackable"]}),
            ("callout", {"title": "Not sure about freight class?", "text": "Most small businesses don't need to know NMFC codes for our dock-to-dock truckloads — just tell us what's on the pallet and its dimensions. If a carrier or broker needs a class, we'll help you work it out before quoting.", "style": "note"}),
            ("heading", {"text": "Retail and event restocks", "level": "h2", "anchor": "routes"}),
            ("paragraph", "<p>We run weekly restock routes for coffee roasters, breweries, boutiques and trade-show booths across Central Texas. Tell us your schedule and we'll build a standing route with the same driver each week — someone who knows your dock, your gate code and how you like your pallets turned.</p>"),
            ("heading", {"text": "Coverage and transit times", "level": "h2", "anchor": "transit"}),
            ("paragraph", "<p>Typical transit from our Austin yard: San Antonio same day, Houston and DFW next day, El Paso and out-of-state lanes 2–4 days depending on appointment windows. Every quote includes the truck, driver, fuel and standard cargo insurance.</p>"),
        ],
    },
    {
        "slug": "storage-and-donation-runs", "title": "Storage & donation runs", "service_key": "storage", "icon": "box",
        "card_image": "boxes-living", "hero_image": "couple-boxes", "popular": False, "sort_order": 5,
        "eyebrow": "Storage & donation runs",
        "hero_title": "Garage full? Storage unit halfway across town? We'll take a load off.",
        "hero_intro": "Not a full move — just a truckload of stuff that needs to go somewhere else. We pick up, drop off, and make sure your donation receipt gets signed.",
        "short_description": "Locker and storage-unit runs, donation drop-offs, small cleanouts and 'get this out of my garage' hauls.",
        "starting_price": 139, "price_unit": "starting · 16 ft box truck + driver", "price_note": "Donation runs are tax-deductible — we'll bring the signed receipt back to you.",
        "features": "Storage unit, locker and PODS®-style container runs\nDonation drop-offs at Goodwill, Savers or Salvation Army\nOne free stop along the way (within 5 miles)\nOld-unit sweep and photo confirmation\nTruck waits while you unlock and load",
        "cta_note": "We don't haul trash or hazardous waste — for that, ask us for a referral.",
        "body": [
            ("heading", {"text": "Small load, zero hassle", "level": "h2", "anchor": "how"}),
            ("paragraph", "<p>Maybe you're between leases, decluttering before a renovation, or rotating a storage unit that's been untouched since 2021. Book a truck and driver (with or without a helper), and we'll make one clean loop: pick up, stop at the donation center if needed, drop at storage, and text you a photo once the unit is locked.</p>"),
            ("checklist", {"title": "Popular runs", "items": ["Apartment to storage unit", "Storage unit to new apartment", "Garage cleanout with a donation stop", "Furniture donation pickup from your porch", "PODS®-style container loading"]}),
            ("callout", {"title": "Packing tip", "text": "Put the things you'll need first near the roll-up door. Sounds obvious until you're digging for your winter coats behind a treadmill in December.", "style": "tip"}),
        ],
    },
    {
        "slug": "event-logistics", "title": "Events & production", "service_key": "events", "icon": "tent",
        "card_image": "film-crew", "hero_image": "film-crew", "popular": False, "sort_order": 6,
        "eyebrow": "Events & production",
        "hero_title": "From the warehouse to load-in, before the first guest arrives.",
        "hero_intro": "Farmers' markets, pop-ups, weddings, film shoots and conference booths. We move the tables, tents, backline, props and branded bits — on time and in the right order.",
        "short_description": "Pop-ups, festivals, film shoots and trade-show booths — moved on tight load-in windows.",
        "starting_price": 199, "price_unit": "starting · 26 ft box truck + driver", "price_note": "Night and early-morning load-ins available; quote includes one pickup and one drop within Austin.",
        "features": "Load-in and load-out crews\nTents, tables, staging, backline and booth kits\nMulti-stop pickups across vendor locations\nStandby or return trips after the event\nCertificate of insurance for venues on request",
        "cta_note": "Weekend festival? Book at least two weeks ahead if you can.",
        "body": [
            ("heading", {"text": "We know load-in windows are non-negotiable", "level": "h2", "anchor": "windows"}),
            ("paragraph", "<p>Venues give you a 45-minute dock window, the rental company needs their tables back by 10, and the band's gear has to be in place before soundcheck. Event logistics is really just choreography. We'll build a simple run-of-show with you, bring the right truck and enough hands, and stay flexible when the schedule shifts.</p>"),
            ("checklist", {"title": "What we've moved lately", "items": ["Pop-up market booths and branded tents", "Film and photo production lighting kits", "Wedding rentals from three vendor warehouses", "Conference booths, banners and display cases", "Backline gear from storage to venue and back"]}),
            ("callout", {"title": "Need a truck on standby?", "text": "For multi-day shoots and festivals, we offer half-day and full-day standby rates. Call dispatch and tell us the venue, dates and load-in window.", "style": "note"}),
        ],
    },
]

TRUCKS = [
    {
        "slug": "pickup-truck", "title": "Pickup truck", "pricing_key": "pickup", "image": "pickup", "sort_order": 1,
        "eyebrow": "The fleet", "badge": "Smallest · quickest",
        "hero_title": "The pickup truck",
        "tagline": "The Marketplace workhorse.",
        "hero_intro": "One big thing, one quick trip. Our crew-cab pickups handle the jobs that don't need a whole box truck — and park anywhere.",
        "description": "A full-size pickup with a 6.5-foot bed, ratchet straps, moving blankets and a driver who isn't afraid to help you wiggle a dresser through a gate. Perfect for a single item or a light IKEA run.",
        "capacity": "1,000 lb", "dimensions": "6.5 ft bed × 4 ft wide", "seats": "Crew cab · up to 3 seats",
        "features": "Driver, straps and blankets included\nOne helper can ride along ($40/hr)\nGreat for couches, fridges, bikes and Marketplace finds\nNo ramp or liftgate — we lift by hand\nNot sized for full apartment moves",
    },
    {
        "slug": "cargo-van", "title": "Cargo van", "pricing_key": "van", "image": "delivery-van", "sort_order": 2,
        "eyebrow": "The fleet", "badge": "Most popular for deliveries",
        "hero_title": "The cargo van",
        "tagline": "The apartment-sized sprinter.",
        "hero_intro": "Weatherproof, easy to park and tall enough to stand boxes upright. Our high-roof cargo vans are the sweet spot for studio moves and furniture delivery.",
        "description": "A high-roof cargo van that holds a studio apartment's worth of boxes and a few key furniture pieces. Sliding side door makes loading on tight Austin streets a breeze, and everything stays dry if the weather turns.",
        "capacity": "2,500 lb", "dimensions": "10 ft long × 5.5 ft wide × 5.5 ft high", "seats": "2 seats in cab",
        "features": "Fits a studio or one-bedroom move with boxes\nSliding side door for tight street parking\nBlankets, straps and a hand truck included\nUp to 2 helpers ($40/hr each)\nNo ramp — crew lifts by hand",
    },
    {
        "slug": "16ft-box-truck", "title": "16 ft box truck", "pricing_key": "box16", "image": "box-truck", "sort_order": 3,
        "eyebrow": "The fleet", "badge": "The Austin standard",
        "hero_title": "The 16 ft box truck",
        "tagline": "The Austin move-day standard.",
        "hero_intro": "Fits most one-bedroom apartments, small offices and a surprisingly large amount of stuff when loaded right. The truck our crews ask for first.",
        "description": "Our most-booked truck. A 16-foot box with E-track tie-downs, a wide roll-up door and a low loading height so your crew isn't lifting boxes over their heads all morning. Roughly the size of a one-bedroom apartment — plus a little breathing room.",
        "capacity": "5,000 lb", "dimensions": "16 ft long × 7.5 ft wide × 7 ft high", "seats": "3 seats in cab",
        "features": "E-track tie-downs, blankets, dollies and straps included\nFits a one-bedroom apartment or small office\nLiftgate available on request\nUp to 3 helpers ($45/hr each)\nNeeds driveway or curbside parking (about 20 ft)",
    },
    {
        "slug": "26ft-box-truck", "title": "26 ft box truck", "pricing_key": "box26", "image": "box-truck-large", "sort_order": 4,
        "eyebrow": "The fleet", "badge": "For bigger homes & pallets",
        "hero_title": "The 26 ft box truck",
        "tagline": "For big houses and pallet runs.",
        "hero_intro": "Two-to-three-bedroom homes, bigger offices and most pallet deliveries. If you're wondering whether you need it: you probably do.",
        "description": "A full-size moving truck with a 26-foot box, a rear roll-up door and a side door for easy loading. It handles a three-bedroom house or several pallets without turning a move into Tetris. Our drivers are comfortable with tight alleys and loading docks alike.",
        "capacity": "10,000 lb", "dimensions": "26 ft long × 8 ft wide × 8.5 ft high", "seats": "3 seats in cab",
        "features": "Fits 2–3 bedroom homes, larger offices and 4–6 pallets\nLiftgate and pallet jack available on request\nE-track tie-downs and full blanket kit included\nUp to 3 helpers ($45/hr each)\nNeeds 35+ ft of clear curbside or driveway space",
    },
    {
        "slug": "53ft-dry-van", "title": "53 ft dry van", "pricing_key": "semi", "image": "semi-dusk", "sort_order": 5,
        "eyebrow": "The fleet", "badge": "Long-haul freight",
        "hero_title": "The 53 ft dry van",
        "tagline": "For full truckloads out of Texas.",
        "hero_intro": "When the shipment outgrows a box truck, our dry vans carry full loads to Houston, DFW, El Paso and beyond — with a real person on the other end of the phone.",
        "description": "A 53-foot dock-height trailer for full truckloads and multi-pallet freight. We handle the booking, dispatch and delivery confirmation ourselves, so you always know which truck your freight is on and who's driving it.",
        "capacity": "45,000 lb", "dimensions": "53 ft long × 8.5 ft wide × 9 ft high", "seats": "Sleeper cab · team drivers on request",
        "features": "Dock-height trailer with pallet-jack access\nFull truckloads across Texas and out-of-state lanes\nTeam drivers available for time-critical loads\nWeight, dimensions and freight class confirmed before pickup\nStandard cargo insurance included",
    },
]

TESTIMONIALS = [
    {"customer_name": "Maya R.", "detail": "Hyde Park · 2-bed apartment move", "avatar": "face-2", "rating": 5, "sort_order": 1, "source": "Google review", "featured": True,
     "quote": "I had a 9 am window and they texted at 8:40 that they were five minutes out. Two guys, one truck, three hours, and not a scratch on my grandmother's bookcase. I've already sent their number to two friends."},
    {"customer_name": "Daniel K.", "detail": "South Congress · Marketplace sofa pickup", "avatar": "face-1", "rating": 5, "sort_order": 2, "source": "Google review", "featured": False,
     "quote": "Bought a sectional off Facebook Marketplace that was never going to fit in my car. Booked at 11, it was in my living room by 3. Flat price, no drama, and they even took the seller's gate code so I didn't have to wait around."},
    {"customer_name": "Priya S.", "detail": "Round Rock · 11-person office relocation", "avatar": "face-4", "rating": 5, "sort_order": 3, "source": "Yelp", "featured": False,
     "quote": "We moved on a Saturday and had 11 people at desks by Monday at 8:30. Every box was labeled by department, the monitors were wrapped like they were going to space, and the COI showed up in our property manager's inbox before she had to ask twice."},
    {"customer_name": "Tom & Ellie B.", "detail": "Travis Heights · 3-bed home move", "avatar": "face-3", "rating": 5, "sort_order": 4, "source": "Google review", "featured": False,
     "quote": "Ray came out to look at the house beforehand, told us we'd need the 26-footer, and quoted a number we could actually plan around. On the day, the crew was early, kind to our kids, and worked around nap time like pros. Worth every penny."},
    {"customer_name": "Marisol G.", "detail": "East Austin · weekly retail restock", "avatar": "face-5", "rating": 5, "sort_order": 5, "source": "Google review", "featured": False,
     "quote": "We run a small vintage shop and Cargomile has been our Thursday truck for over a year. Same driver most weeks — Marcus knows our loading dock, our inventory and how we like things stacked. It's one less thing I think about."},
    {"customer_name": "Chris W.", "detail": "Pflugerville · storage unit cleanout", "avatar": "face-6", "rating": 5, "sort_order": 6, "source": "Google review", "featured": False,
     "quote": "I expected a sales pitch and got a straightforward quote in about two minutes. They met me at the storage unit, hauled everything to the donation center, and texted a photo of the signed receipt. Honest folks."},
]

FAQS = [
    # booking
    {"group": "booking", "sort_order": 1, "show_on_home": True, "question": "How does the online estimate work? Is it the final price?",
     "answer": "<p>Your estimate is calculated from the pickup and drop-off ZIP codes, truck size, helper count, stairs and any supplies. It's the same price we confirm when we book your truck. If something changes — an extra stop, a third flight of stairs, a much heavier load — we tell you before any extra work starts. You'll never get a surprise line item after delivery.</p>"},
    {"group": "booking", "sort_order": 2, "show_on_home": True, "question": "Can I book a truck for today?",
     "answer": "<p>Often, yes. We hold a few same-day slots for Austin-area moves and deliveries. If the online form lets you pick today, we have capacity; you'll still get a confirmation from a dispatcher before the truck rolls. For urgent requests, call <a href='tel:+15125550184'>(512) 555-0184</a> and we'll check the board in real time.</p>"},
    {"group": "booking", "sort_order": 3, "show_on_home": False, "question": "When do I pay, and how much is the deposit?",
     "answer": "<p>No card is needed to request a booking. Once a dispatcher confirms your truck, we text or email a secure link for a 20% deposit. The remaining balance is due after delivery by card, ACH or tap-to-pay — your crew lead carries a reader. Business accounts can apply for net-15 invoicing after their first job.</p>"},
    {"group": "booking", "sort_order": 4, "show_on_home": True, "question": "What if I need to reschedule or cancel?",
     "answer": "<p>Reschedule for free up to 24 hours before your window — just call or reply to your confirmation text. Cancellations more than 24 hours out are fully refunded. Inside 24 hours, we keep the deposit, because we've already turned down other work for that truck and crew.</p>"},
    # day
    {"group": "day", "sort_order": 5, "show_on_home": True, "question": "What do the helpers actually do? Do I have to help?",
     "answer": "<p>Helpers do the lifting, carrying, loading, strapping and unloading. You can absolutely help if you want to, but you don't have to lift a finger — plenty of customers point at the couch and supervise from the sidewalk. Two helpers is right for most one-bedroom moves; go with three for a larger home or a lot of stairs.</p>"},
    {"group": "day", "sort_order": 6, "show_on_home": False, "question": "How much can your crews move, and what can't you take?",
     "answer": "<p>We move furniture, boxes, appliances, office equipment, pallets and most household items. For safety and legal reasons we can't take hazardous materials (paint, propane, fuel, chemicals), firearms, cash, jewelry or irreplaceable documents, and we don't connect gas or water lines. If you're unsure about an item, text a photo to dispatch before move day.</p>"},
    {"group": "day", "sort_order": 7, "show_on_home": False, "question": "Do I need to be there for pickup or delivery?",
     "answer": "<p>Someone 18 or older should be present at pickup to sign the short job sheet, and at delivery to confirm placement and pay any balance. For store or Marketplace pickups, we can coordinate directly with the seller — just include their contact info in the booking notes and we'll send you a photo at pickup.</p>"},
    {"group": "day", "sort_order": 8, "show_on_home": True, "question": "How do I prepare for the crew's arrival?",
     "answer": "<p>Three things make the biggest difference: clear a parking spot near the door (or tell us about HOA rules and permits), have boxes taped up and ready to go, and reserve the freight elevator if you're in a condo or apartment building. We bring blankets, straps and dollies — you don't need to rent anything.</p>"},
    # business
    {"group": "business", "sort_order": 9, "show_on_home": False, "question": "Can you handle recurring deliveries for my business?",
     "answer": "<p>Yes. We run weekly, biweekly and monthly routes for shops, roasters, breweries, furniture makers and clinics. Regular routes get a dedicated driver where possible, consolidated invoicing and priority scheduling during busy weeks. Use the <a href='/contact/?topic=business'>business enquiry form</a> or call dispatch and we'll put together a simple route plan.</p>"},
    {"group": "business", "sort_order": 10, "show_on_home": False, "question": "Do you move pallets and freight outside Austin?",
     "answer": "<p>We do. Our 26 ft box truck handles one to six pallets around Central Texas; our 53 ft dry vans run full truckloads to Houston, Dallas–Fort Worth, San Antonio, El Paso and out-of-state lanes. Send over pallet count, dimensions, total weight and dock or liftgate needs, and we'll get a quote back within one business hour.</p>"},
    # damage
    {"group": "damage", "sort_order": 11, "show_on_home": False, "question": "Are my things insured while they're on the truck?",
     "answer": "<p>Every job carries $2 million in cargo and liability coverage through our commercial policy, and we're licensed and bonded in Texas. If something gets damaged in our care, tell your crew lead before they leave and we'll file a claim the same day. Our claims rate is about 0.6%, and we work hard to keep it that way with blankets, wrap and proper strapping.</p>"},
    {"group": "damage", "sort_order": 12, "show_on_home": False, "question": "What happens if something gets damaged?",
     "answer": "<p>Point it out to your crew lead before they leave — they'll take photos and start a claim on the spot. Our claims partner reviews photos and receipts within two business days, and most straightforward claims are settled within a week. You'll have a named contact at Cargomile throughout, not a 1-800 number.</p>"},
]

COVERAGE = [
    ("Austin", "Central, South, East, North & Northwest", True, "15–25 min from the yard"),
    ("South Congress", "Zip 78704 — narrow streets, we know them", True, "15 min from the yard"),
    ("Hyde Park & Mueller", "Permit-friendly, alley-smart crews", True, "20 min from the yard"),
    ("Travis Heights & Bouldin", "Plus Zilker, Barton Hills and 78704", True, "15 min from the yard"),
    ("East Austin", "78702, 78721, 78722, 78723", True, "10 min from the yard"),
    ("Westlake Hills & Rollingwood", "Gated driveways welcome", True, "25 min from the yard"),
    ("Round Rock", "Plus Hutto and Wells Branch", True, "30 min from the yard"),
    ("Pflugerville", "Same-day trucks most weekdays", True, "25 min from the yard"),
    ("Cedar Park & Leander", "Including Brushy Creek", True, "35 min from the yard"),
    ("Georgetown", "Sun City and downtown", True, "40 min from the yard"),
    ("San Marcos & Kyle", "Texas State move-in weekends included", True, "35–45 min from the yard"),
    ("Buda", "Plus Mountain City", True, "25 min from the yard"),
    ("Lakeway & Bee Cave", "Hill Country routes", True, "35 min from the yard"),
    ("Dripping Springs", "Plus Driftwood", True, "40 min from the yard"),
    ("Manor & Elgin", "Weekday afternoons often available", True, "30 min from the yard"),
    ("Bastrop", "Same-day by request", True, "45 min from the yard"),
    ("Lockhart", "Same-day by request", True, "40 min from the yard"),
    ("Marble Falls", "Next-day standard; same-day when available", False, "1 hr from the yard"),
    ("Wimberley", "Next-day standard; same-day when available", False, "50 min from the yard"),
    ("Temple & Killeen", "Next-day truck and freight runs", False, "1 hr 15 min from the yard"),
    ("San Antonio", "Daily freight, next-day home moves", False, "1 hr 30 min from the yard"),
    ("Houston & Dallas–Fort Worth", "Freight and full-truckload routes", False, "Next-day transit"),
]

HOME_STATS = [
    ("31,400+", "loads moved since 2016"),
    ("4.9/5", "from 412 neighbor reviews"),
    ("96%", "arrived inside the window"),
    ("18 min", "average reply in dispatch hours"),
]

PARTNERS = [
    ("Gibson & Co. Realtors", "staging deliveries"),
    ("Eastside Coffee Roasters", "weekly restocks"),
    ("Cedar & Clay", "showroom last mile"),
    ("Wheatville Furniture", "white-glove delivery"),
    ("Violet Sound Co.", "tour & event gear"),
    ("Mueller Dental Group", "office moves"),
]

STEPS = [
    ("Tell us what's moving", "Pick a service, drop in two ZIP codes and choose a truck. The price updates as you go — no phone tag, no 'we'll get back to you.'"),
    ("Get a flat, honest price", "Your estimate includes the truck, driver, mileage, helpers and supplies. A dispatcher double-checks it and texts your confirmation, usually within 15 minutes."),
    ("We show up and handle it", "Your crew lead texts when the truck leaves the yard. We wrap, load, drive, unload and put things where you want them. You pay the balance only after delivery."),
]

WHY_POINTS = [
    ("The quote we confirm is the price you pay", "Your online estimate is locked when we confirm your truck. If something changes — an extra flight of stairs, a second stop — we tell you before the work starts, not after."),
    ("Vetted crews, not randoms with a truck", "Every driver has a clean motor-vehicle record, a background check and at least two years behind the wheel. Our helpers are Cargomile employees, not day labor pulled off a corner."),
    ("A real person answers the phone", "Call (512) 555-0184 and an Austin dispatcher picks up — not a call center. After hours, the phone rolls to the on-call crew lead."),
    ("Blankets, straps and dollies come standard", "We don't nickel-and-dime for the basics. Everything gets wrapped and strapped before we roll, and every job carries $2M in cargo coverage."),
]

ABOUT_STORY = (
    "<p>In 2016, Ray Delgado was driving a rented box truck on the weekends to help friends move. He kept noticing the same thing: people weren't short on stuff. They were short on someone reliable to help them move it. The big rental chains handed over a set of keys and wished them luck. The brokers advertised one price and showed up with another. Nobody seemed to answer the phone.</p>"
    "<p>Cargomile started with one 16-foot truck, a flip phone and a rule Ray still repeats at every Monday morning huddle: <em>answer the phone, show up early, and quote it like it's your own money.</em> The first year we moved 214 households, mostly through word of mouth from real estate agents and neighbors in Travis Heights.</p>"
    "<p>Ten years later, we're 12 trucks, 23 crew members and a small dispatch office off Todd Lane. We still move apartments and deliver Marketplace sofas. We also run weekly restock routes for East Austin shops, move clinics on the weekend and send 53-foot dry vans to Houston and DFW. What hasn't changed is who picks up when you call, and how carefully your grandmother's bookcase gets treated.</p>"
)

ABOUT_STATS = [
    ("12", "trucks in our own fleet — no brokers, no rentals"),
    ("23", "W-2 crew members who live right here"),
    ("1,900+", "customers who've booked us more than once"),
    ("7 days", "a week on the road (yes, even most holidays)"),
]

ABOUT_VALUES = [
    ("Show up early. Not 'on time' — early.", "Our arrival windows are two hours wide because Austin traffic is Austin traffic. But when we can get there sooner, we do. Crews are dispatched with a cushion, not a prayer."),
    ("Quote it like it's our own money.", "We'd rather lose a job than surprise a customer with a bill they didn't expect. If we misjudged the size of a load, that's on us to solve — not on you to pay for."),
    ("Treat every box like it's got Grandma's china in it.", "Blankets and straps aren't decoration. Our crews are trained to pad corners, wrap legs and never stack heavy on fragile. Our damage rate is 0.6% — and we'd like to keep it there."),
    ("Leave it better than we found it.", "We sweep the truck, take our tape and water bottles with us, and ask 'is there anything that isn't where you want it?' before we hand over the keys. Small things add up."),
]

TEAM = [
    {"name": "Ray Delgado", "role": "Founder & head dispatcher", "photo": "mover-smile",
     "bio": "Ray drove the first Cargomile truck and still takes Saturday routes when the board gets busy. He grew up in Brownsville, moved to Austin for UT, and knows which streets in 78704 you can't fit a 26-footer down.",
     "fun_fact": "Keeps a running list of the best breakfast tacos within two miles of every job site."},
    {"name": "Nia Brooks", "role": "Operations lead", "photo": "ops-clipboard",
     "bio": "Nia runs the dispatch board, the crew schedule and the little details that keep move day boring in the best way. Before Cargomile she managed logistics for a San Antonio food distributor, which is as chaotic as it sounds.",
     "fun_fact": "Color-codes the truck board and refuses to apologize for it."},
    {"name": "Marcus Reed", "role": "Fleet lead", "photo": "mover-warehouse",
     "bio": "Marcus has been driving professionally for 14 years and oversees maintenance, inspections and driver training. If a truck makes a sound it shouldn't, Marcus already heard it.",
     "fun_fact": "Restores a 1972 Ford F-100 in his garage on Sundays."},
]

HOME_PROCESS_INTRO = "Booking a truck should take less time than finding parking on South Congress. Here's the whole process, start to finish."

HOME_SERVICES_INTRO = "Six ways to get something from here to there — each with a flat price, a right-sized truck and a crew that knows what it's doing."

HOME_FLEET_INTRO = "Our own trucks, maintained in-house and cleaned between jobs. Not sure what you need? The booking form suggests the right size based on what you're moving."

HOME_WHY_TITLE = "You've got enough going on. We're the part that shows up."

HOME_REVIEWS_INTRO = "412 reviews and counting. We don't filter the bad ones out — we just try to earn the next one too."
