# Cargomile — truck booking & moving website (Wagtail demo)

A self-initiated portfolio project: a marketing site, instant-quote **truck booking engine** and **Wagtail CMS blog** for a fictional Austin, Texas truck company. Built to look and behave like a real local moving brand — not a template — with a working customer booking flow on the front end and a real editorial/operations back office in Wagtail.

> **Demo scope.** Cargomile is a fictional company. Bookings, prices, addresses, blog posts, reviews and crew members are demo content stored in SQLite. Quotes, bookings, ZIP lookups, status tracking, calendar files, contact messages and newsletter sign-ups are real features. Payments, email/SMS delivery and driver dispatch are intentionally simulated and documented below.

![Cargomile homepage](docs/screenshots/home-hero.png)

## Screens

| Homepage (full) | Instant quote & booking wizard |
| --- | --- |
| ![Homepage](docs/screenshots/home.png) | ![Booking step 3](docs/screenshots/booking-step3.png) |

| Booking confirmation | The Mile Marker (blog) |
| --- | --- |
| ![Booking confirmation](docs/screenshots/booking-confirmation.png) | ![Blog](docs/screenshots/blog.png) |

| Article with StreamField content | Wagtail admin — booking dispatch board |
| --- | --- |
| ![Article](docs/screenshots/blog-post.png) | ![Admin bookings](docs/screenshots/admin-bookings.png) |

| Wagtail page editor | Service area & ZIP checker |
| --- | --- |
| ![Admin page editor](docs/screenshots/admin-page-editor.png) | ![Service area](docs/screenshots/service-area.png) |

| Services index | Fleet & rates |
| --- | --- |
| ![Services](docs/screenshots/services.png) | ![Fleet](docs/screenshots/fleet.png) |

| About | Contact |
| --- | --- |
| ![About](docs/screenshots/about.png) | ![Contact](docs/screenshots/contact.png) |

| Mobile home | Mobile booking |
| --- | --- |
| ![Mobile home](docs/screenshots/mobile-home.png) | ![Mobile booking](docs/screenshots/mobile-booking.png) |

## What you can do

### For visitors / customers
- **Get a live, all-in estimate** in the four-step booking wizard at `/book/`. Pick a service, enter pickup and drop-off ZIPs, choose a truck, helpers, stairs, supplies and a date. The summary sidebar updates with a real server-calculated quote on every change.
- **Book a truck for real** — submitting saves a booking with a unique reference (`CM-XXXXXX`), goes to a confirmation page with a price breakdown and "what happens next" timeline, and generates a downloadable `.ics` calendar file.
- **Track a booking** at `/track/` with a reference + email. A sample lookup (`?demo=1`) lets reviewers see the status view without booking first.
- **Check ZIP coverage** on the homepage and `/service-area/` — the same 41,490-row US ZIP centroid dataset that powers pricing answers whether a ZIP is inside the 45-mile same-day radius, with a friendly fallback for long-distance freight.
- **Browse six service pages and five truck pages**, each with real prices, included features, specs and a prefilled booking CTA.
- **Read The Mile Marker**, a real Wagtail blog: featured story, categories, search, pagination, StreamField article bodies with headings, images, checklists, callouts, pull-quotes and an author box, plus related posts and a copy-link button.
- **Subscribe to the newsletter** (stored as a `NewsletterSubscriber`) and **send dispatch a message** using a validated contact form with honeypot spam protection.
- **Use the site on a phone** — sticky mobile call/book bar, full-screen menu, stacked cards, 390 px layouts and accessible focus states.

