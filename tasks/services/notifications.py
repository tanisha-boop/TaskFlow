from datetime import date, timedelta

from tasks.models import Task

def get_due_date_notifications(user):

    notifications = []

    today = date.today()

    tomorrow = today + timedelta(days=1)

    tasks = Task.objects.filter(user=user)

    due_today = tasks.filter(
        due_date=today,
        status="Pending"
    )

    for task in due_today:

        notifications.append({

            "type":"warning",

            "message":f"{task.title} is due today."

        })

    due_tomorrow = tasks.filter(
        due_date=tomorrow,
        status="Pending"
    )

    for task in due_tomorrow:

        notifications.append({

            "type":"info",

            "message":f"{task.title} is due tomorrow."

        })

    overdue = tasks.filter(
        due_date__lt=today,
        status="Pending"
    )

    for task in overdue:

        notifications.append({

            "type":"danger",

            "message":f"{task.title} is overdue."

        })

    return notifications