from django.urls import path

from . import views
from .route_views import (
    route_list,
    route_create,
    route_detail,
    route_update,
    route_delete,
    pickup_point_create,
    pickup_point_update,
    pickup_point_delete,
)
from .assignment_views import (
    assignment_list,
    assignment_create,
    assignment_update,
    assignment_delete,
)

from .trip_views import (
    trip_list,
    trip_create,
    trip_update,
    trip_delete,
    trip_start,
    trip_complete,
)

from .driver_views import (
    driver_dashboard,
    driver_start_trip,
    driver_complete_trip,
)


app_name = "transport"


urlpatterns = [

    # =====================================================
    # BUS MANAGEMENT
    # =====================================================

    path(
        "buses/",
        views.bus_list,
        name="bus_list"
    ),

    path(
        "buses/create/",
        views.bus_create,
        name="bus_create"
    ),

    path(
        "buses/<int:bus_id>/edit/",
        views.bus_update,
        name="bus_update"
    ),

    path(
        "buses/<int:bus_id>/delete/",
        views.bus_delete,
        name="bus_delete"
    ),


    # =====================================================
    # DRIVER MANAGEMENT
    # =====================================================

    path(
        "drivers/",
        views.driver_list,
        name="driver_list"
    ),

    path(
        "drivers/create/",
        views.driver_create,
        name="driver_create"
    ),

    path(
        "drivers/<int:driver_id>/edit/",
        views.driver_update,
        name="driver_update"
    ),

    path(
        "drivers/<int:driver_id>/delete/",
        views.driver_delete,
        name="driver_delete"
    ),


    # =====================================================
    # ROUTE MANAGEMENT
    # =====================================================

    path(
        "routes/",
        route_list,
        name="route_list"
    ),

    path(
        "routes/create/",
        route_create,
        name="route_create"
    ),

    path(
        "routes/<int:route_id>/",
        route_detail,
        name="route_detail"
    ),

    path(
        "routes/<int:route_id>/edit/",
        route_update,
        name="route_update"
    ),

    path(
        "routes/<int:route_id>/delete/",
        route_delete,
        name="route_delete"
    ),


    # =====================================================
    # PICKUP POINTS
    # =====================================================

    path(
        "routes/<int:route_id>/pickup-points/create/",
        pickup_point_create,
        name="pickup_point_create"
    ),

    path(
        "pickup-points/<int:pickup_id>/edit/",
        pickup_point_update,
        name="pickup_point_update"
    ),

    path(
        "pickup-points/<int:pickup_id>/delete/",
        pickup_point_delete,
        name="pickup_point_delete"
    ),
    # =====================================================
    # TRANSPORT ASSIGNMENTS
    # =====================================================

    path(
        "assignments/",
        assignment_list,
        name="assignment_list"
    ),

    path(
        "assignments/create/",
        assignment_create,
        name="assignment_create"
    ),

    path(
        "assignments/<int:assignment_id>/edit/",
        assignment_update,
        name="assignment_update"
    ),

    path(
        "assignments/<int:assignment_id>/delete/",
        assignment_delete,
        name="assignment_delete"
    ),

    # =====================================================
    # TRIP MANAGEMENT
    # =====================================================

    path(
        "trips/",
        trip_list,
        name="trip_list"
    ),

    path(
        "trips/create/",
        trip_create,
        name="trip_create"
    ),

    path(
        "trips/<int:trip_id>/edit/",
        trip_update,
        name="trip_update"
    ),

    path(
        "trips/<int:trip_id>/delete/",
        trip_delete,
        name="trip_delete"
    ),

    path(
        "trips/<int:trip_id>/start/",
        trip_start,
        name="trip_start"
    ),

    path(
        "trips/<int:trip_id>/complete/",
        trip_complete,
        name="trip_complete"
    ),

    # =====================================================
    # DRIVER DASHBOARD
    # =====================================================

    path(
        "driver/dashboard/",
        driver_dashboard,
        name="driver_dashboard"
    ),

    path(
        "driver/trips/<int:trip_id>/start/",
        driver_start_trip,
        name="driver_start_trip"
    ),

    path(
        "driver/trips/<int:trip_id>/complete/",
        driver_complete_trip,
        name="driver_complete_trip"
    ),


]