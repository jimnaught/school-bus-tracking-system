from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import Trip
from accounts.decorators import role_required
from notifications.services import create_trip_notification


def driver_only(request):
    """
    Allow access only to users whose profile role is DRIVER.
    """

    if not request.user.is_authenticated:
        return False

    if not hasattr(request.user, "profile"):
        return False

    return request.user.profile.role == "DRIVER"


@role_required("DRIVER")
def driver_dashboard(request):


    trips = (
        Trip.objects
        .filter(
            assignment__driver__user=request.user
        )
        .select_related(
            "assignment",
            "assignment__bus",
            "assignment__route",
            "assignment__learner",
        )
        .prefetch_related(
            "assignment__grades"
        )
        .order_by(
            "-created_at"
        )
    )

    active_trip = trips.filter(
        status="ACTIVE"
    ).first()

    return render(
        request,
        "transport/driver/dashboard.html",
        {
            "trips": trips,
            "active_trip": active_trip,
        }
    )


@role_required("DRIVER")
@require_POST
def driver_start_trip(request, trip_id):

    trip = get_object_or_404(
        Trip.objects.select_related(
            "assignment",
            "assignment__driver__user",
            "assignment__bus",
            "assignment__route",
        ),
        id=trip_id,
        assignment__driver__user=request.user,
    )

    if trip.status != "SCHEDULED":

        messages.warning(
            request,
            "Only scheduled trips can be started."
        )

        return redirect(
            "transport:driver_dashboard"
        )

    existing_active_trip = Trip.objects.filter(
        assignment__driver__user=request.user,
        status="ACTIVE"
    ).exclude(
        pk=trip.pk
    ).exists()

    if existing_active_trip:

        messages.warning(
            request,
            "You already have an active trip. "
            "Complete it before starting another trip."
        )

        return redirect(
            "transport:driver_dashboard"
        )

    trip.status = "ACTIVE"
    trip.start_time = timezone.now()

    trip.save(
        update_fields=[
            "status",
            "start_time",
        ]
    )

    # -------------------------------------------------
    # SEND DEPARTURE NOTIFICATION
    # -------------------------------------------------

    bus_number = trip.assignment.bus.registration_number
    route_name = trip.assignment.route.name

    message = (
        f"Bus {bus_number} has departed on the "
        f"{route_name} route."
    )

    create_trip_notification(
        trip=trip,
        notification_type="DEPARTURE",
        message=message
    )

    messages.success(
        request,
        "Trip started successfully. "
        "Departure notifications have been sent."
    )

    return redirect(
        "transport:driver_dashboard"
    )


@role_required("DRIVER")
@require_POST
def driver_complete_trip(request, trip_id):

    trip = get_object_or_404(
        Trip.objects.select_related(
            "assignment",
            "assignment__driver__user",
            "assignment__bus",
            "assignment__route",
        ),
        id=trip_id,
        assignment__driver__user=request.user,
    )

    if trip.status != "ACTIVE":

        messages.warning(
            request,
            "Only active trips can be completed."
        )

        return redirect(
            "transport:driver_dashboard"
        )

    trip.status = "COMPLETED"
    trip.end_time = timezone.now()

    trip.save(
        update_fields=[
            "status",
            "end_time",
        ]
    )

    # -------------------------------------------------
    # SEND ARRIVAL NOTIFICATION
    # -------------------------------------------------

    bus_number = trip.assignment.bus.registration_number
    route_name = trip.assignment.route.name

    message = (
        f"Bus {bus_number} has completed its trip "
        f"on the {route_name} route."
    )

    create_trip_notification(
        trip=trip,
        notification_type="ARRIVAL",
        message=message
    )

    messages.success(
        request,
        "Trip completed successfully. "
        "Arrival notifications have been sent."
    )

    return redirect(
        "transport:driver_dashboard"
    )