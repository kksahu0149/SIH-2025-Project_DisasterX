from django.contrib.gis.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class State(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name


class District(models.Model):
    state = models.ForeignKey(State, on_delete=models.CASCADE, related_name="districts")
    name = models.CharField(max_length=150)

    class Meta:
        unique_together = ("state", "name")

    def __str__(self):
        return f"{self.name}, {self.state.name}"


class Training(models.Model):
    PARTNER_TYPES = [
        ("NDMA", "NDMA"),
        ("SDMA", "SDMA"),
        ("ATI", "ATI"),
        ("NGO", "NGO"),
        ("Trainer", "Trainer"),
    ]

    title = models.CharField(max_length=250)
    date = models.DateField()
    partner = models.CharField(max_length=50, choices=PARTNER_TYPES, default="NGO")

    state = models.ForeignKey("State", on_delete=models.CASCADE)
    district = models.ForeignKey("District", on_delete=models.CASCADE, null=True, blank=True)

    venue = models.CharField(max_length=255, blank=True)
    participants = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)
    photo = models.ImageField(upload_to="training_photos/", null=True, blank=True)
    audio = models.FileField(upload_to="training_audio/", null=True, blank=True)
    location = models.PointField(null=True, blank=True)

    created_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} — {self.state.name} ({self.date})"
