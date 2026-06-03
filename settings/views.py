from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from accounts.models import UserProfile


@login_required
def settings_page(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        request.user.username = request.POST.get(
            "username"
        )

        request.user.email = request.POST.get(
            "email"
        )

        request.user.save()

        profile.dark_mode = (
            request.POST.get("dark_mode")
            == "on"
        )

        profile.email_notifications = (
            request.POST.get(
                "email_notifications"
            ) == "on"
        )

        profile.interview_notifications = (
            request.POST.get(
                "interview_notifications"
            ) == "on"
        )

        if request.FILES.get(
            "profile_picture"
        ):
            profile.profile_picture = (
                request.FILES.get(
                    "profile_picture"
                )
            )

        profile.save()

        messages.success(
            request,
            "Settings Updated Successfully"
        )

        return redirect(
            "settings"
        )

    context = {
        "profile": profile
    }

    return render(
        request,
        "settings.html",
        context
    )