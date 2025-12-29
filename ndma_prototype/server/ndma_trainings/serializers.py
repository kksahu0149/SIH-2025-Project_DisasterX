from rest_framework import serializers
from .models import Training
from django.contrib.gis.geos import Point

class TrainingSerializer(serializers.ModelSerializer):
    longitude = serializers.FloatField(write_only=True, required=False)
    latitude = serializers.FloatField(write_only=True, required=False)

    class Meta:
        model = Training
        fields = "__all__"
        read_only_fields = ("created_by", "created_at")

    def create(self, validated_data):
        lon = validated_data.pop("longitude", None)
        lat = validated_data.pop("latitude", None)
        if lon is not None and lat is not None:
            validated_data["location"] = Point(lon, lat)
        return super().create(validated_data)

    def update(self, instance, validated_data):
        lon = validated_data.pop("longitude", None)
        lat = validated_data.pop("latitude", None)
        if lon is not None and lat is not None:
            instance.location = Point(lon, lat)
        return super().update(instance, validated_data)
