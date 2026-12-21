from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier

class SupplierAddressListSerializer(serializers.ModelSerializer):
    raw_address = serializers.CharField(source="address.raw_address", read_only=True)
    
    class Meta:
        model = Supplier
        fields = ["raw_address",]