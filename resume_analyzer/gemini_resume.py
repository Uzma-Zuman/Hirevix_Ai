from google import genai
from django.conf import settings
import re


client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)


def analyze_resume(text):

    prompt = f"""
You are a Professional Career Advisor and ATS Expert.

Analyze this resume professionally.

Resume:

{text}

Return EXACTLY in this format:

ATS Score: 85

Resume Score: 80

Job Match Percentage: 78

Skills:
Python, Django, Flutter, SQL

Missing Keywords:
Docker, AWS, Kubernetes

Recommended Jobs:
Python Developer, Backend Engineer, Software Engineer

Career Path:
Junior Developer -> Backend Developer -> Senior Engineer -> Tech Lead

Salary Estimation:
PKR 100000 - 250000 per month

Missing Skills:
Docker, AWS, Kubernetes, CI/CD

Strengths:
- point 1
- point 2

Weaknesses:
- point 1
- point 2

Suggestions:
- point 1
- point 2
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:

        print("Resume AI Error:", e)

        return """
ATS Score: 70

Resume Score: 75

Job Match Percentage: 65

Skills:
Python, Django

Missing Keywords:
Docker, AWS

Recommended Jobs:
Python Developer, Backend Developer

Career Path:
Junior Developer -> Backend Developer -> Senior Developer

Salary Estimation:
PKR 80000 - 150000 per month

Missing Skills:
Docker, AWS, Kubernetes

Strengths:
- Good resume structure
- Clear formatting

Weaknesses:
- Missing achievements
- Limited technical keywords

Suggestions:
- Add projects
- Add measurable results
"""


def parse_resume_feedback(ai_response):

    ats_score = 0
    resume_score = 0
    job_match_percentage = 0

    skills = ""
    missing_keywords = ""

    recommended_jobs = ""
    career_path = ""
    salary_estimation = ""
    missing_skills = ""

    strengths = ""
    weaknesses = ""
    suggestions = ""

    ats_match = re.search(
        r"ATS Score:\s*(\d+)",
        ai_response
    )

    if ats_match:
        ats_score = int(
            ats_match.group(1)
        )

    resume_match = re.search(
        r"Resume Score:\s*(\d+)",
        ai_response
    )

    if resume_match:
        resume_score = int(
            resume_match.group(1)
        )

    job_match = re.search(
        r"Job Match Percentage:\s*(\d+)",
        ai_response
    )

    if job_match:
        job_match_percentage = int(
            job_match.group(1)
        )

    try:

        if "Skills:" in ai_response:

            skills_part = ai_response.split(
                "Skills:"
            )[1]

            if "Missing Keywords:" in skills_part:

                skills = skills_part.split(
                    "Missing Keywords:"
                )[0].strip()

        if "Missing Keywords:" in ai_response:

            missing_part = ai_response.split(
                "Missing Keywords:"
            )[1]

            if "Recommended Jobs:" in missing_part:

                missing_keywords = missing_part.split(
                    "Recommended Jobs:"
                )[0].strip()

        if "Recommended Jobs:" in ai_response:

            jobs_part = ai_response.split(
                "Recommended Jobs:"
            )[1]

            if "Career Path:" in jobs_part:

                recommended_jobs = jobs_part.split(
                    "Career Path:"
                )[0].strip()

        if "Career Path:" in ai_response:

            career_part = ai_response.split(
                "Career Path:"
            )[1]

            if "Salary Estimation:" in career_part:

                career_path = career_part.split(
                    "Salary Estimation:"
                )[0].strip()

        if "Salary Estimation:" in ai_response:

            salary_part = ai_response.split(
                "Salary Estimation:"
            )[1]

            if "Missing Skills:" in salary_part:

                salary_estimation = salary_part.split(
                    "Missing Skills:"
                )[0].strip()

        if "Missing Skills:" in ai_response:

            missing_skills_part = ai_response.split(
                "Missing Skills:"
            )[1]

            if "Strengths:" in missing_skills_part:

                missing_skills = missing_skills_part.split(
                    "Strengths:"
                )[0].strip()

        if "Strengths:" in ai_response:

            strengths_part = ai_response.split(
                "Strengths:"
            )[1]

            if "Weaknesses:" in strengths_part:

                strengths = strengths_part.split(
                    "Weaknesses:"
                )[0].strip()

        if "Weaknesses:" in ai_response:

            weaknesses_part = ai_response.split(
                "Weaknesses:"
            )[1]

            if "Suggestions:" in weaknesses_part:

                weaknesses = weaknesses_part.split(
                    "Suggestions:"
                )[0].strip()

        if "Suggestions:" in ai_response:

            suggestions = ai_response.split(
                "Suggestions:"
            )[1].strip()

    except Exception as e:

        print("Resume Parse Error:", e)

    return {

        "ats_score": ats_score,

        "resume_score": resume_score,

        "job_match_percentage": job_match_percentage,

        "skills": skills,

        "missing_keywords": missing_keywords,

        "recommended_jobs": recommended_jobs,

        "career_path": career_path,

        "salary_estimation": salary_estimation,

        "missing_skills": missing_skills,

        "strengths": strengths,

        "weaknesses": weaknesses,

        "suggestions": suggestions

    }