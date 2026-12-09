from datetime import timedelta

from datetime import timedelta

from django.shortcuts import render
from django.utils import timezone

from accounts.decorators import role_required
from accounts.models import Learner
from notifications.models import Notification
import json

from django.db.models import Count
from django.db.models.functions import TruncDate

from transport.models import (
    Bus,
    Driver,
    Route,
    Trip,
)


@role_required("ADMIN", "MANAGEMENT")
def dashboard(request):
    # ---------------------------------------------------------
    # BASIC COUNTS
    # ---------------------------------------------------------

    total_buses = Bus.objects.count()

    active_buses = Bus.objects.filter(
        status="ACTIVE"
    ).count()

    total_drivers = Driver.objects.count()

    total_learners = Learner.objects.count()

    active_trips = Trip.objects.filter(
        status="ACTIVE"
    ).count()

    delayed_trips = Trip.objects.filter(
        status="DELAYED"
    ).count()

    # ---------------------------------------------------------
    # RECENT NOTIFICATIONS
    # ---------------------------------------------------------

    recent_notifications = Notification.objects.select_related(
        "parent",
        "trip",
        "trip__assignment",
        "trip__assignment__bus",
        "trip__assignment__route",
    ).order_by(
        "-sent_at"
    )[:5]

    # ---------------------------------------------------------
    # WEEKLY TRIP STATISTICS
    # ---------------------------------------------------------

    today = timezone.localdate()

    # Monday of the current week
    monday = today - timedelta(days=today.weekday())

    weekly_trip_labels = []
    weekly_trip_data = []

    for day_number in range(5):
        current_day = monday + timedelta(days=day_number)

        weekly_trip_labels.append(
            current_day.strftime("%a")
        )

        trip_count = Trip.objects.filter(
            start_time__date=current_day
        ).count()

        weekly_trip_data.append(
            trip_count
        )

    # ---------------------------------------------------------
    # CONTEXT
    # ---------------------------------------------------------

    context = {
        "total_buses": total_buses,
        "active_buses": active_buses,
        "total_drivers": total_drivers,
        "total_learners": total_learners,
        "active_trips": active_trips,
        "delayed_trips": delayed_trips,

        "recent_notifications": recent_notifications,

        "weekly_trip_labels": weekly_trip_labels,
        "weekly_trip_data": weekly_trip_data,
    }

    return render(
        request,
        "dashboard/dashboard.html",
        context
    )

@role_required("ADMIN", "MANAGEMENT")
def transport_reports(request):

    trips = Trip.objects.select_related(
        "assignment",
        "assignment__bus",
        "assignment__driver",
        "assignment__route",
    ).order_by("-created_at")

    # =====================================================
    # FILTER VALUES FROM REQUEST
    # =====================================================

    date_from = request.GET.get("date_from", "").strip()
    date_to = request.GET.get("date_to", "").strip()

    bus_id = request.GET.get("bus", "").strip()
    driver_id = request.GET.get("driver", "").strip()
    route_id = request.GET.get("route", "").strip()
    status = request.GET.get("status", "").strip()

    # =====================================================
    # APPLY FILTERS
    # =====================================================

    if date_from:
        trips = trips.filter(
            start_time__date__gte=date_from
        )

    if date_to:
        trips = trips.filter(
            start_time__date__lte=date_to
        )

    if bus_id:
        trips = trips.filter(
            assignment__bus_id=bus_id
        )

    if driver_id:
        trips = trips.filter(
            assignment__driver_id=driver_id
        )

    if route_id:
        trips = trips.filter(
            assignment__route_id=route_id
        )

    if status:
        trips = trips.filter(
            status=status
        )


    # =====================================================
    # CHART 1 - TRIP STATUS DISTRIBUTION
    # =====================================================

    status_labels = [
        "Scheduled",
        "Active",
        "Completed",
        "Delayed",
        "Cancelled",
    ]

    status_values = [
        trips.filter(status="SCHEDULED").count(),
        trips.filter(status="ACTIVE").count(),
        trips.filter(status="COMPLETED").count(),
        trips.filter(status="DELAYED").count(),
        trips.filter(status="CANCELLED").count(),
    ]


    # =====================================================
    # CHART 2 - TRIP ACTIVITY TREND
    # =====================================================

    trend_queryset = (
        trips
        .exclude(start_time__isnull=True)
        .annotate(
            trip_date=TruncDate("start_time")
        )
        .values("trip_date")
        .annotate(
            total=Count("id")
        )
        .order_by("trip_date")
    )

    trend_labels = []
    trend_values = []

    for item in trend_queryset:

        trend_labels.append(
            item["trip_date"].strftime("%d %b")
        )

        trend_values.append(
            item["total"]
        )

    # =====================================================
    # SUMMARY COUNTS
    # =====================================================


    context = {
        "trips": trips,

        "total_trips": trips.count(),

        "completed_trips": trips.filter(
            status="COMPLETED"
        ).count(),

        "active_trips": trips.filter(
            status="ACTIVE"
        ).count(),

        "delayed_trips": trips.filter(
            status="DELAYED"
        ).count(),

        # =================================================
        # FILTER OPTIONS
        # =================================================

        "buses": Bus.objects.all().order_by(
            "registration_number"
        ),

        "drivers": Driver.objects.select_related(
            "user"
        ).order_by(
            "user__first_name",
            "user__last_name"
        ),

        "routes": Route.objects.all().order_by(
            "name"
        ),

        "status_choices": Trip.STATUS_CHOICES,

        # =================================================
        # SELECTED FILTERS
        # =================================================

        "selected_date_from": date_from,
        "selected_date_to": date_to,
        "selected_bus": bus_id,
        "selected_driver": driver_id,
        "selected_route": route_id,
        "selected_status": status,

        "status_chart_labels": json.dumps(status_labels),
        "status_chart_values": json.dumps(status_values),

        "trend_chart_labels": json.dumps(trend_labels),
        "trend_chart_values": json.dumps(trend_values),        
    }

    return render(
        request,
        "reports/transport_reports.html",
        context
    )