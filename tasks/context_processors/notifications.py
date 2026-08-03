from notifications.models import Notification


def notifications(request):

    if request.user.is_authenticated:

        return {
            "notifications": Notification.objects.filter(
                recipient=request.user
            ).order_by("-created_at")[:10]
        }

    return {
        "notifications": []
    }