from django.shortcuts import redirect

from accounts.models import UserProfile
from reports.views import dashboard


def home(request):
    # Send unauthenticated users to the login page.
    if not request.user.is_authenticated:
        return redirect("login")

    # Superusers can access the main dashboard.
    if request.user.is_superuser:
        return dashboard(request)

    # Find the user's assigned role.
    profile = UserProfile.objects.filter(
        user=request.user
    ).first()

    if profile is None:
        return redirect("login")

    # Administrator and Management dashboard.
    if profile.role in ["ADMIN", "MANAGEMENT"]:
        return dashboard(request)

    # Driver dashboard.
    if profile.role == "DRIVER":
        return redirect("transport:driver_dashboard")

    # Parent dashboard.
    if profile.role == "PARENT":
        return redirect("parent_dashboard")

    return redirect("login")