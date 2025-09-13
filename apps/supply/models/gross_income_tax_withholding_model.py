
from django.db import models
from apps.supply.abstracts.withholding_document_base_abstract import AbstractWithholdingDocument


class GrossIncomeTaxWithholding(AbstractWithholdingDocument):
    
    class Meta:
        app_label = "supply"
        verbose_name = "gross income tax withholding"
        verbose_name_plural = "gross income tax withholdings"

    def __str__(self):
        return f"Gross Income Tax "

