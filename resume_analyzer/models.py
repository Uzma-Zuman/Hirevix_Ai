from django.db import models
from django.contrib.auth.models import User


class Resume(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    resume_file = models.FileField(
        upload_to="resumes/"
    )

    extracted_text = models.TextField(
        blank=True
    )

    ats_score = models.IntegerField(
        default=0
    )

    resume_score = models.IntegerField(
        default=0
    )

    job_match_percentage = models.IntegerField(
        default=0
    )

    skills = models.TextField(
        blank=True
    )

    missing_keywords = models.TextField(
        blank=True
    )

    # AI Career Features

    recommended_jobs = models.TextField(
        blank=True
    )

    career_path = models.TextField(
        blank=True
    )

    salary_estimation = models.TextField(
        blank=True
    )

    missing_skills = models.TextField(
        blank=True
    )

    strengths = models.TextField(
        blank=True
    )

    weaknesses = models.TextField(
        blank=True
    )

    suggestions = models.TextField(
        blank=True
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return (
            f"{self.user.username} - "
            f"Resume #{self.id}"
        )


class Job(models.Model):

    title = models.CharField(
        max_length=200
    )

    company = models.CharField(
        max_length=200
    )

    skills_required = models.TextField()

    description = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True,
        null=True,
        blank=True
    )

    def __str__(self):

        return (
            f"{self.title} - "
            f"{self.company}"
        )