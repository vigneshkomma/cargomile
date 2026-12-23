from __future__ import annotations

import re

from django.core.paginator import Paginator
from django.db import models
from django.utils import timezone
from django.utils.html import strip_tags
from modelcluster.fields import ParentalKey
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from wagtail.fields import RichTextField, StreamField
from wagtail.images import get_image_model_string
from wagtail.models import Orderable, Page

from ..blocks import BodyBlock
from ..pricing import SERVICES, TRUCKS, default_quote, estimate
from .snippets import BlogAuthor, BlogCategory, FAQItem, Testimonial


class BasePage(Page):
    """Shared hero fields for public pages."""

    hero_eyebrow = models.CharField(max_length=90, blank=True, default="")
    hero_title = models.CharField(max_length=180, blank=True, default="")
    hero_intro = models.TextField(blank=True, default="")
    hero_image = models.ForeignKey(
        get_image_model_string(), null=True, blank=True,
        on_delete=models.SET_NULL, related_name="+",
    )
    hero_image_alt = models.CharField(max_length=200, blank=True, default="")

    promote_panels = Page.promote_panels + [
        FieldPanel("hero_image"),
        FieldPanel("hero_image_alt"),
    ]

    class Meta:
        abstract = True


class StatItem(Orderable):
    page = ParentalKey(Page, on_delete=models.CASCADE, related_name="stats")
    value = models.CharField(max_length=24)
    label = models.CharField(max_length=90)

    panels = [FieldPanel("value"), FieldPanel("label")]


class PartnerItem(Orderable):
    page = ParentalKey(Page, on_delete=models.CASCADE, related_name="partners")
    name = models.CharField(max_length=80)
    note = models.CharField(max_length=90, blank=True)

    panels = [FieldPanel("name"), FieldPanel("note")]


class ProcessStep(Orderable):
    page = ParentalKey(Page, on_delete=models.CASCADE, related_name="steps")
    title = models.CharField(max_length=110)
    text = models.TextField()

    panels = [FieldPanel("title"), FieldPanel("text")]


class WhyPoint(Orderable):
    page = ParentalKey(Page, on_delete=models.CASCADE, related_name="why_points")
    title = models.CharField(max_length=110)
    text = models.TextField()

    panels = [FieldPanel("title"), FieldPanel("text")]


class ValueItem(Orderable):
    page = ParentalKey(Page, on_delete=models.CASCADE, related_name="values")
    title = models.CharField(max_length=110)
    text = models.TextField()

    panels = [FieldPanel("title"), FieldPanel("text")]


class TeamMember(Orderable):
    page = ParentalKey(Page, on_delete=models.CASCADE, related_name="team_members")
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=120)
    bio = models.TextField()
    fun_fact = models.CharField(max_length=160, blank=True)
    photo = models.ForeignKey(
        get_image_model_string(), null=True, blank=True,
        on_delete=models.SET_NULL, related_name="+",
    )

    panels = [
        FieldPanel("name"), FieldPanel("role"), FieldPanel("photo"),
        FieldPanel("bio"), FieldPanel("fun_fact"),
    ]


class CoverageArea(Orderable):
    page = ParentalKey(Page, on_delete=models.CASCADE, related_name="areas")
    name = models.CharField(max_length=80)
    note = models.CharField(max_length=140, blank=True)
    core = models.BooleanField(default=True, help_text="Core Austin metro — same-day and next-day trucks.")
    drive_time = models.CharField(max_length=30, blank=True, help_text="e.g. '25 min from the yard'")

    panels = [FieldPanel("name"), FieldPanel("note"), FieldPanel("core"), FieldPanel("drive_time")]


