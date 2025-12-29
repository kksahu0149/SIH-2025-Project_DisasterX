from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from .models import Training
from .serializers import TrainingSerializer
from django.contrib.gis.geos import GEOSGeometry
from django.contrib.gis.db.models.functions import AsGeoJSON
from django.db.models import Count

class TrainingViewSet(viewsets.ModelViewSet):
    queryset = Training.objects.order_by("-date")
    serializer_class = TrainingSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user if self.request.user.is_authenticated else None)

# GeoJSON endpoint
@api_view(["GET"])
@permission_classes([permissions.AllowAny])
def trainings_geojson(request):
    qs = Training.objects.all()
    features = []
    for t in qs:
        geom = None
        if t.location:
            geom = t.location.geojson
        features.append({
            "type": "Feature",
            "id": t.id,
            "geometry": geom and __import__("json").loads(geom) or None,
            "properties": {
                "title": t.title,
                "date": t.date.isoformat(),
                "state": t.state,
                "district": t.district,
                "participants": t.participants,
                "partner": t.partner,
            }
        })
    return Response({
        "type": "FeatureCollection",
        "features": features
    })