### For the Cargomile team (Wagtail admin)
- **Bookings inbox** at `/admin/bookings/` — a custom Wagtail `ModelViewSet` index with an operations strip (jobs on the board today/tomorrow, new requests, next 7 days' jobs and booked revenue, unread messages/subscribers) and an editable list of every booking, status, crew lead, internal note and price breakdown.
- **Inbox & Subscribers** — custom ModelViewSet admin screens for contact messages and newsletter sign-ups.
- **Pages** — edit homepage sections, hero copy, stats, steps, reasons, FAQs references, service pages, truck specs and prices, about/team, coverage areas, legal pages and the booking page's copy and fine print.
- **Blog** — write posts with a structured StreamField editor, pick authors and categories from snippets, flag featured posts and set reading time.
- **Snippets & settings** — testimonials, FAQs, blog categories and authors as snippets; business name, phone, hours, address, credentials, review counts, announcement bar and social links in Site Settings.

## How the quoting engine works

The price you see is calculated on the server, not hardcoded in JavaScript.

1. `home/pricing.py` looks up both ZIPs in `home/data/zips.json` (derived from the GeoNames US postal-code dataset) and computes road miles from straight-line distance × 1.18, with a 3-mile local minimum.
2. A route is **local** when both ZIPs are within 45 miles of Austin's center; otherwise it's priced as long-distance (extra crew day + a note that dispatch will confirm tolls and timing).
3. Each truck has a base rate, included miles, per-mile rate, helper hourly rate, helper cap, capacity and dimensions.
4. The service sets the loading/unloading labor window; helpers are billed for that window × their hourly rate. Stairs are $15 per flight (capped at 4, requires a helper); packing supplies are $0 / $39 / $89.
5. The total is rounded to the dollar; the 20% deposit and balance are derived from it.

**Worked example from the seeded demo** — 16 ft box truck, 78704 → 78702 (3.9 mi, inside the 15 included), 2 helpers, 1 stair flight, starter kit, home move:

| Line | Amount |
| --- | --- |
| Base rate | $139 |
| Mileage (included) | $0 |
| Helpers (2 × $45 × 2.5 hr) | $225 |
| Stairs (1 flight) | $15 |
| Starter supply kit | $39 |
| **All-in total** | **$418** |
| 20% deposit after confirmation | $84 |
| Balance due after delivery | $334 |

The browser posts to `POST /api/estimate/` for the live sidebar, but **every booking is re-priced from scratch on submit** in `BookingForm.clean()`. Extra fields such as `total=1` or `deposit=0` in a POST body are ignored. Changing the service in step 1 automatically selects the suggested truck and default helpers; changing the truck disables helper counts that don't fit.

## What is real vs. simulated

| Area | Status in this demo |
| --- | --- |
| Wagtail page tree, StreamField blog, snippets, site settings, admin | **Real** Wagtail 8 / Django 6 features |
| Distance + pricing engine, 41,490-row ZIP dataset, coverage API | **Real**, calculated server-side |
| Booking creation, validation, unique references, totals, deposits | **Real** database writes with server-side re-pricing |
| Booking lookup, status timeline, ICS calendar file | **Real** |
| Contact form, newsletter sign-up (deduped) | **Real** database writes, validation, honeypot |
| Wagtail admin operations board, booking editing, inbox, subscribers | **Real** ModelViewSet screens |
| Sitemap, robots.txt, canonical/OG tags, JSON-LD (MovingCompany, FAQPage, BlogPosting) | **Real** |
| Payments / deposits | **Simulated** — no card is collected; the confirmation explains a deposit link would follow in production |
| Email + SMS confirmations | **Simulated** — messages use Django's flash framework and console mail config; nothing is sent |
| Real-time GPS tracking | **Not included** — tracking shows status updates from the booking record |
| External map tiles | **Not included** — maps are hand-drawn inline SVG so the demo works offline with no API keys |
| Production login security, rate limiting, background jobs | Out of scope for the demo; noted below as the production path |

## Run it

### Docker (recommended)

```bash
docker compose up --build
```

Open <http://localhost:8000>. On first start the container migrates SQLite, collects static files, seeds the demo around today's date and starts Gunicorn as a non-root user.

```bash
# Wipe and reseed around today's date on next start
SEED_DEMO=force docker compose up --build

# Reseed from inside a running container (your demo bookings will be replaced)
docker compose exec web python manage.py seed_demo

# Skip seeding entirely
SEED_DEMO=0 docker compose up --build
```

`SEED_DEMO=auto` (the default) seeds only when the database has no homepage, so visitor bookings survive a container restart. Named volumes `cargomile_data` and `cargomile_media` persist the database and uploaded/seed images.

### Without Docker

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open <http://127.0.0.1:8000>. Python 3.12+ and Django 6.1 are required.

### Demo logins

| Where | Username | Password |
| --- | --- | --- |
| Wagtail admin — `/admin/` | `admin` | `cargomile-demo` |

The admin user is named Ray Delgado (the fictional founder). The customer-facing site has no login by design — anyone can get an estimate and request a truck, and track it with their reference + email.

### Environment variables (production image)

| Variable | Default in Dockerfile | Purpose |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | `change-me-for-a-real-deployment` | Set a fresh secret for any public deployment |
| `DJANGO_DEBUG` | `0` | Keep `0` in production |
| `DJANGO_ALLOWED_HOSTS` | `*` | Comma-separated hosts (`*` is fine for a throwaway demo container; Compose uses localhost) |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | empty | Comma-separated HTTPS origins when behind a proxy |
| `DJANGO_DB_PATH` | `/app/data/db.sqlite3` | SQLite file location |
| `DJANGO_MEDIA_ROOT` | `/app/media` | Image/rendition storage |
| `WAGTAILADMIN_BASE_URL` | `http://localhost:8000` | Public base URL used in admin notifications |
| `DJANGO_SECURE_SSL` | `0` | Set `1` behind HTTPS to enable secure cookies, SSL redirect and HSTS |
| `SEED_DEMO` | `auto` | `auto` seeds a new DB only; `force` wipes/reseeds; `0` skips |
| `WEB_CONCURRENCY` | `2` | Gunicorn workers |

## Tests

```bash
python manage.py test home
```

**32 Django tests** cover: seeded homepage rendering and price annotations, every public page, service and fleet pages, blog listing/featured/category/search/pagination/StreamField/related posts/reading time, local and long-distance pricing math, helper/stair clamping, unknown ZIPs, server-authoritative pricing (tampered totals ignored), coverage API, booking creation and redirect, every validation failure (past date, too far ahead, too many helpers, missing terms, bad phone, unknown ZIP), non-JS error rendering, confirmation 404s, ICS generation, tracking email matching and demo shortcut, contact form validation/honeypot, newsletter dedupe and safe redirects, seeded status variety, health/robots/sitemap/404, admin login protection, the bookings operations board, edit pages and the Wagtail page editor.

The UI flows were also driven end-to-end in headless Chrome (via Playwright): the four-step booking wizard with live estimates, confirmation, ICS download, quick quote prefill from the homepage, ZIP checker, newsletter and contact submissions, tracking lookup, blog search, mobile menu, sticky header and mobile layout checks at 390 px (no horizontal overflow).

## Design notes

The brief was to look like an authentic, human-made local business — not an AI landing page. References and decisions:

- **Dolly / Taskrabbit Delivery** for plain-spoken, benefit-first copy ("Here for the heavy lifting"), upfront pricing and a "how it works" rhythm.
- **Lugg** for the booking-as-hero pattern: estimate-first, same-day availability, transparent vehicle choices, and a blog that sounds like humans wrote it.
- **Porter / uShip** for service taxonomy and the "what fits in which truck" style of practical content.
- **Flexport and small freight operators** for the typography of trust: credentials, coverage and specifics rather than vague "solutions".
- **FreshBooks / paper forms** for the warm cream, ink borders and offset print-like shadows instead of generic drop-shadow cards.

Specific choices that make it feel authored:

- **Clean blue-and-white logistics palette** — white surfaces, deep navy `#0a2547`, action blue `#0d5bd7`, soft ice-blue `#f4f8fd` section bands and slate text. Stars use amber; everything else stays in the blue family. No cream/beige, no orange-and-green retro theme, no gradients, glassmorphism or floating orbs.
- **Typography** — Barlow (bold, slightly condensed display and numerals — a nod to real trucking and freight companies) paired with Inter for body copy and UI. All fonts are bundled locally (SIL OFL), so the site works offline.
- **Real-company layout patterns, not landing-page clichés** — a blue utility bar, white sticky header, left-aligned hero with one large truck photo plus a real crew inset, flat 8–12 px buttons, uniform service cards, a navy fleet band with white truck cards, and a solid-blue CTA/footer system. Removed from the earlier draft: rotated cards, offset print shadows, paper-grain overlay, rotating seals, serif-italic headline gimmicks, oversized review quotes and the beige bento layout.
- **Real copy** — every service, truck, FAQ, review, author and blog post was written for this demo. Posts include actual numbers and opinions (the 16-foot truck guide, a sample $433 one-bedroom move, tipping ranges, what a liftgate is and why it matters). No lorem ipsum.
- **Cohesive photography + more trucks** — the hero now leads with a clean white box truck and an inset of a real mover loading a sofa; the fleet band shows all five vehicle types, and service/coverage pages use truck, forklift, dock and loading photography. Most people photos come from one Pexels shoot so the crew feels consistent across pages.
- **Logistics background graphics** — hand-built SVG assets in `home/static/home/img/`: a faint route-and-pins doodle behind hero/page headers, dot grids on white sections, cargo/box/truck line-pattern tiles on ice-blue and navy bands, a truck line drawing tucked into the CTA band, and a faint truck-and-cargo pattern in the footer. They sit behind content at low contrast so the blue/white layout stays readable.
- **Blue/white rhythm** — alternating white and ice-blue bands, one navy fleet section, one blue CTA band, one blue featured review and a blue featured blog story. The blog still reads like a real publication ("The Mile Marker").
- **Accessibility & performance** — semantic landmarks, skip link, visible focus rings, labelled fields, live-region status messages, `prefers-reduced-motion` handling, native `<details>` accordions, WebP image renditions with width/height, lazy loading below the fold, local fonts with preload.

## Architecture

- **Wagtail 8.1 on Django 6.1**, server-rendered Django templates, no frontend build step and no JS framework.
- **SQLite** for zero-setup persistence. Models are ordinary Django/Wagtail models; PostgreSQL would be a settings change.
- **Handwritten CSS** in five layers: `base.css` (tokens, type, buttons, header/footer, toasts), `home.css` (homepage sections), `pages.css` (inner pages, about, coverage, FAQ, contact, tracking, confirmation, forms), `blog.css` (index, article, newsletter) and `booking.css` (wizard + live summary). No Tailwind, no CSS-in-JS.
- **Vanilla JavaScript** — `site.js` (mobile nav, sticky header, toasts, quick-quote validation, ZIP coverage checker, accordions, copy buttons, reading progress) and `booking.js` (wizard state, client-side step checks, debounced fetch to `/api/estimate/`, summary/review rendering, helper limits, auto-suggested trucks). Everything degrades gracefully: with JS off, all booking panels are visible and the form still submits to the server.
- **WhiteNoise + Gunicorn** in Docker, with `CompressedManifestStaticFilesStorage`. No separate web server or CDN is needed.

### Page tree

```text
Home (/)
├── Services (/services/)
│   ├── Home moves
│   ├── Furniture & store delivery
│   ├── Office moves
│   ├── Pallets & freight
│   ├── Storage & donation runs
│   └── Events & production
├── Our fleet (/fleet/)
│   ├── Pickup truck
│   ├── Cargo van
│   ├── 16 ft box truck
│   ├── 26 ft box truck
│   └── 53 ft dry van
├── The Mile Marker (/blog/)        ← BlogIndexPage
│   └── 7 × BlogPostPage (StreamField bodies)
├── About us (/about/)              ← story, stats, values, team
├── Service area (/service-area/)   ← core + extended areas, ZIP checker
├── FAQ (/faq/)                     ← grouped snippet-driven accordions
├── Contact (/contact/)             ← validated contact form
├── Track a booking (/track/)       ← reference + email lookup
├── Book a truck (/book/)           ← BookingPage, custom serve()
├── Privacy policy (/privacy/)      ← StandardPage
└── Terms of service (/terms/)      ← StandardPage
```

### Data model in brief

- **Pages:** `BasePage` (hero + OG image fields) → `HomePage`, `ServiceIndexPage`, `ServicePage`, `FleetIndexPage`, `TruckPage`, `BlogIndexPage`, `BlogPostPage`, `AboutPage`, `CoveragePage`, `FAQPage`, `ContactPage`, `TrackingPage`, `BookingPage`, `StandardPage`; orderables for stats, steps, reasons, values, team, coverage areas and partners.
- **Snippets / settings:** `Testimonial`, `FAQItem`, `BlogCategory`, `BlogAuthor`, `SiteSettings` (registered with `@register_setting`).
- **Operations:** `Booking` (customer, route, schedule, extras, distance, line-item amounts, total, deposit, status, crew lead, internal notes, timestamps), `ContactMessage`, `NewsletterSubscriber`.
- **ViewSets:** `BookingViewSet`, `ContactMessageViewSet`, `SubscriberViewSet` registered through `home/wagtail_hooks.py`; the bookings index uses a custom `BookingIndexView` + template with the ops strip.
- **Blocks:** `HeadingBlock`, `ParagraphBlock` (RichText), `QuoteBlock`, `ImageBlock`, `CalloutBlock` (tip/note/warning), `ChecklistBlock` composed into `BodyBlock`.

### Layout

```text
cargomile/
├── Dockerfile, compose.yaml, docker-entrypoint.sh, requirements.txt, README.md
├── cargomile/
│   ├── settings/ (base.py, dev.py, production.py)
│   ├── urls.py (Wagtail + APIs + confirmation/ICS/newsletter + sitemap/robots/health)
│   ├── templates/404.html
│   └── wsgi.py
├── home/
│   ├── models/ (__init__, pages, snippets, bookings)
│   ├── blocks.py
│   ├── pricing.py + data/zips.json (GeoNames ZIP centroids)
│   ├── forms.py
│   ├── views.py (booking page, estimate + coverage APIs)
│   ├── views_site.py (confirmation, ICS, tracking, contact, newsletter, misc)
│   ├── admin.py + wagtail_hooks.py
│   ├── context_processors.py
│   ├── seed.py, seed_data.py, seed_blog.py, seed_utils.py
│   ├── seed_assets/images/ (27 bundled JPEGs)
│   ├── management/commands/seed_demo.py (--if-empty)
│   ├── static/home/ (css, js, fonts, favicon)
│   ├── templates/ (base, blocks, includes, pages, admin overrides, 404)
│   └── tests/test_app.py (32 tests)
└── docs/screenshots/
```

## When this becomes a paid build

This is deliberately the "best foot forward" slice a client can click through. The next production layer would be:

- **Payments:** Stripe Checkout for the 20% deposit + webhook to mark it paid; receipts and refund handling; ACH for business accounts.
- **Comms:** transactional email/SMS (Postmark/Twilio) for confirmation, crew-on-the-way and review requests; calendar invites; real `.ics` for crew schedules.
- **Dispatch tools:** drag-and-drop day board, crew/truck assignment, time-block conflicts, driver mobile view, live ETA map tracking, automated status changes.
- **Accounts:** customer portal (reschedule, receipts, saved addresses), business accounts with net-15 invoicing and recurring routes, staff roles beyond admin.
- **CMS polish:** Wagtail scheduled publishing, workflows for blog posts, form builder for surveys, redirects management.
- **Infrastructure:** PostgreSQL (RDS/Neon), S3-compatible media storage, Celery/Redis or a managed queue for async jobs, Sentry/health checks, CI running tests + Docker build, backups and point-in-time recovery, rate limiting and WAF on public POST endpoints.
- **SEO/content growth:** real photography, Google Business Profile review feed, location landing pages, RSS for The Mile Marker, OpenSearch, and an email welcome sequence.

## Decisions & caveats (things to confirm if this becomes your portfolio piece)

I made sensible defaults so the build was complete rather than blocked. If this is going on **your** Upwork profile, these are easy to change:

1. **Brand & market** — invented **Cargomile** as an Austin, TX truck company with USD pricing. If you're targeting a specific city/country (e.g. Bengaluru, Lagos, London, Dubai), swapping brand name, phone, address, ZIP dataset and currency is straightforward.
2. **Business focus** — positioned as *trucks + optional helpers* (not a full-service packing company, not a pure freight broker) so the quoting engine stays honest and understandable.
3. **Demo admin credentials** — `admin` / `cargomile-demo` are committed for reviewers. For a public link, change them or gate `/admin/`.
4. **Copy is fictional** — real-sounding names, reviews, license numbers and phone numbers are invented. Replace the 555 phone number and TxDMV/USDOT numbers before using this for a real business.
5. **No payment provider** — deposits are explained, not charged. Wiring Stripe is the first thing to add if a client wants to see money move.
6. **Photography credits** — all images are free-licence stock (see Credits). For a paid client build, replace them with the client's real trucks and crew; the layout is designed to swap images in Wagtail.
7. **Admin footprint** — bookings can be edited/deleted from Wagtail admin. That's intentional for a demo; production would restrict destructive actions and add an audit log.

## Known demo limitations

- SQLite + two Gunicorn workers is fine for a portfolio link; concurrent writers or multiple replicas would want PostgreSQL.
- `seed_demo` wipes and recreates pages, snippets, images, bookings, messages and subscribers. Use `SEED_DEMO=auto` in Docker to avoid wiping bookings on restart.
- Seed images are re-uploaded and renditions regenerated on each seed, so the first page load after a reset is a little slower.
- ZIP distance is straight-line × 1.18, not a turn-by-turn routing engine. Long-distance jobs say dispatch will confirm the route. ZIP 00000/territories without centroids in the GeoNames set return a friendly validation error.
- The "demo lookup" on `/track/?demo=1` exposes a seeded sample booking to make the status page easy to review; remove it before using this pattern with real customer data.
- Newsletter double opt-in, unsubscribe pages, email deliverability and contact-form rate limiting are not included.

## Credits

- **Framework:** Wagtail 8.1.1, Django 6.1.4, WhiteNoise, Gunicorn, Pillow, django-taggit, django-modelcluster and related Wagtail dependencies.
- **Fonts:** Barlow and Inter under the SIL Open Font License, bundled locally from Google Fonts (plus the earlier Instrument Serif/DM Mono files kept for legacy fallbacks).
- **ZIP centroids:** [GeoNames US postal codes](https://download.geonames.org/export/zip/) (Creative Commons Attribution 4.0), reduced to ZIP, lat, lon, city and state.
- **Pexels photos (Pexels License):** photo IDs 7464712, 7464393, 7464676, 7464232, 7464477, 4391486, 6407433, 14438396, 2199293, 6574072, 1267329, 29786116, 7674972, 39204870, 30397430, 7464713, 4487422, 7018645, 3434533. Thank you to the photographers, including RDNE Stock project, Norma Mortenson, Pavel Danilyuk, Tiger Lily, Elevate and others who share their work on Pexels.
- **Wikimedia Commons (CC BY-SA 4.0):** *ISUZU ELF, 6th Gen, Hi-cab White Box truck* by Mj-bird, and *2022 Ford E-450 DRW Cutaway Box Truck in Oxford White, Front Right* by Elise240SX. Both images were cropped by CSS/Wagtail renditions; no other changes were made. [Source file 1](https://commons.wikimedia.org/wiki/File:ISUZU_ELF,_6th_Gen,_Hi-cab_White_Box_truck.jpg) · [Source file 2](https://commons.wikimedia.org/wiki/File:2022_Ford_E-450_DRW_Cutaway_Box_Truck_in_Oxford_White,_Front_Right,_01-21-2023.jpg)
- **Unsplash photos (Unsplash License):** portraits for reviews `/face-1` to `/face-6` from photo IDs 1500648767791-00dcc994a43e, 1494790108377-be9c29b29330, 1507003211169-0a1dd7228f2d, 1573496359142-b8d87734a5a2, 1531123897727-8f129e1688ce and 1506794778202-cad84cf45f1d.
- **Inspiration only, no affiliation:** Dolly / Taskrabbit Delivery, Lugg, Porter, uShip, Flexport, FreshBooks and the other brands referenced in the design notes. All trademarks belong to their owners. Cargomile, its people, clients, reviews, prices, licence numbers and stories are fictional.
