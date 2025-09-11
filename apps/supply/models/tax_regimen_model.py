from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.supplier_model import Supplier


class TaxRegimen(AbstractAudit):
    class Meta:
        app_label = "supply"
        verbose_name = "tax regimen"
        verbose_name_plural = "tax regimens"

    def __str__(self):
        return self.description
    
    code_regimen = models.CharField(max_length=50, verbose_name="código")
    description = models.CharField(max_length=150, verbose_name="descripción")
    exclusion_value = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0.00,
        verbose_name="valor de exclusión"
    )
