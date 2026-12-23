from __future__ import annotations

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.utils import timezone
from wagtail.models import Page, Site

from . import seed_blog, seed_data
from .models import (
    AboutPage, BlogAuthor, BlogCategory, BlogIndexPage, BlogPostPage, Booking, BookingPage,
    ContactMessage, ContactPage, CoverageArea, CoveragePage, FAQItem, FAQPage, FleetIndexPage,
    HomePage, NewsletterSubscriber, PartnerItem, ProcessStep, ServiceIndexPage, ServicePage,
    SiteSettings, StandardPage, StatItem, TeamMember, Testimonial, TrackingPage, TruckPage,
    ValueItem, WhyPoint,
)
from .pricing import estimate
from .seed_utils import import_images


def _add(parent, cls, **kwargs):
    page = cls(**kwargs)
    parent.add_child(instance=page)
    return page


def _add_children(page, items):
    return list(items)


def seed_blog_pages(blog_index, images):
    categories = {}
    for row in seed_blog.CATEGORIES:
        categories[row["slug"]] = BlogCategory.objects.create(**row)
    authors = {}
    for row in seed_blog.AUTHORS:
        photo = images.get(row["photo"])
        authors[row["name"]] = BlogAuthor.objects.create(
            name=row["name"], role=row["role"], bio=row["bio"], photo=photo,
            favorite_load=row["favorite_load"],
        )
    posts = []
    for row in seed_blog.POSTS:
        post = _add(
            blog_index, BlogPostPage,
            title=row["title"], slug=row["slug"], hero_eyebrow=row["eyebrow"], hero_title=row["title"],
            hero_intro=row["hero_intro"], hero_image=images.get(row["image"]),
            hero_image_alt=images[row["image"]].description if images.get(row["image"]) else "",
            date=timezone.datetime.fromisoformat(row["date"]).date(),
            author=authors[row["author"]], category=categories[row["category"]],
            excerpt=row["excerpt"], read_time=row["read_time"], featured=row["featured"],
            body=row["body"],
        )
        post.save_revision().publish()
        posts.append(post)
    return categories, authors, posts


def seed_home(root, images):
    home = HomePage(
        title="Home", slug="home", seo_title="Cargomile — Book a truck in Austin in about 30 seconds",
        search_description="Austin's friendliest truck crew. Upfront pricing on home moves, furniture delivery, office moves and pallet freight. Book online in about 30 seconds.",
        hero_eyebrow="Austin's truck crew since 2016",
        hero_title="Book a truck.", hero_highlight="Skip the heavy lifting.",
        hero_intro="Cargomile sends a vetted driver, a right-sized truck and — if you want us — a couple of strong backs. Moves, store pickups, offices and pallets, with a flat price in about 30 seconds.",
        hero_microcopy="No card needed to book · Free reschedule up to 24 hours out",
        hero_image=images["box-truck-large"], hero_image_alt="A clean white Cargomile box truck ready for a move in Austin",
        hero_image_tag="16 ft box truck · ready to roll",
        quick_note="Instant estimate. Real trucks. Real people.",
        partners_label="Trusted by Austin shops, studios & property managers",
        process_eyebrow="How it works", process_title="From “I'll just rent a truck” to “it's already done.”",
        process_intro=seed_data.HOME_PROCESS_INTRO,
        services_eyebrow="What we move", services_title="If it fits, it flies. If it's heavy, we lift it.",
        services_intro=seed_data.HOME_SERVICES_INTRO,
        fleet_eyebrow="The fleet", fleet_title="Right truck. Right price. No “sorry, all we had was a 26-footer.”",
        fleet_intro=seed_data.HOME_FLEET_INTRO,
        why_eyebrow="Why Cargomile", why_title=seed_data.HOME_WHY_TITLE,
        why_intro="We're not a broker, and we're not a rental counter. We own the trucks, we employ the crews, and we live here. That's why the little things get handled.",
        why_image=images["couch-street"], why_image_alt=images["couch-street"].description,
        why_badge_value="96%", why_badge_label="of jobs finished inside the window",
        reviews_eyebrow="Neighbors, not numbers", reviews_title="The reviews write themselves. We just try to keep earning them.",
        reviews_intro=seed_data.HOME_REVIEWS_INTRO,
        coverage_eyebrow="Where we roll", coverage_title="Austin metro today. Texas freight tomorrow.",
        coverage_intro="Our yard is ten minutes from downtown, so most of Central Texas is an easy morning drive. Outside the metro? Our freight vans cover the rest of Texas every week.",
        faq_eyebrow="Good questions", faq_title="The things people ask before they book.",
        cta_title="Your couch called.", cta_highlight="It's ready to move.",
        cta_text="Get a flat estimate in about 30 seconds. Rather talk it through? Call (512) 555-0184 and a real Austin dispatcher will pick up.",
        cta_note="Open 7 days · Same-day trucks when the board allows",
    )
    root.add_child(instance=home)
    for value, label in seed_data.HOME_STATS:
        home.stats.create(value=value, label=label)
    for name, note in seed_data.PARTNERS:
        home.partners.create(name=name, note=note)
    for title, text in seed_data.STEPS:
        home.steps.create(title=title, text=text)
    for title, text in seed_data.WHY_POINTS:
        home.why_points.create(title=title, text=text)
    home.save_revision().publish()
    return home


