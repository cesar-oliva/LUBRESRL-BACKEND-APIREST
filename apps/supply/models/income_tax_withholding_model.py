from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.supply.abstracts.withholding_document_base_abstract import AbstractWithholdingDocument
from apps.supply.enums.tax_code_choice_enum import TaxCodeChoice  
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice 
from apps.supply.enums.suspended_subjects_choice_enum import SuspendedSubjectsChoice
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice

class IncomeTaxWithholding(AbstractWithholdingDocument):

    class Meta:
        app_label = "supply"
        verbose_name = "income tax withholding"
        verbose_name_plural = "income tax withholdings"

    def __str__(self):
        return f"Income Tax - {self.amount} on {self.date}"
    
    tax_code = models.IntegerField(
            choices=TaxCodeChoice.choices,
            default=TaxCodeChoice.INCOME_TAX,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(9999)
            ],
            verbose_name="tipo de letra",
            blank=True
    )
    regime_code = models.IntegerField(
            choices=TaxCodeChoice.choices,
            default=TaxCodeChoice.INCOME_TAX,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(999)
            ],
            verbose_name="código de régimen",
            blank=True
    )
    transaction_code = models.IntegerField(
            choices=TaxCodeChoice.choices,
            default=TaxCodeChoice.INCOME_TAX,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(9)
            ],
            verbose_name="código de operación",
            blank=True
    )
    tax_condition = models.IntegerField(
            choices=TaxConditionChoice.choices,
            default=TaxConditionChoice.CONTRACT_MONTHLY,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(99)
            ],
            verbose_name="condición tributaria",
            blank=True
    )
    suspended_subjects = models.IntegerField(
            choices=SuspendedSubjectsChoice.choices,
            default=SuspendedSubjectsChoice.NONE,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(9)
            ],
            verbose_name="código de operación",
            blank=True
    )
    exclusion_percentage = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0.00,
        verbose_name="porcentaje de exclusión"
    )
    expiration_date = models.DateField(
        verbose_name="fecha de expiración",
        null=True,
    )
    withholdee_document_type = models.IntegerField(
        choices=DocumentTypeChoice.choices,
        default=DocumentTypeChoice.CUIT,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(99)
        ],
        verbose_name="tipo de documento",
        blank=True
    )
    withholdee_document_number = models.CharField(
        max_length=20,
        verbose_name="número de documento del retenido"
    )
    original_certificate_number = models.CharField(
        max_length=14,
        verbose_name="número de certificado original",
        blank=True,
        null=True
    )