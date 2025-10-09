from apps.supply.models.supplier_address_model import SupplierAddress
from apps.common.serializers.address_serializer import AddressSerializer
from apps.common.enums.address_type_choice_enum import AddressTypeChoice
from rest_framework import serializers

class SupplierAddressSerializer(serializers.ModelSerializer):
    address = AddressSerializer()
    is_primary = serializers.BooleanField(default=False)

    class Meta:
        model = SupplierAddress
        exclude = ['supplier']
        
    # ------------------------------
    # REPRESENTACIÓN
    # ------------------------------
    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['address_type'] = {
            "id": AddressTypeChoice.choices(instance.address_type).value,
            "name": AddressTypeChoice.choices(instance.address_type).label,
        }
        return data
