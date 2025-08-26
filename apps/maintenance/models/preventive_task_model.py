from django.db import models
from .equipment_model import Equipment
from apps.maintenance.enums.preventive_frequency_enum import FrequencyChoice
from apps.common.abstracts.audit_base_abstract import AbstractAudit

class PreventiveTask(AbstractAudit):
    class Meta:
        app_label = "maintenance"
        verbose_name = "preventive task"
        verbose_name_plural = "preventive tasks"

    def __str__(self):
        return f"{self.name} - {self.equipment.name}"

    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='preventive_tasks')
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    frequency = models.CharField(
        verbose_name="frecuencia",
        max_length=2,
        choices=FrequencyChoice,
        default="DA",
        blank=True,
        null=False,
    )
    responsible = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)