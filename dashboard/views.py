from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Max

from interviews.models import Interview
from resume_analyzer.models import Resume


@login_required
def dashboard(request):

    interviews = Interview.objects.filter(
        user=request.user
    ).order_by("-created_at")

    # Latest Resume
    latest_resume = Resume.objects.filter(
        user=request.user
    ).order_by("-uploaded_at").first()

    resume_score = 0
    ats_score = 0

    if latest_resume:
        resume_score = latest_resume.resume_score
        ats_score = latest_resume.ats_score

    # Interview Statistics
    total_interviews = interviews.count()

    avg_score = interviews.aggregate(
        Avg("score")
    )["score__avg"] or 0

    best_score = interviews.aggregate(
        Max("score")
    )["score__max"] or 0

    hr_interviews = interviews.filter(
        interview_type="HR"
    ).count()

    technical_interviews = interviews.filter(
        interview_type="TECH"
    ).count()

    context = {

        "username": request.user.username,

        "interviews": interviews,

        "total_interviews": total_interviews,

        "average_score": round(avg_score),

        "best_score": best_score,

        "hr_interviews": hr_interviews,

        "technical_interviews": technical_interviews,

        "resume_score": resume_score,

        "ats_score": ats_score,

    }

    return render(
        request,
        "dashboard.html",
        context
    )