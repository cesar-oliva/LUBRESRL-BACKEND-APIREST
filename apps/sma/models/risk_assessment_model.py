from django.db import models
from datetime import date
from apps.common.abstracts.audit_base_abstract import AbstractAudit
#from apps.enterprise.models.enterprise_model import Enterprise
from apps.enterprise.models.department_model import Department
from apps.rrhh.models.employee_model import Employee
from django.core.exceptions import ValidationError


class RiskAssessment(AbstractAudit):
    class Meta:
        app_label = "sma"
        verbose_name = "riskAssessment"
        verbose_name_plural = "risksAssessments"
        ordering = ["id"]

    RISK_CHOICES = [("AI", "Acto Inseguro"), ("CI", "Condición Insegura")]

    LEVEL_CHOICES = [("B", "Bajo"), ("M", "Medio"), ("A", "Alto")]

    AUDIT_CHOICES = [("AI", "Auditoria Interna"), ("AE", "Auditoria Externa")]

    def __str__(self):
        return str(self.description)

    # enterprise = models.ForeignKey(
    #     Enterprise, on_delete=models.CASCADE, null=True, blank=False
    # )
    date_of_discovery = models.DateField(
        verbose_name="fecha", blank=False, null=True
    )
    description = models.TextField(
        verbose_name="descripción", max_length=200, blank=False, null=False
    )
    type_of_risk = models.CharField(
        verbose_name="tipo de riesgo",
        max_length=2,
        choices=RISK_CHOICES,
        default="CI",
        blank=True,
        null=False,
    )
    risk_level = models.CharField(
        verbose_name="nivel de riesgo",
        max_length=1,
        choices=LEVEL_CHOICES,
        default="B",
        blank=True,
        null=False,
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        verbose_name="area afectada",
        null=True,
        blank=False,
    )
    origin = models.CharField(
        verbose_name="origen",
        max_length=2,
        choices=AUDIT_CHOICES,
        default="AI",
        blank=False,
        null=False,
    )
    observations = models.TextField(
        verbose_name="observaciones", max_length=200, blank=False, null=False
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        verbose_name="auditor",
        null=True,
        blank=False,
    )
    external_auditor = models.CharField(
        verbose_name="institución externa",
        max_length=200,
        blank=True,
        null=True,
    )
    auditor = models.CharField(
        verbose_name="auditor", max_length=80, blank=True, null=False
    )
    closing_risk_date = models.DateField(
        verbose_name="cierre", blank=True, null=True
    )

    def clean(self):
        # Validación para permitir solo uno de los dos campos: 'employee' o
        # 'externalAuditor'
        if self.origin == "AI":  # Si es Auditoría Interna
            if not self.employee:
                raise ValidationError(
                    "Debe seleccionar un empleado activo para auditoría interna."
                )
            if self.employee and not self.employee.is_active:
                raise ValidationError(
                    "El empleado seleccionado debe estar activo."
                )
            if self.external_auditor:
                raise ValidationError(
                    "No se debe ingresar una persona o institución externa cuando el origen es Auditoría Interna."
                )

        elif self.origin == "AE":  # Si es Auditoría Externa
            if not self.external_auditor:
                raise ValidationError(
                    "Debe ingresar la persona o institución externa para auditoría externa."
                )
            if self.employee:
                raise ValidationError(
                    "No se debe ingresar un empleado cuando el origen es Auditoría Externa."
                )

        # Validación para asegurarse de que la fecha de descubrimiento no esté
        # en el futuro
        if self.date_of_discovery > date.today():
            raise ValidationError(
                "La fecha de levantamiento no puede ser futura."
            )

        # Llamamos al método de limpieza original
        super().clean()

    def save(self, *args, **kwargs):
        self.full_clean()  # Esto llama al método clean() antes de guardar
        super().save(*args, **kwargs)
