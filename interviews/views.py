from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Interview, Answer
from .questions import HR_QUESTIONS, TECH_QUESTIONS

from ai_feedback.models import Feedback
from ai_feedback.gemini_service import (
    analyze_answer,
    parse_feedback,
    generate_next_question
)


@login_required
def start_interview(request):

    return render(
        request,
        "start_interview.html"
    )


@login_required
def create_interview(request, interview_type):

    first_question = (
        "Tell me about yourself."
        if interview_type == "HR"
        else
        "Introduce yourself and your technical background."
    )

    interview = Interview.objects.create(
        user=request.user,
        interview_type=interview_type,
        last_question=first_question
    )

    return redirect(
        "interview_session",
        id=interview.id
    )


@login_required
def interview_session(request, id):

    interview = Interview.objects.get(
        id=id,
        user=request.user
    )

    questions = (
        HR_QUESTIONS
        if interview.interview_type == "HR"
        else TECH_QUESTIONS
    )

    current_index = interview.current_question

    # Interview Complete
    if current_index >= len(questions):

        answers = Answer.objects.filter(
            interview=interview
        )

        full_text = ""
        total_words = 0

        for ans in answers:

            full_text += f"""
Question:
{ans.question}

Answer:
{ans.answer}

"""

            total_words += len(
                ans.answer.split()
            )

        ai_response = analyze_answer(
            "Complete Interview Evaluation",
            full_text
        )

        parsed = parse_feedback(
            ai_response
        )

        Feedback.objects.update_or_create(

            interview=interview,

            defaults={

                "score":
                parsed.get("score", 0),

                "communication_score":
                parsed.get(
                    "communication_score",
                    0
                ),

                "confidence_score":
                parsed.get(
                    "confidence_score",
                    0
                ),

                "technical_score":
                parsed.get(
                    "technical_score",
                    0
                ),

                "word_count":
                total_words,

                "duration":
                len(answers) * 60,

                "hiring_recommendation":
                parsed.get(
                    "hiring_recommendation",
                    "Pending"
                ),

                "strengths":
                parsed.get(
                    "strengths",
                    ""
                ),

                "weaknesses":
                parsed.get(
                    "weaknesses",
                    ""
                ),

                "suggestions":
                parsed.get(
                    "suggestions",
                    ""
                )

            }

        )

        interview.score = parsed.get(
            "score",
            0
        )

        interview.communication_score = parsed.get(
            "communication_score",
            0
        )

        interview.completed = True

        interview.save()

        return redirect(
            "feedback",
            id=interview.id
        )

    question = interview.last_question

    # Save Answer
    if request.method == "POST":

        answer_text = request.POST.get(
            "answer"
        )

        if answer_text:

            Answer.objects.create(
                interview=interview,
                question=question,
                answer=answer_text
            )

            next_question = generate_next_question(
                question,
                answer_text,
                interview.interview_type
            )
            print("NEXT QUESTION =", next_question)

            interview.last_question = next_question

            interview.current_question += 1

            interview.save()

        return redirect(
            "interview_session",
            id=interview.id
        )

    progress = int(
        ((current_index + 1)
         / len(questions)) * 100
    )

    context = {

        "interview": interview,

        "question": question,

        "current": current_index + 1,

        "total": len(questions),

        "progress": progress

    }

    return render(
        request,
        "interview_session.html",
        context
    )


@login_required
def feedback_view(request, id):

    interview = Interview.objects.get(
        id=id,
        user=request.user
    )

    feedback = Feedback.objects.filter(
        interview=interview
    ).first()

    return render(
        request,
        "feedback.html",
        {
            "interview": interview,
            "feedback": feedback
        }
    )