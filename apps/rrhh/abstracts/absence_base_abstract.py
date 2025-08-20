from django.db import models
from datetime import timedelta
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.rrhh.models.absence_type_model import AbsenceType
from apps.rrhh.models.work_calendar_model import WorkCalendar
from django.forms import ValidationError



class AbstractAbsence(AbstractAudit):

    class Meta:
        abstract = True
        app_label = "rrhh"
        verbose_name = "absence"
        verbose_name_plural = "absences"

    def __str__(self):
        return f"{self.absence_type}"

    absence_type = models.ForeignKey(
        AbsenceType, on_delete=models.SET_NULL, null=True
    )
    start_date = models.DateField(verbose_name="inicio", blank=False, null=False)
    end_date = models.DateField(verbose_name="fin", blank=False, null=False)
    
    def clean(self):
        if self.start_date and self.end_date and self.start_date > self.end_date:
            raise ValidationError("La fecha de inicio no puede ser posterior a la fecha de fin.")

    def total_days(self):
        return (self.end_date - self.start_date).days + 1

    def working_days(self):
        total = 0
        current_date = self.start_date
        while current_date <= self.end_date:
            if current_date.weekday() < 5:
                if not WorkCalendar.objects.filter(
                    date=current_date, is_holiday=True
                ).exists():
                    total += 1
            current_date += timedelta(days=1)
        return total

