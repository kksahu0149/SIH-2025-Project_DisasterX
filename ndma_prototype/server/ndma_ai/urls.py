from django.urls import path
from .views import priority_scores

urlpatterns = [
    path("priority-score/", priority_scores),
]
