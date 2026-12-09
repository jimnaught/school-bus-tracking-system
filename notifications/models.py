from django.db import models

from accounts.models import Parent
from transport.models import Trip


class Notification(models.Model):

    TYPE_CHOICES = [
        ("DEPARTURE", "Departure"),
        ("ARRIVAL", "Arrival"),
        ("DELAY", "Delay"),
        ("INCIDENT", "Incident"),
        ("GENERAL", "General"),
    ]

    trip = models.ForeignKey(
        Trip,
        on_delete=models.CASCADE,
        related_name="notifications",
        null=True,
        blank=True
    )

    parent = models.ForeignKey(
        Parent,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    notification_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES
    )

    message = models.TextField()

    sent_at = models.DateTimeField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        default="SENT"
    )

    is_read = models.BooleanField(
        default=False
    )

    read_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):

        return (
            f"{self.notification_type} - "
            f"{self.parent}"
        )