def seed_services_fleet(home, images):
    service_index = _add(
        home, ServiceIndexPage, title="Services", slug="services",
        seo_title="Truck services in Austin — Cargomile",
        search_description="Home moves, furniture delivery, office moves, pallet freight, storage runs and event logistics across Austin.",
        hero_eyebrow="What we move", hero_title="One call. The right truck. A crew that shows up.",
        hero_intro="Six services, one simple idea: tell us what you need moved, where it's going, and we'll give you a flat price. No rental counter, no brokerage, no nonsense.",
        intro_heading="Pick the job that sounds most like yours.",
        note="Not sure which service fits? Start with a home move or a furniture delivery and add a note — we'll sort it out and call you if we have a question.",
        hero_image=images["couch-street"], hero_image_alt=images["couch-street"].description,
    )
    for row in seed_data.SERVICES:
        page = _add(
            service_index, ServicePage,
            title=row["title"], slug=row["slug"], seo_title=f"{row['title']} in Austin — Cargomile",
            search_description=row["short_description"],
            hero_eyebrow=row["eyebrow"], hero_title=row["hero_title"], hero_intro=row["hero_intro"],
            hero_image=images[row["hero_image"]], hero_image_alt=images[row["hero_image"]].description,
            service_key=row["service_key"], icon=row["icon"], short_description=row["short_description"],
            starting_price=row["starting_price"], price_unit=row["price_unit"], price_note=row["price_note"],
            features=row["features"], popular=row["popular"], sort_order=row["sort_order"],
            body=row["body"], cta_note=row["cta_note"],
        )
        page.save_revision().publish()

    fleet_index = _add(
        home, FleetIndexPage, title="Our fleet", slug="fleet",
        seo_title="Trucks & rates — Cargomile Austin",
        search_description="Pickup trucks, cargo vans, 16 and 26 ft box trucks and 53 ft dry vans. Clear Austin rates and what's included.",
        hero_eyebrow="The fleet", hero_title="Five trucks. Zero rental-counter surprises.",
        hero_intro="Every truck is ours, maintained in-house and stocked with blankets, straps and dollies. Rates below are for Austin-area jobs; your booking page gives the exact all-in price including mileage, helpers and extras.",
        intro_heading="What should I book?",
        included_title="Every Cargomile truck comes with",
        included_items="A vetted, background-checked driver\nMoving blankets and ratchet straps\nA furniture dolly and hand truck\nFuel, standard mileage and cargo insurance\nText updates from your crew lead\nA clean cargo area (we sweep between jobs)",
        rate_note="Base rates include the truck, driver and the mileage shown. Long-distance trips add $2.35–$3.75 per mile beyond the included miles, and helpers are billed at $40–$45/hr for the loading/unloading window, not from portal to portal. Skip the line and book online — the estimate you see is the price we confirm.",
        hero_image=images["semi-fleet"], hero_image_alt=images["semi-fleet"].description,
    )
    for row in seed_data.TRUCKS:
        page = _add(
            fleet_index, TruckPage,
            title=row["title"], slug=row["slug"], seo_title=f"{row['title']} rental with driver in Austin — Cargomile",
            search_description=row["tagline"],
            hero_eyebrow=row["eyebrow"], hero_title=row["title"], hero_intro=row["hero_intro"],
            hero_image=images[row["image"]], hero_image_alt=images[row["image"]].description,
            pricing_key=row["pricing_key"], tagline=row["tagline"], description=row["description"],
            badge=row["badge"], capacity=row["capacity"], dimensions=row["dimensions"], seats=row["seats"],
            features=row["features"], sort_order=row["sort_order"],
        )
        page.save_revision().publish()
    return service_index, fleet_index


