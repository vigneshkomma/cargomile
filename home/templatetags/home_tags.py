from decimal import Decimal, InvalidOperation

from django import template
from django.utils.html import format_html
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def money(value, decimals=0):
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return "$0"
    places = int(decimals)
    return f"${amount:,.{places}f}"


@register.filter
def lines(value):
    return [line.strip() for line in str(value or "").splitlines() if line.strip()]


@register.filter
def nav_active(path, page):
    """Return 'is-active' when the current path is the page or inside it."""
    if not page:
        return ""
    try:
        url = page.url
    except Exception:
        return ""
    if path == url:
        return "is-active"
    if url != "/" and path.startswith(url):
        return "is-active"
    return ""


@register.filter
def service_active(path, page):
    if not page:
        return ""
    url = page.url if hasattr(page, "url") else str(page)
    return "is-active" if path.startswith(url) else ""


@register.filter
def initials(name):
    parts = [p for p in str(name or "").split() if p]
    return "".join(p[0].upper() for p in parts[:2])


@register.filter
def sub(value, arg):
    try:
        return Decimal(str(value)) - Decimal(str(arg))
    except (InvalidOperation, TypeError, ValueError):
        return 0


@register.simple_tag(takes_context=True)
def query_replace(context, **kwargs):
    """Rebuild the current querystring with the given keys replaced."""
    params = context["request"].GET.copy()
    for key, value in kwargs.items():
        if value in (None, ""):
            params.pop(key, None)
        else:
            params[key] = value
    return params.urlencode()


@register.simple_tag
def star_rating(rating=5):
    full = "★" * int(rating) + "☆" * (5 - int(rating))
    return mark_safe(f'<span class="stars" aria-label="{rating} out of 5 stars">{full}</span>')


@register.simple_tag
def picture(image, spec="fill-800x600", alt="", css_class="", loading="lazy", fetchpriority="auto", sizes="100vw"):
    """Render a WebP rendition with width/height set to avoid layout shift."""
    if not image:
        return ""
    try:
        rendition = image.get_rendition(f"{spec}|format-webp|webpquality-82")
    except Exception:
        return ""
    return format_html(
        '<img src="{}" alt="{}" width="{}" height="{}" loading="{}" decoding="async" fetchpriority="{}" sizes="{}"{}>',
        rendition.url, alt, rendition.width, rendition.height, loading, fetchpriority, sizes,
        mark_safe(f' class="{css_class}"') if css_class else "",
    )


@register.filter
def truck_label(key):
    from ..pricing import TRUCKS
    return TRUCKS.get(key, {}).get("label", "")
