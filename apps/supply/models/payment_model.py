from django.db import models
from django.utils import timezone
from django.db.models import Sum
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .supplier_model import Supplier
from apps.supply.enums.letter_type_choice_enum import LetterTypeChoice
from apps.supply.enums.receipt_type_choice_enum import ReceiptTypeChoice
from apps.common.utils.format_voucher_number_util import format_voucher_number

class Payment(AbstractAudit):

    class Meta:
        app_label = "supply"
        verbose_name = "payment"
        verbose_name_plural = "payments"

    def __str__(self):
        return f"Pago {self.id} - {self.supplier.name}"

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        to_field="document_number",  
        related_name="payments"
    )
    issue_date = models.DateField(default=timezone.now, verbose_name="fecha de emisión")
    receipt_type = models.IntegerField(
        choices=ReceiptTypeChoice.choices,
        default=ReceiptTypeChoice.PAYMENT_ORDER,
        verbose_name="tipo de recibo"
    )
    letter_type = models.CharField(
        max_length=1,
        choices=LetterTypeChoice.choices,
        default=LetterTypeChoice.LETTER_A,
        verbose_name="tipo de letra",
        blank=True
    )
    place_of_issue = models.IntegerField(default=0, verbose_name="lugar de emisión")
    voucher_number = models.CharField(
        max_length=8,
        verbose_name="número",
        default= '00000001'
    )
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="monto total", default=0.00)
    net_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="importe neto", default=0.00)
    taxable_base = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="base imponible", editable=False, default=0.00)   
    payment_method = models.CharField(max_length=50, verbose_name="forma de pago",default='')
    is_processed = models.BooleanField(default=False)
       

    def save(self, *args, **kwargs):
        if self.voucher_number:
            self.voucher_number = format_voucher_number(self.voucher_number)
        super().save(*args, **kwargs)


    @property
    def total_retentions(self):
        return sum(r.amount for r in self.retentions.all())

    @property
    def final_amount(self):
        return self.amount - self.total_retentions
    
    
    @staticmethod
    def get_accumulated_base() -> float:
        first_day_of_month = timezone.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        accumulated_base = Payment.objects.filter(
            issue_date__gte=first_day_of_month
        ).aggregate(Sum('taxable_base'))['taxable_base__sum']
        return accumulated_base or 0.0
