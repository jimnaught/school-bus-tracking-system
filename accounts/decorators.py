from functools import wraps

from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def role_required(*allowed_roles):
    """
    Restrict a view to users with one of the specified roles.
    Superusers are allowed through regardless of their profile role.
    """

    def decorator(view_func):

        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            # Allow Django superusers.
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)

            # Check whether the user has a profile.
            if not hasattr(request.user, "profile"):
                return render(
                    request,
                    "errors/access_denied.html",
                    {
                        "error_message":
                            "Your account does not have a role assigned."
                    },
                    status=403,
                )

            # Check the user's assigned role.
            user_role = request.user.profile.role

            if user_role not in allowed_roles:
                return render(
                    request,
                    "errors/access_denied.html",
                    {
                        "error_message":
                            "You do not have permission to access this page."
                    },
                    status=403,
                )

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator