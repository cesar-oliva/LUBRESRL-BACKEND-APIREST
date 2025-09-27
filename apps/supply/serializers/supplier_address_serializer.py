from apps.supply.models.supplier_address_model import SupplierAddress
from apps.common.serializers.address_serializer import AddressSerializer
from rest_framework import serializers

class SupplierAddressSerializer(serializers.ModelSerializer):
    address = AddressSerializer(read_only=True)  # nested address
    address_type = serializers.CharField()      
    is_primary = serializers.BooleanField()   

    class Meta:
        model = SupplierAddress
        fields = ["address", "address_type", "is_primary"]