from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.rrhh.models.employee_model import Employee
from apps.sma.models.risk_analysis_model import RiskAnalysis


# Create your models here.
class TaskToDo(AbstractAudit):
    class Meta:
        app_label = "sma"
        verbose_name = "task todo"
        verbose_name_plural = "tasks todo"
        ordering = [
            "id",
        ]

    def __str__(self):
        cadena = self.description
        return str(cadena)

    status = [("F", "Finalizada"), ("E", "En curso"), ("P", "Pendiente")]

    risk_analysis = models.ForeignKey(
        RiskAnalysis, on_delete=models.CASCADE, verbose_name="riesgo"
    )
    description = models.CharField(
        verbose_name="descripción", max_length=100, blank=False, null=False
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        verbose_name="responsable de la tarea",
        blank=False,
        null=False,
    )
    status_task = models.CharField(
        verbose_name="estado",
        max_length=1,
        choices=status,
        default="P",
        blank=False,
        null=False,
    )
