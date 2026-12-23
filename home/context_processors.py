from django.db import OperationalError, ProgrammingError

from .models import (
    AboutPage, BlogIndexPage, BookingPage, ContactPage, CoveragePage, FAQPage,
    FleetIndexPage, ServiceIndexPage, SiteSettings, TrackingPage,
)


def site_globals(request):
    """Small, cached-per-request set of links and business details for the shell."""
    try:
        settings_obj = SiteSettings.for_request(request)
    except (OperationalError, ProgrammingError, SiteSettings.DoesNotExist):
        settings_obj = None

    def first(model):
        return model.objects.live().public().first()

    nav = {
        "services": first(ServiceIndexPage),
        "fleet": first(FleetIndexPage),
        "about": first(AboutPage),
        "coverage": first(CoveragePage),
        "blog": first(BlogIndexPage),
        "faq": first(FAQPage),
        "contact": first(ContactPage),
        "tracking": first(TrackingPage),
        "booking": first(BookingPage),
    }
    return {
        "site_settings": settings_obj,
        "nav": nav,
        "path": request.path,
    }
