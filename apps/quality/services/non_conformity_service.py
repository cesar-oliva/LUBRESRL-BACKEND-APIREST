from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from apps.quality.models import (
    CorrectiveAction,
    DueDateChange,
    EffectivenessVerification,
    FindingType,
    NonConformity,
    NonConformityHistory,
)


def record_history(instance, action, user, field_name="", old_value="", new_value="", justification=""):
    return NonConformityHistory.objects.create(
        non_conformity=instance,
        action=action,
        field_name=field_name,
        old_value=str(old_value or ""),
        new_value=str(new_value or ""),
        justification=justification,
        changed_by=user if getattr(user, "is_authenticated", False) else None,
    )


@transaction.atomic
def validate_finding(instance, user, priority, assigned_to=None):
    if instance.status != NonConformity.Status.REGISTERED:
        raise ValidationError("Solo se pueden validar hallazgos registrados.")
    old_status = instance.status
    instance.priority = priority
    instance.assigned_to = assigned_to
    instance.status = NonConformity.Status.VALIDATED
    instance.validated_by = user
    instance.validated_at = timezone.now()
    instance.save()
    record_history(instance, "validated", user, "status", old_status, instance.status)
    return instance


@transaction.atomic
def reschedule_action(action, new_due_date, justification, user):
    if not justification:
        raise ValidationError("La reprogramación requiere una justificación.")
    if new_due_date < action.original_due_date:
        raise ValidationError("La nueva fecha no puede ser anterior a la fecha original.")
    previous = action.due_date
    action.due_date = new_due_date
    action.save(update_fields=["due_date", "updated_date"])
    DueDateChange.objects.create(
        action=action,
        previous_due_date=previous,
        new_due_date=new_due_date,
        justification=justification,
        changed_by=user,
    )
    record_history(
        action.non_conformity,
        "due_date_rescheduled",
        user,
        "due_date",
        previous,
        new_due_date,
        justification,
    )
    return action


@transaction.atomic
def close_finding(instance, user):
    if instance.status == NonConformity.Status.CLOSED:
        raise ValidationError("El hallazgo ya está cerrado.")
    if instance.finding_types.filter(code=FindingType.Code.NON_CONFORMITY).exists():
        if not instance.root_cause_analysis and not instance.root_cause_exemption_justification:
            raise ValidationError("Una NC requiere análisis de causa o justificación de exención.")
        if not instance.actions.filter(
            action_type=CorrectiveAction.ActionType.CORRECTIVE
        ).exists():
            raise ValidationError("Una NC requiere al menos una acción correctiva.")
    corrective_actions = instance.actions.filter(
        action_type=CorrectiveAction.ActionType.CORRECTIVE
    )
    if corrective_actions.exists() and (
        corrective_actions.filter(status=CorrectiveAction.Status.IMPLEMENTED).count()
        != corrective_actions.count()
        or corrective_actions.filter(effectiveness__isnull=False).count()
        != corrective_actions.count()
    ):
        raise ValidationError("Todas las acciones correctivas deben estar implementadas y verificadas.")
    old_status = instance.status
    instance.status = NonConformity.Status.CLOSED
    instance.closure_requested_at = timezone.now()
    instance.closed_at = timezone.now()
    instance.closed_by = user
    instance.save()
    record_history(instance, "closed", user, "status", old_status, instance.status)
    return instance
