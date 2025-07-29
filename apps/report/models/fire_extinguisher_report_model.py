from django.db import models
from apps.sma.models.fire_extinguisher_model import FireExtinguisher
from apps.report.abstracts.report_base_abstract import AbstractReport


class FireExtinguisherReport(AbstractReport):

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"Reporte #{self.id} con {self.extinguishers.count()} matafuegos"

    extinguishers = models.ManyToManyField(
        FireExtinguisher,
        related_name="extinguisher_reports",
        verbose_name="matafuegos incluidos",
    )
