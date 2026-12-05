"""Root URL configuration for PARK HERE."""

from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView


def health_check(_request):
    """Lightweight liveness probe for PARK HERE backend."""
    return JsonResponse({"service": "PARK HERE", "status": "ok"})


urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("api/health/", health_check, name="api-health"),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/v1/", include("apps.accounts.urls")),
]
