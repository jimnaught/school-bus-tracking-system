from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Route, PickupPoint
from .forms import RouteForm, PickupPointForm
from accounts.decorators import role_required


# =========================================================
# ROUTE MANAGEMENT
# =========================================================

@role_required("ADMIN")
def route_list(request):

    routes = Route.objects.all().order_by("name")

    return render(
        request,
        "transport/routes/list.html",
        {"routes": routes}
    )


@role_required("ADMIN")
def route_create(request):

    if request.method == "POST":

        form = RouteForm(request.POST)

        if form.is_valid():

            route = form.save()

            messages.success(
                request,
                f"Route '{route.name}' created successfully."
            )

            return redirect(
                "transport:route_detail",
                route_id=route.id
            )

    else:

        form = RouteForm()

    return render(
        request,
        "transport/routes/form.html",
        {
            "form": form,
            "title": "Add Route"
        }
    )


@role_required("ADMIN")
def route_detail(request, route_id):

    route = get_object_or_404(
        Route,
        id=route_id
    )

    pickup_points = route.pickup_points.all().order_by("order")

    return render(
        request,
        "transport/routes/detail.html",
        {
            "route": route,
            "pickup_points": pickup_points
        }
    )


@role_required("ADMIN")
def route_update(request, route_id):

    route = get_object_or_404(
        Route,
        id=route_id
    )

    if request.method == "POST":

        form = RouteForm(
            request.POST,
            instance=route
        )

        if form.is_valid():

            route = form.save()

            messages.success(
                request,
                f"Route '{route.name}' updated successfully."
            )

            return redirect(
                "transport:route_detail",
                route_id=route.id
            )

    else:

        form = RouteForm(
            instance=route
        )

    return render(
        request,
        "transport/routes/form.html",
        {
            "form": form,
            "title": "Edit Route"
        }
    )


@role_required("ADMIN")
def route_delete(request, route_id):

    route = get_object_or_404(
        Route,
        id=route_id
    )

    if request.method == "POST":

        route_name = route.name

        route.delete()

        messages.success(
            request,
            f"Route '{route_name}' deleted successfully."
        )

        return redirect("transport:route_list")

    return render(
        request,
        "transport/routes/delete.html",
        {"route": route}
    )


# =========================================================
# PICKUP POINT MANAGEMENT
# =========================================================

@role_required("ADMIN")
def pickup_point_create(request, route_id):

    route = get_object_or_404(
        Route,
        id=route_id
    )

    if request.method == "POST":

        form = PickupPointForm(request.POST)

        if form.is_valid():

            pickup_point = form.save(commit=False)
            pickup_point.route = route
            pickup_point.save()

            messages.success(
                request,
                f"Pickup point '{pickup_point.name}' added successfully."
            )

            return redirect(
                "transport:route_detail",
                route_id=route.id
            )

    else:

        form = PickupPointForm()

    return render(
        request,
        "transport/routes/pickup_form.html",
        {
            "form": form,
            "route": route,
            "title": "Add Pickup Point"
        }
    )


@role_required("ADMIN")
def pickup_point_update(request, pickup_id):

    pickup_point = get_object_or_404(
        PickupPoint,
        id=pickup_id
    )

    route = pickup_point.route

    if request.method == "POST":

        form = PickupPointForm(
            request.POST,
            instance=pickup_point
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Pickup point updated successfully."
            )

            return redirect(
                "transport:route_detail",
                route_id=route.id
            )

    else:

        form = PickupPointForm(
            instance=pickup_point
        )

    return render(
        request,
        "transport/routes/pickup_form.html",
        {
            "form": form,
            "route": route,
            "title": "Edit Pickup Point"
        }
    )


@role_required("ADMIN")
def pickup_point_delete(request, pickup_id):

    pickup_point = get_object_or_404(
        PickupPoint,
        id=pickup_id
    )

    route = pickup_point.route

    if request.method == "POST":

        pickup_name = pickup_point.name

        pickup_point.delete()

        messages.success(
            request,
            f"Pickup point '{pickup_name}' deleted successfully."
        )

        return redirect(
            "transport:route_detail",
            route_id=route.id
        )

    return render(
        request,
        "transport/routes/pickup_delete.html",
        {
            "pickup_point": pickup_point,
            "route": route
        }
    )



