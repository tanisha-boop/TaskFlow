from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Activity


@login_required
def history(request):

    activities = Activity.objects.filter(
        user=request.user
    )

    return render(
        request,
        "activity/history.html",
        {
            "activities": activities
        }
    )