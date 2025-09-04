from django.db import models
from decimal import Decimal
from datetime import datetime
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.supply.models.withholding_model import Withholding
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.receipt_type_choice_enum import ReceiptTypeChoice
from apps.supply.models.supplier_withholding_model import SupplierWithholding


class AbstractWithholdingDocument(Withholding):
    class Meta:
        abstract = True
        ordering = ["-number"]

    def __str__(self):
        return str(self.number)

    supplier_withholding = models.ForeignKey(
        SupplierWithholding,
        on_delete=models.CASCADE,
        related_name="%(class)s_supplier_withholdings",
        blank=True, null=True,

    )
    number = models.CharField(
        max_length=16,
        unique=True,
        blank=True,
        verbose_name="número",
        validators=[
            MinLengthValidator(16),
            RegexValidator(r'^\d{16}$', message="El número debe tener exactamente 16 dígitos numéricos.")
        ],

    )
    issue_date = models.DateField(default=datetime.now, verbose_name="fecha de emisión")
    document_type = models.IntegerField(
        choices=DocumentTypeChoice.choices,
        default=DocumentTypeChoice.CUIT,
        validators=[
                MinValueValidator(0),
                MaxValueValidator(99)
            ],
        verbose_name="tipo de documento",
        blank=False
    )
    receipt_type = models.IntegerField(
        choices=ReceiptTypeChoice.choices,
        default=ReceiptTypeChoice.OTHER_DOCUMENTS,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(99)
        ],
        verbose_name="tipo de recibo",
        blank=False
    )
    amount = models.DecimalField(
        default=0.00,
        max_digits=15,
        decimal_places=2,
        blank=False,
        null=False,
        verbose_name="monto",
    )
    base_calculation = models.DecimalField(
        default=0.00,
        max_digits=15,
        decimal_places=2,
        blank=False,
        null=False,
        verbose_name="base de cálculo",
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
        if not self.number:
            branch_code = "0000"
            year = str(self.issue_date.year)

            count = self.__class__.objects.filter(
                number__startswith=f"{branch_code}{year}"
            ).count() + 1

            sequence = f"{count:04d}"  
            self.number = f"{branch_code}{year}{sequence}"

        if self.base_calculation and self.supplier_withholding:
            self.total_tax = (self.base_calculation * self.supplier_withholding.applied_tax_rate) / Decimal("100.0")
        else:
            self.total_tax = Decimal("0.00")

        super().save(*args, **kwargs)

    
    
    def get_year(self):
        return self.date.year

    def get_month(self):
        return self.date.month