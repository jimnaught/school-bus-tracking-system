from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Assignment
from .forms import AssignmentForm
from accounts.decorators import role_required

@role_required("ADMIN")
def assignment_list(request):

    assignments = Assignment.objects.prefetch_related(
        "grades"
    ).select_related(
        "learner",
        "learner__parent__user",
        "bus",
        "driver",
        "driver__user",
        "route",
    ).order_by(
        "-active",
        "-date_assigned"
    )

    return render(
        request,
        "transport/assignments/list.html",
        {
            "assignments": assignments
        }
    )


@role_required("ADMIN")
def assignment_create(request):

    if request.method == "POST":

        form = AssignmentForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Transport assignment created successfully."
            )

            return redirect(
                "transport:assignment_list"
            )

    else:

        form = AssignmentForm(
            initial={
                "active": True
            }
        )

    return render(
        request,
        "transport/assignments/form.html",
        {
            "form": form,
            "title": "Create Transport Assignment"
        }
    )


@role_required("ADMIN")
def assignment_update(request, assignment_id):

    assignment = get_object_or_404(
        Assignment,
        id=assignment_id
    )

    if request.method == "POST":

        form = AssignmentForm(
            request.POST,
            instance=assignment
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Transport assignment updated successfully."
            )

            return redirect(
                "transport:assignment_list"
            )

    else:

        form = AssignmentForm(
            instance=assignment
        )

    return render(
        request,
        "transport/assignments/form.html",
        {
            "form": form,
            "title": "Edit Transport Assignment"
        }
    )


@role_required("ADMIN")
def assignment_delete(request, assignment_id):

    assignment = get_object_or_404(
        Assignment,
        id=assignment_id
    )

    if request.method == "POST":

        assignment.delete()

        messages.success(
            request,
            "Transport assignment deleted successfully."
        )

        return redirect(
            "transport:assignment_list"
        )

    return render(
        request,
        "transport/assignments/delete.html",
        {
            "assignment": assignment
        }
    )