from django.db import models
from apps.rrhh.models.contract_model import Contract
from apps.abstract.models.audit_model import Audit

class ProcessArea(Audit):


    class Meta:
        app_label = 'sma'
        verbose_name = "Process Area"
        verbose_name_plural = "Processes Areas"

    def __str__(self):
        return self.name
    
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    responsible_employee = models.ForeignKey(
        Contract,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='process_areas_responsible'
    )

    
