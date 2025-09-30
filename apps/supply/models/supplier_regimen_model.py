from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .income_tax_regimen_model import IncomeTaxRegimen
from .supplier_model import Supplier    


class SupplierRegimen(AbstractAudit):

    class Meta:
        app_label = "supply"
        verbose_name = "supplier regimen"
        verbose_name_plural = "supplier regimens"
        unique_together = ("supplier", "income_tax_regimen")

    def __str__(self):
        return f"{self.supplier} - {self.income_tax_regimen.description}"
    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name="proveedor",related_name='supplier_regimens')
    income_tax_regimen = models.ForeignKey(IncomeTaxRegimen, on_delete=models.CASCADE, verbose_name="régimen",blank=True, null=True)
    