class HomePage(BasePage):
    template = "home/pages/home_page.html"

    hero_highlight = models.CharField(max_length=90, blank=True, default="")
    hero_microcopy = models.CharField(max_length=160, blank=True, default="")
    hero_image_tag = models.CharField(max_length=60, blank=True, default="")
    quick_note = models.CharField(max_length=160, blank=True, default="")

    partners_label = models.CharField(max_length=120, blank=True, default="")
    process_eyebrow = models.CharField(max_length=60, blank=True, default="")
    process_title = models.CharField(max_length=140, blank=True, default="")
    process_intro = models.TextField(blank=True, default="")
    services_eyebrow = models.CharField(max_length=60, blank=True, default="")
    services_title = models.CharField(max_length=140, blank=True, default="")
    services_intro = models.TextField(blank=True, default="")
    fleet_eyebrow = models.CharField(max_length=60, blank=True, default="")
    fleet_title = models.CharField(max_length=140, blank=True, default="")
    fleet_intro = models.TextField(blank=True, default="")
    why_eyebrow = models.CharField(max_length=60, blank=True, default="")
    why_title = models.CharField(max_length=150, blank=True, default="")
    why_intro = models.TextField(blank=True, default="")
    why_image = models.ForeignKey(
        get_image_model_string(), null=True, blank=True,
        on_delete=models.SET_NULL, related_name="+",
    )
    why_image_alt = models.CharField(max_length=200, blank=True, default="")
    why_badge_value = models.CharField(max_length=16, blank=True, default="")
    why_badge_label = models.CharField(max_length=80, blank=True, default="")
    reviews_eyebrow = models.CharField(max_length=60, blank=True, default="")
    reviews_title = models.CharField(max_length=140, blank=True, default="")
    reviews_intro = models.TextField(blank=True, default="")
    coverage_eyebrow = models.CharField(max_length=60, blank=True, default="")
    coverage_title = models.CharField(max_length=140, blank=True, default="")
    coverage_intro = models.TextField(blank=True, default="")
    faq_eyebrow = models.CharField(max_length=60, blank=True, default="")
    faq_title = models.CharField(max_length=140, blank=True, default="")
    cta_title = models.CharField(max_length=140, blank=True, default="")
    cta_highlight = models.CharField(max_length=80, blank=True, default="")
    cta_text = models.TextField(blank=True, default="")
    cta_note = models.CharField(max_length=140, blank=True, default="")

    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [
                FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_highlight"),
                FieldPanel("hero_intro"), FieldPanel("hero_image"), FieldPanel("hero_image_alt"),
                FieldPanel("hero_image_tag"), FieldPanel("hero_microcopy"), FieldPanel("quick_note"),
            ],
            heading="Hero",
        ),
        InlinePanel("stats", label="Trust stats", max_num=5),
        MultiFieldPanel(
            [FieldPanel("partners_label"), InlinePanel("partners", label="Partner names", max_num=8)],
            heading="Partner strip",
        ),
        MultiFieldPanel(
            [
                FieldPanel("process_eyebrow"), FieldPanel("process_title"), FieldPanel("process_intro"),
                InlinePanel("steps", label="Steps", max_num=4),
            ],
            heading="How it works",
        ),
        MultiFieldPanel(
            [FieldPanel("services_eyebrow"), FieldPanel("services_title"), FieldPanel("services_intro")],
            heading="Services intro (cards come from child pages)",
        ),
        MultiFieldPanel(
            [FieldPanel("fleet_eyebrow"), FieldPanel("fleet_title"), FieldPanel("fleet_intro")],
            heading="Fleet intro (cards come from child pages)",
        ),
        MultiFieldPanel(
            [
                FieldPanel("why_eyebrow"), FieldPanel("why_title"), FieldPanel("why_intro"),
                FieldPanel("why_image"), FieldPanel("why_image_alt"), FieldPanel("why_badge_value"),
                FieldPanel("why_badge_label"), InlinePanel("why_points", label="Reasons", max_num=5),
            ],
            heading="Why Cargomile",
        ),
        MultiFieldPanel(
            [FieldPanel("reviews_eyebrow"), FieldPanel("reviews_title"), FieldPanel("reviews_intro")],
            heading="Reviews intro (quotes are snippets)",
        ),
        MultiFieldPanel(
            [FieldPanel("coverage_eyebrow"), FieldPanel("coverage_title"), FieldPanel("coverage_intro")],
            heading="Coverage intro",
        ),
        MultiFieldPanel([FieldPanel("faq_eyebrow"), FieldPanel("faq_title")], heading="FAQ intro"),
        MultiFieldPanel(
            [
                FieldPanel("cta_title"), FieldPanel("cta_highlight"), FieldPanel("cta_text"),
                FieldPanel("cta_note"),
            ],
            heading="Closing call to action",
        ),
    ]

    def get_url(self, request=None, current_site=None):
        return "/"

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        context["services"] = list(ServicePage.objects.live().public().order_by("path")[:6])
        trucks = list(TruckPage.objects.live().public().order_by("sort_order")[:5])
        for truck in trucks:
            truck.from_price = TRUCKS.get(truck.pricing_key, TRUCKS["box16"])["base"]
        context["trucks"] = trucks
        context["testimonials"] = list(Testimonial.objects.all())
        context["faqs"] = list(FAQItem.objects.filter(show_on_home=True))
        context["posts"] = list(BlogPostPage.objects.live().public().order_by("-date")[:3])
        coverage = CoveragePage.objects.live().public().first()
        context["coverage_page"] = coverage
        context["coverage_areas"] = list(coverage.areas.all()) if coverage else []
        context["quote_services"] = SERVICES
        context["quote_trucks"] = TRUCKS
        context["next_opening"] = "today" if timezone.localtime().hour < 14 else "tomorrow"
        from wagtail.images import get_image_model
        context["hero_people_image"] = get_image_model().objects.filter(title__startswith="A smiling Cargomile mover").first()
        return context


