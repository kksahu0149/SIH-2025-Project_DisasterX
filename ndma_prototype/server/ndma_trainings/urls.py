from django.urls import path, include
from rest_framework import routers
from .views import TrainingViewSet, trainings_geojson

router = routers.DefaultRouter()
router.register(r"trainings", TrainingViewSet, basename="training")

urlpatterns = [
    path("api/", include(router.urls)),
    path("api/gis/trainings-geojson/", trainings_geojson),
]
