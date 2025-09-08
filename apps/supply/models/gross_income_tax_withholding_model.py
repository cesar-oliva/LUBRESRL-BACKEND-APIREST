
from django.db import models
from apps.supply.abstracts.withholding_document_base_abstract import AbstractWithholdingDocument
from apps.supply.enums.letter_type_choice_enum import LetterTypeChoice
from apps.supply.models.supplier_withholding_model import SupplierWithholding


class GrossIncomeTaxWithholding(AbstractWithholdingDocument):
    
    class Meta:
        app_label = "supply"
        verbose_name = "gross income tax withholding"
        verbose_name_plural = "gross income tax withholdings"

    def __str__(self):
        return f"Gross Income Tax "

