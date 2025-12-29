from rest_framework import generics
from .models import Training
from .serializers import TrainingSerializer

class TrainingListAPI(generics.ListAPIView):
    queryset = Training.objects.all().order_by("-date")
    serializer_class = TrainingSerializer
