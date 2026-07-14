from django.db import models
from django.contrib.auth.models import User


class Tag(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    name = models.CharField(
        max_length=40
    )

    color = models.CharField(
        max_length=7,
        default="#4F46E5"
    )

    def __str__(self):
        return self.name