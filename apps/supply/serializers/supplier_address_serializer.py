from apps.supply.models.supplier_address_model import SupplierAddress
from apps.common.serializers.address_serializer import AddressSerializer
from rest_framework import serializers

class SupplierAddressSerializer(serializers.ModelSerializer):
    address = AddressSerializer(read_only=True)  # nested address
    address_type_detail = serializers.SerializerMethodField() 
    is_primary = serializers.BooleanField()   

    class Meta:
        model = SupplierAddress
        fields = ["address", "address_type_detail", "is_primary"]
        
    
    def get_address_type_detail(self, obj):
        if obj.address_type:
            return {
                "id": obj.address_type,
                "name": obj.get_address_type_display()
            }
        return None