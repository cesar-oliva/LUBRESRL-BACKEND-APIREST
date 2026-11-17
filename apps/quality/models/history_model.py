from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .action_model import CorrectiveAction
from .non_conformity_model import NonConformity


class NonConformityHistory(models.Model):
    non_conformity = models.ForeignKey(
        NonConformity, on_delete=models.CASCADE, related_name="history"
    )
    action = models.CharField(max_length=80)
    field_name = models.CharField(max_length=80, blank=True)
    old_value = models.TextField(blank=True)
    new_value = models.TextField(blank=True)
    justification = models.TextField(blank=True)
    changed_at = models.DateTimeField(default=timezone.now)
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True
    )

    class Meta:
        ordering = ["changed_at", "id"]


class DueDateChange(AbstractAudit):
    class Meta:
        app_label = "quality"

    action = models.ForeignKey(
        CorrectiveAction, on_delete=models.CASCADE, related_name="due_date_changes"
    )
    previous_due_date = models.DateField()
    new_due_date = models.DateField()
    justification = models.TextField()
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT
    )
    changed_at = models.DateTimeField(default=timezone.now)
