from django.db import models
from interviews.models import Interview


class Feedback(models.Model):

    interview = models.OneToOneField(
        Interview,
        on_delete=models.CASCADE
    )

    score = models.IntegerField(default=0)

    communication_score = models.IntegerField(default=0)

    confidence_score = models.IntegerField(default=0)

    technical_score = models.IntegerField(default=0)

    word_count = models.IntegerField(default=0)

    duration = models.IntegerField(default=0)

    hiring_recommendation = models.CharField(
        max_length=100,
        default="Pending"
    )

    strengths = models.TextField()

    weaknesses = models.TextField()

    suggestions = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Score: {self.score}"