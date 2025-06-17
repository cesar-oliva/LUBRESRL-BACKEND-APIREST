from django.db import models
from rrhh.models.employee import Employee
from abstract.models.audit import Audit

class VacationSummary(Audit):
    period = models.CharField(max_length=4, verbose_name="Período (Año)", help_text="Ej: 2024")
    employee = models.OneToOneField(Employee, on_delete=models.CASCADE, verbose_name="Empleado")
    total_vacation_days = models.IntegerField(default=0, verbose_name="Días Otorgados")
    total_requested_days = models.IntegerField(default=0, verbose_name="Días Solicitados")
    remaining_days = models.IntegerField(default=0, verbose_name="Días Pendientes")

    class Meta:
        app_label = 'rrhh'
        verbose_name = 'vacation_summary'
        verbose_name_plural = 'vacations_summaries'
        unique_together = ('employee', 'period')  # Para que no haya duplicados por año

    def __str__(self):
        return f"{self.employee} - {self.period} - Pendientes: {self.remaining_days}"