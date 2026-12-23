from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.urls import include, path
from wagtail import urls as wagtail_urls
from wagtail.admin import urls as wagtailadmin_urls
from wagtail.contrib.sitemaps.views import sitemap
from wagtail.documents import urls as wagtaildocs_urls

from home import views, views_site

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("admin/", include(wagtailadmin_urls)),
    path("documents/", include(wagtaildocs_urls)),
    path("healthz/", views_site.healthz, name="healthz"),
    path("robots.txt", views_site.robots_txt, name="robots_txt"),
    path("favicon.ico", views_site.favicon, name="favicon"),
    path("sitemap.xml", sitemap, name="sitemap"),
    path("api/estimate/", views.estimate_api, name="estimate_api"),
    path("api/coverage/", views.coverage_check_api, name="coverage_api"),
    path("booking/confirmed/<str:reference>/", views_site.booking_confirmation, name="booking_confirmation"),
    path("booking/<str:reference>/calendar.ics", views_site.booking_calendar, name="booking_calendar"),
    path("newsletter/subscribe/", views_site.newsletter_subscribe, name="newsletter_subscribe"),
]

if settings.DEBUG:
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += [
    path("", include(wagtail_urls)),
]
