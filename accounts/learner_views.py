from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Learner
from .forms import LearnerCreateForm, LearnerUpdateForm
from accounts.decorators import role_required

@role_required("ADMIN")
def learner_list(request):

    learners = Learner.objects.select_related(
        "parent__user"
    ).all().order_by(
        "first_name",
        "last_name"
    )

    return render(
        request,
        "accounts/learners/list.html",
        {"learners": learners}
    )


@role_required("ADMIN")
def learner_create(request):

    if request.method == "POST":

        form = LearnerCreateForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Learner registered successfully."
            )

            return redirect("learner_list")

    else:

        form = LearnerCreateForm()

    return render(
        request,
        "accounts/learners/form.html",
        {
            "form": form,
            "title": "Add Learner"
        }
    )


@role_required("ADMIN")
def learner_update(request, learner_id):

    learner = get_object_or_404(
        Learner,
        id=learner_id
    )

    if request.method == "POST":

        form = LearnerUpdateForm(
            request.POST,
            instance=learner
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Learner information updated successfully."
            )

            return redirect("learner_list")

    else:

        form = LearnerUpdateForm(
            instance=learner
        )

    return render(
        request,
        "accounts/learners/form.html",
        {
            "form": form,
            "title": "Edit Learner"
        }
    )


@role_required("ADMIN")
def learner_delete(request, learner_id):

    learner = get_object_or_404(
        Learner,
        id=learner_id
    )

    if request.method == "POST":

        learner_name = (
            f"{learner.first_name} {learner.last_name}"
        )

        learner.delete()

        messages.success(
            request,
            f"Learner '{learner_name}' was deleted successfully."
        )

        return redirect("learner_list")

    return render(
        request,
        "accounts/learners/delete.html",
        {"learner": learner}
    )