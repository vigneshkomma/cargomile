from __future__ import annotations

import re
from datetime import timedelta

from django import forms
from django.core.validators import RegexValidator
from django.utils import timezone

from .models import Booking, ContactMessage, NewsletterSubscriber
from .pricing import ARRIVAL_WINDOWS, MAX_HELPERS, MAX_STAIR_FLIGHTS, SERVICES, SUPPLIES, TRUCKS, estimate

zip_validator = RegexValidator(r"^\d{5}$", "Enter a 5-digit ZIP code.")

HELPER_CHOICES = [
    (0, "No extra hands — driver only"),
    (1, "1 helper"),
    (2, "2 helpers"),
    (3, "3 helpers"),
]
STAIR_CHOICES = [(i, "None" if i == 0 else ("1 flight" if i == 1 else f"{i} flights")) for i in range(MAX_STAIR_FLIGHTS + 1)]


class BookingForm(forms.ModelForm):
    service = forms.ChoiceField(choices=[("", "Choose a service…")] + [(k, v["label"]) for k, v in SERVICES.items()])
    pickup_zip = forms.CharField(max_length=5, validators=[zip_validator], widget=forms.TextInput(attrs={"inputmode": "numeric", "autocomplete": "postal-code", "placeholder": "78704"}))
    dropoff_zip = forms.CharField(max_length=5, validators=[zip_validator], widget=forms.TextInput(attrs={"inputmode": "numeric", "autocomplete": "postal-code", "placeholder": "78745"}))
    move_date = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))
    arrival_window = forms.ChoiceField(choices=ARRIVAL_WINDOWS)
    truck = forms.ChoiceField(choices=[(k, v["label"]) for k, v in TRUCKS.items()])
    helpers = forms.TypedChoiceField(choices=HELPER_CHOICES, coerce=int, empty_value=0)
    stairs = forms.TypedChoiceField(choices=STAIR_CHOICES, coerce=int, empty_value=0, required=False)
    supplies = forms.ChoiceField(choices=[(k, v["label"]) for k, v in SUPPLIES.items()])
    terms = forms.BooleanField(
        required=True,
        error_messages={"required": "Please confirm you've read how the estimate works."},
        label="I've read the estimate note and understand the final price is confirmed before dispatch.",
    )

    class Meta:
        model = Booking
        fields = [
            "service", "pickup_address", "pickup_zip", "dropoff_address", "dropoff_zip",
            "move_date", "arrival_window", "truck", "helpers", "stairs", "supplies", "notes",
            "customer_name", "customer_email", "customer_phone",
        ]
        widgets = {
            "pickup_address": forms.TextInput(attrs={"placeholder": "Street address (optional — helps the crew)", "autocomplete": "street-address"}),
            "dropoff_address": forms.TextInput(attrs={"placeholder": "Street address (optional)", "autocomplete": "street-address"}),
            "notes": forms.Textarea(attrs={"rows": 3, "placeholder": "Gate codes, a piano, a tight stairwell, a loading-dock time window…"}),
            "customer_name": forms.TextInput(attrs={"placeholder": "First and last name", "autocomplete": "name"}),
            "customer_email": forms.EmailInput(attrs={"placeholder": "you@example.com", "autocomplete": "email"}),
            "customer_phone": forms.TextInput(attrs={"placeholder": "(512) 555-0100", "autocomplete": "tel", "inputmode": "tel"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        today = timezone.localdate()
        self.fields["move_date"].widget.attrs.update({
            "min": today.isoformat(),
            "max": (today + timedelta(days=120)).isoformat(),
        })
        self.fields["pickup_zip"].widget.attrs.update({"maxlength": 5})
        self.fields["dropoff_zip"].widget.attrs.update({"maxlength": 5})
        self.fields["terms"].widget.attrs.update({"class": "checkbox-input"})
        for name in ("helpers", "stairs"):
            self.fields[name].required = False
        self.fields["helpers"].initial = 2
        self.fields["stairs"].initial = 0
        self.fields["supplies"].initial = "none"
        self.fields["arrival_window"].initial = "08:00"
        self.fields["service"].widget.attrs.update({"data-booking-service": "1"})
        self.fields["truck"].widget.attrs.update({"data-booking-truck": "1"})

    def clean_move_date(self):
        value = self.cleaned_data["move_date"]
        today = timezone.localdate()
        if value < today:
            raise forms.ValidationError("That date has already passed — pick today or a day coming up.")
        if value > today + timedelta(days=120):
            raise forms.ValidationError("We're only booking up to four months out online. Call us for later dates.")
        return value

    def clean_customer_phone(self):
        value = self.cleaned_data.get("customer_phone", "")
        digits = re.sub(r"\D", "", value)
        if len(digits) < 10 or len(digits) > 11:
            raise forms.ValidationError("Enter a 10-digit US phone number so the crew lead can text you.")
        return value.strip()

    def clean(self):
        cleaned = super().clean()
        service = cleaned.get("service")
        truck = cleaned.get("truck")
        pickup_zip = cleaned.get("pickup_zip")
        dropoff_zip = cleaned.get("dropoff_zip")
        helpers = cleaned.get("helpers") or 0
        stairs = cleaned.get("stairs") or 0
        supplies = cleaned.get("supplies") or "none"

        if service and truck and service in SERVICES and truck in TRUCKS:
            max_helpers = TRUCKS[truck]["max_helpers"]
            if helpers > max_helpers:
                self.add_error("helpers", f"A {TRUCKS[truck]['label'].lower()} can carry up to {max_helpers} helper{'s' if max_helpers != 1 else ''}.")
            if helpers > MAX_HELPERS:
                self.add_error("helpers", "Choose up to 3 helpers.")

        cleaned["helpers"] = helpers
        cleaned["stairs"] = stairs
        cleaned["supplies"] = supplies

        if pickup_zip and dropoff_zip and service and truck:
            try:
                cleaned["estimate"] = estimate(
                    service=service, pickup_zip=pickup_zip, dropoff_zip=dropoff_zip,
                    truck=truck, helpers=helpers, stairs=stairs, supplies=supplies,
                )
            except ValueError as exc:
                self.add_error(None, str(exc))
        return cleaned

    def save(self, commit=True):
        data = self.cleaned_data
        quote = data["estimate"]
        booking = Booking(
            service=data["service"], truck=data["truck"],
            pickup_address=data.get("pickup_address", "").strip(),
            pickup_zip=quote["pickup"]["zip"], pickup_city=quote["pickup"]["city"],
            pickup_state=quote["pickup"]["state"],
            dropoff_address=data.get("dropoff_address", "").strip(),
            dropoff_zip=quote["dropoff"]["zip"], dropoff_city=quote["dropoff"]["city"],
            dropoff_state=quote["dropoff"]["state"],
            move_date=data["move_date"], arrival_window=data["arrival_window"],
            helpers=data["helpers"], stairs=data["stairs"], supplies=data["supplies"],
            notes=data.get("notes", "").strip(),
            customer_name=data["customer_name"].strip(), customer_email=data["customer_email"].strip().lower(),
            customer_phone=data["customer_phone"].strip(),
            distance_miles=quote["distance_miles"], is_local=quote["is_local"],
            base_amount=quote["base_amount"], mileage_amount=quote["mileage_amount"],
            helper_amount=quote["helper_amount"], stairs_amount=quote["stairs_amount"],
            supplies_amount=quote["supplies_amount"], total_amount=quote["total"],
            deposit_amount=quote["deposit"],
        )
        if commit:
            booking.save()
        return booking


class ContactForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput(), label="")

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "phone", "topic", "company", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name", "autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com", "autocomplete": "email"}),
            "phone": forms.TextInput(attrs={"placeholder": "(512) 555-0100 (optional)", "autocomplete": "tel"}),
            "company": forms.TextInput(attrs={"placeholder": "Company name (if relevant)"}),
            "message": forms.Textarea(attrs={"rows": 5, "placeholder": "Tell us what you're moving, when, and anything that would help us quote it well."}),
        }

    def clean_message(self):
        value = self.cleaned_data.get("message", "").strip()
        if len(value) < 10:
            raise forms.ValidationError("Give us a little more detail — at least a sentence helps.")
        return value

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("website"):
            raise forms.ValidationError("Something went wrong. Please try again.")
        return cleaned


class NewsletterForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={"placeholder": "you@example.com", "autocomplete": "email"}))
    first_name = forms.CharField(required=False, max_length=80, widget=forms.TextInput(attrs={"placeholder": "First name (optional)"}))
    website = forms.CharField(required=False, widget=forms.HiddenInput(), label="")

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("website"):
            raise forms.ValidationError("Something went wrong. Please try again.")
        return cleaned

    def save(self, source="blog"):
        subscriber, _ = NewsletterSubscriber.objects.update_or_create(
            email=self.cleaned_data["email"].strip().lower(),
            defaults={"first_name": self.cleaned_data.get("first_name", "").strip(), "active": True, "source": source},
        )
        return subscriber


class TrackingForm(forms.Form):
    reference = forms.CharField(max_length=20, widget=forms.TextInput(attrs={"placeholder": "CM-XXXXXX", "autocomplete": "off", "class": "mono-input"}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={"placeholder": "Email used on the booking", "autocomplete": "email"}))

    def clean_reference(self):
        return self.cleaned_data["reference"].strip().upper()
