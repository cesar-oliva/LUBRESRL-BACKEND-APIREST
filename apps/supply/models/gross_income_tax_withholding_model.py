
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
        return f"Gross Income Tax - {self.amount} {self.letter_type}-{self.place_of_issue}-{self.number_receipt}"

    letter_type = models.CharField(
            max_length=1,
            choices=LetterTypeChoice.choices,
            default=LetterTypeChoice.LETTER_A,
            verbose_name="tipo de letra",
            blank=True
    )
    place_of_issue = models.IntegerField(blank=False, default=0, verbose_name="lugar de emisión")
    number_receipt = models.IntegerField(blank=False, default=0, null=False, verbose_name="número de recibo")
    
    def save(self, *args, **kwargs):
        if not self.supplier_withholding:
            # Buscar el SupplierWithholdingType con withholding_type = "Ingresos Brutos"
            try:
                self.supplier_withholding = SupplierWithholding.objects.get(
                    supplier=self.supplier_withholding.supplier,  # si tenés el supplier
                    withholding__name="ingresos brutos"
                )
            except SupplierWithholding.DoesNotExist:
                raise ValueError("No existe SupplierWithholding con tipo 'Ingresos Brutos'")
        super().save(*args, **kwargs)