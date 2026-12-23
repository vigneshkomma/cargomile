from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from home.models import (
    BlogIndexPage, BlogPostPage, Booking, BookingPage, ContactMessage, HomePage,
    NewsletterSubscriber, ServicePage, Testimonial,
)
from home.pricing import estimate, lookup_zip
from home.seed import seed_demo


class CargomileTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        seed_demo()
        cls.admin = get_user_model().objects.get(username="admin")
        cls.home = HomePage.objects.first()
        cls.post = BlogPostPage.objects.order_by("date").first()
        cls.today = timezone.localdate()

    def booking_payload(self, **overrides):
        data = {
            "service": "home_move", "pickup_address": "1408 Bouldin Ave", "pickup_zip": "78704",
            "dropoff_address": "2210 Cedar Bend Dr", "dropoff_zip": "78745",
            "move_date": (self.today + timedelta(days=3)).isoformat(), "arrival_window": "10:00",
            "truck": "box16", "helpers": "2", "stairs": "1", "supplies": "starter",
            "notes": "Piano stays. Gate code 4417.", "customer_name": "Test Customer",
            "customer_email": "test.customer@example.com", "customer_phone": "(512) 555-0199", "terms": "on",
        }
        data.update(overrides)
        return data

    # ---- public pages ----------------------------------------------------
    def test_home_page_renders_core_sections(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Book a truck.")
        self.assertContains(response, "Skip the heavy lifting.")
        self.assertContains(response, "Home moves")
        self.assertContains(response, "16 ft box truck")
        self.assertContains(response, "The reviews write themselves")
        self.assertContains(response, "application/ld+json")
        self.assertContains(response, 'From $69')  # annotated fleet prices
        self.assertContains(response, 'From $450')
        self.assertEqual(len(response.context["services"]), 6)
        self.assertEqual(len(response.context["trucks"]), 5)

    def test_all_public_pages_return_200(self):
        urls = [
            "/", "/services/", "/fleet/", "/blog/", "/about/", "/service-area/", "/faq/",
            "/contact/", "/track/", "/book/", "/privacy/", "/terms/",
            BlogIndexPage.objects.first().url, "/blog/what-fits-in-a-16-foot-box-truck/",
            ServicePage.objects.get(slug="home-moves").url,
        ]
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_services_index_lists_every_service(self):
        response = self.client.get("/services/")
        for title in ["Home moves", "Furniture &amp; store delivery", "Office moves", "Pallets &amp; freight", "Storage &amp; donation runs", "Events &amp; production"]:
            self.assertContains(response, title)
        self.assertContains(response, "From $139")

    def test_service_detail_has_booking_cta_and_blocks(self):
        response = self.client.get("/services/home-moves/")
        self.assertContains(response, "Get my flat price")
        self.assertContains(response, 'href="/book/?service=home_move"')
        self.assertContains(response, "What&#x27;s included on every home move")
        self.assertContains(response, "How early should you book?")

    def test_fleet_index_and_truck_detail(self):
        response = self.client.get("/fleet/")
        self.assertContains(response, "From $450")
        self.assertContains(response, "53 ft dry van")
        detail = self.client.get("/fleet/16ft-box-truck/")
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "$139")
        self.assertContains(detail, "5,000 lb")

    def test_blog_index_featured_and_posts(self):
        response = self.client.get("/blog/")
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context["featured"])
        self.assertEqual(response.context["total_posts"], 7)
        self.assertEqual(len(response.context["posts"]), 5)  # page 1 of 6 minus the featured story
        self.assertContains(response, "What actually fits in a 16-foot box truck?")

    def test_blog_category_filter(self):
        response = self.client.get("/blog/?category=business-freight")
        self.assertEqual(len(response.context["posts"]), 1)
        self.assertContains(response, "Pallets, liftgates and freight class")

    def test_blog_search_filter(self):
        response = self.client.get("/blog/?q=tipping")
        self.assertEqual(response.context["query"], "tipping")
        self.assertTrue(any("tip movers" in p.title.lower() for p in response.context["posts"]))
        empty = self.client.get("/blog/?q=zzzznothing")
        self.assertContains(empty, "No stories matched that search.")

    def test_blog_pagination(self):
        response = self.client.get("/blog/?page=2")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["posts"]), 1)  # 6 non-featured -> 1 on page 2
        self.assertContains(response, "Page 2 of 2")

    def test_blog_post_renders_blocks_toc_and_related(self):
        response = self.client.get("/blog/what-fits-in-a-16-foot-box-truck/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["page"].slug, "what-fits-in-a-16-foot-box-truck")
        self.assertContains(response, "The short version")
        self.assertContains(response, "The 16-footer starter list")
        self.assertContains(response, "A packing trick that buys you two feet")
        self.assertContains(response, "In this story")
        self.assertContains(response, "BlogPosting")
        self.assertEqual(len(response.context["related_posts"]), 3)

    def test_reading_time_falls_back_to_word_count(self):
        post = BlogPostPage.objects.get(slug="what-fits-in-a-16-foot-box-truck")
        post.read_time = 0
        self.assertGreaterEqual(post.reading_minutes, 2)

    def test_about_coverage_faq_pages_render_seeded_content(self):
        about = self.client.get("/about/")
        self.assertContains(about, "Ray Delgado")
        self.assertContains(about, "Nia Brooks")
        coverage = self.client.get("/service-area/")
        self.assertContains(coverage, "Round Rock")
        self.assertContains(coverage, "Houston &amp; Dallas–Fort Worth")
        faq = self.client.get("/faq/")
        self.assertContains(faq, "How does the online estimate work?")
        self.assertContains(faq, "Business &amp; freight")

    # ---- pricing & APIs --------------------------------------------------
    def test_local_estimate_math(self):
        q = estimate(service="home_move", pickup_zip="78704", dropoff_zip="78705", truck="box16", helpers=2, stairs=1, supplies="starter")
        self.assertTrue(q["is_local"])
        self.assertEqual(q["base_amount"], 139.0)
        self.assertEqual(q["mileage_amount"], 0.0)  # 3-mile minimum is inside 15 included miles
        self.assertEqual(q["helper_amount"], 225.0)  # 2 x $45 x 2.5 h
        self.assertEqual(q["stairs_amount"], 15.0)
        self.assertEqual(q["supplies_amount"], 39.0)
        self.assertEqual(q["total"], 418.0)
        self.assertEqual(q["deposit"], 84.0)
        self.assertEqual(q["balance"], 334.0)

    def test_long_distance_estimate_adds_crew_day(self):
        q = estimate(service="home_move", pickup_zip="78704", dropoff_zip="77002", truck="box26", helpers=3, stairs=0, supplies="none")
        self.assertFalse(q["is_local"])
        self.assertGreater(q["distance_miles"], 140)
        self.assertEqual(q["labor_hours"], 4.5)  # 2.5 base + 2.0 long-distance
        self.assertEqual(q["helper_amount"], round(3 * 45 * 4.5))
        self.assertGreater(q["mileage_amount"], 0)
        self.assertIn("Long-distance", q["area_note"])

    def test_estimate_rejects_unknown_zip(self):
        with self.assertRaises(ValueError):
            estimate(service="home_move", pickup_zip="00000", dropoff_zip="78704")
        with self.assertRaises(ValueError):
            estimate(service="not_a_service", pickup_zip="78704", dropoff_zip="78705")
        self.assertIsNone(lookup_zip("7870"))

    def test_estimate_clamps_helpers_and_stairs(self):
        q = estimate(service="delivery", pickup_zip="78704", dropoff_zip="78745", truck="pickup", helpers=3, stairs=9, supplies="full")
        self.assertEqual(q["helpers"], 1)  # pickup max 1
        self.assertEqual(q["stairs"], 4)   # capped at 4 flights
        self.assertEqual(q["supplies_amount"], 89.0)

    def test_estimate_api_returns_quote_and_is_server_authoritative(self):
        payload = {"service": "home_move", "pickup_zip": "78704", "dropoff_zip": "78745", "truck": "box16", "helpers": 2, "stairs": 1, "supplies": "starter", "total": 1, "deposit": 0}
        response = self.client.post("/api/estimate/", data=payload, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data["ok"])
        self.assertEqual(data["quote"]["total"], 418.0)
        self.assertEqual(data["quote"]["deposit"], 84.0)

    def test_estimate_api_handles_bad_input(self):
        response = self.client.post("/api/estimate/", data={"service": "home_move", "pickup_zip": "78704", "dropoff_zip": "99999"}, content_type="application/json")
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()["ok"])
        bad = self.client.post("/api/estimate/", data="nope", content_type="application/json")
        self.assertEqual(bad.status_code, 400)

    def test_coverage_api(self):
        ok = self.client.get("/api/coverage/?zip=78704").json()
        self.assertTrue(ok["ok"] and ok["covered"])
        far = self.client.get("/api/coverage/?zip=90210").json()
        self.assertFalse(far["covered"])
        bad = self.client.get("/api/coverage/?zip=abc")
        self.assertEqual(bad.status_code, 400)

    # ---- booking flow ----------------------------------------------------
    def test_booking_wizard_creates_booking_and_prices_server_side(self):
        before = Booking.objects.count()
        payload = self.booking_payload(total_amount="1", deposit_amount="0")
        response = self.client.post("/book/", payload)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Booking.objects.count(), before + 1)
        booking = Booking.objects.get(customer_email="test.customer@example.com")
        self.assertRegex(booking.reference, r"^CM-[A-Z0-9]{6}$")
        self.assertEqual(response.url, reverse("booking_confirmation", kwargs={"reference": booking.reference}))
        self.assertEqual(booking.status, Booking.STATUS_NEW)
        self.assertEqual(booking.pickup_city, "Austin")
        self.assertEqual(booking.truck, "box16")
        self.assertEqual(float(booking.total_amount), 418.0)
        self.assertEqual(float(booking.deposit_amount), 84.0)
        self.assertTrue(booking.is_local)

        confirmation = self.client.get(response.url)
        self.assertEqual(confirmation.status_code, 200)
        self.assertContains(confirmation, booking.reference)
        self.assertContains(confirmation, "$418")
        self.assertContains(confirmation, "What happens next")

    def test_booking_rejects_bad_dates_helpers_terms_and_phone(self):
        cases = [
            {"move_date": (self.today - timedelta(days=1)).isoformat()},
            {"move_date": (self.today + timedelta(days=200)).isoformat()},
            {"truck": "pickup", "helpers": "2"},
            {"terms": ""},
            {"customer_phone": "123"},
            {"dropoff_zip": "00000"},
        ]
        for override in cases:
            with self.subTest(override=override):
                response = self.client.post("/book/", self.booking_payload(**override))
                self.assertEqual(response.status_code, 422)
                self.assertFalse(Booking.objects.filter(customer_email="test.customer@example.com").exists())

    def test_booking_without_js_gets_full_page_with_errors(self):
        response = self.client.post("/book/", self.booking_payload(terms="", customer_name=""))
        self.assertEqual(response.status_code, 422)
        self.assertContains(response, "Please confirm you&#x27;ve read how the estimate works.", status_code=422)
        self.assertContains(response, "wizard-panel", status_code=422)

    def test_booking_confirmation_unknown_reference_404(self):
        self.assertEqual(self.client.get("/booking/confirmed/CM-ZZZZZZ/").status_code, 404)

    def test_booking_calendar_ics(self):
        response = self.client.post("/book/", self.booking_payload())
        booking = Booking.objects.get(customer_email="test.customer@example.com")
        ics = self.client.get(reverse("booking_calendar", kwargs={"reference": booking.reference}))
        self.assertEqual(ics.status_code, 200)
        self.assertEqual(ics["Content-Type"], "text/calendar; charset=utf-8")
        body = ics.content.decode()
        self.assertIn("BEGIN:VCALENDAR", body)
        self.assertIn(f"UID:{booking.reference}@cargomile.demo", body)
        self.assertIn("DTSTART;TZID=America/Chicago:", body)
        self.assertIn("Cargomile truck", body)
        self.assertEqual(self.client.get("/booking/CM-NOPE00/calendar.ics").status_code, 404)

    def test_tracking_requires_reference_and_matching_email(self):
        sample = Booking.objects.filter(status=Booking.STATUS_CONFIRMED).first()
        wrong = self.client.post("/track/", {"reference": sample.reference, "email": "someone.else@example.com"})
        self.assertEqual(wrong.status_code, 200)
        self.assertNotContains(wrong, 'id="tracking-result"')
        self.assertContains(wrong, "couldn&#x27;t match that reference")
        right = self.client.post("/track/", {"reference": sample.reference.lower(), "email": sample.customer_email.upper()})
        self.assertContains(right, 'id="tracking-result"')
        self.assertContains(right, sample.reference)
        self.assertContains(right, sample.status_copy["title"])

    def test_tracking_demo_shortcut_shows_an_active_booking(self):
        response = self.client.get("/track/?demo=1")
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context["booking"])
        self.assertNotEqual(response.context["booking"].status, Booking.STATUS_COMPLETED)

    # ---- contact, newsletter, misc --------------------------------------
    def test_contact_form_saves_message(self):
        response = self.client.post("/contact/", {
            "name": "Taylor Brooks", "email": "taylor@example.com", "phone": "5125550100",
            "topic": "business", "company": "Brooks Bakery",
            "message": "We need a weekly Thursday delivery run to two cafes. Can you quote it?",
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/contact/#message-sent")
        msg = ContactMessage.objects.get(email="taylor@example.com")
        self.assertEqual(msg.topic, "business")
        self.assertFalse(msg.handled)

    def test_contact_form_validation_and_honeypot(self):
        bad = self.client.post("/contact/", {"name": "T", "email": "not-an-email", "message": "short"})
        self.assertEqual(bad.status_code, 422)
        self.assertEqual(ContactMessage.objects.filter(email="not-an-email").count(), 0)
        spam = self.client.post("/contact/", {
            "name": "Bot", "email": "bot@example.com", "topic": "general",
            "message": "Buy cheap backlinks today and rank higher.", "website": "http://spam.example",
        })
        self.assertEqual(spam.status_code, 422)
        self.assertFalse(ContactMessage.objects.filter(email="bot@example.com").exists())

    def test_newsletter_subscribe_and_invalid_email(self):
        response = self.client.post("/newsletter/subscribe/", {"email": "reader@example.com", "next": "/blog/"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/blog/#newsletter")
        self.assertTrue(NewsletterSubscriber.objects.filter(email="reader@example.com", active=True).exists())
        again = self.client.post("/newsletter/subscribe/", {"email": "reader@example.com", "next": "/blog/"})
        self.assertEqual(again.status_code, 302)
        self.assertEqual(NewsletterSubscriber.objects.filter(email="reader@example.com").count(), 1)
        bad = self.client.post("/newsletter/subscribe/", {"email": "not-an-email", "next": "https://evil.example/phish"})
        self.assertEqual(bad.status_code, 302)
        self.assertEqual(bad.url, "/blog/#newsletter")
        self.assertFalse(NewsletterSubscriber.objects.filter(email="not-an-email").exists())

    def test_seeded_bookings_span_today_and_statuses(self):
        self.assertTrue(Booking.objects.filter(move_date=self.today).exists())
        self.assertTrue(Booking.objects.filter(status=Booking.STATUS_NEW).exists())
        self.assertTrue(Booking.objects.filter(status=Booking.STATUS_IN_PROGRESS).exists())
        self.assertTrue(Booking.objects.filter(status=Booking.STATUS_COMPLETED).exists())
        self.assertTrue(Booking.objects.filter(status=Booking.STATUS_CANCELLED).exists())
        self.assertGreaterEqual(Testimonial.objects.count(), 5)

    def test_healthz_robots_sitemap_and_404(self):
        self.assertEqual(self.client.get("/healthz/").content, b"ok")
        robots = self.client.get("/robots.txt")
        self.assertContains(robots, "Disallow: /admin/")
        self.assertContains(robots, "Sitemap:")
        sitemap = self.client.get("/sitemap.xml")
        self.assertEqual(sitemap.status_code, 200)
        self.assertContains(sitemap, "/blog/")
        missing = self.client.get("/this-page-does-not-exist/")
        self.assertEqual(missing.status_code, 404)
        self.assertContains(missing, "Wrong turn.", status_code=404)

    # ---- Wagtail admin ---------------------------------------------------
    def test_admin_requires_login_and_booking_ops_board_works(self):
        self.assertEqual(self.client.get("/admin/").status_code, 302)
        self.assertEqual(self.client.get("/admin/bookings/").status_code, 302)
        client = Client()
        client.force_login(self.admin)
        self.assertEqual(client.get("/admin/").status_code, 200)
        board = client.get("/admin/bookings/")
        self.assertEqual(board.status_code, 200)
        self.assertContains(board, "On the board today")
        self.assertContains(board, "New requests")
        self.assertContains(board, "Booked revenue")
        sample = Booking.objects.first()
        self.assertContains(board, sample.reference)
        self.assertEqual(client.get(f"/admin/bookings/edit/{sample.pk}/").status_code, 200)
        self.assertEqual(client.get("/admin/contact_messages/").status_code, 200)
        self.assertEqual(client.get("/admin/subscribers/").status_code, 200)
        self.assertEqual(client.get(f"/admin/pages/{self.home.pk}/").status_code, 200)
