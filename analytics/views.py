from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from resume_analyzer.models import Resume
from interviews.models import Interview

@login_required
def analytics_page(request):

    latest_resume = Resume.objects.filter(
        user=request.user
    ).order_by("-id").first()

    interviews = Interview.objects.filter(
        user=request.user
    )

    interview_score = 0

    if interviews.exists():

        interview_score = int(
            sum(i.score for i in interviews) /
            interviews.count()
        )

    context = {

        "ats_score": latest_resume.ats_score if latest_resume else 0,

        "resume_score": latest_resume.resume_score if latest_resume else 0,

        "job_match": latest_resume.job_match_percentage if latest_resume else 0,

        "interview_score": interview_score,

    }

    return render(
        request,
        "analytics.html",
        context
    )