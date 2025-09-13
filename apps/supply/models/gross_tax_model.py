from django.db import models
from apps.supply.models.tax_model import Tax
from apps.supply.models.supplier_model import Supplier
from apps.supply.enums.taxpayer_type_choice_enum import TaxPayerTypeChoice


class GrossTax(Tax):
    class Meta:
        app_label = "supply"
        verbose_name = "gross tax"
        verbose_name_plural = "gross taxes"
        constraints = [
            models.UniqueConstraint(
                fields=["supplier", "tax_payer"],
                name="unique_tax_payer"
            )
        ]
        indexes = [
            models.Index(
                fields=["supplier", "tax_payer"],
                name="idx_tax_payer"
            )
        ]

    def __str__(self):
        return f"{self.code_regimen} - {self.get_tax_condition_display()}"

    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name="proveedor")
    tax_payer = models.CharField(
        max_length=2,
        verbose_name="Tipo de convenio",
        choices=TaxPayerTypeChoice.choices,
        default=TaxPayerTypeChoice.LOCAL_AGREEMENT,
    )