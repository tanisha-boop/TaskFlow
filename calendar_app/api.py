from django.http import JsonResponse

from tasks.models import Task

def events(request):

    tasks = Task.objects.filter(user=request.user)

    data = []

    for task in tasks:

        data.append({

            'title': task.title,

            'start': str(task.due_date),

            'color':{

            'High':'red',

            'Medium':'orange',

            'Low':'green'

            }[task.priority]

            })

    return JsonResponse(data, safe=False)