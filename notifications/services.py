from .models import Notification
from django.urls import reverse


def create_notification(
    recipient,
    title,
    message,
    sender=None,
    notification_type="System",
    link=""
):

    return Notification.objects.create(
        recipient=recipient,
        sender=sender,
        title=title,
        message=message,
        notification_type=notification_type,
        link=link,
    )