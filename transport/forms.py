from django import forms
from .models import Bus, Driver,Route, PickupPoint,SchoolGrade, Assignment,Trip
from django.contrib.auth.models import User
from django import forms
from accounts.models import Learner


class BusForm(forms.ModelForm):

    class Meta:
        model = Bus

        fields = [
            "registration_number",
            "model",
            "year",
            "capacity",
            "status",
        ]

        widgets = {
            "registration_number": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. ABC 1234",
                }
            ),

            "model": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Toyota Coaster",
                }
            ),

            "year": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. 2022",
                }
            ),

            "capacity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. 30",
                    "min": 1,
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }

    def clean_registration_number(self):
        registration_number = (
            self.cleaned_data["registration_number"]
            .strip()
            .upper()
        )

        return registration_number

    def clean_capacity(self):
        capacity = self.cleaned_data["capacity"]

        if capacity <= 0:
            raise forms.ValidationError(
                "Capacity must be greater than zero."
            )

        return capacity








class BusForm(forms.ModelForm):

    class Meta:
        model = Bus

        fields = [
            "registration_number",
            "model",
            "year",
            "capacity",
            "status",
            "tracking_device_id",
        ]

        widgets = {

            "registration_number": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. AAB 1234"
                }
            ),

            "model": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Toyota Coaster"
                }
            ),

            "year": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. 2022"
                }
            ),

            "capacity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "1",
                    "placeholder": "e.g. 30"
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "tracking_device_id": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. bus001"
                }
            ),
        }

        labels = {

            "registration_number": "Registration Number",

            "model": "Bus Model",

            "year": "Year",

            "capacity": "Capacity",

            "status": "Status",

            "tracking_device_id": "GPS Tracking Device ID",
        }

        help_texts = {

            "tracking_device_id":
                "Unique ID used by the GPS tracking application."
        }

class DriverCreateForm(forms.Form):

    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter first name",
            }
        )
    )

    last_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter last name",
            }
        )
    )

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g. driver001",
            }
        )
    )

    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "driver@example.com",
            }
        )
    )

    phone = forms.CharField(
        max_length=20,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g. 0771234567",
            }
        )
    )

    licence_number = forms.CharField(
        max_length=50,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter licence number",
            }
        )
    )

    password = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Minimum 8 characters",
            }
        )
    )

    status = forms.BooleanField(
        required=False,
        initial=True,
        widget=forms.CheckboxInput(
            attrs={
                "class": "form-check-input",
            }
        )
    )

    def clean_username(self):
        username = self.cleaned_data["username"].strip()

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError(
                "This username is already in use."
            )

        return username

    def clean_licence_number(self):
        licence = self.cleaned_data["licence_number"].strip().upper()

        if Driver.objects.filter(
            licence_number=licence
        ).exists():
            raise forms.ValidationError(
                "This licence number is already registered."
            )

        return licence


class DriverUpdateForm(forms.Form):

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

    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(
            attrs={"class": "form-control"}
        )
    )

    phone = forms.CharField(
        max_length=20,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    licence_number = forms.CharField(
        max_length=50,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        )
    )

    password = forms.CharField(
        required=False,
        min_length=8,
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Leave blank to keep current password",
            }
        )
    )

    status = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(
            attrs={
                "class": "form-check-input",
            }
        )
    )





class RouteForm(forms.ModelForm):

    class Meta:
        model = Route
        fields = [
            "name",
            "description",
            "schedule",
        ]

        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Gweru Central Route"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Describe the route"
                }
            ),

            "schedule": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Morning 06:30 - Afternoon 16:00"
                }
            ),
        }

        labels = {
            "name": "Route Name",
            "description": "Description",
            "schedule": "Schedule",
        }


class PickupPointForm(forms.ModelForm):

    class Meta:
        model = PickupPoint

        fields = [
            "name",
            "latitude",
            "longitude",
            "order",
        ]

        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Mkoba 6 Bus Stop"
                }
            ),

            "latitude": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "any",
                    "placeholder": "-19.450000"
                }
            ),

            "longitude": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "any",
                    "placeholder": "29.820000"
                }
            ),

            "order": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "1"
                }
            ),
        }

        labels = {
            "name": "Pickup Point",
            "latitude": "Latitude",
            "longitude": "Longitude",
            "order": "Pickup Order",
        }



