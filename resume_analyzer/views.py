from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .jobs_api import get_remote_jobs

from .models import (
    Resume,
    Job
)

from .pdf_utils import extract_text_from_pdf

from .gemini_resume import (
    analyze_resume,
    parse_resume_feedback
)

from .job_matcher import (
    calculate_match
)


@login_required
def upload_resume(request):

    if request.method == "POST":

        resume_file = request.FILES.get(
            "resume"
        )

        if resume_file:

            # Save Resume

            resume = Resume.objects.create(
                user=request.user,
                resume_file=resume_file
            )

            # Extract Resume Text

            extracted_text = extract_text_from_pdf(
                resume.resume_file.path
            )

            resume.extracted_text = (
                extracted_text
            )

            # Gemini Analysis

            ai_response = analyze_resume(
                extracted_text
            )

            parsed = parse_resume_feedback(
                ai_response
            )

            # Scores

            resume.ats_score = parsed.get(
                "ats_score",
                0
            )

            resume.resume_score = parsed.get(
                "resume_score",
                0
            )

            resume.job_match_percentage = parsed.get(
                "job_match_percentage",
                0
            )

            # Skills

            resume.skills = parsed.get(
                "skills",
                ""
            )

            resume.missing_keywords = parsed.get(
                "missing_keywords",
                ""
            )

            # AI Career Insights

            # AI Career Insights

            resume.recommended_jobs = parsed.get(
    "recommended_jobs",
    ""
)

            resume.career_path = parsed.get(
    "career_path",
    ""
)

            resume.salary_estimation = parsed.get(
    "salary_estimation",
    ""
)

            resume.missing_skills = parsed.get(
    "missing_skills",
    ""
)

# Feedback

            resume.strengths = parsed.get(
    "strengths",
    ""
)

            resume.weaknesses = parsed.get(
    "weaknesses",
    ""
)

            resume.suggestions = parsed.get(
    "suggestions",
    ""
)

            resume.save()

            return redirect(
    "resume_result",
    id=resume.id
)
        

    latest_resume = Resume.objects.filter(
    user=request.user
).order_by("-uploaded_at").first()

    return render(
    request,
    "upload_resume.html",
    {
        "resume": latest_resume
    }
)

@login_required
def job_matcher(request):

    latest_resume = Resume.objects.filter(
        user=request.user
    ).order_by("-id").first()

    jobs = get_remote_jobs()

    print("TOTAL JOBS:", len(jobs))

    if jobs:
        print("FIRST JOB:")
        print(jobs[0])

    matched_jobs = []

    if latest_resume:

        user_skills = latest_resume.skills.lower()

        for job in jobs:

            title = job.get("title", "")
            company = job.get("company_name", "")
            description = job.get("description", "")

            score = 0

            for skill in user_skills.split(","):

                if skill.strip().lower() in description.lower():
                    score += 10

            matched_jobs.append({

                "title": title,
                "company": company,
                "description": description[:300],
                "url": job.get("url", "#"),
                "score": score

            })

    matched_jobs.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return render(
        request,
        "job_matcher.html",
        {
            "jobs": matched_jobs[:50]
        }
    )
@login_required
def resume_result(request, id):

    resume = Resume.objects.get(
        id=id,
        user=request.user
    )

    return render(
        request,
        "resume_result.html",
        {
            "resume": resume
        }
    )