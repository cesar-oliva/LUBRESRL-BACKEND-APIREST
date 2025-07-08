from django.db import models
from apps.abstract.models.audit_model import Audit
from .fire_extinguisher_model import FireExtinguisher


class FireExtinguisherInspection(Audit):
    
    def __str__(self):
        return f"{self.extinguisher.serial_number} - {self.result}"

    class Meta:
        ordering = ['inspection_date']
        
    extinguisher = models.ForeignKey(
        FireExtinguisher,
        on_delete=models.CASCADE,
        related_name='inspections'
    )
    inspection_date = models.DateField(verbose_name='reprueba',)
    notes = models.TextField(verbose_name='detalle',blank=True, null=True)
    result = models.CharField(
        max_length=50,
        choices=[
            ('Passed', 'Passed'),
            ('Requires Replacement', 'Requires Replacement'),
        ]
    )