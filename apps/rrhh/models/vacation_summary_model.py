from django.db import models
from apps.rrhh.models.contract_model import Contract
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class VacationSummary(AbstractAudit):

    class Meta:
        app_label = "rrhh"
        verbose_name = "vacation summary"
        verbose_name_plural = "vacations summaries"
        unique_together = ("contract", "period")

    def __str__(self):
        return f"{self.contract.employee} - {self.period} "

    period = models.CharField(
        max_length=4, verbose_name="Período (Año)", help_text="Ej: 2024"
    )
    contract = models.ForeignKey(
        Contract, on_delete=models.CASCADE, verbose_name="Contrato"
    )
    total_vacation_days = models.IntegerField(
        default=0, verbose_name="Días Otorgados"
    )
