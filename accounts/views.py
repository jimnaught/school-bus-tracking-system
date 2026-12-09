from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

from .models import UserProfile


def custom_login(request):

    # =================================================
    # ALREADY LOGGED-IN USER
    # =================================================

    if request.user.is_authenticated:

        return redirect_user_by_role(
            request,
            request.user
        )


    error_message = None


    # =================================================
    # LOGIN FORM SUBMITTED
    # =================================================

    if request.method == "POST":

        username = request.POST.get(
            "username",
            ""
        ).strip()

        password = request.POST.get(
            "password",
            ""
        )


        user = authenticate(
            request,
            username=username,
            password=password
        )


        # =================================================
        # VALID LOGIN
        # =================================================

        if user is not None:

            login(
                request,
                user
            )

            return redirect_user_by_role(
                request,
                user
            )


        # =================================================
        # INVALID LOGIN
        # =================================================

        error_message = (
            "Invalid username or password."
        )


    # =================================================
    # USE YOUR ORIGINAL LOGIN TEMPLATE
    # =================================================

    return render(
        request,
        "registration/login.html",
        {
            "error_message": error_message
        }
    )


def redirect_user_by_role(request, user):

    # =================================================
    # SUPERUSER
    # =================================================

    if user.is_superuser:

        return redirect(
            "/dashboard/"
        )


    # =================================================
    # FIND USER PROFILE
    # =================================================

    profile = UserProfile.objects.filter(
        user=user
    ).first()


    # =================================================
    # RECOVER MISSING PROFILE
    # =================================================

    if profile is None:

        # ---------------------------------------------
        # DRIVER
        # ---------------------------------------------

        if hasattr(user, "driver"):

            profile = UserProfile.objects.create(
                user=user,
                role="DRIVER"
            )


        # ---------------------------------------------
        # PARENT
        # ---------------------------------------------

        elif hasattr(user, "parent"):

            profile = UserProfile.objects.create(
                user=user,
                role="PARENT"
            )


        # ---------------------------------------------
        # NO ROLE
        # ---------------------------------------------

        else:

            error_message = (
                "Access denied. No user role is assigned."
            )

            return render(
                request,
                "registration/login.html",
                {
                    "error_message": error_message
                }
            )


    # =================================================
    # ROLE-BASED REDIRECTION
    # =================================================

    if profile.role == "ADMIN":

        return redirect(
            "/dashboard/"
        )


    elif profile.role == "DRIVER":

        return redirect(
            "/transport/driver/dashboard/"
        )


    elif profile.role == "PARENT":

        return redirect(
            "/accounts/parent/dashboard/"
        )


    elif profile.role == "MANAGEMENT":

        return redirect(
            "/dashboard/"
        )


    # =================================================
    # INVALID ROLE
    # =================================================

    error_message = (
        "Access denied. Invalid user role."
    )

    return render(
        request,
        "registration/login.html",
        {
            "error_message": error_message
        }
    )