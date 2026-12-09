from django.contrib import admin

from .models import (
    Driver,
    Bus,
    Route,
    PickupPoint,
    Assignment,
    Trip,
    TransportActivity,
)


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "licence_number",
        "status",
    )


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = (
        "registration_number",
        "model",
        "capacity",
        "status",
    )


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "schedule",
    )


@admin.register(PickupPoint)
class PickupPointAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "route",
        "order",
    )


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = (
        "learner",
        "bus",
        "driver",
        "route",
        "active",
    )


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "assignment",
        "status",
        "start_time",
        "end_time",
    )


@admin.register(TransportActivity)
class TransportActivityAdmin(admin.ModelAdmin):
    list_display = (
        "trip",
        "activity_type",
        "timestamp",
    )