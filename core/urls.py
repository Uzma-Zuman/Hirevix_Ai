from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    path(
        'admin/',
        admin.site.urls
    ),

    path(
        '',
        include('accounts.urls')
    ),

    path(
        'dashboard/',
        include('dashboard.urls')
    ),

    path(
        'interviews/',
        include('interviews.urls')
    ),

    path(
        '',
        include('ai_feedback.urls')
    ),

    path(
        'resume/',
        include('resume_analyzer.urls')
    ),

    path(
        'analytics/',
        include('analytics.urls')
    ),
    path(
    "settings/",
    include("settings.urls")
),

]

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )