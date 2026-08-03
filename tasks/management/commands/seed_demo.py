from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from faker import Faker
from datetime import timedelta
import random
from django.core.files import File
from notifications.models import Notification
from notifications.services import create_notification
from tasks.models import (
    Task,
    Workspace,
    Label,
    TaskComment,
    TaskAttachment,
    ChecklistItem,
    TaskReminder,
    TaskHistory,
    Team,
    TeamMember,
    TaskCollaborator,
    TaskDependency,
    RecurringTask,
)

from categories.models import Category

fake = Faker()


class Command(BaseCommand):

    help = "Generate demo data"

    def add_arguments(self, parser):

     parser.add_argument(
        "--reset",
        action="store_true",
        help="Delete existing demo data before creating new data",
    )

    def handle(self, *args, **kwargs):

        user = User.objects.get(username="tanishajalaf")

        if kwargs["reset"]:

            self.stdout.write(
                self.style.WARNING(
                    "Removing existing demo data..."
                )
            )
            Notification.objects.all().delete()

            TaskReminder.objects.all().delete()

            TaskHistory.objects.all().delete()

            ChecklistItem.objects.all().delete()

            TaskComment.objects.all().delete()

            TaskAttachment.objects.all().delete()

            TaskCollaborator.objects.all().delete()

            TaskDependency.objects.all().delete()

            RecurringTask.objects.all().delete()

            TeamMember.objects.all().delete()

            Team.objects.all().delete()

            Task.objects.all().delete()

            Workspace.objects.all().delete()

            Label.objects.all().delete()

        self.stdout.write(
            self.style.SUCCESS(
                f"Generating demo data for {user.username}"
            )
        )

        # -----------------------------
        # Demo Users
        # -----------------------------

        demo_users = [user]

        for i in range(1, 6):

            username = f"demo{i}"

            demo_user, created = User.objects.get_or_create(

                username=username,

                defaults={
                    "email": f"{username}@taskflow.com"
                }
            )

            if created:

                demo_user.set_password("password123")

                demo_user.save()

            demo_users.append(demo_user)

        self.stdout.write("✓ Demo users created")

        # -----------------------------
        # Workspaces
        # -----------------------------

        workspace_names = [
            "Academic",
            "Personal",
            "Internship",
            "Research",
            "Capstone"
        ]

        workspaces = []

        for name in workspace_names:

            workspace, created = Workspace.objects.get_or_create(
                user=user,
                name=name,
                defaults={
                    "description": fake.sentence(),
                    "color": fake.hex_color()
                }
            )

            workspaces.append(workspace)

        self.stdout.write("✓ Workspaces created")

        # -----------------------------
        # Teams
        # -----------------------------

        team_names = [

            "Frontend Team",

            "Backend Team",

            "QA Team",

            "Design Team",

            "Research Team",

        ]

        teams = []

        for name in team_names:

            team = Team.objects.create(

                owner=user,

                workspace=random.choice(workspaces),

                name=name,

                description=fake.sentence()

            )

            teams.append(team)

        self.stdout.write("✓ Teams created")

        # -----------------------------
        # -----------------------------
        # Team Members
        # -----------------------------

        for team in teams:

            TeamMember.objects.get_or_create(

                team=team,

                user=user,

                defaults={

                    "role": "Owner"

                }

            )

            for member in random.sample(

                demo_users[1:],

                random.randint(2, 5)

            ):

                TeamMember.objects.get_or_create(

                    team=team,

                    user=member,

                    defaults={

                        "role": random.choice(

                            [

                                "Admin",

                                "Member"

                            ]

                        )

                    }

                )

        self.stdout.write("✓ Team members created")

        # -----------------------------
        # Labels
        # -----------------------------

        label_names = [
            "Bug",
            "Feature",
            "Urgent",
            "Documentation",
            "Testing",
            "Research",
            "Frontend",
            "Backend",
            "Database",
            "API",
            "Meeting",
            "Design",
        ]

        labels = []

        for name in label_names:

            label, created = Label.objects.get_or_create(
                user=user,
                name=name,
                defaults={
                    "color": fake.hex_color()
                }
            )

            labels.append(label)

        self.stdout.write("✓ Labels created")

        # -----------------------------
        # Categories
        # -----------------------------

        categories = list(Category.objects.all())

        if not categories:

            self.stdout.write(
                self.style.ERROR(
                    "No categories found."
                )
            )

            return

        # -----------------------------
        # Tasks
        # -----------------------------

        priorities = [
            "High",
            "Medium",
            "Low"
        ]

        statuses = [
            "Pending",
            "Completed",
            "In Progress"
        ]

        for i in range(50):

            task = Task.objects.create(

                user=user,

                workspace=random.choice(workspaces),

                category=random.choice(categories),

                title=fake.sentence(nb_words=4),

                description=fake.paragraph(),

                priority=random.choice(priorities),

                status=random.choice(statuses),

                due_date=timezone.now().date() +
                timedelta(days=random.randint(1,60))

            )

            random_labels = random.sample(
                labels,
                random.randint(1,3)
            )

            task.labels.set(random_labels)

        self.stdout.write(
            self.style.SUCCESS(
                "✓ 50 Tasks created"
            )
        )

        # -----------------------------
        # Comments
        # -----------------------------

        for task in Task.objects.filter(user=user):

            for _ in range(random.randint(1, 4)):

                TaskComment.objects.create(

                    task=task,

                    user=user,

                    message=fake.sentence()

                )

        self.stdout.write("✓ Comments created")


        # -----------------------------
        # Checklist
        # -----------------------------

        for task in Task.objects.filter(user=user):

            for i in range(random.randint(2, 6)):

                ChecklistItem.objects.create(

                    task=task,

                    title=fake.sentence(nb_words=3),

                    completed=random.choice([True, False])

                )

        self.stdout.write("✓ Checklist created")


        # -----------------------------
        # History
        # -----------------------------

        actions = [

            "Created",

            "Edited",

            "Completed",

            "Reopened",

            "Priority Changed",

        ]

        for task in Task.objects.filter(user=user):

            for _ in range(random.randint(2,5)):

                TaskHistory.objects.create(

                    task=task,

                    user=user,

                    action=random.choice(actions),

                    description=fake.sentence()

                )

        self.stdout.write("✓ History created")


        # -----------------------------
        # Reminders
        # -----------------------------

        for task in Task.objects.filter(user=user):

            if random.random() > 0.35:

                TaskReminder.objects.create(

                    task=task,

                    reminder_datetime=timezone.now() +

                    timedelta(days=random.randint(1,20)),

                    message=fake.sentence()

                )

        self.stdout.write("✓ Reminders created")

        # -----------------------------
        # Task Collaborators
        # -----------------------------

        for task in Task.objects.filter(user=user):

            collaborators = random.sample(

                demo_users,

                random.randint(1, min(3, len(demo_users)))

            )

            for collaborator in collaborators:

                TaskCollaborator.objects.get_or_create(

                    task=task,

                    user=collaborator,

                    defaults={

                        "role": random.choice(

                            [

                                "Owner",

                                "Editor",

                                "Viewer",

                            ]

                        ),

                        "active": True,

                    }

                )

        self.stdout.write("✓ Task collaborators created")

        # -----------------------------
        # Task Dependencies
        # -----------------------------

        tasks = list(

            Task.objects.filter(user=user)

        )

        if len(tasks) > 10:

            created = 0

            attempts = 0

            while created < 30 and attempts < 200:

                predecessor = random.choice(tasks)

                successor = random.choice(tasks)

                attempts += 1

                if predecessor == successor:

                    continue

                dependency, was_created = TaskDependency.objects.get_or_create(

                    predecessor=predecessor,

                    successor=successor,

                    defaults={

                        "created_by": user

                    }

                )

                if was_created:

                    created += 1

        self.stdout.write("✓ Task dependencies created")

        # -----------------------------
        # Recurring Tasks
        # -----------------------------

        eligible_tasks = list(

            Task.objects.filter(

                user=user

            )

        )

        random.shuffle(eligible_tasks)

        created = 0

        for task in eligible_tasks:

            if created >= 15:

                break

            RecurringTask.objects.get_or_create(

                task=task,

                defaults={

                    "frequency": random.choice(

                        [

                            "Daily",

                            "Weekly",

                            "Monthly",

                            "Yearly",

                        ]

                    ),

                    "interval": random.randint(1,3),

                    "next_run": timezone.now().date() +

                    timedelta(days=random.randint(1,30)),

                    "active": random.choice(

                        [

                            True,

                            True,

                            True,

                            False

                        ]

                    )

                }

            )

            created += 1

        self.stdout.write("✓ Recurring tasks created")

        # -----------------------------
        # Attachments
        # -----------------------------

        from pathlib import Path

        attachment_folder = Path("media/attachments")

        sample_files = list(
            attachment_folder.glob("*.txt")
        )

        if sample_files:

            for task in Task.objects.filter(user=user):

                if random.random() < 0.60:

                    file_path = random.choice(sample_files)

                    with open(file_path, "rb") as f:

                        TaskAttachment.objects.create(
                            task=task,
                            uploaded_by=user,
                            file=File(
                                f,
                                name=file_path.name
                            )
                        )

            self.stdout.write("✓ Attachments created")

        else:

            self.stdout.write(
                self.style.WARNING(
                    "No sample attachment files found."
                )
            )
        # -----------------------------
        # Notifications
        # -----------------------------

        notification_titles = [

            "Task Assigned",
            "Comment Added",
            "Reminder",
            "Workspace Updated",
            "Team Invitation",
            "Attachment Uploaded",

        ]

        for task in Task.objects.filter(user=user):

            create_notification(

                recipient=user,

                sender=user,

                title=random.choice(notification_titles),

                message=fake.sentence(),

                notification_type="Task",

                link=f"/task/{task.id}/",

            )

        self.stdout.write("✓ Notifications created")
        self.stdout.write(

            self.style.SUCCESS(

                "Demo data finished!"

            )

        )