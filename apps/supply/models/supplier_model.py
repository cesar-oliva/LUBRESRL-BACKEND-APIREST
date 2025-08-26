from django.db import models
from apps.supply.abstracts.company_base_abstract import AbstractCompany
from .withholding_type_model import WithholdingType


class Supplier(AbstractCompany):
    
    class Meta:
        app_label = "supply"
        verbose_name = "supplier"
        verbose_name_plural = "suppliers"
        ordering = [
            "name",
        ]

    def __str__(self):
        return f"{self.name}"
    
    withholdings = models.ManyToManyField(
        WithholdingType,
        through='supply.SupplierWithholding',
        related_name='suppliers'
    )
    
   