def seed_company_pages(home, images, categories):
    about = _add(
        home, AboutPage, title="About us", slug="about",
        seo_title="About Cargomile — Austin's truck crew since 2016",
        search_description="One truck, a flip phone and a promise to answer the phone. Meet the people behind Cargomile.",
        hero_eyebrow="The people under the caps", hero_title="We're the crew your neighbor recommends.",
        hero_intro="Cargomile is 23 people in Austin who like showing up early, lifting heavy things carefully and answering the phone when you call. This is how we got here.",
        story_eyebrow="Our story", story_title="One truck, a flip phone and a lot of 6 am coffee.",
        story_lede="Ray Delgado started Cargomile in 2016 with a rented box truck and a hunch: people didn't need another rental counter. They needed someone reliable to show up.",
        story_body=seed_data.ABOUT_STORY, story_image=images["mover-smile"],
        story_image_alt=images["mover-smile"].description,
        story_image_caption="Ray at the yard on Todd Lane — yes, he still drives on busy Saturdays.",
        story_badge_value="2016", story_badge_label="First truck, first load, first 6 am start",
        values_title="Four rules we actually follow", values_intro="We wrote these down in 2017 and read them at every Monday huddle. They're not fancy, but they're why people book us twice.",
        team_title="The folks behind the trucks", team_intro="Some of us drive, some dispatch, all of us have pulled a couch out of a third-floor walk-up.",
        cta_title="Got a move coming up? Let's make it the easy part of your week.",
        hero_image=images["couch-street"], hero_image_alt=images["couch-street"].description,
    )
    for value, label in seed_data.ABOUT_STATS:
        about.stats.create(value=value, label=label)
    for title, text in seed_data.ABOUT_VALUES:
        about.values.create(title=title, text=text)
    for row in seed_data.TEAM:
        about.team_members.create(name=row["name"], role=row["role"], bio=row["bio"], fun_fact=row["fun_fact"], photo=images[row["photo"]])
    about.save_revision().publish()

    coverage = _add(
        home, CoveragePage, title="Service area", slug="service-area",
        seo_title="Austin service area & long-distance trucking — Cargomile",
        search_description="Check whether Cargomile delivers to your ZIP, and see our Central Texas and freight coverage.",
        hero_eyebrow="Where we roll", hero_title="If there's a road, we can probably get a truck down it.",
        hero_intro="Our yard sits just south of downtown, so same-day trucks cover most of the Austin metro. Beyond that, our box trucks and dry vans run across Texas every week.",
        map_eyebrow="The home turf", map_caption="Austin is home base. The blue pins are towns we reach most days.",
        list_title="Towns we know by heart", list_intro="Core areas get same-day and next-day trucks. Outside the core, we run scheduled routes — call and we'll find a slot.",
        long_distance_title="Heading further afield?", long_distance_text="We run pallet freight and full truckloads to San Antonio, Houston, Dallas–Fort Worth, El Paso and out-of-state lanes. Home moves beyond about 45 miles are quoted as long-distance jobs, so add your ZIPs on the booking page and we'll include the longer crew day automatically.",
        zip_note="Not sure if we reach you? Type your ZIP below — if it's in our same-day zone, you'll see it right away.",
        hero_image=images["semi-dusk"], hero_image_alt=images["semi-dusk"].description,
    )
    for name, note, core, drive_time in seed_data.COVERAGE:
        coverage.areas.create(name=name, note=note, core=core, drive_time=drive_time)
    coverage.save_revision().publish()

    faq = _add(
        home, FAQPage, title="FAQ", slug="faq",
        seo_title="Frequently asked questions — Cargomile",
        search_description="Pricing, booking, move day, business freight and coverage — answers to the questions we hear most.",
        hero_eyebrow="Good questions", hero_title="Everything you were about to ask. Answered.",
        hero_intro="Booking a truck shouldn't require a decoder ring. Here are the questions we hear most, sorted by topic. Still unsure? Call (512) 555-0184 and ask a real person.",
        intro_heading="Pick a topic",
        still_title="Still have a question?", still_text="Call dispatch at (512) 555-0184 or send a note. We answer within one business hour, Monday through Saturday.",
    )

    contact = _add(
        home, ContactPage, title="Contact", slug="contact",
        seo_title="Contact Cargomile — Austin truck dispatch",
        search_description="Call, email or send a note to Cargomile's Austin dispatch team. Real people, quick replies.",
        hero_eyebrow="Talk to a person", hero_title="A real Austin dispatcher picks up. Every time.",
        hero_intro="Questions about a quote, a tricky pickup, a business route or a booking already on the board? Call, text or send a note below and we'll get back to you fast.",
        form_title="Send dispatch a note", form_intro="Tell us a little about what you need. We reply within one business hour, Monday to Saturday.",
        response_note="Average reply time: 18 minutes during dispatch hours.",
        map_caption="Our yard is just off Todd Lane, minutes from US-183 and SH-71.",
    )

    track = _add(
        home, TrackingPage, title="Track a booking", slug="track",
        seo_title="Track your booking — Cargomile",
        search_description="Look up your Cargomile booking with your reference and email to see the latest status.",
        hero_eyebrow="Booking lookup", hero_title="Where's my truck?",
        hero_intro="Enter the reference from your confirmation email and the email you booked with. We'll show you the latest status from dispatch.",
        help_title="Can't find your reference?", help_text="It looks like CM-XXXXXX and is in the subject line of your confirmation email. If you're on the clock and can't find it, call (512) 555-0184 — a dispatcher can look it up by your phone number.",
    )

    book = _add(
        home, BookingPage, title="Book a truck", slug="book",
        seo_title="Book a truck online — instant estimate | Cargomile",
        search_description="Get a flat, all-in estimate and request a truck in about 60 seconds. Home moves, deliveries, offices, freight and more across Austin.",
        hero_eyebrow="Book a truck", hero_title="Let's get you a truck.",
        hero_intro="Four short steps. No card needed today. The price on the right updates as you go and is the price we confirm before dispatch.",
        form_title="Tell us about the job", form_intro="Takes about a minute. You can go back and change anything before confirming.",
        sidebar_note="Your estimate updates as you type. A dispatcher confirms every request personally — usually within 15 minutes during dispatch hours.",
        fine_print="<p><strong>The honest print:</strong> your estimate includes the truck, driver, fuel, included miles, helpers, stairs and supplies shown above. It is the price we confirm when we book your truck. If your move turns out to be different from what was described — extra stops, more stair flights, a much larger load — we will tell you before any extra work starts. Tolls and parking are reimbursed at cost. Cancel or reschedule free up to 24 hours before your window. A 20% deposit is due after we confirm, and the balance is due after delivery. Coverage: $2M cargo & liability on every job.</p>",
    )

    privacy = _add(
        home, StandardPage, title="Privacy policy", slug="privacy", hero_eyebrow="The fine print",
        hero_title="Privacy policy", hero_intro="We collect only what we need to move your stuff and run the business. Here's exactly what that means.",
        last_updated=timezone.localdate(),
        body=[
            ("heading", {"text": "What we collect", "level": "h2", "anchor": "collect"}),
            ("paragraph", "<p>When you request a booking we store your name, email, phone number, pickup and drop-off details, move date and any notes you give us. If you subscribe to our emails we store your email address and optional first name. Like most websites, our server logs basic technical information such as your IP address and browser type for security and troubleshooting.</p>"),
            ("heading", {"text": "How we use it", "level": "h2", "anchor": "use"}),
            ("paragraph", "<p>We use your details to quote, confirm and complete your booking, to send the crew to the right place, and to answer your questions. With your permission, we send one useful email a month with moving tips and occasional offers. We never sell your personal information to data brokers — full stop.</p>"),
            ("heading", {"text": "Who we share it with", "level": "h2", "anchor": "share"}),
            ("paragraph", "<p>Only the people who need it to do the job: our dispatch team, your assigned crew, our payment processor, our email provider and our insurance partner if there's a claim. If you ask us to coordinate with a building manager or marketplace seller, we share only what's needed for that pickup or delivery.</p>"),
            ("heading", {"text": "How long we keep it", "level": "h2", "anchor": "retention"}),
            ("paragraph", "<p>Booking records are kept for seven years for tax, insurance and dispute purposes. Newsletter data is kept until you unsubscribe. Contact messages are deleted after two years unless they relate to a job. You can ask us to correct, export or delete your information at any time by emailing hello@cargomile.com.</p>"),
            ("callout", {"title": "This is a demo site", "text": "Cargomile is a portfolio demo. Bookings, contact messages and newsletter sign-ups submitted here are stored in a local SQLite database for demonstration and are cleared whenever the demo is reset.", "style": "note"}),
        ],
    )
    terms = _add(
        home, StandardPage, title="Terms of service", slug="terms", hero_eyebrow="The fine print",
        hero_title="Terms of service", hero_intro="Plain-language terms for booking a truck with Cargomile. No 14-page scroll.",
        last_updated=timezone.localdate(),
        body=[
            ("heading", {"text": "Quotes and estimates", "level": "h2", "anchor": "quotes"}),
            ("paragraph", "<p>The online estimate is based on the ZIP codes, truck, helper count, stairs and supplies you enter. It becomes the confirmed price when a dispatcher accepts your request and you receive a confirmation. If the actual job differs materially — more items, additional stops, more stairs, difficult access — we will explain any change in price before doing the extra work.</p>"),
            ("heading", {"text": "Deposits, rescheduling and cancellations", "level": "h2", "anchor": "deposits"}),
            ("paragraph", "<p>A 20% deposit is due after we confirm your truck, with the balance due after delivery. Reschedule or cancel free of charge up to 24 hours before your arrival window. Within 24 hours, the deposit is non-refundable because that truck and crew have been reserved for you.</p>"),
            ("heading", {"text": "Your responsibilities", "level": "h2", "anchor": "you"}),
            ("paragraph", "<p>Please pack boxes so they can be safely carried, empty fuel from power equipment, and remove cash, jewelry, firearms, hazardous materials and irreplaceable documents before we arrive. We do not disconnect or reconnect utilities, gas lines or appliances. Someone 18 or older must be present at pickup and delivery.</p>"),
            ("heading", {"text": "Coverage and claims", "level": "h2", "anchor": "claims"}),
            ("paragraph", "<p>Every job carries $2 million in cargo and liability coverage. Report any damage to your crew lead before they leave or email dispatch within 24 hours. We'll take photos, open a claim the same day and stay your point of contact until it's resolved.</p>"),
            ("callout", {"title": "This is a demo site", "text": "Cargomile is a fictional company built as a portfolio demonstration of a Wagtail website. Nothing on this site is a real commercial offer, and no payments are collected.", "style": "note"}),
        ],
    )
    for page in (faq, contact, track, book, privacy, terms):
        page.save_revision().publish()
    return about, coverage, faq, contact, track, book, privacy, terms


