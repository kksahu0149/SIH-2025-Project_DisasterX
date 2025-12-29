import tensorflow as tf
import numpy as np
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from PIL import Image
import io

@api_view(['POST'])
@permission_classes([AllowAny])
def analyze_training_image(request):
    if "file" not in request.FILES:
        return Response({"error": "Image not provided"}, status=400)

    file = request.FILES["file"]
    img = Image.open(file).resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Fake model prediction — replace with real model later
    fake_score = float(np.random.uniform(0.6, 0.99))

    return Response({
        "status": "success",
        "quality_score": fake_score,
        "assessment": "Good Quality" if fake_score > 0.75 else "Average"
    })

@api_view(['POST'])
@permission_classes([AllowAny])
def analyze_audio(request):
    if "file" not in request.FILES:
        return Response({"error": "Audio not provided"}, status=400)

    # Fake inference
    participants_estimated = int(np.random.randint(15, 50))

    return Response({
        "detected_participants": participants_estimated,
        "remarks": "Voice-based participant estimation completed."
    })

@api_view(['POST'])
@permission_classes([AllowAny])
def summarize_report(request):
    # This is a placeholder. You can add the real logic for summarizing reports here.
    report_text = request.data.get("text", "")

    return Response({
        "summary": f"This is a summary of: {report_text[:30]}..."
    })
