from activity.services.logger import log_activity

from django.shortcuts import render, redirect, get_object_or_404

from .models import Task

from .forms import TaskForm

from django.contrib.auth.models import User

from django.contrib.auth.decorators import login_required

from django.db.models import Q

from django.core.paginator import Paginator

from tasks.services.notifications import get_notifications

from datetime import date, timedelta

from django.http import JsonResponse
import csv
from django.http import HttpResponse
# Dashboard
@login_required
def dashboard(request):

    search = request.GET.get('search', '')
    status = request.GET.get('status', '')
    priority = request.GET.get("priority", "")
    sort = request.GET.get("sort", "-created_at")
    tasks = Task.objects.filter(user=request.user,archived=False)
    if search:
        tasks = tasks.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )

    if status:
        tasks = tasks.filter(status=status)
    if priority:
        tasks = tasks.filter(priority=priority)

    # Due date status
    today = date.today()
    tomorrow = today + timedelta(days=1)

    for task in tasks:

        if task.due_date < today:
            task.due_status = "Overdue"

        elif task.due_date == today:
            task.due_status = "Today"

        elif task.due_date == tomorrow:
            task.due_status = "Tomorrow"

        else:
            task.due_status = "Upcoming"

    tasks = tasks.order_by(sort)
    paginator = Paginator(tasks, 8)
    page_number = request.GET.get("page")
    tasks = paginator.get_page(page_number)
    total_tasks = Task.objects.filter(
    user=request.user,
    archived=False
    ).count()

    completed_tasks = Task.objects.filter(
    user=request.user,
    archived=False,
    status="Completed"
    ).count()

    pending_tasks = Task.objects.filter(
    user=request.user,
    archived=False,
    status="Pending"
    ).count()

    in_progress_tasks = Task.objects.filter(
    user=request.user,
    archived=False,
    status="In Progress"
    ).count()

    progress = 0

    if total_tasks > 0:
        progress = int((completed_tasks / total_tasks) * 100)

    context = {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        "in_progress_tasks": in_progress_tasks,
        'progress': progress,
    }

    return render(request, 'dashboard.html', context)

# Create Task
@login_required
def create_task(request):

    if request.method == "POST":

        form = TaskForm(
    request.POST,
    user=request.user
)

        if form.is_valid():

            task = form.save(commit=False)

            # Temporary user
            task.user = request.user

            task.save()

            log_activity(
                request.user,
                f'Created task "{task.title}"'
            )

            return redirect('dashboard')

    else:

        form = TaskForm(
    user=request.user
)

    return render(
        request,
        'task_form.html',
        {
            'form': form
        }
    )
@login_required
def edit_task(request,id):

    task = get_object_or_404(

    Task,

    id=id,

    user=request.user 
    
    )

    if request.method=="POST":

        form = TaskForm(
    request.POST,
    instance=task,
    user=request.user
)

        if form.is_valid():

            form.save()

            log_activity(
                request.user,
                f'Edited task "{task.title}"'
            )

            return redirect('dashboard')

    else:

        form = TaskForm(
    instance=task,
    user=request.user
)

    return render(
        request,
        'task_form.html',
        {
            'form':form
        }
    )
@login_required
def delete_task(request, id):

    task = get_object_or_404(

    Task,

    id=id,

    user=request.user

    )

    task.delete()

    log_activity(
        request.user,
        f'Deleted task "{task.title}"'
    )

    return redirect('dashboard')
@login_required
def analytics(request):

    return render(

        request,

        "tasks/analytics/dashboard.html"

    )
@login_required
def toggle_status(request, id):

    task = get_object_or_404(

        Task,

        id=id,

        user=request.user

    )

    if task.status == "Pending":

        task.status = "Completed"

    else:

        task.status = "Pending"

    task.save()

    return redirect("dashboard")
@login_required
def dashboard_stats(request):

    tasks = Task.objects.filter(
        user=request.user,
        archived=False
    )

    total = tasks.count()

    completed = tasks.filter(
        status="Completed"
    ).count()

    pending = tasks.filter(
        status="Pending"
    ).count()

    progress = 0

    if total > 0:

        progress = int(

            completed / total * 100

        )

    return JsonResponse({

        "total": total,

        "completed": completed,

        "pending": pending,

        "progress": progress

    })

@login_required
def kanban_board(request):

    pending_tasks = Task.objects.filter(
    user=request.user,
    archived=False,
    status="Pending"
    ).order_by("due_date")

    completed_tasks = Task.objects.filter(
    user=request.user,
    archived=False,
    status="Completed"
    ).order_by("-updated_at")

    recent_tasks = Task.objects.filter(
    user=request.user
    ).order_by("-created_at")[:5]

    upcoming_tasks = Task.objects.filter(
    user=request.user,
    status="Pending"
    ).order_by("due_date")[:5]

    context = {
        "pending_tasks": pending_tasks,
        "completed_tasks": completed_tasks,
        "recent_tasks": recent_tasks,
        "upcoming_tasks": upcoming_tasks,
    }

    return render(
        request,
        "tasks/kanban/board.html",
        context
    )
@login_required
def update_task_status(request):

    if request.method == "POST":

        task_id = request.POST.get("task_id")
        status = request.POST.get("status")

        task = get_object_or_404(
            Task,
            id=task_id,
            user=request.user
        )

        task.status = status
        task.save()

        return JsonResponse({
            "success": True
        })

    return JsonResponse({
        "success": False
    })
@login_required
def export_tasks_csv(request):

    response = HttpResponse(
        content_type="text/csv"
    )

    response["Content-Disposition"] = (
        'attachment; filename="tasks.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        "Title",
        "Category",
        "Priority",
        "Status",
        "Due Date"
    ])

    tasks = Task.objects.filter(
    user=request.user,
    archived=False
)

    for task in tasks:

        writer.writerow([

            task.title,

            task.category.name if task.category else "",

            task.priority,

            task.status,

            task.due_date

        ])

    return response
@login_required
def import_tasks_csv(request):

    if request.method == "POST":

        csv_file = request.FILES["csv_file"]

        decoded = csv_file.read().decode("utf-8").splitlines()

        reader = csv.DictReader(decoded)

        for row in reader:

            Task.objects.create(

                user=request.user,

                title=row["Title"],

                description="",

                priority=row["Priority"],

                status=row["Status"],

                due_date=row["Due Date"]

            )

        return redirect("dashboard")

    return render(

        request,

        "tasks/import_csv.html"

    )
@login_required
def archive_task(request, id):

    task = get_object_or_404(

        Task,

        id=id,

        user=request.user

    )

    task.archived = True

    task.save()

    log_activity(
        request.user,
        f'Archived task "{task.title}"'
    )

    return redirect("dashboard")

@login_required
def archived_tasks(request):

    tasks = Task.objects.filter(

        user=request.user,

        archived=True

    )

    return render(

        request,

        "tasks/archive.html",

        {

            "tasks": tasks

        }

    )


@login_required
def restore_task(request, id):

    task = get_object_or_404(

        Task,

        id=id,

        user=request.user

    )

    task.archived = False

    task.save()

    log_activity(

        request.user,

        f'Restored task "{task.title}"'

    )

    return redirect("archived_tasks")

    task = get_object_or_404(

        Task,

        id=id,

        user=request.user

    )

    task.archived = False

    task.save()

    log_activity(

        request.user,

        f'Restored task "{task.title}"'

    )

    return redirect("archived_tasks")


@login_required
def task_detail(request, id):

    task = get_object_or_404(
        Task,
        id=id,
        user=request.user
    )

    return render(
        request,
        "tasks/task_detail.html",
        {
            "task": task
        }
    )