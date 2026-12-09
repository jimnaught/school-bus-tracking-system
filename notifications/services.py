from accounts.models import Learner, Parent
from .models import Notification
from django.conf import settings
from django.core.mail import send_mail

def normalize_grade(value):
    """
    Convert different grade formats into a comparable value.

    Examples:
        Form 1  -> FORM1
        FORM 1  -> FORM1
        form1   -> FORM1
    """

    if not value:
        return ""

    return (
        str(value)
        .strip()
        .upper()
        .replace(" ", "")
    )


def get_trip_parents(trip):
    """
    Return unique parents whose learners belong to the trip
    assignment.

    Supports:
    1. Individual learner assignments
    2. Grade-based assignments
    """

    assignment = trip.assignment

    parent_ids = set()

    # -------------------------------------------------
    # Individual assignment
    # -------------------------------------------------

    if assignment.learner:

        parent_ids.add(
            assignment.learner.parent_id
        )

    # -------------------------------------------------
    # Grade-based assignment
    # -------------------------------------------------

    else:

        assignment_grade_codes = set(
            assignment.grades.values_list(
                "name",
                flat=True
            )
        )

        learners = Learner.objects.select_related(
            "parent"
        ).all()

        for learner in learners:

            learner_grade = normalize_grade(
                learner.grade
            )

            if learner_grade in assignment_grade_codes:

                parent_ids.add(
                    learner.parent_id
                )

    if not parent_ids:
        return Parent.objects.none()

    return Parent.objects.filter(
        id__in=parent_ids
    )


def create_trip_notification(trip, notification_type, message):

    parents = get_trip_parents(trip)

    for parent in parents:

        # =====================================================
        # CREATE IN-APP NOTIFICATION
        # =====================================================

        Notification.objects.create(
            trip=trip,
            parent=parent,
            notification_type=notification_type,
            message=message,
            status="SENT",
        )


        # =====================================================
        # SEND EMAIL NOTIFICATION
        # =====================================================

        parent_email = ""

        if parent.user:
            parent_email = (
                parent.user.email or ""
            ).strip()


        # Only send when the parent has an email address

        if not parent_email:
            continue


        # -----------------------------------------------------
        # EMAIL SUBJECT
        # -----------------------------------------------------

        if notification_type == "DEPARTURE":

            subject = (
                "School Transport - Bus Departed"
            )

        elif notification_type == "ARRIVAL":

            subject = (
                "School Transport - Bus Arrived"
            )

        elif notification_type == "DELAY":

            subject = (
                "School Transport - Bus Delayed"
            )

        elif notification_type == "INCIDENT":

            subject = (
                "School Transport - Transport Incident"
            )

        else:

            subject = (
                "School Transport Notification"
            )


        # -----------------------------------------------------
        # EMAIL BODY
        # -----------------------------------------------------

        email_message = f"""
Dear {parent},

{message}

This notification was sent by the
Anderson Adventist High School Transport
Tracking and Notification System. View
you web app dashboard for more information.

Regards,
Anderson Adventist High School
School Transport System
"""


        # -----------------------------------------------------
        # SEND EMAIL
        # -----------------------------------------------------

        try:

            send_mail(
                subject,
                email_message,
                settings.DEFAULT_FROM_EMAIL,
                [parent_email],
                fail_silently=False,
            )

        except Exception as error:

            # Email failure should NOT stop the
            # in-app notification from working.

            print(
                f"Email notification failed for "
                f"{parent_email}: {error}"
            )