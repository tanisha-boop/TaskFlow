from django import forms
from .models import (
    Task,
    TaskComment,
    TaskAttachment,
    ChecklistItem,
)
from categories.models import Category
from .models import Workspace

class TaskForm(forms.ModelForm):

    class Meta:

        model = Task

        fields = [

            "workspace",

            "category",

            "title",

            "description",

            "priority",

            "due_date",

        ]

        widgets = {

            "workspace": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "category": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Task title"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Task description"
                }
            ),

            "priority": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "due_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

        }

    def __init__(self, *args, **kwargs):

        user = kwargs.pop("user", None)

        super().__init__(*args, **kwargs)

        if user:

            self.fields["category"].queryset = Category.objects.filter(
                user=user
            )

            self.fields["workspace"].queryset = Workspace.objects.filter(
    user=user
)
            
class TaskCommentForm(forms.ModelForm):

    class Meta:

        model = TaskComment

        fields = [

            "message",

        ]

        widgets = {

            "message": forms.Textarea(

                attrs={

                    "class": "form-control",

                    "rows": 3,

                    "placeholder": "Write a comment..."

                }

            )

        }
class TaskAttachmentForm(forms.ModelForm):

    class Meta:

        model = TaskAttachment

        fields = [
            "file",
        ]
class ChecklistItemForm(forms.ModelForm):

    class Meta:

        model = ChecklistItem

        fields = [
            "title",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "New checklist item"
                }
            )

        }