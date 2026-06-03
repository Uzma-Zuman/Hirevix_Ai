from django.urls import path
from . import views

urlpatterns = [

    path(
        "feedback-report/",
        views.feedback_report,
        name="feedback_report"
    ),

    path(
        "feedback/<int:id>/",
        views.feedback_view,
        name="feedback"
    ),

]