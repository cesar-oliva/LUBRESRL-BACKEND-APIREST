from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.enums.vacation_trip_choice_enum import VacationTripChoice
from django.core.exceptions import ValidationError


class VacationTrip(AbstractAudit):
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
    
    start_date = models.DateField(
        verbose_name="inicio", blank=False, null=False
    )
    end_date = models.DateField(verbose_name="fin", blank=False, null=False)
    
    state = models.CharField(
        verbose_name="estado",
        max_length=2,
        choices=VacationTripChoice.choices,
        default=VacationTripChoice.REQUESTED,
    )
  

    def clean(self):
        if (
            self.start_date
            and self.end_date
            and self.start_date > self.end_date
        ):
            raise ValidationError(
                "La fecha de inicio no puede ser posterior a la fecha de fin."
            )
    
