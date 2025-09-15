
from apps.supply.abstracts.withholding_document_base_abstract import AbstractWithholdingDocument


class IncomeTaxWithholding(AbstractWithholdingDocument):

    class Meta:
        app_label = "supply"
        verbose_name = "income tax withholding"
        verbose_name_plural = "income tax withholdings"

    def __str__(self):
        return f"Income Tax -"
    
    