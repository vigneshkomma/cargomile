"""Instant quote engine for Cargomile.

Distances are straight-line miles between ZIP centroids, padded by 18% to
approximate road miles. All prices are recalculated on the server when a
booking is submitted, so the browser never gets to set its own total.
"""

from __future__ import annotations

import json
import math
from decimal import Decimal, ROUND_HALF_UP
from functools import lru_cache
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "zips.json"

AUSTIN_LAT = 30.2672
AUSTIN_LON = -97.7431
LOCAL_RADIUS_MILES = 45

SERVICES = {
    "home_move": {
        "label": "Home move",
        "short": "Home moves",
        "blurb": "Apartments, condos and houses — loaded, strapped and set down where you want it.",
        "default_truck": "box16",
        "labor_hours": Decimal("2.5"),
        "default_helpers": 2,
        "popular": True,
    },
    "delivery": {
        "label": "Furniture & store delivery",
        "short": "Furniture delivery",
        "blurb": "That Facebook Marketplace sofa, a new mattress, or a showroom floor model.",
        "default_truck": "van",
        "labor_hours": Decimal("1.0"),
        "default_helpers": 1,
        "popular": False,
    },
    "office_move": {
        "label": "Office move",
        "short": "Office moves",
        "blurb": "Desks, monitors, files and the good coffee machine — moved after hours if you like.",
        "default_truck": "box16",
        "labor_hours": Decimal("3.0"),
        "default_helpers": 2,
        "popular": False,
    },
    "freight": {
        "label": "Pallets & freight",
        "short": "Freight & pallets",
        "blurb": "Palletized goods, dock-height deliveries and recurring routes for small businesses.",
        "default_truck": "box26",
        "labor_hours": Decimal("1.0"),
        "default_helpers": 0,
        "popular": False,
    },
    "storage": {
        "label": "Storage, donation & cleanout run",
        "short": "Storage & donation runs",
        "blurb": "Off to the storage unit, the donation center, or finally out of the garage.",
        "default_truck": "box16",
        "labor_hours": Decimal("1.5"),
        "default_helpers": 1,
        "popular": False,
    },
    "events": {
        "label": "Event & production logistics",
        "short": "Events & production",
        "blurb": "Tables, tents, backline and brand kits — from the warehouse to the venue and back.",
        "default_truck": "box26",
        "labor_hours": Decimal("2.0"),
        "default_helpers": 2,
        "popular": False,
    },
}

TRUCKS = {
    "pickup": {
        "label": "Pickup truck",
        "base": Decimal("69"),
        "included_miles": Decimal("10"),
        "per_mile": Decimal("2.50"),
        "capacity": "1,000 lb",
        "dimensions": "6.5 ft bed × 4 ft wide",
        "helper_hourly": Decimal("40"),
        "max_helpers": 1,
        "best_for": "One big thing — a couch, a fridge, a Marketplace find.",
    },
    "van": {
        "label": "Cargo van",
        "base": Decimal("99"),
        "included_miles": Decimal("12"),
        "per_mile": Decimal("2.75"),
        "capacity": "2,500 lb",
        "dimensions": "10 ft long × 5.5 ft wide × 5.5 ft high",
        "helper_hourly": Decimal("40"),
        "max_helpers": 2,
        "best_for": "Studio and one-bedroom moves, furniture delivery, box runs.",
    },
    "box16": {
        "label": "16 ft box truck",
        "base": Decimal("139"),
        "included_miles": Decimal("15"),
        "per_mile": Decimal("3.25"),
        "capacity": "5,000 lb",
        "dimensions": "16 ft long × 7.5 ft wide × 7 ft high",
        "helper_hourly": Decimal("45"),
        "max_helpers": 3,
        "best_for": "One-bedroom homes, small offices, most local moves.",
    },
    "box26": {
        "label": "26 ft box truck",
        "base": Decimal("199"),
        "included_miles": Decimal("20"),
        "per_mile": Decimal("3.75"),
        "capacity": "10,000 lb",
        "dimensions": "26 ft long × 8 ft wide × 8.5 ft high",
        "helper_hourly": Decimal("45"),
        "max_helpers": 3,
        "best_for": "Two-to-three-bedroom homes, pallets, larger offices.",
    },
    "semi": {
        "label": "53 ft dry van",
        "base": Decimal("450"),
        "included_miles": Decimal("50"),
        "per_mile": Decimal("2.35"),
        "capacity": "45,000 lb",
        "dimensions": "53 ft long × 8.5 ft wide × 9 ft high",
        "helper_hourly": Decimal("45"),
        "max_helpers": 0,
        "best_for": "Full truckloads and long-haul freight out of Texas.",
    },
}

SUPPLIES = {
    "none": {"label": "No supplies needed", "price": Decimal("0")},
    "starter": {
        "label": "Starter kit — 10 boxes, tape, wrap",
        "price": Decimal("39"),
    },
    "full": {
        "label": "Full kit — 25 boxes, tape, wrap, labels",
        "price": Decimal("89"),
    },
}

ARRIVAL_WINDOWS = [
    ("08:00", "8:00 – 10:00 am"),
    ("10:00", "10:00 am – 12:00 pm"),
    ("12:00", "12:00 – 2:00 pm"),
    ("14:00", "2:00 – 4:00 pm"),
    ("16:00", "4:00 – 6:00 pm"),
]

