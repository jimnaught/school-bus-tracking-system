from django.db import models
from accounts.models import Learner
from django.contrib.auth.models import User


class Driver(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="driver"
    )

    licence_number = models.CharField(
        max_length=50,
        unique=True
    )

    status = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class Bus(models.Model):
    STATUS_CHOICES = [
        ("ACTIVE", "Active"),
        ("INACTIVE", "Inactive"),
        ("MAINTENANCE", "Maintenance"),
    ]

    registration_number = models.CharField(
        max_length=30,
        unique=True
    )

    model = models.CharField(
        max_length=100,
        blank=True
    )

    year = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    capacity = models.PositiveIntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="ACTIVE"
    )

    tracking_device_id = models.CharField(
        max_length=100,
        unique=True,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.registration_number

class Route(models.Model):
    name = models.CharField(
        max_length=100
    )

    description = models.TextField(
        blank=True
    )

    schedule = models.CharField(
        max_length=100,
        blank=True
    )

    def __str__(self):
        return self.name


class PickupPoint(models.Model):
    route = models.ForeignKey(
        Route,
        on_delete=models.CASCADE,
        related_name="pickup_points"
    )

    name = models.CharField(
        max_length=150
    )

    latitude = models.FloatField(
        null=True,
        blank=True
    )

    longitude = models.FloatField(
        null=True,
        blank=True
    )

    order = models.PositiveIntegerField(
        default=1
    )

    def __str__(self):
        return self.name


class SchoolGrade(models.Model):
    GRADE_CHOICES = [
        ("FORM1", "Form 1"),
        ("FORM2", "Form 2"),
        ("FORM3", "Form 3"),
        ("FORM4", "Form 4"),
        ("FORM5", "Form 5"),
        ("FORM6", "Form 6"),
    ]

    name = models.CharField(
        max_length=20,
        choices=GRADE_CHOICES,
        unique=True
    )

    def __str__(self):
        return self.get_name_display()


class Assignment(models.Model):

    # Leave learner optional.
    # When learner is empty, this is a grade-based assignment.
    # When learner is provided, it is an individual assignment/override.
    learner = models.ForeignKey(
        Learner,
        on_delete=models.CASCADE,
        related_name="assignments",
        null=True,
        blank=True
    )

    bus = models.ForeignKey(
        Bus,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    driver = models.ForeignKey(
        Driver,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    route = models.ForeignKey(
        Route,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    # One assignment can cover multiple grades.
    grades = models.ManyToManyField(
        SchoolGrade,
        blank=True,
        related_name="assignments"
    )

    date_assigned = models.DateField(
        auto_now_add=True
    )

    active = models.BooleanField(
        default=True
    )

    def __str__(self):
        if self.learner:
            return (
                f"Individual - {self.learner} - "
                f"{self.bus.registration_number} - "
                f"{self.route.name}"
            )

        return (
            f"Grade Group - "
            f"{self.bus.registration_number} - "
            f"{self.route.name}"
        )


class Trip(models.Model):
    STATUS_CHOICES = [
        ("SCHEDULED", "Scheduled"),
        ("ACTIVE", "Active"),
        ("COMPLETED", "Completed"),
        ("DELAYED", "Delayed"),
        ("CANCELLED", "Cancelled"),
    ]

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name="trips"
    )

    start_time = models.DateTimeField(
        null=True,
        blank=True
    )

    end_time = models.DateTimeField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="SCHEDULED"
    )

    distance_km = models.FloatField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Trip #{self.id} - {self.assignment.bus}"


class TransportActivity(models.Model):
    trip = models.ForeignKey(
        Trip,
        on_delete=models.CASCADE,
        related_name="activities"
    )

    activity_type = models.CharField(
        max_length=100
    )

    description = models.TextField()

    timestamp = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.activity_type} - Trip #{self.trip.id}"