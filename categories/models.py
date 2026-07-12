from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="categories"
    )

    name = models.CharField(
        max_length=50
    )

    color = models.CharField(
        max_length=7,
        default="#4F46E5"
    )

    icon = models.CharField(
        max_length=50,
        default="bi-folder-fill"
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