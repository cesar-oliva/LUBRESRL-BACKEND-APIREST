from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .supplier_withholding_model import SupplierWithholding
from django.core.exceptions import ValidationError

class TaxExemption(AbstractAudit):
    class Meta:
        app_label = "supply"
        verbose_name = "tax exemption"
        verbose_name_plural = "tax exemptions"


    supplier_withholding = models.ForeignKey(
        SupplierWithholding, on_delete=models.CASCADE, verbose_name="proveedor"
    )
    exclusion_percentage = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0.00,
        verbose_name="porcentaje de exclusión"
    )
    exclusion_start_date = models.DateField(verbose_name="fecha de inicio de exclusión", null=True)
    exclusion_expiration_date = models.DateField(verbose_name="fecha de expiración de exclusión", null=True)

    def __str__(self):
        return f"{self.exclusion_percentage}%"

    def clean(self):
        if self.exclusion_start_date is None or self.exclusion_expiration_date is None:
            return
        overlapping = TaxExemption.objects.filter(
            supplier_withholding=self.supplier_withholding,
            exclusion_start_date__lte=self.exclusion_expiration_date,
            exclusion_expiration_date__gte=self.exclusion_start_date,
        ).exclude(pk=self.pk)
        if overlapping.exists():
            raise ValidationError("Las fechas de exclusión se solapan con otro registro.")

    