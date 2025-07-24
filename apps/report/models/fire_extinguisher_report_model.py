from django.db import models
from apps.sma.models.fire_extinguisher_model import FireExtinguisher
from apps.report.abstracts.report_base_abstract import AbstractReport


class FireExtinguisherReport(AbstractReport):
    
    def __str__(self):
        return f"Reporte #{self.id} con {self.extinguishers.count()} matafuegos"

    class Meta:
        app_label = 'report'
        verbose_name = "fire extinguisher report"
        verbose_name_plural = "fire extinguisher reports"
        ordering = ['supply']
        
    extinguishers = models.ManyToManyField(
        FireExtinguisher,
        related_name="reports",
        verbose_name="matafuegos incluidos"
    )

