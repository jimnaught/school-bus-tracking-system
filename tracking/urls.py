from django.urls import path

from .views import (
    receive_gps,
    latest_locations,
    live_tracking,
    parent_latest_locations,
)


urlpatterns = [

    path(
        "gps/",
        receive_gps,
        name="receive_gps"
    ),

    path(
        "latest/",
        latest_locations,
        name="latest_locations"
    ),
    path(
        "live/",
        live_tracking,
        name="live_tracking"
    ),
    path(
        "parent/latest/",
        parent_latest_locations,
        name="parent_latest_locations"
    ),

]