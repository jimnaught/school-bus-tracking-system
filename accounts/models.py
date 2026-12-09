from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ("ADMIN", "Administrator"),
        ("DRIVER", "Driver"),
        ("PARENT", "Parent"),
        ("MANAGEMENT", "School Management"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.role}"



class Parent(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="parent"
    )

    address = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class Learner(models.Model):
    parent = models.ForeignKey(
        Parent,
        on_delete=models.CASCADE,
        related_name="learners"
    )

    first_name = models.CharField(
        max_length=100
    )

    last_name = models.CharField(
        max_length=100
    )

    grade = models.CharField(
        max_length=50
    )

    date_of_birth = models.DateField(
        null=True,
        blank=True
    )

    admission_number = models.CharField(
        max_length=50,
        unique=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"