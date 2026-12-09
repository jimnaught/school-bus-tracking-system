from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404

from .models import Parent, UserProfile, Learner
from .forms import ParentCreateForm, ParentUpdateForm
from accounts.decorators import role_required
from transport.services import get_learner_transport_assignment



@role_required("ADMIN")
def parent_list(request):
    parents = Parent.objects.select_related("user").all().order_by(
        "user__first_name",
        "user__last_name"
    )

    return render(
        request,
        "accounts/parents/list.html",
        {"parents": parents}
    )


@role_required("ADMIN")
def parent_create(request):

    if request.method == "POST":

        form = ParentCreateForm(request.POST)

        if form.is_valid():

            with transaction.atomic():

                user = User.objects.create_user(
                    username=form.cleaned_data["username"],
                    email=form.cleaned_data["email"],
                    password=form.cleaned_data["password"],
                    first_name=form.cleaned_data["first_name"],
                    last_name=form.cleaned_data["last_name"],
                )

                UserProfile.objects.create(
                    user=user,
                    role="PARENT",
                    phone=form.cleaned_data["phone"]
                )

                Parent.objects.create(
                    user=user,
                    address=form.cleaned_data["address"]
                )

            messages.success(
                request,
                "Parent account created successfully."
            )

            return redirect("parent_list")

    else:
        form = ParentCreateForm()

    return render(
        request,
        "accounts/parents/form.html",
        {
            "form": form,
            "title": "Add Parent"
        }
    )


@role_required("ADMIN")
def parent_update(request, parent_id):

    parent = get_object_or_404(
        Parent.objects.select_related("user"),
        id=parent_id
    )

    user = parent.user
    profile = user.profile

    initial_data = {
        "first_name": user.first_name,
        "last_name": user.last_name,
        "username": user.username,
        "email": user.email,
        "phone": profile.phone,
        "address": parent.address,
    }

    if request.method == "POST":

        form = ParentUpdateForm(
            request.POST,
            user=user
        )

        if form.is_valid():

            with transaction.atomic():

                user.first_name = form.cleaned_data["first_name"]
                user.last_name = form.cleaned_data["last_name"]
                user.username = form.cleaned_data["username"]
                user.email = form.cleaned_data["email"]
                user.save()

                profile.phone = form.cleaned_data["phone"]
                profile.save()

                parent.address = form.cleaned_data["address"]
                parent.save()

            messages.success(
                request,
                "Parent information updated successfully."
            )

            return redirect("parent_list")

    else:
        form = ParentUpdateForm(
            initial=initial_data,
            user=user
        )

    return render(
        request,
        "accounts/parents/form.html",
        {
            "form": form,
            "title": "Edit Parent"
        }
    )


@role_required("ADMIN")
def parent_delete(request, parent_id):

    parent = get_object_or_404(
        Parent.objects.select_related("user"),
        id=parent_id
    )

    if request.method == "POST":

        user = parent.user
        parent_name = user.get_full_name() or user.username

        # Deleting the User also deletes:
        # UserProfile and Parent because of CASCADE relationships.
        user.delete()

        messages.success(
            request,
            f"Parent '{parent_name}' was deleted successfully."
        )

        return redirect("parent_list")

    return render(
        request,
        "accounts/parents/delete.html",
        {"parent": parent}
    )



@role_required("PARENT")
def parent_dashboard(request):

    parent = request.user.parent


    # ================================================
    # PARENT'S LEARNERS
    # ================================================

    learners = Learner.objects.filter(
        parent=parent
    ).order_by(
        "first_name",
        "last_name"
    )


    # ================================================
    # RECENT NOTIFICATIONS
    # ================================================

    notifications = (
        parent.notifications
        .select_related(
            "trip__assignment__bus",
            "trip__assignment__route",
        )
        .order_by(
            "-sent_at"
        )[:5]
    )


    unread_notifications = parent.notifications.filter(
        is_read=False
    ).count()


    return render(
        request,
        "accounts/parents/dashboard.html",
        {
            "parent": parent,
            "learners": learners,
            "notifications": notifications,
            "unread_notifications": unread_notifications,
        }
    )

@role_required("PARENT")
def parent_bus_location(request):

    parent = request.user.parent

    learners = parent.learners.all().order_by(
        "first_name",
        "last_name"
    )

    learner_transport = []

    for learner in learners:

        assignment, source = (
            get_learner_transport_assignment(
                learner
            )
        )

        learner_transport.append(
            {
                "learner": learner,
                "assignment": assignment,
                "source": source,
            }
        )


    return render(
        request,
        "accounts/parents/bus_location.html",
        {
            "parent": parent,
            "learner_transport": learner_transport,
        }
    )