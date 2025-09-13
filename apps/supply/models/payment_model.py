# apps/supply/models/payment_model.py

from datetime import timezone
from django.db import models
from decimal import Decimal
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.supplier_model import Supplier
from django.core.validators import MinLengthValidator, RegexValidator
from apps.supply.enums.letter_type_choice_enum import LetterTypeChoice
from apps.supply.enums.receipt_type_choice_enum import ReceiptTypeChoice
from apps.supply.models.supplier_withholding_model import SupplierWithholding


class Payment(AbstractAudit):

    class Meta:
        app_label = "supply"
        verbose_name = "payment"
        verbose_name_plural = "payments"

    def __str__(self):
        return f"Pago {self.id} - {self.supplier.name}"

    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name="payments")

    issue_date = models.DateField(verbose_name="fecha de emisión", null=True, blank=True)

    voucher_number = models.CharField(
        max_length=16,
        blank=True,
        verbose_name="número",
    )

    receipt_type = models.IntegerField(
        choices=ReceiptTypeChoice.choices,
        default=ReceiptTypeChoice.OTHER_DOCUMENTS,
        verbose_name="tipo de recibo"
    )

    letter_type = models.CharField(
        max_length=1,
        choices=LetterTypeChoice.choices,
        default=LetterTypeChoice.LETTER_A,
        verbose_name="tipo de letra",
        blank=True
    )

    code_place_of_issue = models.IntegerField(default=0, verbose_name="lugar de emisión")
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="monto total", null=True, blank=True)
    taxable_base = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="base imponible", null=True, blank=True)
    net_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="importe neto", null=True, blank=True, editable=False )

    payment_method = models.CharField(max_length=50, verbose_name="forma de pago", blank=True, null=True)

    is_processed = models.BooleanField(default=False)

    def update_net_amount(self):
        total_withholdings = sum(
            w.total_tax for w in self.gross_income_withholdings.all()
        )
        self.net_amount = (self.amount or 0) - total_withholdings
        self.save(update_fields=["net_amount"])

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)  # primero guardamos el pago
        
 
        
        
    