class ServiceIndexPage(BasePage):
    template = "home/pages/service_index_page.html"
    intro_heading = models.CharField(max_length=140, blank=True, default="")
    note = models.TextField(blank=True, default="")

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        FieldPanel("hero_image"), FieldPanel("hero_image_alt"),
        FieldPanel("intro_heading"), FieldPanel("note"),
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        services = list(self.get_children().live().public().specific())
        for service in services:
            service.feature_list = [line.strip() for line in service.features.splitlines() if line.strip()]
        context["services"] = services
        return context


class ServicePage(BasePage):
    template = "home/pages/service_page.html"

    ICON_CHOICES = [
        ("home", "House"), ("sofa", "Sofa"), ("desk", "Desk"), ("pallet", "Pallet"),
        ("box", "Box"), ("tent", "Tent"),
    ]
    service_key = models.CharField(max_length=24, choices=[(k, v["label"]) for k, v in SERVICES.items()])
    icon = models.CharField(max_length=16, choices=ICON_CHOICES, default="home")
    short_description = models.TextField()
    starting_price = models.DecimalField(max_digits=7, decimal_places=2)
    price_unit = models.CharField(max_length=60, default="starting, all-in")
    price_note = models.CharField(max_length=140, blank=True, default="")
    features = models.TextField(help_text="One included item per line.")
    popular = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    body = StreamField(BodyBlock(), blank=True, use_json_field=True)
    cta_note = models.CharField(max_length=140, blank=True, default="Flat quote before we roll. No card needed to book.")

    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
             FieldPanel("hero_image"), FieldPanel("hero_image_alt")],
            heading="Hero",
        ),
        MultiFieldPanel(
            [FieldPanel("service_key"), FieldPanel("icon"), FieldPanel("short_description"),
             FieldPanel("starting_price"), FieldPanel("price_unit"), FieldPanel("price_note"),
             FieldPanel("popular"), FieldPanel("sort_order")],
            heading="Card & pricing",
        ),
        FieldPanel("features"),
        FieldPanel("body"),
        FieldPanel("cta_note"),
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        context["feature_list"] = [line.strip() for line in self.features.splitlines() if line.strip()]
        context["other_services"] = [
            s for s in ServicePage.objects.live().public().order_by("sort_order") if s.pk != self.pk
        ][:3]
        cfg = SERVICES.get(self.service_key, {})
        context["default_truck"] = TRUCKS.get(cfg.get("default_truck", "box16"), TRUCKS["box16"])
        return context


class FleetIndexPage(BasePage):
    template = "home/pages/fleet_index_page.html"
    intro_heading = models.CharField(max_length=140, blank=True, default="")
    included_title = models.CharField(max_length=120, blank=True, default="Every truck comes with")
    included_items = models.TextField(blank=True, default="", help_text="One included item per line.")
    rate_note = models.TextField(blank=True, default="")

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        FieldPanel("hero_image"), FieldPanel("hero_image_alt"),
        FieldPanel("intro_heading"), FieldPanel("included_title"), FieldPanel("included_items"),
        FieldPanel("rate_note"),
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        trucks = list(TruckPage.objects.live().public().order_by("sort_order"))
        for truck in trucks:
            cfg = TRUCKS.get(truck.pricing_key, TRUCKS["box16"])
            truck.from_price = cfg["base"]
            truck.included_miles = cfg["included_miles"]
        context["trucks"] = trucks
        context["included_list"] = [x.strip() for x in self.included_items.splitlines() if x.strip()]
        return context