class AssignmentForm(forms.ModelForm):

    ASSIGNMENT_TYPE_CHOICES = [
        ("GROUP", "Assign by Grade(s)"),
        ("INDIVIDUAL", "Assign Individual Learner"),
    ]

    assignment_type = forms.ChoiceField(
        choices=ASSIGNMENT_TYPE_CHOICES,
        widget=forms.RadioSelect(
            attrs={
                "class": "assignment-type"
            }
        ),
        initial="GROUP"
    )

    class Meta:
        model = Assignment

        fields = [
            "learner",
            "bus",
            "driver",
            "route",
            "grades",
            "active",
        ]

        widgets = {

            "learner": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "bus": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "driver": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "route": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "grades": forms.CheckboxSelectMultiple(),

            "active": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),
        }

        labels = {
            "learner": "Learner",
            "bus": "Bus",
            "driver": "Driver",
            "route": "Route",
            "grades": "Applicable Grade(s)",
            "active": "Active Assignment",
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        # Active buses only
        self.fields["bus"].queryset = Bus.objects.filter(
            status="ACTIVE"
        ).order_by(
            "registration_number"
        )

        # Active drivers only
        self.fields["driver"].queryset = Driver.objects.filter(
            status=True
        ).order_by(
            "user__first_name",
            "user__last_name"
        )

        # Learners
        self.fields["learner"].queryset = Learner.objects.select_related(
            "parent__user"
        ).order_by(
            "first_name",
            "last_name"
        )

        # Grades
        self.fields["grades"].queryset = SchoolGrade.objects.all().order_by(
            "name"
        )

        # Determine assignment type when editing
        if self.instance.pk:

            if self.instance.learner:
                self.fields["assignment_type"].initial = "INDIVIDUAL"
            else:
                self.fields["assignment_type"].initial = "GROUP"

        else:

            self.fields["assignment_type"].initial = "GROUP"

    def clean(self):

        cleaned_data = super().clean()

        assignment_type = cleaned_data.get(
            "assignment_type"
        )

        learner = cleaned_data.get(
            "learner"
        )

        grades = cleaned_data.get(
            "grades"
        )

        if assignment_type == "GROUP":

            if not grades:
                raise forms.ValidationError(
                    "Select at least one grade for a group assignment."
                )

        elif assignment_type == "INDIVIDUAL":

            if not learner:
                raise forms.ValidationError(
                    "Select a learner for an individual assignment."
                )

        return cleaned_data

    def save(self, commit=True):

        assignment = super().save(commit=False)

        assignment_type = self.cleaned_data.get(
            "assignment_type"
        )

        if assignment_type == "GROUP":

            assignment.learner = None

        else:

            assignment.learner = self.cleaned_data.get(
                "learner"
            )

        if commit:

            assignment.save()

            self.save_m2m()

            if assignment_type == "INDIVIDUAL":

                assignment.grades.clear()

        return assignment



class TripForm(forms.ModelForm):

    class Meta:
        model = Trip

        fields = [
            "assignment",
            "start_time",
            "end_time",
            "distance_km",
        ]

        widgets = {

            "assignment": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "start_time": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

            "end_time": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local"
                }
            ),

            "distance_km": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": "0",
                    "placeholder": "e.g. 12.50"
                }
            ),
        }

        labels = {
            "assignment": "Transport Assignment",
            "start_time": "Start Time",
            "end_time": "End Time",
            "distance_km": "Distance (km)",
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["assignment"].queryset = (
            Assignment.objects
            .filter(active=True)
            .select_related(
                "bus",
                "driver__user",
                "route",
                "learner",
            )
            .prefetch_related("grades")
            .order_by(
                "route__name"
            )
        )

    def clean(self):

        cleaned_data = super().clean()

        start_time = cleaned_data.get("start_time")
        end_time = cleaned_data.get("end_time")

        if start_time and end_time:

            if end_time <= start_time:

                raise forms.ValidationError(
                    "End time must be later than start time."
                )

        return cleaned_data
