from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.rrhh.models.employee_model import Employee
from apps.sma.models.risk_assessment_model import RiskAssessment
from django.db import models


class RiskAnalysis(AbstractAudit):
    class Meta:
        app_label = "sma"
        verbose_name = "riskAnalysis"
        verbose_name_plural = "risksAnalysis"
        ordering = ["id"]

    IMPACT_CHOICES = [
        ("IB", "Impacto Bajo"),
        ("IM", "Impacto Moderado"),
        ("IA", "Impacto Alto"),
        ("IC", "Impacto Crítico"),
    ]

    def __str__(self):
        return str(self.id)

    risk_assessment = models.ForeignKey(
        RiskAssessment,
        on_delete=models.CASCADE,
        verbose_name="riesgo",
        null=True,
        blank=True,
    )
    date_of_reviewed = models.DateField(
        verbose_name="analizado", blank=False, null=True
    )
    identified_root = models.TextField(
        verbose_name="causa raiz", max_length=200, blank=False, null=False
    )
    method_used = models.CharField(
        verbose_name="metodo de analisis",
        max_length=50,
        blank=False,
        null=False,
    )
    potencial_impact = models.CharField(
        verbose_name="impacto potencial",
        max_length=2,
        choices=IMPACT_CHOICES,
        default="IB",
        blank=True,
        null=False,
    )
    recommendations = models.TextField(
        verbose_name="recomendaciones", max_length=200, blank=True, null=True
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        verbose_name="analista",
        null=True,
        blank=False,
    )
    closing_analisis_date = models.DateField(
        verbose_name="cierre", blank=True, null=True
    )
