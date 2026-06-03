from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    profile_picture = models.ImageField(
        upload_to="profiles/",
        blank=True,
        null=True
    )

    dark_mode = models.BooleanField(
        default=False
    )

    email_notifications = models.BooleanField(
        default=True
    )

    interview_notifications = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.user.username