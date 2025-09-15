from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .withholding_model import Withholding
from .tax_model import Tax
from .supplier_model import Supplier    


class SupplierWithholding(AbstractAudit):

    class Meta:
        app_label = "supply"
        verbose_name = "supplier withholding"
        verbose_name_plural = "supplier withholdings"
        unique_together = ("supplier", "withholding", "tax")

    def __str__(self):
        return f"{self.supplier} - {self.withholding.name})"
    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name="proveedor")
    withholding = models.ForeignKey(Withholding, on_delete=models.CASCADE, verbose_name="retención")
    tax = models.ForeignKey(Tax, on_delete=models.CASCADE, verbose_name="impuesto", null=True, blank=True)