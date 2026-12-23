from django.db import models
from django.utils.text import slugify
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting
from wagtail.fields import RichTextField
from wagtail.images import get_image_model_string
from wagtail.snippets.models import register_snippet


@register_setting(icon="cog")
class SiteSettings(BaseSiteSetting):
    """Business details used across the header, footer, emails and structured data."""

    tagline = models.CharField(max_length=140, default="Trucks booked. Heavy lifting handled.")
    phone = models.CharField(max_length=30, default="(512) 555-0184")
    phone_link = models.CharField(max_length=30, default="+15125550184")
    email = models.EmailField(default="hello@cargomile.com")
    dispatch_email = models.EmailField(default="dispatch@cargomile.com")
    street_address = models.CharField(max_length=160, default="4108 Todd Lane, Suite B")
    city = models.CharField(max_length=80, default="Austin")
    state = models.CharField(max_length=20, default="TX")
    zip_code = models.CharField(max_length=10, default="78744")
    hours_weekdays = models.CharField(max_length=80, default="Mon–Fri, 7 am – 7 pm")
    hours_weekend = models.CharField(max_length=80, default="Sat–Sun, 8 am – 5 pm")
    dispatch_note = models.CharField(
        max_length=160,
        default="Phones answered by a real person in Austin — never a call center.",
    )
    license_line = models.CharField(max_length=120, default="TxDMV #0068421 · USDOT #3184772")
    insurance_line = models.CharField(max_length=120, default="$2M cargo & liability coverage on every job")
    founded_year = models.CharField(max_length=8, default="2016")
    announcement = models.CharField(
        max_length=180,
        blank=True,
        default="Same-day trucks are rolling in Austin today — 3 slots left.",
    )
    announcement_active = models.BooleanField(default=True)
    google_rating = models.CharField(max_length=10, default="4.9")
    review_count = models.CharField(max_length=10, default="412")
    facebook_url = models.URLField(blank=True, default="https://facebook.com/")
    instagram_url = models.URLField(blank=True, default="https://instagram.com/")
    yelp_url = models.URLField(blank=True, default="https://yelp.com/")

    panels = [
        MultiFieldPanel(
            [
                FieldPanel("tagline"),
                FieldPanel("announcement_active"),
                FieldPanel("announcement"),
            ],
            heading="Brand & announcement bar",
        ),
        MultiFieldPanel(
            [
                FieldPanel("phone"),
                FieldPanel("phone_link"),
                FieldPanel("email"),
                FieldPanel("dispatch_email"),
                FieldPanel("dispatch_note"),
            ],
            heading="Contact",
        ),
        MultiFieldPanel(
            [
                FieldPanel("street_address"),
                FieldPanel("city"),
                FieldPanel("state"),
                FieldPanel("zip_code"),
                FieldPanel("hours_weekdays"),
                FieldPanel("hours_weekend"),
            ],
            heading="Address & hours",
        ),
        MultiFieldPanel(
            [
                FieldPanel("license_line"),
                FieldPanel("insurance_line"),
                FieldPanel("founded_year"),
            ],
            heading="Credentials",
        ),
        MultiFieldPanel(
            [
                FieldPanel("google_rating"),
                FieldPanel("review_count"),
                FieldPanel("facebook_url"),
                FieldPanel("instagram_url"),
                FieldPanel("yelp_url"),
            ],
            heading="Reviews & social",
        ),
    ]


@register_snippet
class BlogCategory(models.Model):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=60, unique=True, blank=True)
    description = models.CharField(max_length=220, blank=True)
    panel_color = models.CharField(
        max_length=20,
        choices=[
            ("green", "Forest green"),
            ("orange", "Safety orange"),
            ("butter", "Butter yellow"),
            ("clay", "Warm clay"),
        ],
        default="green",
    )

    panels = [
        FieldPanel("name"),
        FieldPanel("slug"),
        FieldPanel("description"),
        FieldPanel("panel_color"),
    ]

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "blog categories"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


@register_snippet
class BlogAuthor(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=120, blank=True)
    bio = models.TextField(blank=True)
    photo = models.ForeignKey(
        get_image_model_string(),
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    favorite_load = models.CharField(max_length=140, blank=True, help_text="A small human detail for the author card.")

    panels = [
        FieldPanel("name"),
        FieldPanel("role"),
        FieldPanel("photo"),
        FieldPanel("bio"),
        FieldPanel("favorite_load"),
    ]

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


@register_snippet
class Testimonial(models.Model):
    quote = models.TextField()
    customer_name = models.CharField(max_length=100)
    detail = models.CharField(max_length=140, help_text="Neighborhood and move type, e.g. 'Hyde Park · 2-bed apartment move'")
    avatar = models.ForeignKey(
        get_image_model_string(),
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    rating = models.PositiveSmallIntegerField(default=5)
    featured = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    source = models.CharField(max_length=40, default="Google review")

    panels = [
        FieldPanel("quote"),
        FieldPanel("customer_name"),
        FieldPanel("detail"),
        FieldPanel("avatar"),
        MultiFieldPanel(
            [FieldPanel("rating"), FieldPanel("source"), FieldPanel("featured"), FieldPanel("sort_order")],
            heading="Display",
        ),
    ]

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self):
        return f"{self.customer_name} — {self.detail}"

    @property
    def initials(self):
        parts = [p for p in self.customer_name.split() if p]
        return "".join(p[0].upper() for p in parts[:2]) or "C"


@register_snippet
class FAQItem(models.Model):
    GROUP_CHOICES = [
        ("booking", "Booking & pricing"),
        ("day", "On the day"),
        ("business", "Business & freight"),
        ("damage", "Coverage & claims"),
    ]
    question = models.CharField(max_length=200)
    answer = RichTextField()
    group = models.CharField(max_length=20, choices=GROUP_CHOICES, default="booking")
    sort_order = models.PositiveIntegerField(default=0)
    show_on_home = models.BooleanField(default=False)

    panels = [
        FieldPanel("question"),
        FieldPanel("answer"),
        FieldPanel("group"),
        FieldPanel("sort_order"),
        FieldPanel("show_on_home"),
    ]

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self):
        return self.question