class TruckPage(BasePage):
    template = "home/pages/truck_page.html"
    pricing_key = models.CharField(max_length=16, choices=[(k, v["label"]) for k, v in TRUCKS.items()])
    tagline = models.CharField(max_length=140, blank=True, default="")
    description = models.TextField(blank=True, default="")
    badge = models.CharField(max_length=40, blank=True, default="")
    capacity = models.CharField(max_length=50, blank=True, default="")
    dimensions = models.CharField(max_length=90, blank=True, default="")
    seats = models.CharField(max_length=40, blank=True, default="Crew cab · 3 seats")
    features = models.TextField(blank=True, default="", help_text="One feature per line.")
    sort_order = models.PositiveIntegerField(default=0)

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        FieldPanel("hero_image"), FieldPanel("hero_image_alt"),
        MultiFieldPanel(
            [FieldPanel("pricing_key"), FieldPanel("tagline"), FieldPanel("description"),
             FieldPanel("badge"), FieldPanel("capacity"), FieldPanel("dimensions"),
             FieldPanel("seats"), FieldPanel("sort_order")],
            heading="Truck details",
        ),
        FieldPanel("features"),
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        context["cfg"] = TRUCKS.get(self.pricing_key, TRUCKS["box16"])
        context["from_price"] = context["cfg"]["base"]
        context["per_mile"] = context["cfg"]["per_mile"]
        context["included_miles"] = context["cfg"]["included_miles"]
        context["feature_list"] = [x.strip() for x in self.features.splitlines() if x.strip()]
        other_trucks = [t for t in TruckPage.objects.live().public().order_by("sort_order") if t.pk != self.pk]
        for t in other_trucks:
            t.from_price = TRUCKS.get(t.pricing_key, TRUCKS["box16"])["base"]
        context["other_trucks"] = other_trucks
        return context


class BlogIndexPage(BasePage):
    template = "home/pages/blog_index_page.html"
    intro_heading = models.CharField(max_length=140, blank=True, default="")
    newsletter_title = models.CharField(max_length=140, blank=True, default="")
    newsletter_text = models.TextField(blank=True, default="")
    posts_per_page = models.PositiveSmallIntegerField(default=6)

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        FieldPanel("intro_heading"), FieldPanel("newsletter_title"), FieldPanel("newsletter_text"),
        FieldPanel("posts_per_page"),
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        posts = list(BlogPostPage.objects.live().public().order_by("-date"))
        category_slug = request.GET.get("category", "").strip()
        query = request.GET.get("q", "").strip()
        active_category = None
        if category_slug:
            active_category = BlogCategory.objects.filter(slug=category_slug).first()
            if active_category:
                posts = [p for p in posts if p.category_id == active_category.pk]
        if query:
            needle = query.lower()
            posts = [
                p for p in posts
                if needle in p.title.lower()
                or needle in (p.excerpt or "").lower()
                or needle in p.search_text.lower()
                or needle in (p.category.name if p.category else "").lower()
            ]
        categories = []
        all_posts = list(BlogPostPage.objects.live().public())
        for cat in BlogCategory.objects.all():
            categories.append({"category": cat, "count": sum(1 for p in all_posts if p.category_id == cat.pk)})
        paginator = Paginator(posts, self.posts_per_page)
        page_obj = paginator.get_page(request.GET.get("page"))
        page_posts = list(page_obj.object_list)
        featured = None
        if not category_slug and not query and page_obj.number == 1:
            featured = next((p for p in page_posts if p.featured), None)
            if featured:
                page_posts = [p for p in page_posts if p.pk != featured.pk]
        context.update({
            "featured": featured, "page_obj": page_obj, "posts": page_posts,
            "categories": categories, "active_category": active_category, "query": query,
            "total_posts": len(all_posts),
        })
        return context


