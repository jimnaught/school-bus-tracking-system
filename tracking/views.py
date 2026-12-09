from datetime import datetime

from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from transport.models import Bus
from .models import GPSLocation
from django.shortcuts import render
from accounts.decorators import role_required
from transport.services import get_learner_transport_assignment


@csrf_exempt
@require_http_methods(["GET", "POST"])
def receive_gps(request):

    # -------------------------------------------------
    # Read incoming values
    # -------------------------------------------------

    data = request.POST if request.method == "POST" else request.GET

    device_id = (
        data.get("deviceid")
        or data.get("device_id")
        or data.get("id")
    )

    latitude = data.get("lat")
    longitude = data.get("lon")

    timestamp = data.get("timestamp")
    speed = data.get("speed")
    accuracy = data.get("accuracy")


    # -------------------------------------------------
    # Check required fields
    # -------------------------------------------------

    if not device_id:
        return JsonResponse(
            {
                "success": False,
                "error": "Device ID is required."
            },
            status=400
        )


    if latitude is None or longitude is None:
        return JsonResponse(
            {
                "success": False,
                "error": "Latitude and longitude are required."
            },
            status=400
        )


    # -------------------------------------------------
    # Convert coordinates
    # -------------------------------------------------

    try:

        latitude = float(latitude)
        longitude = float(longitude)

    except (TypeError, ValueError):

        return JsonResponse(
            {
                "success": False,
                "error": "Latitude and longitude must be numbers."
            },
            status=400
        )


    # -------------------------------------------------
    # Validate coordinate ranges
    # -------------------------------------------------

    if not (-90 <= latitude <= 90):

        return JsonResponse(
            {
                "success": False,
                "error": "Invalid latitude."
            },
            status=400
        )


    if not (-180 <= longitude <= 180):

        return JsonResponse(
            {
                "success": False,
                "error": "Invalid longitude."
            },
            status=400
        )


    # -------------------------------------------------
    # Find the bus using the device ID
    # -------------------------------------------------

    try:

        bus = Bus.objects.get(
            tracking_device_id=device_id
        )

    except Bus.DoesNotExist:

        return JsonResponse(
            {
                "success": False,
                "error": "No bus is registered with this device ID.",
                "device_id": device_id
            },
            status=404
        )


    # -------------------------------------------------
    # Find the bus's active trip
    # -------------------------------------------------

    active_trip = (
        bus.assignments
        .filter(
            active=True,
            trips__status="ACTIVE"
        )
        .order_by(
            "-trips__start_time"
        )
        .first()
    )


    if active_trip:

        trip = active_trip.trips.filter(
            status="ACTIVE"
        ).order_by(
            "-start_time"
        ).first()

    else:

        trip = None


    # -------------------------------------------------
    # Process timestamp
    # -------------------------------------------------

    if timestamp:

        try:

            # Allow Unix timestamp in seconds
            timestamp_value = float(timestamp)

            gps_timestamp = datetime.fromtimestamp(
                timestamp_value,
                tz=timezone.get_current_timezone()
            )

        except (ValueError, TypeError, OverflowError):

            gps_timestamp = timezone.now()

    else:

        gps_timestamp = timezone.now()


    # -------------------------------------------------
    # Process optional values
    # -------------------------------------------------

    try:
        speed = float(speed) if speed else None
    except (ValueError, TypeError):
        speed = None

    try:
        accuracy = float(accuracy) if accuracy else None
    except (ValueError, TypeError):
        accuracy = None


    # -------------------------------------------------
    # Save GPS location
    # -------------------------------------------------

    gps_location = GPSLocation.objects.create(

        trip=trip,

        bus=bus,

        device_id=device_id,

        latitude=latitude,

        longitude=longitude,

        timestamp=gps_timestamp,

        speed=speed,

        accuracy=accuracy,

    )


    # -------------------------------------------------
    # Response
    # -------------------------------------------------

    return JsonResponse(
        {
            "success": True,

            "message": "GPS location received successfully.",

            "location_id": gps_location.id,

            "device_id": device_id,

            "bus_id": bus.id,

            "bus_registration": bus.registration_number,

            "trip_id": trip.id if trip else None,

            "latitude": latitude,

            "longitude": longitude,

            "timestamp": gps_timestamp.isoformat(),

        }
    )




