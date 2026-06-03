from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.upload_resume,
        name="upload_resume"
    ),

    path(
        "result/<int:id>/",
        views.resume_result,
        name="resume_result"
    ),
path(
    "job-matcher/",
    views.job_matcher,
    name="job_matcher"
),
]