def seed_shared_content(images):
    for row in seed_data.FAQS:
        FAQItem.objects.create(
            question=row["question"], answer=row["answer"], group=row["group"],
            sort_order=row["sort_order"], show_on_home=row["show_on_home"],
        )
    for row in seed_data.TESTIMONIALS:
        Testimonial.objects.create(
            quote=row["quote"], customer_name=row["customer_name"], detail=row["detail"],
            avatar=images.get(row["avatar"]), rating=row["rating"], featured=row["featured"],
            sort_order=row["sort_order"], source=row["source"],
        )


BOOKING_SEED = [
    (0, "home_move", "78704", "78745", "box16", 2, 1, "starter", "08:00", "in_progress", "Maya Ramirez", "maya.ramirez@example.com", "(512) 555-0142", "1408 Bouldin Ave", "2210 Cedar Bend Dr", "Grandmother's walnut bookcase needs extra padding. Gate code 4417.", "Marcus Reed", "Repeat customer. Bookcase is 5 ft tall — pad extra.", 6),
    (0, "delivery", "78704", "78702", "van", 1, 2, "none", "10:00", "confirmed", "Daniel Kim", "daniel.kim@example.com", "(512) 555-0188", "1704 S Congress Ave", "1208 E 6th St", "Green velvet sofa from Marketplace. Narrow stairwell, 2 flights.", "Luis Ortega", "Seller leaving town Friday — call 30 min ahead.", 3),
    (0, "office_move", "78701", "78702", "box16", 2, 0, "none", "12:00", "confirmed", "Priya Shah", "priya.shah@northloopstudio.com", "(512) 555-0117", "301 Congress Ave, Floor 9", "1601 E Cesar Chavez St", "12 desks, 15 monitors, boxes labeled by department. Freight elevator 12–2 pm.", "Ray Delgado", "COI sent to building manager.", 4),
    (1, "home_move", "78704", "78664", "box26", 3, 1, "full", "08:00", "confirmed", "Tom Bennett", "tom.bennett@example.com", "(512) 555-0155", "1902 Oxford Ave", "4103 Bent Tree Loop", "3-bedroom house. Piano stays. Two cats will be in a bedroom.", "Ray Delgado", "Ray did the walkthrough — 26-footer confirmed.", 8),
    (1, "freight", "78744", "77002", "box26", 0, 0, "none", "08:00", "new", "Marisol Guerra", "marisol@eastsidecoffee.example", "(512) 555-0129", "4108 Todd Ln", "1201 Fannin St, Houston", "4 pallets of roasted coffee, 1,920 lb total. Liftgate at delivery.", "", "Needs delivery appointment before 2 pm.", 1),
    (1, "storage", "78757", "78758", "box16", 1, 0, "none", "10:00", "new", "Chris Walker", "chris.walker@example.com", "(512) 555-0163", "7712 Burnet Rd", "9001 N Lamar Blvd", "Storage unit cleanout, about 20 boxes and a treadmill.", "", "", 1),
]

