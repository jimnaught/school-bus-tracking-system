from django.db import models

from transport.models import Trip, Bus


class GPSLocation(models.Model):

    trip = models.ForeignKey(
        Trip,
        on_delete=models.SET_NULL,
        related_name="gps_locations",
        null=True,
        blank=True
    )

    bus = models.ForeignKey(
        Bus,
        on_delete=models.SET_NULL,
        related_name="gps_locations",
        null=True,
        blank=True
    )

    device_id = models.CharField(
        max_length=100
    )

    latitude = models.FloatField()

    longitude = models.FloatField()

    timestamp = models.DateTimeField()

    speed = models.FloatField(
        null=True,
        blank=True
    )

    accuracy = models.FloatField(
        null=True,
        blank=True
    )

    received_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-timestamp"]

    def __str__(self):
        return (
            f"{self.device_id} - "
            f"{self.latitude}, {self.longitude}"
        )