from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.enums.tax_code_choice_enum import TaxCodeChoice  
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from django.core.validators import MinValueValidator, MaxValueValidator

class TaxExemption(AbstractAudit):
    class Meta:
        app_label = "supply"
        verbose_name = "tax exemption"
        verbose_name_plural = "tax exemptions"

    def __str__(self):
        return self.exclusion_percentage
    
    supplier_withholding = models.ForeignKey(SupplierWithholding, on_delete=models.CASCADE, verbose_name="proveedor")
    exclusion_percentage = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0.00,
        verbose_name="porcentaje de exclusión"
    )
    exclusion_start_date = models.DateField(
        verbose_name="fecha de inicio de exclusión",
        null=True,
    )
    exclusion_expiration_date = models.DateField(
        verbose_name="fecha de expiración de exclusión",
        null=True,
    )
 
    