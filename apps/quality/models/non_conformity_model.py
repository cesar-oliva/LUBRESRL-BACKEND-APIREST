from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.enterprise.models.department_model import Department
from apps.rrhh.models.employee_model import Employee
from .finding_type_model import FindingType


class NonConformity(AbstractAudit):
    class Status(models.TextChoices):
        REGISTERED = "registered", "Registrada"
        VALIDATED = "validated", "Validada"
        IN_TREATMENT = "in_treatment", "En tratamiento"
        ESCALATED = "escalated", "Elevada a la Dirección"
        PENDING_VERIFICATION = "pending_verification", "Pendiente de verificación"
        CLOSED = "closed", "Cerrada"
        CANCELLED = "cancelled", "Cancelada"

    class Priority(models.TextChoices):
        LOW = "low", "Baja"
        MEDIUM = "medium", "Media"
        HIGH = "high", "Alta"
        CRITICAL = "critical", "Crítica"

    reference = models.CharField(max_length=30, unique=True, editable=False)
    title = models.CharField(max_length=200)
    description = models.TextField()
    detected_date = models.DateField(default=timezone.localdate)
    process_area = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name="quality_findings"
    )
    evidence = models.TextField(blank=True)
    finding_types = models.ManyToManyField(
        FindingType, related_name="non_conformities"
    )
    recurrence_of = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="recurrences",
    )
    priority = models.CharField(
        max_length=10, choices=Priority.choices, default=Priority.MEDIUM
    )
    status = models.CharField(
        max_length=25, choices=Status.choices, default=Status.REGISTERED
    )
    risk_significant = models.BooleanField(default=False)
    assigned_to = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_quality_findings",
    )
    validated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="validated_quality_findings",
    )
    validated_at = models.DateTimeField(null=True, blank=True)
    root_cause_analysis = models.TextField(blank=True)
    root_cause_exemption_justification = models.TextField(blank=True)
    closure_requested_at = models.DateTimeField(null=True, blank=True)
    closed_at = models.DateTimeField(null=True, blank=True)
    closed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="closed_quality_findings",
    )

    class Meta:
        ordering = ["-detected_date", "-id"]

    def __str__(self):
        return f"{self.reference} - {self.title}"

    def save(self, *args, **kwargs):
        if not self.reference:
            year = self.detected_date.year if self.detected_date else timezone.now().year
            self.reference = f"NC-{year}-{NonConformity.objects.filter(detected_date__year=year).count() + 1:04d}"
        super().save(*args, **kwargs)

    @property
    def age_days(self):
        end = self.closed_at.date() if self.closed_at else timezone.localdate()
        return max((end - self.detected_date).days, 0)

    @property
    def age_alert(self):
        if self.status == self.Status.CLOSED:
            return None
        if self.age_days >= 60:
            return "priority_review"
        if self.age_days >= 30:
            return "over_30_days"
        return None


class ContainmentAction(AbstractAudit):
    class Meta:
        app_label = "quality"

    non_conformity = models.ForeignKey(
        NonConformity, on_delete=models.CASCADE, related_name="containment_actions"
    )
    description = models.TextField()
    taken_at = models.DateTimeField(default=timezone.now)
    responsible = models.ForeignKey(
        Employee, on_delete=models.SET_NULL, null=True, blank=True
    )
    completed = models.BooleanField(default=False)