BOOKING_SEED += [
    (2, "events", "78702", "78701", "box26", 2, 0, "none", "10:00", "confirmed", "June Park", "june@violetsound.example", "(512) 555-0194", "2400 E Cesar Chavez St", "500 E 4th St", "Backline and lighting for a 2-day showcase. Load-in 10 am, load-out Sunday.", "Luis Ortega", "Venue dock reservation 10:00–10:45.", 5),
    (2, "delivery", "78745", "78704", "van", 1, 1, "none", "14:00", "new", "Alicia Moreno", "alicia.moreno@example.com", "(512) 555-0171", "7001 Manchaca Rd", "2103 S Lamar Blvd", "Queen bed frame + mattress from consignment store. Two flights up.", "", "", 1),
    (3, "home_move", "78751", "78723", "box16", 2, 0, "starter", "10:00", "confirmed", "Jordan Patel", "jordan.patel@example.com", "(512) 555-0136", "4608 Avenue H", "6105 Manor Rd", "One-bedroom duplex. Packed and ready except the kitchen.", "Marcus Reed", "Customer requested starter kit left unopened if possible.", 4),
    (4, "office_move", "78701", "78746", "box26", 3, 0, "none", "08:00", "new", "Lena Ortiz", "lena.ortiz@muellerdental.example", "(512) 555-0108", "600 Congress Ave", "3811 Bee Caves Rd", "Dental practice move — 18 workstations, after-hours preferred. COI needed.", "", "After-hours access — building requires COI 48 hrs ahead.", 1),
    (5, "home_move", "78702", "78610", "box26", 3, 1, "full", "08:00", "confirmed", "Sofia Alvarez", "sofia.alvarez@example.com", "(512) 555-0122", "1112 Tillery St", "135 Valley Run", "3-bedroom to Buda. Full packing kit. Portable AC unit in garage.", "Ray Delgado", "", 7),
    (7, "freight", "78744", "78205", "box26", 0, 0, "none", "09:00", "new", "Wheatville Furniture", "ops@wheatville.example", "(512) 555-0176", "4108 Todd Ln, Dock 2", "200 E Market St, San Antonio", "6 pallets of showroom pieces. Dock at both ends.", "", "Regular monthly run candidate.", 2),
]

