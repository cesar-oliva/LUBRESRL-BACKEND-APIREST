from django.db import models
from apps.common.models.address_model import Address
from apps.common.enums.address_type_choice_enum import AddressTypeChoice
from .supplier_model import Supplier


class SupplierAddress(models.Model):
    class Meta:
        app_label = "supply"
        verbose_name = "supplier address"
        verbose_name_plural = "supplier addresses"

    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='supplier_addresses')
    address = models.ForeignKey(Address, on_delete=models.CASCADE)

    address_type = models.CharField(
        max_length=2,
        choices=AddressTypeChoice.choices,
        default=AddressTypeChoice.TAX,
    )
    is_primary = models.BooleanField(default=False)

