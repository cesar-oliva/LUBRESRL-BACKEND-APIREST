from django.db import models
from apps.abstract.models.audit_base_model import AbstractAudit
from .fire_extinguisher_model import FireExtinguisher
from apps.enterprise.models.supplier_model import Supplier


class FireExtinguisherInspection(AbstractAudit):
    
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
        related_name='proveedor'
    )
    notes = models.TextField(verbose_name='observaciones', max_length=200, blank=True, null=True)
    result = models.CharField(
        max_length=50,
        choices=[
            ('Passed', 'Passed'),
            ('Requires Replacement', 'Requires Replacement'),
        ]
    )
    expiration_date = models.DateField(verbose_name='vencimiento',blank=True, null=True)