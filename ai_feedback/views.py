from django.shortcuts import render
from .models import Feedback


def feedback_view(request, id):

    feedback = Feedback.objects.get(
        interview_id=id
    )

    return render(
        request,
        "feedback.html",
        {
            "feedback": feedback,
            "interview": feedback.interview
        }
    )


def feedback_report(request):

    feedback = Feedback.objects.order_by(
        "-created_at"
    ).first()

    return render(
        request,
        "feedback.html",
        {
            "feedback": feedback,
            "interview": feedback.interview if feedback else None
        }
    )