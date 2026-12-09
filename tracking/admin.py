from django.contrib import admin

from .models import GPSLocation


@admin.register(GPSLocation)
class GPSLocationAdmin(admin.ModelAdmin):
    list_display = (
        "device_id",
        "latitude",
        "longitude",
        "timestamp",
        "speed",
        "accuracy",
        "received_at",
    )
    list_filter = ("device_id",)
    search_fields = ("device_id",)