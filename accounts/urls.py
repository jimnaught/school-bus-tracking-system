from django.urls import path
from django.contrib.auth.views import LogoutView

from .views import custom_login


from .learner_views import (
    learner_list,
    learner_create,
    learner_update,
    learner_delete,
)

from .parent_views import (
    parent_list,
    parent_create,
    parent_update,
    parent_delete,
    parent_dashboard,
    parent_bus_location,
)


urlpatterns = [

    # Authentication
    path(
        "login/",
        custom_login,
        name="login"
    ),

    path(
        "logout/",
        LogoutView.as_view(),
        name="logout"
    ),

    # Parent Management
    path(
        "parents/",
        parent_list,
        name="parent_list"
    ),

    path(
        "parents/create/",
        parent_create,
        name="parent_create"
    ),

    path(
        "parents/<int:parent_id>/edit/",
        parent_update,
        name="parent_update"
    ),

    path(
        "parents/<int:parent_id>/delete/",
        parent_delete,
        name="parent_delete"
    ),

    # Learner Management
    path(
        "learners/",
        learner_list,
        name="learner_list"
    ),

    path(
        "learners/create/",
        learner_create,
        name="learner_create"
    ),

    path(
        "learners/<int:learner_id>/edit/",
        learner_update,
        name="learner_update"
    ),

    path(
        "learners/<int:learner_id>/delete/",
        learner_delete,
        name="learner_delete"
    ),
    path(
        "parent/dashboard/",
        parent_dashboard,
        name="parent_dashboard"
    ),
    path(
        "parent/bus-location/",
        parent_bus_location,
        name="parent_bus_location"
    ),

]