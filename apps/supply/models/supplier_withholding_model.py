from django.db import models
import calendar
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .withholding_model import Withholding
from .tax_model import Tax
from .supplier_model import Supplier    


class SupplierWithholding(AbstractAudit):

    class Meta:
        app_label = "supply"
        verbose_name = "supplier withholding"
        verbose_name_plural = "supplier withholdings"
        unique_together = ("supplier", "withholding")

    def __str__(self):
        return f"{self.supplier} - {self.withholding.name})"
    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name="proveedor")
    withholding = models.ForeignKey(Withholding, on_delete=models.CASCADE, verbose_name="retención",blank=True, null=True)
    Tax = models.ForeignKey(Tax, on_delete=models.CASCADE, verbose_name="alicuota",blank=True, null=True)