class BlogPostPage(BasePage):
    template = "home/pages/blog_post_page.html"
    date = models.DateField()
    author = models.ForeignKey(BlogAuthor, null=True, blank=True, on_delete=models.SET_NULL, related_name="posts")
    category = models.ForeignKey(BlogCategory, null=True, blank=True, on_delete=models.SET_NULL, related_name="posts")
    excerpt = models.TextField(blank=True, default="")
    read_time = models.PositiveSmallIntegerField(default=0, help_text="Minutes. Leave 0 to calculate automatically.")
    featured = models.BooleanField(default=False)
    body = StreamField(BodyBlock(), use_json_field=True)

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        FieldPanel("hero_image"), FieldPanel("hero_image_alt"),
        MultiFieldPanel(
            [FieldPanel("date"), FieldPanel("author"), FieldPanel("category"),
             FieldPanel("excerpt"), FieldPanel("read_time"), FieldPanel("featured")],
            heading="Article details",
        ),
        FieldPanel("body"),
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        siblings = list(BlogPostPage.objects.live().public().order_by("-date"))
        related = [p for p in siblings if p.pk != self.pk and p.category_id == self.category_id][:3]
        if len(related) < 3:
            extras = [p for p in siblings if p.pk != self.pk and p not in related]
            related += extras[: 3 - len(related)]
        context["related_posts"] = related
        context["categories"] = BlogCategory.objects.all()
        context["toc"] = [
            {"anchor": block.value.get("anchor"), "text": block.value.get("text")}
            for block in self.body
            if block.block_type == "heading" and block.value.get("anchor") and block.value.get("level") == "h2"
        ]
        return context

    @property
    def search_text(self) -> str:
        return " ".join([
            self.title, self.hero_eyebrow or "", self.hero_intro or "",
            self.excerpt or "", self.body_text,
        ])

    @property
    def body_text(self) -> str:
        parts = []
        for block in self.body:
            if block.block_type == "paragraph":
                parts.append(strip_tags(str(block.value)))
            elif block.block_type in ("heading", "quote"):
                parts.append(str(block.value.get("text") or block.value.get("quote") or ""))
            elif block.block_type == "checklist":
                parts.extend(str(x) for x in block.value.get("items", []))
        return " ".join(parts)

    @property
    def reading_minutes(self) -> int:
        if self.read_time:
            return self.read_time
        words = len(re.findall(r"\w+", self.body_text))
        return max(2, round(words / 210))

    @property
    def author_name(self) -> str:
        return self.author.name if self.author else "The Cargomile crew"


class AboutPage(BasePage):
    template = "home/pages/about_page.html"
    story_eyebrow = models.CharField(max_length=60, blank=True, default="")
    story_title = models.CharField(max_length=150, blank=True, default="")
    story_lede = models.TextField(blank=True, default="")
    story_body = RichTextField(blank=True)
    story_image = models.ForeignKey(
        get_image_model_string(), null=True, blank=True,
        on_delete=models.SET_NULL, related_name="+",
    )
    story_image_alt = models.CharField(max_length=200, blank=True, default="")
    story_image_caption = models.CharField(max_length=180, blank=True, default="")
    story_badge_value = models.CharField(max_length=20, blank=True, default="")
    story_badge_label = models.CharField(max_length=100, blank=True, default="")
    values_title = models.CharField(max_length=140, blank=True, default="")
    values_intro = models.TextField(blank=True, default="")
    team_title = models.CharField(max_length=140, blank=True, default="")
    team_intro = models.TextField(blank=True, default="")
    cta_title = models.CharField(max_length=140, blank=True, default="")

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        MultiFieldPanel(
            [FieldPanel("story_eyebrow"), FieldPanel("story_title"), FieldPanel("story_lede"),
             FieldPanel("story_body"), FieldPanel("story_image"), FieldPanel("story_image_alt"),
             FieldPanel("story_image_caption"), FieldPanel("story_badge_value"), FieldPanel("story_badge_label")],
            heading="Our story",
        ),
        InlinePanel("stats", label="Numbers"),
        MultiFieldPanel(
            [FieldPanel("values_title"), FieldPanel("values_intro"),
             InlinePanel("values", label="Values", max_num=4)],
            heading="How we work",
        ),
        MultiFieldPanel(
            [FieldPanel("team_title"), FieldPanel("team_intro"),
             InlinePanel("team_members", label="Team", max_num=6)],
            heading="Team",
        ),
        FieldPanel("cta_title"),
    ]