BOOKING_SEED += [
    (-8, "home_move", "78704", "78745", "box16", 2, 1, "starter", "08:00", "completed", "Rachel Nguyen", "rachel.nguyen@example.com", "(512) 555-0113", "1500 Eva St", "3105 Sesbania Dr", "One-bedroom apartment. Plants on the balcony.", "Luis Ortega", "", 15),
    (-10, "delivery", "78745", "78704", "van", 1, 0, "none", "14:00", "completed", "Ben Carter", "ben.carter@example.com", "(512) 555-0164", "2100 W William Cannon Dr", "1802 Monroe St", "Dining table and six chairs, already wrapped.", "Luis Ortega", "", 13),
    (-12, "office_move", "78702", "78701", "box16", 2, 0, "none", "09:00", "completed", "Gibson & Co. Realtors", "office@gibsonco.example", "(512) 555-0198", "1204 E 11th St", "815 Brazos St, Suite 400", "6 desks, 10 chairs, filing cabinets and staging furniture.", "Marcus Reed", "Weekly route lead — add to follow-up list.", 18),
    (-15, "home_move", "78702", "78751", "box16", 2, 0, "none", "12:00", "cancelled", "Kyle Jensen", "kyle.jensen@example.com", "(512) 555-0179", "2205 E 7th St", "4906 Clarkson Ave", "Lease fell through — customer cancelled inside 24 hours.", "", "Deposit retained per policy.", 20),
    (-20, "home_move", "78751", "78757", "box26", 3, 1, "full", "08:00", "completed", "Dana Whitfield", "dana.whitfield@example.com", "(512) 555-0140", "5204 Avenue F", "8306 Rockwood Ln", "3-bedroom house, garage gym, deep freeze.", "Ray Delgado", "", 28),
    (-26, "freight", "78744", "78205", "box26", 0, 0, "none", "09:00", "completed", "Wheatville Furniture", "ops@wheatville.example", "(512) 555-0176", "4108 Todd Ln, Dock 2", "200 E Market St, San Antonio", "4 pallets, showroom chairs.", "Marcus Reed", "POD emailed.", 31),
    (-33, "storage", "78704", "78745", "van", 1, 0, "none", "10:00", "completed", "Elena Vasquez", "elena.vasquez@example.com", "(512) 555-0181", "1110 Bouldin Ave", "4501 S Congress Ave", "Donation run — 12 boxes and two armchairs.", "Luis Ortega", "Goodwill receipt emailed.", 36),
]


