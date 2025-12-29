from django.urls import path
from .views import SubmitFeedbackView, ListFeedbackView, AddReplyView

urlpatterns = [
    path("submit/", SubmitFeedbackView.as_view()),
    path("list/", ListFeedbackView.as_view()),
    path("reply/", AddReplyView.as_view()),
]
