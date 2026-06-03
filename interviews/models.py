from django.db import models
from django.contrib.auth.models import User


class Interview(models.Model):

    INTERVIEW_TYPES = (
        ('HR', 'HR'),
        ('TECHNICAL', 'TECHNICAL'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    interview_type = models.CharField(
        max_length=20,
        choices=INTERVIEW_TYPES
    )

    score = models.IntegerField(
        default=0
    )

    communication_score = models.IntegerField(
        default=0
    )

    current_question = models.IntegerField(
        default=0
    )

    last_question = models.TextField(
        blank=True,
        null=True
    )

    completed = models.BooleanField(
        default=False
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.interview_type}"


class Answer(models.Model):

    interview = models.ForeignKey(
        Interview,
        on_delete=models.CASCADE
    )

    question = models.TextField()

    answer = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.question