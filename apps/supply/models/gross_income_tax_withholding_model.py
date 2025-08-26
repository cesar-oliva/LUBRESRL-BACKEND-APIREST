
from django.db import models
from apps.supply.abstracts.withholding_base_abstract import AbstractWithholding
from apps.supply.enums.letter_type_choice_enum import LetterTypeChoice


class GrossIncomeTaxWithholding(AbstractWithholding):
    
    class Meta:
        app_label = "supply"
        verbose_name = "gross income tax withholding"
        verbose_name_plural = "gross income tax withholdings"

    def __str__(self):
        return f"Gross Income Tax - {self.amount} on {self.date}"

    letter_type = models.CharField(
            max_length=1,
            choices=LetterTypeChoice.choices,
            default=LetterTypeChoice.LETTER_A,
            verbose_name="tipo de letra",
            blank=True
    )
    place_of_issue = models.IntegerField(blank=False, default=0, verbose_name="lugar de emisión")
    number_receipt = models.IntegerField(blank=False, default=0, null=False, verbose_name="número de recibo")
    tax = models.DecimalField(
        default=0.00,
        max_digits=6,
        decimal_places=3,
        blank=False,
        null=False,
        verbose_name="alicuota",
    )