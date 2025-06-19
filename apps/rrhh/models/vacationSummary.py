from django.db import models
from rrhh.models.contract import Contract
from abstract.models.audit import Audit
""" from rrhh.services.vacationSummaryService import VacationSummaryService """

class VacationSummary(Audit):

    class Meta:
        app_label = 'rrhh'
        verbose_name = 'vacation_summary'
        verbose_name_plural = 'vacations_summaries'
        unique_together = ('contract', 'period')  # Para que no haya duplicados por año

    def __str__(self):
        return f"{self.contract} - {self.period} - Pendientes: {self.remaining_days}"
    
    period = models.CharField(max_length=4, verbose_name="Período (Año)", help_text="Ej: 2024")
    contract= models.ForeignKey(Contract, on_delete=models.CASCADE, verbose_name="Contrato")
    total_vacation_days = models.IntegerField(default=0, verbose_name="Días Otorgados")

    