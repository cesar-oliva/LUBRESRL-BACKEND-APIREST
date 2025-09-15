from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.enums.tax_code_choice_enum import TaxCodeChoice  
from django.core.validators import MinValueValidator, MaxValueValidator

class Withholding(AbstractAudit):
    
    class Meta:
        app_label = "supply"
        verbose_name = "withholding"
        verbose_name_plural = "withholding"

    def __str__(self):
        return self.name
    
    tax_code = models.IntegerField(verbose_name="código de impuesto", unique=True, blank=True, null=True)
    name = models.CharField(verbose_name="descriptción", max_length=100, unique=True, blank=True, null=True)
    default_tax_rate = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, verbose_name="alícuota por defecto"
    )
    start_date = models.DateField(verbose_name="vigencia desde", blank=False, null=True)
    valid_until = models.DateField(
        verbose_name="vigente hasta",
        null=True,
        blank=True,
    )

    @property
    def is_active(self):
        from django.utils.timezone import now
        today = now().date()
        return (self.start_date <= today) and (self.valid_until is None or today <= self.valid_until)
    