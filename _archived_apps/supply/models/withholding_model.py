from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit

class Withholding(AbstractAudit):
    
    class Meta:
        app_label = "supply"
        verbose_name = "withholding"
        verbose_name_plural = "withholding"

    def __str__(self):
        return self.name
    
    tax_code = models.IntegerField(verbose_name="código de impuesto", primary_key=True)
    name = models.CharField(verbose_name="descriptción", max_length=100, unique=True, blank=True, null=True)
    default_tax_rate = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, verbose_name="alícuota por defecto"
    )