MAX_HELPERS = 3
STAIR_FEE = Decimal("15")
MAX_STAIR_FLIGHTS = 4
DEPOSIT_RATE = Decimal("0.20")
LOCAL_MINIMUM_MILES = Decimal("3")


@lru_cache(maxsize=1)
def _zip_table() -> dict[str, tuple[float, float, str, str]]:
    with DATA_FILE.open(encoding="utf-8") as fh:
        rows = json.load(fh)
    return {row[0]: (row[1], row[2], row[3], row[4]) for row in rows}


def lookup_zip(zip_code: str):
    zip_code = (zip_code or "").strip()
    if len(zip_code) != 5 or not zip_code.isdigit():
        return None
    hit = _zip_table().get(zip_code)
    if not hit:
        return None
    lat, lon, city, state = hit
    return {"zip": zip_code, "lat": lat, "lon": lon, "city": city, "state": state}


def haversine_miles(lat1, lon1, lat2, lon2) -> float:
    radius = 3958.8
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlambda / 2) ** 2
    return 2 * radius * math.asin(math.sqrt(a))


def road_miles(a: dict, b: dict) -> Decimal:
    miles = haversine_miles(a["lat"], a["lon"], b["lat"], b["lon"]) * 1.18
    miles = max(float(LOCAL_MINIMUM_MILES), miles)
    return Decimal(str(miles)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def is_local(a: dict, b: dict) -> bool:
    center = {"lat": AUSTIN_LAT, "lon": AUSTIN_LON}
    return (
        haversine_miles(a["lat"], a["lon"], center["lat"], center["lon"]) <= LOCAL_RADIUS_MILES
        and haversine_miles(b["lat"], b["lon"], center["lat"], center["lon"]) <= LOCAL_RADIUS_MILES
    )


def money(value: Decimal) -> Decimal:
    return Decimal(value).quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def estimate(
    *,
    service: str,
    pickup_zip: str,
    dropoff_zip: str,
    truck: str | None = None,
    helpers: int = 0,
    stairs: int = 0,
    supplies: str = "none",
) -> dict:
    """Return a priced quote or raise ValueError with a friendly message."""
    if service not in SERVICES:
        raise ValueError("Pick a service so we know which crew to send.")
    pickup = lookup_zip(pickup_zip)
    if not pickup:
        raise ValueError("We don't recognize that pickup ZIP. Please double-check it.")
    dropoff = lookup_zip(dropoff_zip)
    if not dropoff:
        raise ValueError("We don't recognize that drop-off ZIP. Please double-check it.")

    service_cfg = SERVICES[service]
    truck_key = truck if truck in TRUCKS else service_cfg["default_truck"]
    truck_cfg = TRUCKS[truck_key]

    distance = road_miles(pickup, dropoff)
    local = is_local(pickup, dropoff)
    # Long hauls need a longer crew day than the local default.
    labor_hours = service_cfg["labor_hours"]
    if not local:
        labor_hours += Decimal("2.0")

    helpers = max(0, min(int(helpers or 0), truck_cfg["max_helpers"]))
    stairs = max(0, min(int(stairs or 0), MAX_STAIR_FLIGHTS))
    supplies_key = supplies if supplies in SUPPLIES else "none"

    base = truck_cfg["base"]
    extra_miles = max(Decimal("0"), distance - truck_cfg["included_miles"])
    mileage = money(extra_miles * truck_cfg["per_mile"])
    helper_fee = money(helpers * truck_cfg["helper_hourly"] * labor_hours)
    stair_fee = STAIR_FEE * stairs if helpers else Decimal("0")
    supplies_fee = SUPPLIES[supplies_key]["price"]

    subtotal = base + mileage + helper_fee + stair_fee + supplies_fee
    total = money(subtotal)
    deposit = money(total * DEPOSIT_RATE)

    # Rough on-site time: loading/unloading + driving at an average 35 mph.
    hours = float(labor_hours) + float(distance) / 35.0
    eta_hours = max(1.0, round(hours * 2) / 2)

    return {
        "service": service,
        "service_label": service_cfg["label"],
        "truck": truck_key,
        "truck_label": truck_cfg["label"],
        "pickup": pickup,
        "dropoff": dropoff,
        "distance_miles": float(distance),
        "is_local": local,
        "area_note": "Austin metro" if local else "Long-distance route — dispatch will call to confirm details",
        "labor_hours": float(labor_hours),
        "eta_hours": eta_hours,
        "helpers": helpers,
        "stairs": stairs,
        "supplies": supplies_key,
        "supplies_label": SUPPLIES[supplies_key]["label"],
        "base_amount": float(base),
        "included_miles": float(truck_cfg["included_miles"]),
        "extra_miles": float(extra_miles),
        "mileage_amount": float(mileage),
        "helper_amount": float(helper_fee),
        "stairs_amount": float(stair_fee),
        "supplies_amount": float(supplies_fee),
        "subtotal": float(subtotal),
        "total": float(total),
        "deposit": float(deposit),
        "balance": float(total - deposit),
        "truck_config": {k: (str(v) if isinstance(v, Decimal) else v) for k, v in truck_cfg.items()},
        "service_config": {
            "label": service_cfg["label"],
            "default_truck": service_cfg["default_truck"],
            "default_helpers": service_cfg["default_helpers"],
        },
    }


def default_quote() -> dict:
    """A harmless example quote used for first render before JS runs."""
    return estimate(service="home_move", pickup_zip="78704", dropoff_zip="78745", truck="box16", helpers=2, stairs=1)
