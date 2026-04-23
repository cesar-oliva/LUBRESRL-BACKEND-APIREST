from apps.supply.models.supplier_address_model import SupplierAddress
from apps.common.serializers.address_serializer import AddressSerializer
from apps.common.enums.address_type_choice_enum import AddressTypeChoice
from rest_framework import serializers

class SupplierAddressSerializer(serializers.ModelSerializer):
    address = AddressSerializer(read_only=True)

    class Meta:
        model = SupplierAddress
        exclude = ['supplier']
        

    
    

