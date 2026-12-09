from .models import Assignment


def normalize_grade(value):
    """
    Convert learner grade values into the same format
    used by SchoolGrade.

    Examples:
        Form 1 -> FORM1
        FORM 1 -> FORM1
        form1  -> FORM1
    """

    if not value:
        return ""

    return (
        str(value)
        .strip()
        .upper()
        .replace(" ", "")
    )


def get_learner_transport_assignment(learner):
    """
    Determine the transport assignment for a learner.

    Priority:
    1. Individual learner assignment
    2. One matching grade-based assignment
    3. Ambiguous when multiple grade assignments match
    4. None when no assignment exists

    Returns:
        (assignment, source)

    source values:
        INDIVIDUAL
        GRADE
        AMBIGUOUS
        NONE
    """

    # =================================================
    # 1. INDIVIDUAL ASSIGNMENT
    # =================================================

    individual_assignment = (
        Assignment.objects
        .filter(
            learner=learner,
            active=True
        )
        .select_related(
            "bus",
            "driver__user",
            "route",
        )
        .prefetch_related(
            "grades"
        )
        .order_by(
            "-date_assigned",
            "-id"
        )
        .first()
    )

    if individual_assignment:

        return (
            individual_assignment,
            "INDIVIDUAL"
        )


    # =================================================
    # 2. GRADE-BASED ASSIGNMENT
    # =================================================

    grade_code = normalize_grade(
        learner.grade
    )

    if not grade_code:

        return (
            None,
            "NONE"
        )


    matching_assignments = list(
        Assignment.objects
        .filter(
            learner__isnull=True,
            active=True,
            grades__name=grade_code
        )
        .select_related(
            "bus",
            "driver__user",
            "route",
        )
        .prefetch_related(
            "grades"
        )
        .distinct()
        .order_by(
            "-date_assigned",
            "-id"
        )
    )


    # =================================================
    # NO MATCH
    # =================================================

    if len(matching_assignments) == 0:

        return (
            None,
            "NONE"
        )


    # =================================================
    # ONE MATCH
    # =================================================

    if len(matching_assignments) == 1:

        return (
            matching_assignments[0],
            "GRADE"
        )


    # =================================================
    # MORE THAN ONE MATCH
    # =================================================

    return (
        None,
        "AMBIGUOUS"
    )