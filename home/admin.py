from __future__ import annotations

from datetime import timedelta

from django.db.models import Count, Sum
from django.utils import timezone
from wagtail.admin.ui.tables import Column
from wagtail.admin.views.generic.models import IndexView
from wagtail.admin.viewsets.model import ModelViewSet

from .models import Booking, ContactMessage, NewsletterSubscriber


class BookingIndexView(IndexView):
    template_name = "wagtailadmin/bookings/index.html"

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        today = timezone.localdate()
        active = Booking.objects.exclude(status=Booking.STATUS_CANCELLED)
        context["ops"] = {
            "today": active.filter(move_date=today).count(),
            "tomorrow": active.filter(move_date=today + timedelta(days=1)).count(),
            "new": Booking.objects.filter(status=Booking.STATUS_NEW).count(),
            "week_revenue": active.filter(move_date__gte=today, move_date__lte=today + timedelta(days=7)).aggregate(v=Sum("total_amount"))["v"] or 0,
            "week_jobs": active.filter(move_date__gte=today, move_date__lte=today + timedelta(days=7)).count(),
            "upcoming": list(
                active.filter(move_date__gte=today).order_by("move_date", "arrival_window")[:5]
            ),
        }
        context["open_messages"] = ContactMessage.objects.filter(handled=False).count()
        context["subscribers"] = NewsletterSubscriber.objects.filter(active=True).count()
        return context


class BookingViewSet(ModelViewSet):
    model = Booking
    index_view_class = BookingIndexView
    menu_label = "Bookings"
    menu_icon = "list-ul"
    menu_order = 100
    add_to_admin_menu = True
    list_display = [
        "reference", Column("customer_name", label="Customer"), Column("service_display", label="Service"),
        Column("move_date", label="Move date"), Column("route_label", label="Route"),
        Column("truck_display", label="Truck"), Column("total_amount", label="Total ($)"),
        Column("status_display", label="Status"),
    ]
    list_filter = ["status", "service", "truck", "move_date"]
    search_fields = ["reference", "customer_name", "customer_email", "customer_phone", "pickup_zip", "dropoff_zip"]
    inspect_view_enabled = True
    inspect_view_fields = [
        "reference", "status", "customer_name", "customer_email", "customer_phone",
        "service", "truck", "pickup_address", "pickup_place", "dropoff_address", "dropoff_place",
        "move_date", "window_label", "helpers", "stairs", "supplies_label", "notes",
        "distance_miles", "is_local", "base_amount", "mileage_amount", "helper_amount",
        "stairs_amount", "supplies_amount", "total_amount", "deposit_amount", "balance_amount",
        "crew_lead", "internal_note", "created_at",
    ]
    form_fields = [
        "status", "crew_lead", "internal_note", "service", "truck", "pickup_address",
        "pickup_zip", "pickup_city", "pickup_state", "dropoff_address", "dropoff_zip",
        "dropoff_city", "dropoff_state", "move_date", "arrival_window", "helpers", "stairs",
        "supplies", "notes", "customer_name", "customer_email", "customer_phone",
        "distance_miles", "is_local", "base_amount", "mileage_amount", "helper_amount",
        "stairs_amount", "supplies_amount", "total_amount", "deposit_amount",
    ]


class ContactMessageViewSet(ModelViewSet):
    model = ContactMessage
    menu_label = "Inbox"
    menu_icon = "mail"
    menu_order = 110
    add_to_admin_menu = True
    list_display = ["name", "topic", "email", "created_at", "handled"]
    list_filter = ["handled", "topic"]
    search_fields = ["name", "email", "message", "company"]
    form_fields = ["handled", "name", "email", "phone", "topic", "company", "message"]
    inspect_view_enabled = True


class SubscriberViewSet(ModelViewSet):
    model = NewsletterSubscriber
    menu_label = "Subscribers"
    menu_icon = "group"
    menu_order = 120
    add_to_admin_menu = True
    list_display = ["email", "first_name", "source", "active", "created_at"]
    list_filter = ["active", "source"]
    search_fields = ["email", "first_name"]
    form_fields = ["email", "first_name", "source", "active"]


booking_viewset = BookingViewSet("bookings")
contact_viewset = ContactMessageViewSet("contact_messages")
subscriber_viewset = SubscriberViewSet("subscribers")
