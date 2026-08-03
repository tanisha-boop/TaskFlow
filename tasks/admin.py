from django.contrib import admin

from .models import (
    Task,
    TaskComment,
    TaskAttachment,
    ChecklistItem,
    TaskReminder,
    TaskHistory,
    Workspace,
    Team,
    TeamMember,
    TaskCollaborator,
    TaskDependency,
    RecurringTask,
    Label,
)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "workspace",
        "category",
        "priority",
        "status",
        "due_date",
        "created_at",
    )

    list_filter = (
        "status",
        "priority",
        "workspace",
        "category",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = (
        "-created_at",
    )

    list_per_page = 25
admin.site.register(TaskComment)
admin.site.register(TaskAttachment)
admin.site.register(ChecklistItem)
admin.site.register(TaskReminder)
admin.site.register(TaskHistory)
admin.site.register(Workspace)
admin.site.register(Team)
admin.site.register(TeamMember)
admin.site.register(TaskCollaborator)
admin.site.register(TaskDependency)
admin.site.register(RecurringTask)
admin.site.register(Label)