class CoveragePage(BasePage):
    template = "home/pages/coverage_page.html"
    map_eyebrow = models.CharField(max_length=60, blank=True, default="")
    map_caption = models.CharField(max_length=180, blank=True, default="")
    list_title = models.CharField(max_length=140, blank=True, default="")
    list_intro = models.TextField(blank=True, default="")
    long_distance_title = models.CharField(max_length=140, blank=True, default="")
    long_distance_text = models.TextField(blank=True, default="")
    zip_note = models.CharField(max_length=180, blank=True, default="")

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        MultiFieldPanel(
            [FieldPanel("map_eyebrow"), FieldPanel("map_caption"), FieldPanel("list_title"),
             FieldPanel("list_intro"), InlinePanel("areas", label="Service areas", max_num=30)],
            heading="Coverage map & areas",
        ),
        MultiFieldPanel(
            [FieldPanel("long_distance_title"), FieldPanel("long_distance_text"), FieldPanel("zip_note")],
            heading="Long distance & ZIP checker",
        ),
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        areas = list(self.areas.all())
        context["core_areas"] = [a for a in areas if a.core]
        context["extended_areas"] = [a for a in areas if not a.core]
        return context


class FAQPage(BasePage):
    template = "home/pages/faq_page.html"
    intro_heading = models.CharField(max_length=140, blank=True, default="")
    still_title = models.CharField(max_length=140, blank=True, default="")
    still_text = models.TextField(blank=True, default="")

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        FieldPanel("intro_heading"), FieldPanel("still_title"), FieldPanel("still_text"),
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        groups = []
        for key, label in FAQItem.GROUP_CHOICES:
            items = list(FAQItem.objects.filter(group=key))
            if items:
                groups.append({"key": key, "label": label, "items": items})
        context["faq_groups"] = groups
        return context


class ContactPage(BasePage):
    template = "home/pages/contact_page.html"
    form_title = models.CharField(max_length=140, blank=True, default="")
    form_intro = models.TextField(blank=True, default="")
    response_note = models.CharField(max_length=160, blank=True, default="")
    map_caption = models.CharField(max_length=180, blank=True, default="")

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        MultiFieldPanel(
            [FieldPanel("form_title"), FieldPanel("form_intro"), FieldPanel("response_note"),
             FieldPanel("map_caption")],
            heading="Form & sidebar",
        ),
    ]

    def serve(self, request, *args, **kwargs):
        from ..views_site import contact_page_view
        return contact_page_view(self, request)


class TrackingPage(BasePage):
    template = "home/pages/tracking_page.html"
    help_title = models.CharField(max_length=140, blank=True, default="")
    help_text = models.TextField(blank=True, default="")

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        MultiFieldPanel([FieldPanel("help_title"), FieldPanel("help_text")], heading="Help panel"),
    ]

    def serve(self, request, *args, **kwargs):
        from ..views_site import tracking_page_view
        return tracking_page_view(self, request)


class BookingPage(BasePage):
    template = "home/pages/booking_page.html"
    form_title = models.CharField(max_length=140, blank=True, default="")
    form_intro = models.TextField(blank=True, default="")
    sidebar_note = models.CharField(max_length=180, blank=True, default="")
    fine_print = RichTextField(blank=True)

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        MultiFieldPanel(
            [FieldPanel("form_title"), FieldPanel("form_intro"), FieldPanel("sidebar_note"),
             FieldPanel("fine_print")],
            heading="Booking page copy",
        ),
    ]

    def serve(self, request, *args, **kwargs):
        from ..views import booking_page_view
        return booking_page_view(self, request)


class StandardPage(BasePage):
    template = "home/pages/standard_page.html"
    last_updated = models.DateField(null=True, blank=True)
    body = StreamField(BodyBlock(), blank=True, use_json_field=True)

    content_panels = Page.content_panels + [
        FieldPanel("hero_eyebrow"), FieldPanel("hero_title"), FieldPanel("hero_intro"),
        FieldPanel("last_updated"), FieldPanel("body"),
    ]
