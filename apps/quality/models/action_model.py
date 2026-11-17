from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.rrhh.models.employee_model import Employee
from .non_conformity_model import NonConformity


class CorrectiveAction(AbstractAudit):
    class Meta:
        app_label = "quality"

    class ActionType(models.TextChoices):
        CORRECTION = "correction", "Corrección"
        CORRECTIVE = "corrective", "Acción correctiva"
        CONTAINMENT = "containment", "Contención"

    class Status(models.TextChoices):
        PLANNED = "planned", "Planificada"
        IN_PROGRESS = "in_progress", "En curso"
        IMPLEMENTED = "implemented", "Implementada"
        CANCELLED = "cancelled", "Cancelada"

    non_conformity = models.ForeignKey(
        NonConformity, on_delete=models.CASCADE, related_name="actions"
    )
    action_type = models.CharField(
        max_length=15, choices=ActionType.choices, default=ActionType.CORRECTIVE
    )
    description = models.TextField()
    responsible = models.ForeignKey(Employee, on_delete=models.PROTECT)
    resources = models.TextField(blank=True)
    original_due_date = models.DateField(editable=False)
    due_date = models.DateField()
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PLANNED
    )
    implemented_at = models.DateTimeField(null=True, blank=True)

    def clean(self):
        if self.due_date and self.original_due_date and self.due_date < self.original_due_date:
            raise ValidationError({"due_date": "No puede ser anterior al plazo original."})

    def save(self, *args, **kwargs):
        if not self.original_due_date:
            self.original_due_date = self.due_date
        self.full_clean()
        super().save(*args, **kwargs)

    @property
    def is_overdue(self):
        return (
            self.status not in (self.Status.IMPLEMENTED, self.Status.CANCELLED)
            and self.due_date < timezone.localdate()
        )


class EffectivenessVerification(AbstractAudit):
    class Meta:
        app_label = "quality"

    class Result(models.TextChoices):
        EFFECTIVE = "effective", "Eficaz"
        INEFFECTIVE = "ineffective", "No eficaz"

    action = models.OneToOneField(
        CorrectiveAction, on_delete=models.CASCADE, related_name="effectiveness"
    )
    result = models.CharField(max_length=15, choices=Result.choices)
    observation_period_days = models.PositiveIntegerField(default=0)
    evaluated_at = models.DateTimeField(default=timezone.now)
    notes = models.TextField()
    verified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT
    )

    def clean(self):
        if self.action_id and self.action.status != CorrectiveAction.Status.IMPLEMENTED:
            raise ValidationError("La eficacia solo puede verificarse después de implementar la acción.")
