from .models import Notification
from accounts.models import UserProfile, Parent


def unread_notification_count(request):
    """
    Provides the number of unread notifications for the
    currently logged-in user.
    """

    unread_count = 0

    if request.user.is_authenticated:

        # Superuser / Administrator
        if request.user.is_superuser:
            unread_count = Notification.objects.filter(
                is_read=False
            ).count()

        else:
            # Get the user's assigned role safely
            role = UserProfile.objects.filter(
                user=request.user
            ).values_list(
                "role",
                flat=True
            ).first()

            # Administrator and School Management
            if role in ["ADMIN", "MANAGEMENT"]:
                unread_count = Notification.objects.filter(
                    is_read=False
                ).count()

            # Parent
            elif role == "PARENT":
                parent = Parent.objects.filter(
                    user=request.user
                ).first()

                if parent:
                    unread_count = Notification.objects.filter(
                        parent=parent,
                        is_read=False
                    ).count()

    return {
        "unread_notification_count": unread_count
    }