from django.urls import path
from .views import analyze_training_image, analyze_audio, summarize_report

urlpatterns = [
    path("image/", analyze_training_image, name="analyze_image"),
    path("audio/", analyze_audio, name="analyze_audio"),
    path("summary/", summarize_report, name="summarize_report"),
]
