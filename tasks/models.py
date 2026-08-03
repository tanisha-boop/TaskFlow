from django.db import models
from django.contrib.auth.models import User
from categories.models import Category


class Task(models.Model):

    PRIORITY = [
        ("High", "High"),
        ("Medium", "Medium"),
        ("Low", "Low"),
    ]

    STATUS = [
        ("Pending", "Pending"),
        ("In Progress", "In Progress"),
        ("Completed", "Completed"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    workspace = models.ForeignKey(
    "Workspace",
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="tasks"
)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    title = models.CharField(max_length=100)

    description = models.TextField()

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="Pending"
    )

    due_date = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    archived = models.BooleanField(
    default=False
    )

    labels = models.ManyToManyField(
    "Label",
    blank=True,
    related_name="tasks"
)

    def __str__(self):
        return self.title
    
    @property
    def progress(self):

        total = self.checklist_items.count()

        if total == 0:
            return 0

        completed = self.checklist_items.filter(
            completed=True
        ).count()

        return int(
            (completed / total) * 100
        )
    
class TaskComment(models.Model):

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="comments"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):

        return f"{self.user.username} - {self.task.title}"
    

class TaskAttachment(models.Model):

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="attachments"
    )

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    file = models.FileField(
        upload_to="attachments/"
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.file.name
    
class ChecklistItem(models.Model):

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="checklist_items"
    )

    title = models.CharField(
        max_length=200
    )

    completed = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ["id"]

    def __str__(self):

        return self.title

class TaskReminder(models.Model):

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="reminders"
    )

    reminder_datetime = models.DateTimeField()

    message = models.CharField(
        max_length=255,
        blank=True
    )

    sent = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ["reminder_datetime"]

    def __str__(self):

        return f"{self.task.title} - {self.reminder_datetime}"
    
class TaskHistory(models.Model):

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="history"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    action = models.CharField(
        max_length=120
    )

    description = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ["-created_at"]

    def __str__(self):

        return f"{self.task.title} - {self.action}"
    
class Workspace(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="workspaces"
    )

    name = models.CharField(
        max_length=100
    )

    description = models.TextField(
        blank=True
    )

    color = models.CharField(
        max_length=7,
        default="#4F46E5"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["name"]

        unique_together = ["user", "name"]

    def __str__(self):

        return self.name
    
class Team(models.Model):

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="owned_teams"
    )

    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name="teams",
        null=True,
        blank=True
    )

    name = models.CharField(
        max_length=100
    )

    description = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["name"]

        unique_together = ["owner", "name"]

    def __str__(self):

        return self.name
    
class TeamMember(models.Model):

    ROLE_CHOICES = [

        ("Owner", "Owner"),

        ("Admin", "Admin"),

        ("Member", "Member"),

    ]

    team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name="members"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="team_memberships"
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="Member"
    )

    joined_at = models.DateTimeField(
        auto_now_add=True
    )

    active = models.BooleanField(
        default=True
    )

    class Meta:

        ordering = ["team", "user"]

        unique_together = ["team", "user"]

    def __str__(self):

        return f"{self.user.username} ({self.role})"
    
class TaskCollaborator(models.Model):

    ROLE_CHOICES = [

        ("Owner", "Owner"),

        ("Editor", "Editor"),

        ("Viewer", "Viewer"),

    ]

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="collaborators"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="task_collaborations"
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="Editor"
    )

    assigned_at = models.DateTimeField(
        auto_now_add=True
    )

    active = models.BooleanField(
        default=True
    )

    class Meta:

        ordering = ["task", "user"]

        unique_together = ["task", "user"]

    def __str__(self):

        return f"{self.task.title} - {self.user.username}"
    
class TaskDependency(models.Model):

    predecessor = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="dependent_tasks"
    )

    successor = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="prerequisite_tasks"
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ["predecessor", "successor"]

        unique_together = [
            "predecessor",
            "successor"
        ]

    def __str__(self):

        return (
            f"{self.predecessor.title} → "
            f"{self.successor.title}"
        )
    
class RecurringTask(models.Model):

    FREQUENCY_CHOICES = [

        ("Daily", "Daily"),

        ("Weekly", "Weekly"),

        ("Monthly", "Monthly"),

        ("Yearly", "Yearly"),

    ]

    task = models.OneToOneField(
        Task,
        on_delete=models.CASCADE,
        related_name="recurring"
    )

    frequency = models.CharField(
        max_length=20,
        choices=FREQUENCY_CHOICES
    )

    interval = models.PositiveIntegerField(
        default=1
    )

    next_run = models.DateField()

    active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["next_run"]

    def __str__(self):

        return (
            f"{self.task.title} ({self.frequency})"
        )
    
class Label(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="labels"
    )

    name = models.CharField(
        max_length=50
    )

    color = models.CharField(
        max_length=7,
        default="#6366F1"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ["name"]

        unique_together = ["user", "name"]

    def __str__(self):

        return self.name