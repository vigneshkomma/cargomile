from __future__ import annotations

import json
from datetime import timedelta

from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import BookingForm
from .models import Booking
from .pricing import (
    AUSTIN_LAT, AUSTIN_LON, LOCAL_RADIUS_MILES, SERVICES, SUPPLIES, TRUCKS,
    estimate, haversine_miles, lookup_zip,
)


def _js_pricing_config() -> dict:
    return {
        "services": {
            k: {
                "label": v["label"], "default_truck": v["default_truck"],
                "default_helpers": v["default_helpers"], "labor_hours": float(v["labor_hours"]),
            }
            for k, v in SERVICES.items()
        },
        "trucks": {
            k: {
                "label": v["label"], "base": float(v["base"]), "included_miles": float(v["included_miles"]),
                "per_mile": float(v["per_mile"]), "capacity": v["capacity"], "dimensions": v["dimensions"],
                "helper_hourly": float(v["helper_hourly"]), "max_helpers": v["max_helpers"],
                "best_for": v["best_for"],
            }
            for k, v in TRUCKS.items()
        },
        "supplies": {k: {"label": v["label"], "price": float(v["price"])} for k, v in SUPPLIES.items()},
    }


def _clean_int(value, default=0):
    try:
        return max(0, int(value))
    except (TypeError, ValueError):
        return default


def _form_state(form) -> dict:
    data = form.data if form.is_bound else {}
    today = timezone.localdate()
    default_date = (today + timedelta(days=1)).isoformat()
    service = data.get("service") or form.initial.get("service") or "home_move"
    if service not in SERVICES:
        service = "home_move"
    truck = data.get("truck") or form.initial.get("truck") or SERVICES[service]["default_truck"]
    if truck not in TRUCKS:
        truck = SERVICES[service]["default_truck"]
    return {
        "service": service,
        "pickup_zip": data.get("pickup_zip") or form.initial.get("pickup_zip") or "",
        "dropoff_zip": data.get("dropoff_zip") or form.initial.get("dropoff_zip") or "",
        "move_date": data.get("move_date") or form.initial.get("move_date") or default_date,
        "arrival_window": data.get("arrival_window") or form.initial.get("arrival_window") or "08:00",
        "truck": truck,
        "helpers": _clean_int(data.get("helpers", form.initial.get("helpers", SERVICES[service]["default_helpers"]))),
        "stairs": _clean_int(data.get("stairs", form.initial.get("stairs", 0))),
        "supplies": data.get("supplies") or form.initial.get("supplies") or "none",
        "pickup_address": data.get("pickup_address", ""),
        "dropoff_address": data.get("dropoff_address", ""),
    }


def booking_page_view(page, request):
    """Routable Wagtail page at /book/ — handles GET, validation and saving."""
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            # Demo: email delivery is simulated; production would send via a transactional provider.
            messages.success(request, "Boom — your request is in. Check your email for the reference.")
            return redirect("booking_confirmation", reference=booking.reference)
        messages.error(request, "Almost there — a few details need a second look.")
    else:
        initial = {}
        q = request.GET
        service = q.get("service")
        if service in SERVICES:
            initial["service"] = service
            initial["truck"] = SERVICES[service]["default_truck"]
            initial["helpers"] = SERVICES[service]["default_helpers"]
        else:
            initial["service"] = "home_move"
            initial["truck"] = "box16"
            initial["helpers"] = 2
        if q.get("truck") in TRUCKS:
            initial["truck"] = q["truck"]
        if q.get("pickup_zip") and lookup_zip(q["pickup_zip"]):
            initial["pickup_zip"] = q["pickup_zip"]
        if q.get("dropoff_zip") and lookup_zip(q["dropoff_zip"]):
            initial["dropoff_zip"] = q["dropoff_zip"]
        if q.get("date"):
            try:
                parsed = timezone.datetime.fromisoformat(q["date"]).date()
                today = timezone.localdate()
                if today <= parsed <= today + timedelta(days=120):
                    initial["move_date"] = parsed.isoformat()
            except ValueError:
                pass
        form = BookingForm(initial=initial)

    booking_state = _form_state(form)
    today = timezone.localdate()
    context = {
        "page": page,
        "form": form,
        "booking_state": booking_state,
        "pricing_config": _js_pricing_config(),
        "services": SERVICES,
        "trucks": TRUCKS,
        "arrival_windows": form.fields["arrival_window"].choices,
        "helper_choices": form.fields["helpers"].choices,
        "stair_choices": form.fields["stairs"].choices,
        "supply_choices": form.fields["supplies"].choices,
        "today_iso": today.isoformat(),
        "max_date_iso": (today + timedelta(days=120)).isoformat(),
        "is_bound": form.is_bound,
    }
    return render(request, page.get_template(request), context, status=422 if form.is_bound and form.errors else 200)


@require_POST
def estimate_api(request):
    """JSON pricing endpoint used by the booking wizard and the home quick quote."""
    try:
        payload = json.loads(request.body or "{}")
    except json.JSONDecodeError:
        return JsonResponse({"ok": False, "error": "Invalid request."}, status=400)
    try:
        quote = estimate(
            service=payload.get("service", ""),
            pickup_zip=str(payload.get("pickup_zip", "")),
            dropoff_zip=str(payload.get("dropoff_zip", "")),
            truck=payload.get("truck") or None,
            helpers=_clean_int(payload.get("helpers"), 0),
            stairs=_clean_int(payload.get("stairs"), 0),
            supplies=payload.get("supplies") or "none",
        )
    except ValueError as exc:
        return JsonResponse({"ok": False, "error": str(exc)}, status=400)
    return JsonResponse({"ok": True, "quote": quote})


def coverage_check_api(request):
    zip_code = request.GET.get("zip", "")
    info = lookup_zip(zip_code)
    if not info:
        return JsonResponse({"ok": False, "error": "That doesn't look like a ZIP we know. Check the five digits and try again."}, status=400)
    miles = haversine_miles(info["lat"], info["lon"], AUSTIN_LAT, AUSTIN_LON)
    covered = miles <= LOCAL_RADIUS_MILES
    if covered:
        message = f"You're in the zone — {info['city']}, {info['state']} is about {miles:.0f} miles from our yard."
    elif miles <= 250:
        message = f"{info['city']}, {info['state']} is outside our same-day radius ({miles:.0f} miles away), but we run scheduled routes and freight across Texas."
    else:
        message = f"{info['city']}, {info['state']} is well outside our normal routes ({miles:.0f} miles away). Call dispatch and we'll see if a long-haul lane can work."
    return JsonResponse({"ok": True, "zip": info["zip"], "city": info["city"], "state": info["state"], "covered": covered, "miles": round(miles, 1), "message": message})
