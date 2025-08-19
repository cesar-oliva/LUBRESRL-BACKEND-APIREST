from django.db import models
from apps.common.abstracts.equipment_base_abstract import AbstractEquipment

class LaboratoryAnalysis(AbstractEquipment):
    def __str__(self):
        return f"{self.description}"

    class Meta:
        ordering = ["description"]

    description = models.CharField(
        verbose_name="Descripción", max_length=100, unique=True
    )
