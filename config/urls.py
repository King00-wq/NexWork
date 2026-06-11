from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.dashboard.urls", namespace="dashboard")),
    path("auth/", include("apps.accounts.urls", namespace="accounts")),
    path("profile/", include("apps.profiles.urls", namespace="profiles")),
    path("jobs/", include("apps.jobs.urls", namespace="jobs")),
    path("feed/", include("apps.social.urls", namespace="social")),
    path("search/", include("apps.search.urls", namespace="search")),
    path("notifications/", include("apps.notifications.urls", namespace="notifications")),
]

if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [path("__debug__/", include(debug_toolbar.urls))] + urlpatterns
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
