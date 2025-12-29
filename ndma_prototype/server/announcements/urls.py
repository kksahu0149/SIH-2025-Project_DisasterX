from django.urls import path
from .views import AnnouncementListAPI

urlpatterns = [
    path("list/", AnnouncementListAPI.as_view()),
]
