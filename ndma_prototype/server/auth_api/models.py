from django.conf import settings
from django.db import models

class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('NDMA', 'NDMA'),
        ('SDMA', 'SDMA'),
        ('ATI', 'ATI'),
        ('NGO', 'NGO'),
        ('TRAINER', 'Trainer'),
    ]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='TRAINER')

    def __str__(self):
        return f"{self.user.username} - {self.role}"
