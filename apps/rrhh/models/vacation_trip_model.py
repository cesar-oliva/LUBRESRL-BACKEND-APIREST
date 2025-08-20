from django.db import models
from apps.rrhh.abstracts.absence_base_abstract import AbstractAbsence
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.enums.absence_choice_enum import AbsenceChoice


class VacationTrip(AbstractAbsence):
    class Meta:
        app_label = "rrhh"
        verbose_name = "vacation trip"
        verbose_name_plural = "vacations trips"
        ordering = [
            "id",
        ]

    def __str__(self):
        return "{} - {}".format(
            self.start_date.strftime("%d/%m/%y"),
            self.end_date.strftime("%d/%m/%y"),
        )

    vacation_summary = models.ForeignKey(
        VacationSummary,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="trips",
        verbose_name="Resumen de Vacaciones",
    )
    state = models.CharField(
        verbose_name="estado",
        max_length=2,
        choices=AbsenceChoice.choices,
        default=AbsenceChoice.PENDING,
    )
    
