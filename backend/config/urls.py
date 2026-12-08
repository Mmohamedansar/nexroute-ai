
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("rest_framework.urls")),
    path("api/operations/", include("operations.urls")),
    path("api/", include("shipments.urls")),
    path("api/", include("fleet.urls")),
    path("api/tracking/", include("live_tracking.urls")),
]
