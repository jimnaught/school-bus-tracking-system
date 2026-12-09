from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

from accounts.decorators import role_required
from .models import Notification


@login_required
def notification_list(request):

    # ================================================
    # ADMINISTRATOR / MANAGEMENT
    # ================================================

    if request.user.is_superuser:

        notifications = (
            Notification.objects
            .select_related(
                "parent__user",
                "trip__assignment__bus",
                "trip__assignment__route",
            )
            .order_by("-sent_at")
        )

    elif (
        hasattr(request.user, "profile")
        and request.user.profile.role in [
            "ADMIN",
            "MANAGEMENT",
        ]
    ):

        notifications = (
            Notification.objects
            .select_related(
                "parent__user",
                "trip__assignment__bus",
                "trip__assignment__route",
            )
            .order_by("-sent_at")
        )

    # ================================================
    # PARENT
    # ================================================

    elif hasattr(request.user, "parent"):

        notifications = (
            request.user.parent.notifications
            .select_related(
                "trip__assignment__bus",
                "trip__assignment__route",
            )
            .order_by("-sent_at")
        )

    # ================================================
    # OTHER USERS
    # ================================================

    else:

        notifications = Notification.objects.none()


    unread_count = notifications.filter(
        is_read=False
    ).count()


    return render(
        request,
        "notifications/list.html",
        {
            "notifications": notifications,
            "unread_count": unread_count,
        }
    )


@login_required
@require_POST
def mark_notification_read(request, notification_id):

    notification = get_object_or_404(
        Notification,
        id=notification_id
    )


    # ================================================
    # PARENT CAN ONLY MODIFY THEIR OWN NOTIFICATION
    # ================================================

    if hasattr(request.user, "parent"):

        if notification.parent != request.user.parent:

            return redirect(
                "notifications:notification_list"
            )


    # ================================================
    # ADMIN / MANAGEMENT CAN MARK AS READ
    # ================================================

    elif hasattr(request.user, "profile"):

        if request.user.profile.role not in [
            "ADMIN",
            "MANAGEMENT",
        ]:

            return redirect(
                "notifications:notification_list"
            )


    else:

        return redirect(
            "notifications:notification_list"
        )


    notification.is_read = True
    notification.read_at = timezone.now()

    notification.save(
        update_fields=[
            "is_read",
            "read_at",
        ]
    )


    return redirect(
        "notifications:notification_list"
    )