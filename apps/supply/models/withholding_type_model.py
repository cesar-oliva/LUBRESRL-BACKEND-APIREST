from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit

class WithholdingType(AbstractAudit):
    
    class Meta:
        app_label = "supply"
        verbose_name = "withholding type"
        verbose_name_plural = "withholding types"

    def __str__(self):
        return self.name
    
    name = models.CharField(verbose_name="nombre", max_length=100, unique=True)
    description = models.TextField(verbose_name="descripción", blank=True, null=True)