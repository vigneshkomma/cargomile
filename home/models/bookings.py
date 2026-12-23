from __future__ import annotations

import secrets
from datetime import date, timedelta

from django.core.validators import MinValueValidator, RegexValidator
from django.db import models
from django.utils import timezone

from ..pricing import ARRIVAL_WINDOWS, SERVICES, SUPPLIES, TRUCKS


SERVICE_CHOICES = [(key, cfg["label"]) for key, cfg in SERVICES.items()]
TRUCK_CHOICES = [(key, cfg["label"]) for key, cfg in TRUCKS.items()]
SUPPLY_CHOICES = [(key, cfg["label"]) for key, cfg in SUPPLIES.items()]
WINDOW_CHOICES = ARRIVAL_WINDOWS
SUPPLY_LABELS = {key: cfg["label"] for key, cfg in SUPPLIES.items()}
WINDOW_LABELS = dict(ARRIVAL_WINDOWS)


def _new_reference() -> str:
    alphabet = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ"
    return "CM-" + "".join(secrets.choice(alphabet) for _ in range(6))


class Booking(models.Model):
    STATUS_NEW = "new"
    STATUS_CONFIRMED = "confirmed"
    STATUS_IN_PROGRESS = "in_progress"
    STATUS_COMPLETED = "completed"
    STATUS_CANCELLED = "cancelled"
    STATUS_CHOICES = [
        (STATUS_NEW, "New request"),
        (STATUS_CONFIRMED, "Confirmed"),
        (STATUS_IN_PROGRESS, "On the way"),
        (STATUS_COMPLETED, "Delivered"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    reference = models.CharField(max_length=12, unique=True, blank=True, editable=False)
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default=STATUS_NEW, db_index=True)

    service = models.CharField(max_length=24, choices=SERVICE_CHOICES)
    truck = models.CharField(max_length=16, choices=TRUCK_CHOICES)

    pickup_address = models.CharField(max_length=220, blank=True)
    pickup_zip = models.CharField(max_length=5)
    pickup_city = models.CharField(max_length=100, blank=True)
    pickup_state = models.CharField(max_length=20, blank=True)
    dropoff_address = models.CharField(max_length=220, blank=True)
    dropoff_zip = models.CharField(max_length=5)
    dropoff_city = models.CharField(max_length=100, blank=True)
    dropoff_state = models.CharField(max_length=20, blank=True)

    move_date = models.DateField()
    arrival_window = models.CharField(max_length=8, choices=WINDOW_CHOICES)

    helpers = models.PositiveSmallIntegerField(default=0)
    stairs = models.PositiveSmallIntegerField(default=0)
    supplies = models.CharField(max_length=12, choices=SUPPLY_CHOICES, default="none")
    notes = models.TextField(blank=True)

    customer_name = models.CharField(max_length=120)
    customer_email = models.EmailField()
    customer_phone = models.CharField(max_length=30)

    distance_miles = models.DecimalField(max_digits=7, decimal_places=1, default=0)
    is_local = models.BooleanField(default=True)
    base_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    mileage_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    helper_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    stairs_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    supplies_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=9, decimal_places=2, default=0)
    deposit_amount = models.DecimalField(max_digits=9, decimal_places=2, default=0)

    internal_note = models.TextField(blank=True)
    crew_lead = models.CharField(max_length=80, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["move_date", "status"]),
            models.Index(fields=["customer_email"]),
        ]

    def __str__(self):
        return f"{self.reference} · {self.customer_name} · {self.get_service_display()}"

    def save(self, *args, **kwargs):
        if not self.reference:
            for _ in range(12):
                candidate = _new_reference()
                if not Booking.objects.filter(reference=candidate).exists():
                    self.reference = candidate
                    break
            else:  # pragma: no cover - astronomically unlikely
                self.reference = "CM-" + secrets.token_hex(4).upper()
        super().save(*args, **kwargs)

    # ---- display helpers -------------------------------------------------
    @property
    def status_display(self) -> str:
        return self.get_status_display()

    @property
    def service_display(self) -> str:
        return self.get_service_display()

    @property
    def truck_display(self) -> str:
        return self.get_truck_display()

    @property
    def balance_amount(self):
        return self.total_amount - self.deposit_amount

    @property
    def window_label(self) -> str:
        return WINDOW_LABELS.get(self.arrival_window, self.arrival_window)

    @property
    def supplies_label(self) -> str:
        return SUPPLY_LABELS.get(self.supplies, "No supplies")

    @property
    def pickup_place(self) -> str:
        if self.pickup_city:
            return f"{self.pickup_city}, {self.pickup_state} {self.pickup_zip}"
        return self.pickup_zip

    @property
    def dropoff_place(self) -> str:
        if self.dropoff_city:
            return f"{self.dropoff_city}, {self.dropoff_state} {self.dropoff_zip}"
        return self.dropoff_zip

    @property
    def route_label(self) -> str:
        return f"{self.pickup_zip} → {self.dropoff_zip}"

    @property
    def status_step(self) -> int:
        return {
            self.STATUS_NEW: 1,
            self.STATUS_CONFIRMED: 2,
            self.STATUS_IN_PROGRESS: 3,
            self.STATUS_COMPLETED: 4,
            self.STATUS_CANCELLED: 0,
        }.get(self.status, 1)

    @property
    def status_copy(self) -> dict:
        return {
            self.STATUS_NEW: {
                "title": "Request received",
                "body": "A dispatcher is checking the truck board. We confirm every request by text or email — usually within 15 minutes during dispatch hours.",
                "customer_line": "We'll confirm your truck shortly.",
            },
            self.STATUS_CONFIRMED: {
                "title": "Truck confirmed",
                "body": "Your truck and crew are locked in. You'll get a text when the crew leaves the yard with a live ETA.",
                "customer_line": "You're on the board.",
            },
            self.STATUS_IN_PROGRESS: {
                "title": "Crew is on the way",
                "body": "The truck is rolling. Your crew lead will text when they are about 20 minutes out.",
                "customer_line": "Your crew is heading your way.",
            },
            self.STATUS_COMPLETED: {
                "title": "Delivered",
                "body": "Everything made it. A receipt and thank-you note are on their way to your inbox.",
                "customer_line": "All done — thanks for riding with us.",
            },
            self.STATUS_CANCELLED: {
                "title": "Booking cancelled",
                "body": "This booking was cancelled. If that doesn't look right, call dispatch and we'll sort it out.",
                "customer_line": "This booking was cancelled.",
            },
        }.get(self.status, {"title": "Booking", "body": "", "customer_line": ""})

    @property
    def is_upcoming(self) -> bool:
        return self.move_date >= timezone.localdate() and self.status not in {
            self.STATUS_CANCELLED,
            self.STATUS_COMPLETED,
        }


class ContactMessage(models.Model):
    TOPIC_CHOICES = [
        ("general", "General question"),
        ("quote", "Help with a quote"),
        ("business", "Business / recurring account"),
        ("existing", "Existing booking"),
        ("drivers", "Driver application"),
        ("press", "Press or partnership"),
    ]
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    topic = models.CharField(max_length=20, choices=TOPIC_CHOICES, default="general")
    company = models.CharField(max_length=140, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} · {self.get_topic_display()}"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=80, blank=True)
    source = models.CharField(max_length=60, default="blog")
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.email
