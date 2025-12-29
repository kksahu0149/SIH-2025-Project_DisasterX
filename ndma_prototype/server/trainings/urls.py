from django.urls import path
from .views import TrainingListAPI

urlpatterns = [
    path("list/", TrainingListAPI.as_view()),
]

