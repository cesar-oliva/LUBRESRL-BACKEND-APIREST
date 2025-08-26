from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .withholding_type_model import WithholdingType
from .supplier_model import Supplier    

class SupplierWithholding(AbstractAudit):

    class Meta:
        app_label = "supply"
        verbose_name = "supplier withholding"
        verbose_name_plural = "supplier withholdings"
        unique_together = ("supplier", "withholding_type")

    def __str__(self):
        return f"{self.supplier} - {self.withholding_type.name} ({self.tax}%)"
    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name="proveedor")
    withholding_type = models.ForeignKey(WithholdingType, on_delete=models.CASCADE, verbose_name="tipo de retención")
    condition = models.CharField(default="SP", max_length=4, blank=False, null=False)
    tax = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, blank=False, null=False
    )  