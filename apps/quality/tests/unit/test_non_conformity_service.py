from datetime import date, timedelta

import pytest
from django.core.exceptions import ValidationError

from apps.quality.models import (
    CorrectiveAction,
    FindingType,
    NonConformity,
)
from apps.quality.services.non_conformity_service import (
    close_finding,
    reschedule_action,
)
from apps.common.models.gender_model import Gender
from apps.enterprise.models.department_model import Department
from apps.rrhh.models.employee_model import Employee


@pytest.fixture
def quality_context(db):
    gender = Gender.objects.create(description="Otro")
    area = Department.objects.create(description="Calidad")
    employee = Employee.objects.create(
        cuil="20123456789",
        dni="12345678",
        birth_date=date(1990, 1, 1),
        last_name="Responsable",
        first_name="Calidad",
        gender=gender,
    )
    finding_type = FindingType.objects.create(
        code=FindingType.Code.NON_CONFORMITY,
        name="No conformidad",
    )
    finding = NonConformity.objects.create(
        title="Desvío de proceso",
        description="Evidencia del desvío",
        process_area=area,
        detected_date=date.today() - timedelta(days=31),
        root_cause_analysis="Causa identificada",
    )
    finding.finding_types.add(finding_type)
    action = CorrectiveAction.objects.create(
        non_conformity=finding,
        description="Eliminar la causa",
        responsible=employee,
        due_date=date.today() + timedelta(days=5),
    )
    return finding, action, employee


@pytest.mark.django_db
def test_rescheduling_keeps_original_date_and_history(quality_context, django_user_model):
    _, action, _ = quality_context
    user = django_user_model.objects.create_user(username="sgc")
    original = action.original_due_date
    new_date = original + timedelta(days=10)

    reschedule_action(action, new_date, "Dependencia externa documentada", user)

    action.refresh_from_db()
    assert action.original_due_date == original
    assert action.due_date == new_date
    assert action.due_date_changes.count() == 1
    assert action.due_date_changes.get().justification == (
        "dependencia externa documentada"
    )


@pytest.mark.django_db
def test_rescheduling_without_justification_is_rejected(quality_context, django_user_model):
    _, action, _ = quality_context
    user = django_user_model.objects.create_user(username="sgc")

    with pytest.raises(ValidationError, match="justificación"):
        reschedule_action(action, action.due_date + timedelta(days=1), "", user)


@pytest.mark.django_db
def test_non_conformity_cannot_close_before_effectiveness_verification(
    quality_context, django_user_model
):
    finding, action, _ = quality_context
    user = django_user_model.objects.create_user(username="sgc")

    action.status = CorrectiveAction.Status.IMPLEMENTED
    action.save()

    with pytest.raises(ValidationError, match="implementadas y verificadas"):
        close_finding(finding, user)
