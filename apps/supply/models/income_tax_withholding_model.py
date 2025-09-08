from django.db import models

from apps.supply.abstracts.withholding_document_base_abstract import AbstractWithholdingDocument
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice

class IncomeTaxWithholding(AbstractWithholdingDocument):

    class Meta:
        app_label = "supply"
        verbose_name = "income tax withholding"
        verbose_name_plural = "income tax withholdings"

    def __str__(self):
        return f"Income Tax -"
    
    