from django.db import models
from apps.common.abstracts.asset_base_abstract import AbstractAsset  
from apps.maintenance.enums.equipment_status_enum import StatusChoice
from apps.maintenance.enums.equipment_criticality_enum import CriticalityChoice

class Equipment(AbstractAsset):
    class Meta:
        app_label = "maintenance"
        verbose_name = "equipment"
        verbose_name_plural = "equipment"

    def __str__(self):
        return f"{self.name} ({self.location})"
    
    status = models.CharField(
        verbose_name="estado",
        max_length=2,
        choices=StatusChoice,
        default="IN",
        blank=True,
        null=False,
    )
    criticality = models.CharField(
        verbose_name="criticidad",
        max_length=2,
        choices=CriticalityChoice,
        default="LO",
        blank=True,
        null=False,
    )
    location = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    brand = models.CharField(max_length=50, blank=True, null=True)
    model = models.CharField(max_length=50, blank=True, null=True)
    serial_number = models.CharField(max_length=100, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to='manuals/')