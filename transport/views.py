from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.models import User
from django.db import transaction

from accounts.decorators import role_required

from .forms import (
    BusForm,
    DriverCreateForm,
    DriverUpdateForm,
)
from .models import Bus, Driver
from accounts.models import UserProfile


@role_required("ADMIN")
def bus_list(request):

    buses = Bus.objects.all().order_by(
        "registration_number"
    )

    context = {
        "buses": buses,
    }

    return render(
        request,
        "transport/buses/list.html",
        context
    )


@role_required("ADMIN")
def bus_create(request):

    if request.method == "POST":

        form = BusForm(request.POST)

        if form.is_valid():

            bus = form.save()

            messages.success(
                request,
                f"Bus {bus.registration_number} "
                "was added successfully."
            )

            return redirect("transport:bus_list")

    else:
        form = BusForm()

    return render(
        request,
        "transport/buses/form.html",
        {
            "form": form,
            "page_title": "Add Bus",
            "button_text": "Save Bus",
        }
    )


@role_required("ADMIN")
def bus_update(request, bus_id):

    bus = get_object_or_404(
        Bus,
        id=bus_id
    )

    if request.method == "POST":

        form = BusForm(
            request.POST,
            instance=bus
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Bus information updated successfully."
            )

            return redirect(
                "transport:bus_list"
            )

    else:

        form = BusForm(
            instance=bus
        )

    return render(
        request,
        "transport/buses/form.html",
        {
            "form": form,
            "title": "Edit Bus"
        }
    )


@role_required("ADMIN")
def bus_delete(request, bus_id):

    bus = get_object_or_404(
        Bus,
        id=bus_id
    )

    if request.method == "POST":

        registration_number = bus.registration_number

        bus.delete()

        messages.success(
            request,
            f"Bus '{registration_number}' was deleted successfully."
        )

        return redirect(
            "transport:bus_list"
        )

    return render(
        request,
        "transport/buses/delete.html",
        {
            "bus": bus
        }
    )


@role_required("ADMIN")
def driver_list(request):

    drivers = Driver.objects.select_related(
        "user"
    ).order_by(
        "user__first_name",
        "user__last_name"
    )

    return render(
        request,
        "transport/drivers/list.html",
        {
            "drivers": drivers,
        }
    )


@role_required("ADMIN")
@transaction.atomic
def driver_create(request):

    if request.method == "POST":

        form = DriverCreateForm(request.POST)

        if form.is_valid():

            data = form.cleaned_data

            user = User.objects.create_user(
                username=data["username"],
                email=data["email"],
                password=data["password"],
                first_name=data["first_name"],
                last_name=data["last_name"],
            )

            UserProfile.objects.create(
                user=user,
                role="DRIVER",
                phone=data["phone"],
            )

            Driver.objects.create(
                user=user,
                licence_number=data["licence_number"],
                status=data["status"],
            )

            messages.success(
                request,
                (
                    f"Driver {data['first_name']} "
                    f"{data['last_name']} "
                    "was added successfully."
                )
            )

            return redirect(
                "transport:driver_list"
            )

    else:
        form = DriverCreateForm()

    return render(
        request,
        "transport/drivers/form.html",
        {
            "form": form,
            "page_title": "Add Driver",
            "button_text": "Save Driver",
        }
    )


@role_required("ADMIN")
@transaction.atomic
def driver_update(request, driver_id):

    driver = get_object_or_404(
        Driver.objects.select_related("user"),
        pk=driver_id
    )

    user = driver.user

    if request.method == "POST":

        form = DriverUpdateForm(request.POST)

        if form.is_valid():

            data = form.cleaned_data

            user.first_name = data["first_name"]
            user.last_name = data["last_name"]
            user.email = data["email"]

            if data["password"]:
                user.set_password(
                    data["password"]
                )

            user.save()

            user.profile.phone = data["phone"]
            user.profile.save()

            driver.licence_number = (
                data["licence_number"]
                .strip()
                .upper()
            )

            driver.status = data["status"]

            driver.save()

            messages.success(
                request,
                (
                    f"Driver {user.get_full_name()} "
                    "was updated successfully."
                )
            )

            return redirect(
                "transport:driver_list"
            )

    else:

        form = DriverUpdateForm(
            initial={
                "first_name": user.first_name,
                "last_name": user.last_name,
                "email": user.email,
                "phone": user.profile.phone,
                "licence_number": driver.licence_number,
                "status": driver.status,
            }
        )

    return render(
        request,
        "transport/drivers/form.html",
        {
            "form": form,
            "page_title": "Edit Driver",
            "button_text": "Update Driver",
        }
    )


@role_required("ADMIN")
def driver_delete(request, driver_id):

    driver = get_object_or_404(
        Driver.objects.select_related("user"),
        pk=driver_id
    )

    if request.method == "POST":

        name = driver.user.get_full_name()

        driver.user.delete()

        messages.success(
            request,
            f"Driver {name} was deleted successfully."
        )

        return redirect(
            "transport:driver_list"
        )

    return render(
        request,
        "transport/drivers/delete.html",
        {
            "driver": driver,
        }
    )

