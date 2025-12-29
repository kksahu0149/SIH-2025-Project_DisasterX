from rest_framework import generics, permissions
from .models import Feedback, FeedbackReply
from .serializers import FeedbackSerializer, FeedbackReplySerializer

class SubmitFeedbackView(generics.CreateAPIView):
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ListFeedbackView(generics.ListAPIView):
    queryset = Feedback.objects.all().order_by('-created_at')
    serializer_class = FeedbackSerializer
    permission_classes = [permissions.IsAdminUser]  # NDMA only


class AddReplyView(generics.CreateAPIView):
    queryset = FeedbackReply.objects.all()
    serializer_class = FeedbackReplySerializer
    permission_classes = [permissions.IsAdminUser]
