from django.db import models
from django.utils.timezone import now
from django.utils import timezone
from decimal import Decimal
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
    income_tax_regimen = models.ForeignKey(IncomeTaxRegimen, on_delete=models.CASCADE, verbose_name="régimen", null=True, blank=True)
    default_tax_rate = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, verbose_name="alícuota por defecto"
    )
    start_date = models.DateField(verbose_name="vigencia desde", default=timezone.now)
    valid_until = models.DateField(
        verbose_name="vigente hasta",
        default=timezone.now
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
        
    
    @classmethod
    def get_applied_tax_rate(cls, document_number, withholding, regimen=None):
        today = now().date()
        ZERO = Decimal("0.000")

        try:
            supplier = Supplier.objects.get(document_number=document_number)
        except Supplier.DoesNotExist:
            return ZERO

        qs = cls.objects.filter(
            supplier=supplier,
            withholding=withholding,
            start_date__lte=today
        ).filter(
            models.Q(valid_until__gte=today) | models.Q(valid_until__isnull=True)
        )

        if regimen:
            qs = qs.filter(income_tax_regimen=regimen)

        withholding_entry = qs.first()
        if not withholding_entry:
            return ZERO

        base_rate = withholding_entry.default_tax_rate or ZERO

        tax_exemption = withholding_entry.tax_exemption
        if tax_exemption:
            start = tax_exemption.exclusion_start_date
            end = tax_exemption.exclusion_expiration_date

            if start and start <= today and (end is None or today <= end):
                exclusion_percentage = tax_exemption.exclusion_percentage or ZERO
                discount = (base_rate * exclusion_percentage) / Decimal("100.000")
                applied_rate = base_rate - discount
                return applied_rate.quantize(Decimal("0.001"))

        return base_rate.quantize(Decimal("0.001"))