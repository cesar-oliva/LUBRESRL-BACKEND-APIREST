from django.db import models
from apps.supply.abstracts.tax_base_abstract import AbstractTax
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from .withholding_model import Withholding


class IncomeTax(AbstractTax):
    class Meta:
        app_label = "supply"
        verbose_name = "income tax"
        verbose_name_plural = "income taxes"
        constraints = [
            models.UniqueConstraint(
                fields=["code_regimen", "tax_condition"],
                name="unique_regimen_condition"
            )
        ]
        indexes = [
            models.Index(
                fields=["code_regimen", "tax_condition"],
                name="idx_regimen_condition"
            )
        ]

    def __str__(self):
        return f"{self.code_regimen} - {self.get_tax_condition_display()}"

    code_regimen = models.ForeignKey(
        IncomeTaxRegimen,
        on_delete=models.CASCADE,
        to_field="code_regimen",
        related_name="taxes",
        verbose_name="régimen"
    )
    tax_condition = models.IntegerField(
        verbose_name="condición tributaria",
        choices=TaxConditionChoice.choices,
        default=TaxConditionChoice.REGISTERED,
    )
    amount_not_subject = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0.00,
        verbose_name="monto no sujeto"
    )
