from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.rrhh.models.employee_model import Employee
from apps.sma.models.risk_assessment_model import RiskAssessment
from django.db import models


class ExecutionControl(AbstractAudit):
    class Meta:
        app_label = "sma"
        verbose_name = "execution control"
        verbose_name_plural = "execution controls"
        ordering = ["id"]

    RESIDUAL_CHOICES = [("A", "Alto"), ("M", "Medio"), ("B", "Bajo")]
    ACTION_CHOICES = [("A", "Aceptable"), ("N", "No Aceptable")]

    def __str__(self):
        return str(self.id)

    risk_assessment = models.ForeignKey(
        RiskAssessment,
        on_delete=models.CASCADE,
        verbose_name="riesgo",
        null=True,
        blank=True,
    )
    date_of_control = models.DateField(
        verbose_name="fecha de control", blank=False, null=True
    )
    effectiveness_of_action = models.CharField(
        verbose_name="efectividad de acción",
        max_length=1,
        choices=ACTION_CHOICES,
        default="A",
        blank=True,
        null=False,
    )
    residual_risk_level = models.CharField(
        verbose_name="riesgo residual",
        max_length=1,
        choices=RESIDUAL_CHOICES,
        default="B",
        blank=True,
        null=False,
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        verbose_name="responsable",
        null=True,
        blank=True,
    )
    closing_control_date = models.DateField(
        verbose_name="cierre", blank=False, null=True
    )
