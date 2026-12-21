from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.supply.serializers.supplier_address_list_serializer import SupplierAddressListSerializer


class SupplierListSerializer(serializers.ModelSerializer):
    """
    Serializer de listado de Supplier.
    Versión liviana para list endpoint.
    """
    
    addresses = SupplierAddressListSerializer(
        source="supplier_addresses",
        many=True,
        read_only=True
    )
    tax_condition = serializers.SerializerMethodField()
    tax_payer = serializers.SerializerMethodField()
        
    class Meta:
        model = Supplier
        fields = "__all__"

    def get_tax_condition(self, obj):
        return {
            "id": obj.tax_condition,
            "name": obj.get_tax_condition_display()
        }
        
    def get_tax_payer(self, obj):
        return {
            "id": obj.tax_payer,
            "name": obj.get_tax_payer_display()
        }