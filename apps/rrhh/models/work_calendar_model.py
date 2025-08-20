from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class WorkCalendar(AbstractAudit):

    class Meta:
        app_label = "rrhh"
        verbose_name = "work calendar"
        verbose_name_plural = "work calendar"

    def __str__(self):
        return f"{self.date} - {self.description}"

    date = models.DateField(unique=True)
    description = models.CharField(max_length=100)
    is_holiday = models.BooleanField(default=False)
