from __future__ import annotations

from datetime import datetime, time, timedelta

from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from zoneinfo import ZoneInfo

from .forms import ContactForm, NewsletterForm, TrackingForm
from .models import BlogIndexPage, Booking, SiteSettings

CENTRAL = ZoneInfo("America/Chicago")


def booking_confirmation(request, reference):
    booking = get_object_or_404(Booking, reference=reference.upper())
    from .models import BookingPage
    booking_page = BookingPage.objects.live().public().first()
    context = {
        "booking": booking,
        "steps": [
            {"n": 1, "title": "Request received", "text": "Right now. Your reference is saved and the dispatcher sees it."},
            {"n": 2, "title": "Quick confirmation", "text": "Usually within 15 minutes during dispatch hours — by text or email."},
            {"n": 3, "title": "Deposit link", "text": f"We'll send a secure link for the ${booking.deposit_amount:.0f} deposit (20%). The rest is due after delivery."},
            {"n": 4, "title": "Truck day", "text": "Your crew lead texts when they leave the yard with a live ETA."},
        ],
        "calendar_url": reverse("booking_calendar", kwargs={"reference": booking.reference}),
        "show_new_banner": request.GET.get("new") == "1",
        "booking_page": booking_page,
    }
    return render(request, "home/pages/booking_confirmation.html", context)


def booking_calendar(request, reference):
    booking = get_object_or_404(Booking, reference=reference.upper())
    try:
        hour = int((booking.arrival_window or "08:00").split(":")[0])
    except ValueError:
        hour = 8
    start = datetime.combine(booking.move_date, time(hour=hour), tzinfo=CENTRAL)
    end = start + timedelta(hours=3)
    stamp = lambda d: d.strftime("%Y%m%dT%H%M%S")
    location = (booking.pickup_address + ", " if booking.pickup_address else "") + booking.pickup_place
    summary = f"Cargomile truck · {booking.get_service_display()} ({booking.reference})"
    description = (
        f"Truck: {booking.get_truck_display()}\\n"
        f"Pickup: {booking.pickup_place}\\nDrop-off: {booking.dropoff_place}\\n"
        f"Arrival window: {booking.window_label}\\n"
        f"Questions? Call (512) 555-0184 and mention {booking.reference}."
    )
    ics = "\r\n".join([
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Cargomile//Booking Demo//EN",
        "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "BEGIN:VEVENT",
        f"UID:{booking.reference}@cargomile.demo", f"DTSTAMP:{datetime.now(tz=ZoneInfo('UTC')).strftime('%Y%m%dT%H%M%SZ')}",
        f"DTSTART;TZID=America/Chicago:{stamp(start)}", f"DTEND;TZID=America/Chicago:{stamp(end)}",
        f"SUMMARY:{summary}", f"LOCATION:{location}", f"DESCRIPTION:{description}",
        "END:VEVENT", "END:VCALENDAR", "",
    ])
    response = HttpResponse(ics, content_type="text/calendar; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="cargomile-{booking.reference}.ics"'
    return response


def contact_page_view(page, request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            message = form.save()
            messages.success(
                request,
                f"Thanks, {message.name.split()[0]} — your note landed with our Austin team. We reply within one business hour.",
            )
            return redirect(page.url + "#message-sent")
    else:
        initial = {}
        if request.GET.get("topic") in dict(ContactForm.base_fields["topic"].choices):
            initial["topic"] = request.GET["topic"]
        form = ContactForm(initial=initial)

    settings_obj = SiteSettings.for_request(request)
    context = {"page": page, "form": form, "site_settings": settings_obj}
    return render(request, page.get_template(request), context, status=422 if form.is_bound and form.errors else 200)


def tracking_page_view(page, request):
    form = TrackingForm(request.POST or None)
    booking = None
    searched = False
    if request.method == "POST" and form.is_valid():
        searched = True
        ref = form.cleaned_data["reference"]
        email = form.cleaned_data["email"].strip().lower()
        booking = Booking.objects.filter(reference=ref, customer_email__iexact=email).first()
        if not booking:
            form.add_error(None, "We couldn't match that reference and email. Check the confirmation email, or call dispatch and we'll find it.")
    elif request.method == "GET" and request.GET.get("demo") == "1":
        # Demo shortcut: look up a sample booking so reviewers can see the status view.
        today = timezone.localdate()
        sample = (
            Booking.objects.filter(move_date__gte=today, status__in=[Booking.STATUS_CONFIRMED, Booking.STATUS_IN_PROGRESS])
            .order_by("move_date", "created_at").first()
            or Booking.objects.exclude(status=Booking.STATUS_CANCELLED).order_by("-move_date").first()
        )
        if sample:
            searched = True
            booking = sample
            form = TrackingForm(initial={"reference": sample.reference, "email": sample.customer_email})
    context = {"page": page, "form": form, "booking": booking, "searched": searched}
    return render(request, page.get_template(request), context)


@require_POST
def newsletter_subscribe(request):
    form = NewsletterForm(request.POST)
    next_url = request.POST.get("next") or ""
    if not url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
        blog = BlogIndexPage.objects.live().public().first()
        next_url = blog.url if blog else "/"
    if form.is_valid():
        form.save(source="blog")
        messages.success(request, "You're on the list. One useful email a month — no truck spam, ever.")
    else:
        messages.error(request, "That email didn't look right. Mind checking it and trying again?")
    return redirect(next_url + "#newsletter")


def healthz(request):
    try:
        Booking.objects.exists()
        return HttpResponse("ok", content_type="text/plain")
    except Exception:  # pragma: no cover
        return HttpResponse("db unavailable", status=503, content_type="text/plain")


def robots_txt(request):
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        "Disallow: /django-admin/",
        "Disallow: /booking/confirmed/",
        "Sitemap: " + request.build_absolute_uri("/sitemap.xml"),
    ]
    return HttpResponse("\n".join(lines) + "\n", content_type="text/plain")


def favicon(request):
    from django.templatetags.static import static
    return redirect(static("home/img/favicon.svg"), permanent=True)
