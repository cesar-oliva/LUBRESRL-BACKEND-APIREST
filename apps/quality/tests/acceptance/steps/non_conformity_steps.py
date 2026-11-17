from datetime import date

from behave import given, then, when
from django.contrib.auth import get_user_model

from apps.common.models.gender_model import Gender
from apps.enterprise.models.department_model import Department
from apps.quality.models import (
    CorrectiveAction,
    FindingType,
    NonConformity,
)
from apps.quality.services.non_conformity_service import reschedule_action
from apps.rrhh.models.employee_model import Employee


def _create_context(context):
    gender, _ = Gender.objects.get_or_create(description="aceptación")
    context.area, _ = Department.objects.get_or_create(description="calidad")
    context.employee, _ = Employee.objects.get_or_create(
        cuil="20999999999",
        defaults={
            "dni": "99999999",
            "birth_date": date(1990, 1, 1),
            "last_name": "Responsable",
            "first_name": "Calidad",
            "gender": gender,
        },
    )
    context.user, _ = get_user_model().objects.get_or_create(
        username="acceptance-sgc"
    )


@given("un hallazgo de calidad clasificado como reclamo y observación")
def step_create_complaint(context):
    _create_context(context)
    context.complaint = FindingType.objects.create(
        code=FindingType.Code.COMPLAINT, name="Reclamo"
    )
    context.observation = FindingType.objects.create(
        code=FindingType.Code.OBSERVATION, name="Observación"
    )
    context.non_conformity_type = FindingType.objects.create(
        code=FindingType.Code.NON_CONFORMITY, name="No conformidad"
    )
    context.finding = NonConformity.objects.create(
        title="Reclamo de cliente",
        description="El requisito contractual no fue cumplido.",
        process_area=context.area,
    )
    context.finding.finding_types.add(context.complaint, context.observation)


@when("el reclamo implica un incumplimiento formal")
def step_link_non_conformity(context):
    context.finding.finding_types.add(context.non_conformity_type)


@then("el hallazgo también queda clasificado como no conformidad")
def step_assert_non_conformity(context):
    assert context.finding.finding_types.filter(
        code=FindingType.Code.NON_CONFORMITY
    ).exists()


@given('una acción correctiva con vencimiento original en "{due_date}"')
def step_create_action(context, due_date):
    _create_context(context)
    finding_type = FindingType.objects.create(
        code=FindingType.Code.NON_CONFORMITY, name="No conformidad"
    )
    context.finding = NonConformity.objects.create(
        title="Desvío de auditoría",
        description="Evidencia",
        process_area=context.area,
    )
    context.finding.finding_types.add(finding_type)
    context.action = CorrectiveAction.objects.create(
        non_conformity=context.finding,
        description="Implementar corrección",
        responsible=context.employee,
        due_date=date.fromisoformat(due_date),
    )


@when('reprogramo la acción al "{due_date}" con justificación "{justification}"')
def step_reschedule(context, due_date, justification):
    reschedule_action(
        context.action,
        date.fromisoformat(due_date),
        justification,
        context.user,
    )
    context.action.refresh_from_db()


@then('el plazo original continúa siendo "{due_date}"')
def step_assert_original_due_date(context, due_date):
    assert context.action.original_due_date == date.fromisoformat(due_date)


@then("existe un registro histórico de la reprogramación")
def step_assert_reschedule_history(context):
    assert context.action.due_date_changes.count() == 1
    assert context.action.due_date_changes.get().justification == (
        "dependencia externa"
    )
