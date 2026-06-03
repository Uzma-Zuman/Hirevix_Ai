from django.urls import path
from . import views

urlpatterns = [

    path(
        'start/',
        views.start_interview,
        name='start_interview'
    ),

    path(
        'create/<str:interview_type>/',
        views.create_interview,
        name='create_interview'
    ),

    path(
        'session/<int:id>/',
        views.interview_session,
        name='interview_session'
    ),
path(
    'feedback/<int:id>/',
    views.feedback_view,
    name='feedback'
),
]