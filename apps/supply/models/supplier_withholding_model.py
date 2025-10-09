from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .withholding_model import Withholding
from .supplier_model import Supplier  
from .income_tax_regimen_model import IncomeTaxRegimen  
from .tax_exemption_model import TaxExemption


class SupplierWithholding(AbstractAudit):

    class Meta:
        app_label = "supply"
        verbose_name = "supplier withholding"
        verbose_name_plural = "supplier withholdings"
        unique_together = ("supplier", "withholding", "income_tax_regimen")

    def __str__(self):
        return f"{self.supplier} - {self.withholding.name}"
    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name="proveedor",related_name="supplier_withholdings")
    withholding = models.ForeignKey(Withholding, on_delete=models.CASCADE, verbose_name="retención")
    income_tax_regimen = models.ForeignKey(IncomeTaxRegimen, on_delete=models.CASCADE, verbose_name="régimen", null=True)
    default_tax_rate = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, verbose_name="alícuota por defecto"
    )
    start_date = models.DateField(verbose_name="vigencia desde", blank=False, null=True)
    valid_until = models.DateField(
        verbose_name="vigente hasta",
        null=True,
        blank=True,
    )
    tax_exemption = models.ForeignKey(TaxExemption, on_delete=models.CASCADE, verbose_name="excepción",null=True,
        blank=True,)


    @property
    def is_active(self):
        from django.utils.timezone import now
        today = now().date()
        return (self.start_date <= today) and (self.valid_until is None or today <= self.valid_until)
   
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        