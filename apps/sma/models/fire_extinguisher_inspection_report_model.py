from django.db import models
from .fire_extinguisher_model import FireExtinguisher
from apps.supply.models.supplier_model import Supplier
from apps.abstract.models.report_base_model import AbstractReport


class FireExtinguisherInspectionReport(AbstractReport):
    
    def __str__(self):
        return f"{self.extinguisher.serial_number} - {self.result}"

    class Meta:
        ordering = ['supply']
        
    extinguisher = models.ForeignKey(
        FireExtinguisher,
        on_delete=models.CASCADE,
        related_name='inspections'
    )
    supply = models.ForeignKey(
        Supplier, 
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='extinguisher_supply'
    )

