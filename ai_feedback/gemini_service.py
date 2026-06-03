from google import genai
from django.conf import settings
import re

client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)


def analyze_answer(question, answer):

    prompt = f"""
You are an expert AI Interview Evaluator.

Question:
{question}

Answer:
{answer}

Evaluate professionally.

Return EXACTLY in this format:

Score: 85

Communication Score: 80

Confidence Score: 78

Technical Score: 82

Hiring Recommendation:
Recommended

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

        print("Gemini Error:", e)

        return """
Score: 80

Communication Score: 75

Confidence Score: 70

Technical Score: 72

Hiring Recommendation:
Consider

Strengths:
- Good communication
- Clear response

Weaknesses:
- Needs more technical depth
- Could provide more examples

Suggestions:
- Practice mock interviews
- Improve confidence while answering
"""


def parse_feedback(ai_response):

    score = 0
    communication_score = 0
    confidence_score = 0
    technical_score = 0
    hiring_recommendation = "Pending"

    score_match = re.search(
        r"Score:\s*(\d+)",
        ai_response
    )

    if score_match:
        score = int(score_match.group(1))

    communication_match = re.search(
        r"Communication Score:\s*(\d+)",
        ai_response
    )

    if communication_match:
        communication_score = int(
            communication_match.group(1)
        )

    confidence_match = re.search(
        r"Confidence Score:\s*(\d+)",
        ai_response
    )

    if confidence_match:
        confidence_score = int(
            confidence_match.group(1)
        )

    technical_match = re.search(
        r"Technical Score:\s*(\d+)",
        ai_response
    )

    if technical_match:
        technical_score = int(
            technical_match.group(1)
        )

    recommendation_match = re.search(
        r"Hiring Recommendation:\s*(.+)",
        ai_response
    )

    if recommendation_match:
        hiring_recommendation = (
            recommendation_match.group(1).strip()
        )

    strengths = ""
    weaknesses = ""
    suggestions = ""

    try:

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

        print("Parse Error:", e)

    return {

        "score": score,

        "communication_score":
        communication_score,

        "confidence_score":
        confidence_score,

        "technical_score":
        technical_score,

        "word_count":
        0,

        "duration":
        0,

        "hiring_recommendation":
        hiring_recommendation,

        "strengths":
        strengths,

        "weaknesses":
        weaknesses,

        "suggestions":
        suggestions

    }


def generate_next_question(
    previous_question,
    previous_answer,
    interview_type
):

    prompt = f"""
You are an expert AI interviewer.

Interview Type:
{interview_type}

Previous Question:
{previous_question}

Candidate Answer:
{previous_answer}

Based on the candidate's answer, generate ONE professional follow-up interview question.

Rules:
- Ask only one question.
- Keep it concise.
- Relevant to the candidate's previous answer.
- Do not add numbering.
- Do not add explanation.
- Return only the question.
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        next_question = response.text.strip()

        print("\n========== AI QUESTION ==========")
        print(next_question)
        print("=================================\n")

        return next_question

    except Exception as e:

        print("\n========== ERROR ==========")
        print("Question Generation Error:")
        print(str(e))
        print("===========================\n")

        import random

        HR_FALLBACKS = [
            "What motivates you to perform well at work?",
            "Tell me about a challenge you recently faced.",
            "How do you handle workplace pressure?",
            "Describe a situation where you showed leadership.",
            "What are your greatest strengths?",
            "Where do you see yourself in five years?",
            "How do you manage conflicts in a team?",
            "Tell me about a major achievement in your career."
        ]

        TECH_FALLBACKS = [
            "Explain a project you recently completed.",
            "What is object oriented programming?",
            "What is the difference between list and tuple?",
            "Explain database indexing.",
            "How would you optimize slow code?",
            "What is API integration?",
            "Explain REST API concepts.",
            "What is the difference between SQL and NoSQL databases?"
        ]

        if interview_type == "HR":
            fallback_question = random.choice(HR_FALLBACKS)
        else:
            fallback_question = random.choice(TECH_FALLBACKS)

        print("\n========== FALLBACK QUESTION ==========")
        print(fallback_question)
        print("=======================================\n")

        return fallback_question