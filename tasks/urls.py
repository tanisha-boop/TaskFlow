from django.urls import path
from . import views
from .analytics import chart_data
from .views import analytics

urlpatterns = [

    path('', views.dashboard, name='dashboard'),

    path('create/', views.create_task, name='create_task'),

    path('edit/<int:id>/', views.edit_task, name='edit_task'),

    path('delete/<int:id>/', views.delete_task, name='delete_task'),

    path(
        "analytics/data/",
        chart_data,
        name="chart_data"
    ),

    path(
        "analytics/",
        analytics,
        name="analytics"
    ),
path(
    "toggle/<int:id>/",
    views.toggle_status,
    name="toggle_status",
),
path(
    "kanban/",
    views.kanban_board,
    name="kanban_board"
),
path(
    "kanban/update/",
    views.update_task_status,
    name="update_task_status",
),
path(

    "dashboard/stats/",

    views.dashboard_stats,

    name="dashboard_stats",

),
path(
    "export/",
    views.export_tasks_csv,
    name="export_tasks_csv",
),
path(
    "import/",
    views.import_tasks_csv,
    name="import_tasks_csv",
),
path(

    "archive/<int:id>/",

    views.archive_task,

    name="archive_task",

),

path(
    "archived/",
    views.archived_tasks,
    name="archived_tasks",

),

path(

    "restore/<int:id>/",

    views.restore_task,

    name="restore_task",

),

path(
    "task/<int:id>/",

    views.task_detail,

    name="task_detail",
),

path(
    "workspaces/",
    views.workspace_list,
    name="workspace_list",
),

path(
    "workspaces/<int:id>/",
    views.workspace_detail,
    name="workspace_detail",
),

path(
    "workspaces/create/",
    views.workspace_create,
    name="workspace_create",
),

path(
    "workspaces/edit/<int:id>/",
    views.workspace_edit,
    name="workspace_edit",
),

path(
    "workspaces/delete/<int:id>/",
    views.workspace_delete,
    name="workspace_delete",
),
path(

    "checklist/<int:id>/toggle/",

    views.toggle_checklist,

    name="toggle_checklist",

),
]