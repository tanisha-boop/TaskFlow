from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Task

@login_required
def chart_data(request):

    completed = Task.objects.filter(
        user=request.user,
        status="Completed"
    ).count()

    pending = Task.objects.filter(
        user=request.user,
        status="Pending"
    ).count()

    high = Task.objects.filter(
        user=request.user,
        priority="High"
    ).count()

    medium = Task.objects.filter(
        user=request.user,
        priority="Medium"
    ).count()

    low = Task.objects.filter(
        user=request.user,
        priority="Low"
    ).count()

    return JsonResponse({

        "completed": completed,

        "pending": pending,

        "high": high,

        "medium": medium,

        "low": low

    })