def latest_locations(request):

    if not request.user.is_authenticated:
        return JsonResponse(
            {
                "success": False,
                "error": "Authentication required."
            },
            status=401
        )

    # Only administrators and school management
    # can view the live tracking map for now.
    if request.user.is_superuser:
        allowed = True

    elif hasattr(request.user, "profile") and request.user.profile.role in [
        "ADMIN",
        "MANAGEMENT",
    ]:
        allowed = True

    else:
        allowed = False

    if not allowed:
        return JsonResponse(
            {
                "success": False,
                "error": "Access denied."
            },
            status=403
        )


    # Import here to keep the query focused
    from transport.models import Bus
    from .models import GPSLocation


    buses = Bus.objects.filter(
        tracking_device_id__isnull=False
    ).exclude(
        tracking_device_id=""
    ).order_by(
        "registration_number"
    )


    results = []


    for bus in buses:

        latest = GPSLocation.objects.filter(
            bus=bus
        ).first()

        if not latest:
            continue


        # Determine whether this bus currently has
        # an active trip.
        active_trip = (
            bus.assignments
            .filter(
                active=True,
                trips__status="ACTIVE"
            )
            .order_by(
                "-trips__start_time"
            )
            .first()
        )


        trip = None

        if active_trip:

            trip = active_trip.trips.filter(
                status="ACTIVE"
            ).order_by(
                "-start_time"
            ).first()


        results.append(
            {
                "bus_id": bus.id,

                "registration_number":
                    bus.registration_number,

                "device_id":
                    bus.tracking_device_id,

                "latitude":
                    latest.latitude,

                "longitude":
                    latest.longitude,

                "speed":
                    latest.speed,

                "accuracy":
                    latest.accuracy,

                "timestamp":
                    latest.timestamp.isoformat(),

                "received_at":
                    latest.received_at.isoformat(),

                "trip_id":
                    trip.id if trip else None,

                "trip_status":
                    trip.status if trip else None,

                "route":
                    (
                        trip.assignment.route.name
                        if trip
                        else None
                    ),
            }
        )


    return JsonResponse(
        {
            "success": True,
            "locations": results
        }
    )


@role_required("ADMIN", "MANAGEMENT")
def live_tracking(request):

    return render(
        request,
        "tracking/live_tracking.html"
    )

@role_required("PARENT")
def parent_latest_locations(request):

    parent = request.user.parent

    learners = parent.learners.all().order_by(
        "first_name",
        "last_name"
    )


    locations = []

    processed_buses = set()


    for learner in learners:

        assignment, source = (
            get_learner_transport_assignment(
                learner
            )
        )


        # No usable assignment
        if not assignment:
            continue


        bus = assignment.bus


        # Avoid showing the same bus twice
        if bus.id in processed_buses:
            continue


        processed_buses.add(
            bus.id
        )


        # ---------------------------------------------
        # Latest GPS location
        # ---------------------------------------------

        latest = (
            bus.gps_locations
            .all()
            .first()
        )


        if not latest:
            continue


        # ---------------------------------------------
        # Active trip for THIS assignment
        # ---------------------------------------------

        active_trip = (
            assignment.trips
            .filter(
                status="ACTIVE"
            )
            .order_by(
                "-start_time"
            )
            .first()
        )


        # ---------------------------------------------
        # Learners using this bus
        # ---------------------------------------------

        bus_learners = []

        for parent_learner in learners:

            learner_assignment, learner_source = (
                get_learner_transport_assignment(
                    parent_learner
                )
            )


            if (
                learner_assignment
                and learner_assignment.bus_id == bus.id
            ):

                bus_learners.append(
                    (
                        f"{parent_learner.first_name} "
                        f"{parent_learner.last_name}"
                    )
                )


        locations.append(
            {
                "bus_id":
                    bus.id,

                "registration_number":
                    bus.registration_number,

                "device_id":
                    bus.tracking_device_id,

                "latitude":
                    latest.latitude,

                "longitude":
                    latest.longitude,

                "speed":
                    latest.speed,

                "accuracy":
                    latest.accuracy,

                "timestamp":
                    latest.timestamp.isoformat(),

                "received_at":
                    latest.received_at.isoformat(),

                "trip_id":
                    active_trip.id
                    if active_trip
                    else None,

                "trip_status":
                    active_trip.status
                    if active_trip
                    else None,

                "route":
                    (
                        active_trip.assignment.route.name
                        if active_trip
                        else assignment.route.name
                    ),

                "learners":
                    bus_learners,
            }
        )


    return JsonResponse(
        {
            "success": True,
            "locations": locations,
        }
    )