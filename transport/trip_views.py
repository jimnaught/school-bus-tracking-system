from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.utils import timezone

from .models import Trip
from .forms import TripForm
from accounts.decorators import role_required


# =========================================================
# TRIP LIST
# =========================================================

@role_required("ADMIN")
def trip_list(request):

    trips = (
        Trip.objects
        .select_related(
            "assignment",
            "assignment__bus",
            "assignment__driver__user",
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

    return render(
        request,
        "transport/trips/list.html",
        {
            "trips": trips
        }
    )


# =========================================================
# CREATE TRIP
# =========================================================

@role_required("ADMIN")
def trip_create(request):

    if request.method == "POST":

        form = TripForm(request.POST)

        if form.is_valid():

            trip = form.save(
                commit=False
            )

            trip.status = "SCHEDULED"

            trip.save()

            messages.success(
                request,
                "Trip created successfully."
            )

            return redirect(
                "transport:trip_list"
            )

    else:

        form = TripForm()

    return render(
        request,
        "transport/trips/form.html",
        {
            "form": form,
            "title": "Create Trip"
        }
    )


# =========================================================
# UPDATE TRIP
# =========================================================

@role_required("ADMIN")
def trip_update(request, trip_id):

    trip = get_object_or_404(
        Trip,
        id=trip_id
    )

    # Don't allow editing a completed trip
    if trip.status == "COMPLETED":

        messages.warning(
            request,
            "Completed trips cannot be edited."
        )

        return redirect(
            "transport:trip_list"
        )

    if request.method == "POST":

        form = TripForm(
            request.POST,
            instance=trip
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Trip updated successfully."
            )

            return redirect(
                "transport:trip_list"
            )

    else:

        form = TripForm(
            instance=trip
        )

    return render(
        request,
        "transport/trips/form.html",
        {
            "form": form,
            "title": "Edit Trip"
        }
    )


# =========================================================
# DELETE TRIP
# =========================================================

@role_required("ADMIN")
def trip_delete(request, trip_id):

    trip = get_object_or_404(
        Trip,
        id=trip_id
    )

    if request.method == "POST":

        trip.delete()

        messages.success(
            request,
            "Trip deleted successfully."
        )

        return redirect(
            "transport:trip_list"
        )

    return render(
        request,
        "transport/trips/delete.html",
        {
            "trip": trip
        }
    )


# =========================================================
# START TRIP
# =========================================================

@login_required
@require_POST
def trip_start(request, trip_id):

    trip = get_object_or_404(
        Trip,
        id=trip_id
    )

    if trip.status != "SCHEDULED":

        messages.warning(
            request,
            "Only scheduled trips can be started."
        )

        return redirect(
            "transport:trip_list"
        )

    trip.status = "ACTIVE"
    trip.start_time = timezone.now()
    trip.save(
        update_fields=[
            "status",
            "start_time"
        ]
    )

    messages.success(
        request,
        "Trip started successfully. GPS tracking can now begin."
    )

    return redirect(
        "transport:trip_list"
    )


# =========================================================
# COMPLETE TRIP
# =========================================================

@login_required
@require_POST
def trip_complete(request, trip_id):

    trip = get_object_or_404(
        Trip,
        id=trip_id
    )

    if trip.status != "ACTIVE":

        messages.warning(
            request,
            "Only active trips can be completed."
        )

        return redirect(
            "transport:trip_list"
        )

    trip.status = "COMPLETED"
    trip.end_time = timezone.now()
    trip.save(
        update_fields=[
            "status",
            "end_time"
        ]
    )

    messages.success(
        request,
        "Trip completed successfully."
    )

    return redirect(
        "transport:trip_list"
    )