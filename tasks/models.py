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

    def __str__(self):
        return self.title