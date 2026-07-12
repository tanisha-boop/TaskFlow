from django import forms
from .models import Category


class CategoryForm(forms.ModelForm):

    class Meta:

        model = Category

        fields = [

            "name",
            "color",
            "icon",

        ]

        widgets = {

            "name": forms.TextInput(attrs={

                "class": "form-control",

                "placeholder": "Category name"

            }),

            "color": forms.TextInput(attrs={

                "type": "color",

                "class": "form-control form-control-color"

            }),

            "icon": forms.Select(

                attrs={

                    "class": "form-select"

                },

                choices=[

                    ("bi-folder-fill", "Folder"),
                    ("bi-book-fill", "Book"),
                    ("bi-briefcase-fill", "Work"),
                    ("bi-house-fill", "Home"),
                    ("bi-mortarboard-fill", "School"),
                    ("bi-heart-fill", "Health"),
                    ("bi-cart-fill", "Shopping"),
                    ("bi-cash-stack", "Finance"),
                    ("bi-laptop-fill", "Programming"),
                    ("bi-controller", "Gaming"),

                ]

            )

        }