def seed_bookings():
    today = timezone.localdate()
    for (offset, service, p1, p2, truck, helpers, stairs, supplies, window, status, name, email, phone, addr1, addr2, notes, crew, internal, created_days_ago) in BOOKING_SEED:
        q = estimate(service=service, pickup_zip=p1, dropoff_zip=p2, truck=truck, helpers=helpers, stairs=stairs, supplies=supplies)
        Booking.objects.create(
            service=service, truck=truck, pickup_address=addr1, pickup_zip=q["pickup"]["zip"],
            pickup_city=q["pickup"]["city"], pickup_state=q["pickup"]["state"],
            dropoff_address=addr2, dropoff_zip=q["dropoff"]["zip"], dropoff_city=q["dropoff"]["city"],
            dropoff_state=q["dropoff"]["state"], move_date=today + timedelta(days=offset),
            arrival_window=window, helpers=helpers, stairs=stairs, supplies=supplies, notes=notes,
            customer_name=name, customer_email=email, customer_phone=phone, status=status,
            distance_miles=q["distance_miles"], is_local=q["is_local"], base_amount=q["base_amount"],
            mileage_amount=q["mileage_amount"], helper_amount=q["helper_amount"],
            stairs_amount=q["stairs_amount"], supplies_amount=q["supplies_amount"],
            total_amount=q["total"], deposit_amount=q["deposit"], crew_lead=crew, internal_note=internal,
            created_at=timezone.now() - timedelta(days=created_days_ago, hours=3),
        )


