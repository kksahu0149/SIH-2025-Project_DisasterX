
from rest_framework import serializers
from .models import Feedback, FeedbackReply

class FeedbackReplySerializer(serializers.ModelSerializer):
    class Meta:
        model = FeedbackReply
        fields = "__all__"


class FeedbackSerializer(serializers.ModelSerializer):
    replies = FeedbackReplySerializer(many=True, read_only=True)

    class Meta:
        model = Feedback
        fields = "__all__"
