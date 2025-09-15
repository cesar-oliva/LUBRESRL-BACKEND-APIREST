from django.db import models
from .tax_model import Tax
from .income_tax_regimen_model import IncomeTaxRegimen
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from .withholding_model import Withholding


class IncomeTax(Tax):
    class Meta:
        app_label = "supply"
        verbose_name = "income tax"
        verbose_name_plural = "income taxes"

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

    @property
    def is_active(self):
        from django.utils.timezone import now
        today = now().date()
        return (self.start_date <= today) and (self.valid_until is None or today <= self.valid_until)