def seed_inbox():
    ContactMessage.objects.create(name="Brittany Hollis", email="brittany.hollis@example.com", phone="(512) 555-0167", topic="business", company="Cedar & Clay", message="Hi! We're opening a second showroom on Burnet in March and need twice-weekly deliveries from our East Austin workshop. Can we set up a recurring route and get a COI for the new landlord?", handled=False)
    ContactMessage.objects.create(name="Omar Haddad", email="omar.haddad@example.com", phone="(512) 555-0192", topic="quote", message="Moving from a 2-bed in Round Rock to a house in Georgetown on the 14th. We have a piano and way too many books. Rough idea on price for a 26-footer with three helpers?", handled=False)
    ContactMessage.objects.create(name="Grace Liu", email="grace.liu@example.com", phone="(512) 555-0124", topic="general", message="Do your crews take old mattresses to the donation center, or is that a separate landfill trip? We have one queen mattress and a box spring.", handled=True)
    for email, first, source in [
        ("tessa.m@example.com", "Tessa", "blog"), ("mark.oliver@example.com", "Mark", "blog"),
        ("jules.reyes@example.com", "Jules", "booking"), ("sam.tran@example.com", "Sam", "blog"),
    ]:
        NewsletterSubscriber.objects.create(email=email, first_name=first, source=source)


def seed_demo():
    """Wipe demo content and rebuild it around today's date."""
    from django.db import transaction
    root = Page.get_first_root_node()
    site, _ = Site.objects.get_or_create(is_default_site=True, defaults={"hostname": "localhost", "port": 80, "site_name": "Cargomile"})
    site.root_page = root
    site.save()
    with transaction.atomic():
        for child in list(root.get_children()):
            child.delete()

    Booking.objects.all().delete()
    ContactMessage.objects.all().delete()
    NewsletterSubscriber.objects.all().delete()
    SiteSettings.objects.all().delete()
    for model in (Testimonial, FAQItem, BlogPostPage, BlogCategory, BlogAuthor):
        model.objects.all().delete()

    images = import_images(clear=True)
    home = seed_home(root, images)
    seed_shared_content(images)
    categories, authors, posts = seed_blog_pages(home, images)
    service_index, fleet_index = seed_services_fleet(home, images)
    blog_index = _add(
        home, BlogIndexPage, title="The Mile Marker", slug="blog",
        seo_title="The Mile Marker — moving tips & Austin stories | Cargomile",
        search_description="Practical moving guides, Austin neighborhood know-how, small-business freight advice and stories from the Cargomile crew.",
        hero_eyebrow="The Mile Marker", hero_title="Useful things we've learned on the road.",
        hero_intro="Moving guides without the fluff, Austin know-how from people who drive these streets every day, and honest notes from the crew. New stories a couple of times a month.",
        intro_heading="Latest from the blog",
        newsletter_title="The Mile Marker, in your inbox", newsletter_text="One genuinely useful email a month: a moving checklist, a local tip and a story from the road. No spam, no daily sales pitch. Unsubscribe anytime.",
        posts_per_page=6,
    )
    # Re-parent the posts under the real blog index.
    for post in posts:
        post.move(blog_index, pos="last-child")
    seed_company_pages(home, images, categories)
    seed_blog_index_cleanup = [p for p in home.get_children() if p.slug == "blog" and p.pk != blog_index.pk]
    for p in seed_blog_index_cleanup:
        p.delete()
    seed_inbox()
    seed_bookings()
    site.root_page = home
    site.site_name = "Cargomile"
    site.save()
    SiteSettings.objects.update_or_create(site=site)

    User = get_user_model()
    admin, created = User.objects.get_or_create(username="admin", defaults={"email": "hello@cargomile.com", "is_staff": True, "is_superuser": True})
    admin.is_staff = True
    admin.is_superuser = True
    admin.email = "hello@cargomile.com"
    admin.first_name = "Ray"
    admin.last_name = "Delgado"
    admin.set_password("cargomile-demo")
    admin.save()
    return home
