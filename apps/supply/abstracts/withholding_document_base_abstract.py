from django.db import models
from decimal import Decimal
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.payment_model import Payment
from apps.supply.models.withholding_model import Withholding


class AbstractWithholdingDocument(AbstractAudit):
    class Meta:
        abstract = True
        ordering = ["-number"]

    def __str__(self):
        return str(self.number)

    
    withholding = models.OneToOneField(
        Withholding,
        on_delete=models.CASCADE,
        related_name='%(class)s_withholdings',
        primary_key=True,
        default=1 
    )
    
    original_certificate_number = models.CharField(
        max_length=14,
        verbose_name="certificado original",
        blank=True,
        null=True
    )
    
    payment = models.ForeignKey(
        Payment,
        on_delete=models.CASCADE,
        related_name='%(class)s_payments',
        null=True, blank=True
    )

    applied_tax_rate = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, blank=False, null=False, verbose_name="alícuota aplicada"
    )
    total_tax = models.DecimalField(
        default=0.00,
        max_digits=15,
        decimal_places=2,
        verbose_name="total retenido"
    )

    def save(self, *args, **kwargs):
        if not self.original_certificate_number:
            branch_code = "0000"
            year = str(self.payment.issue_date.year)

            count = self.__class__.objects.filter(
                original_certificate_number__startswith=f"{branch_code}{year}"
            ).count() + 1

            sequence = f"{count:04d}"  
            self.original_certificate_number = f"{branch_code}{year}{sequence}"

        super().save(*args, **kwargs)

    
    
    def get_year(self):
        return self.date.year

    def get_month(self):
        return self.date.month