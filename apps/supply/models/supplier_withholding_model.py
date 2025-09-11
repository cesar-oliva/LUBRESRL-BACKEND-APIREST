from django.db import models
import calendar
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .withholding_model import Withholding
from .supplier_model import Supplier    
from .tax_regimen_model import TaxRegimen

class SupplierWithholding(AbstractAudit):

    class Meta:
        app_label = "supply"
        verbose_name = "supplier withholding"
        verbose_name_plural = "supplier withholdings"
        unique_together = ("supplier", "withholding")

    def __str__(self):
        return f"{self.supplier} - {self.withholding.name} ({self.applied_tax_rate}%)"
    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name="proveedor")
    withholding = models.ForeignKey(Withholding, on_delete=models.CASCADE, verbose_name="retención",blank=True, null=True)
    tax_regimen = models.ForeignKey(TaxRegimen, on_delete=models.CASCADE, verbose_name="Régimen",blank=True, null=True)
    applied_tax_rate = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, blank=False, null=False, verbose_name="alícuota aplicada"
    )
    start_date = models.DateField(verbose_name="vigencia desde", blank=False, null=True)
    valid_until = models.DateField(
        verbose_name="vigente hasta",
        null=True,
        blank=True,
    )
    is_exclusion = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.valid_until:
            if self.withholding and self.withholding.name.lower() == "ingresos brutos":
                if self.creation_date:
                    year = self.creation_date.year
                    month = self.creation_date.month
                    last_day = calendar.monthrange(year, month)[1]
                    self.valid_until = self.creation_date.replace(day=last_day).date()
            elif self.withholding and self.withholding.name.lower() == "ganancias":
                self.valid_until = None

        super().save(*args, **kwargs)