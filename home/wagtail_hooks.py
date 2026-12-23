from wagtail import hooks

from .admin import booking_viewset, contact_viewset, subscriber_viewset


@hooks.register("register_admin_viewset")
def register_cargomile_viewsets():
    return [booking_viewset, contact_viewset, subscriber_viewset]
