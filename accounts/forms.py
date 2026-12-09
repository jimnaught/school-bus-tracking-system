from django import forms
from django.contrib.auth.models import User

from .models import Parent, UserProfile, Learner


# =========================================================
# PARENT FORMS
# =========================================================

class ParentCreateForm(forms.Form):

    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    last_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(
            attrs={"class": "form-control"}
        )
    )

    phone = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    address = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 3
            }
        )
    )

    password = forms.CharField(
        min_length=6,
        widget=forms.PasswordInput(
            attrs={"class": "form-control"}
        )
    )

    confirm_password = forms.CharField(
        min_length=6,
        widget=forms.PasswordInput(
            attrs={"class": "form-control"}
        )
    )

    def clean_username(self):
        username = self.cleaned_data["username"]

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError(
                "This username is already in use."
            )

        return username

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError(
                    "Passwords do not match."
                )

        return cleaned_data


class ParentUpdateForm(forms.Form):

    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    last_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(
            attrs={"class": "form-control"}
        )
    )

    phone = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    address = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 3
            }
        )
    )

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_username(self):
        username = self.cleaned_data["username"]

        query = User.objects.filter(username=username)

        if self.user:
            query = query.exclude(pk=self.user.pk)

        if query.exists():
            raise forms.ValidationError(
                "This username is already in use."
            )

        return username


# =========================================================
# LEARNER FORMS
# =========================================================

class LearnerCreateForm(forms.ModelForm):

    class Meta:
        model = Learner

        fields = [
            "first_name",
            "last_name",
            "parent",
            "grade",
            "date_of_birth",
            "admission_number",
        ]

        widgets = {

            "first_name": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "last_name": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "parent": forms.Select(
                attrs={"class": "form-select"}
            ),

            "grade": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "date_of_birth": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "admission_number": forms.TextInput(
                attrs={"class": "form-control"}
            ),
        }

        labels = {

            "first_name": "First Name",

            "last_name": "Last Name",

            "parent": "Parent / Guardian",

            "grade": "Grade",

            "date_of_birth": "Date of Birth",

            "admission_number": "Admission Number",
        }


class LearnerUpdateForm(forms.ModelForm):

    class Meta:
        model = Learner

        fields = [
            "first_name",
            "last_name",
            "parent",
            "grade",
            "date_of_birth",
            "admission_number",
        ]

        widgets = {

            "first_name": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "last_name": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "parent": forms.Select(
                attrs={"class": "form-select"}
            ),

            "grade": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "date_of_birth": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "admission_number": forms.TextInput(
                attrs={"class": "form-control"}
            ),
        }

        labels = {

            "first_name": "First Name",

            "last_name": "Last Name",

            "parent": "Parent / Guardian",

            "grade": "Grade",

            "date_of_birth": "Date of Birth",

            "admission_number": "Admission Number",
        }