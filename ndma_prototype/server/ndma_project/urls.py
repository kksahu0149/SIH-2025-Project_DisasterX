from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import routers
from django.conf import settings
from django.conf.urls.static import static
from ndma_trainings.views import TrainingViewSet
from django.views.generic import TemplateView

# DRF Router
router = routers.DefaultRouter()
router.register(r"trainings", TrainingViewSet, basename="trainings")

urlpatterns = [
    # Admin Panel
    path("admin/", admin.site.urls),

    # JWT Auth
    path("api/auth/", include("auth_api.urls")),

    # API Router
    path("api/", include(router.urls)),

    # Other Apps
    path("api/ai/", include("ndma_ai_models.urls")),
    path("api/feedback/", include("ndma_feedback.urls")),
    path("api/users/", include("ndma_users.urls")),
]

# Media Support in DEV
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# ⭐ React Frontend: Serve index.html for all non-API URLs
# Must be **after all API/admin URLs**
urlpatterns += [
    # Catch-all for React SPA
    re_path(r'^(?!api/).*$', TemplateView.as_view(template_name="index.html"), name="react"),
]
