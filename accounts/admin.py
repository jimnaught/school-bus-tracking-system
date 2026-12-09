from django.contrib import admin
from .models import UserProfile, Parent, Learner


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "role",
        "phone",
        "created_at",
    )


@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "address",
    )


@admin.register(Learner)
class LearnerAdmin(admin.ModelAdmin):
    list_display = (
        "admission_number",
        "first_name",
        "last_name",
        "grade",
        "parent",
    )

    search_fields = (
        "admission_number",
        "first_name",
        "last_name",
    )