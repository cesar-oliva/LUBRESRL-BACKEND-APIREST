from django.db import models
from apps.supply.abstracts.company_base_abstract import AbstractCompany
from .income_tax_regimen_model import IncomeTaxRegimen
from apps.common.models.address_model import Address
from .withholding_model import Withholding
from rest_framework import serializers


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
    
    addresses = models.ManyToManyField(
        Address,
        through="supply.SupplierAddress",
        related_name="supplier_addresses",
    )
    
    withholdings = models.ManyToManyField(
        Withholding,
        through='supply.SupplierWithholding',
        related_name='%(class)s_withholdings',
    )
    
    regimens = models.ManyToManyField(
        IncomeTaxRegimen,
        through='supply.SupplierRegimen',
        related_name='%(class)s_regimens',
    )
    
    
    def get_withholding_tax_rates(self):
        """
        Devuelve un diccionario con las retenciones y sus alícuotas (porcentajes)
        asociados a este proveedor.
        """
        retentions = self.supplierwithholding_set.select_related("withholding", "tax")

        result = []
        for sw in retentions:
            result.append({
                "withholding": sw.withholding.name,
                "default_tax_rate": sw.tax.default_tax_rate if sw.tax else None,
                "valid_until": sw.tax.valid_until if sw.tax else None, 
            })

        return result
    
    def validate_addresses(self, value):
        if not value or len(value) == 0:
            raise serializers.ValidationError("At least one address is required.")
        return value
        
   
