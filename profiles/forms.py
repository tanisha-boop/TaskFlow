from django import forms
from .models import Profile


class ProfileForm(forms.ModelForm):

    class Meta:

        model = Profile

        fields = [

            "avatar",

            "bio",

            "phone",

            "location",

            "website"

        ]

        widgets = {

            "bio": forms.Textarea(
                attrs={
                    "rows":4,
                    "class":"form-control"
                }
            ),

            "phone": forms.TextInput(
                attrs={
                    "class":"form-control"
                }
            ),

            "location": forms.TextInput(
                attrs={
                    "class":"form-control"
                }
            ),

            "website": forms.URLInput(
                attrs={
                    "class":"form-control"
                }
            ),

        }