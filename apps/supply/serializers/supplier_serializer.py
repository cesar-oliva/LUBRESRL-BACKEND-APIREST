from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.supply.services.supplier_service import SupplierService
from apps.common.utils.formatting_util import Formatter
from apps.supply.serializers.supplier_withholding_serializer import SupplierWithholdingSerializer
from apps.common.serializers.address_serializer import AddressSerializer   
from apps.supply.serializers.supplier_address_serializer import SupplierAddressSerializer
from apps.supply.serializers.supplier_regimen_serializer import SupplierRegimenSerializer


# ------------------------------
# SUPPLIER SERIALIZER
# ------------------------------
class SupplierSerializer(serializers.ModelSerializer):
    # Lectura
    tax_condition = serializers.SerializerMethodField(read_only=True)
    document_type = serializers.SerializerMethodField(read_only=True)

    # Relaciones nested
    addresses = SupplierAddressSerializer(many=True, read_only=True, source="supplier_addresses")
    withholdings = SupplierWithholdingSerializer(many=True, read_only=True, source="supplierwithholding_set")
    regimens = SupplierRegimenSerializer(many=True, read_only=True, source="supplier_regimens")
    # Escritura

    withholdings_input = SupplierWithholdingSerializer(
        many=True, write_only=True, required=False, source="withholdings"
    ) 
    regimens_input = serializers.ListField(
        child=serializers.CharField(), write_only=True, required=False
    )
    addresses_input = serializers.ListField(
        write_only=True, required=False, source="addresses"
    )
    
 

    class Meta:
        model = Supplier
        fields = [
            "document_number",
            "name",
            "tax_condition",
            "document_type",
            "addresses_input",  # write
            "addresses",       # nested read
            "regimens_input",  # write
            "regimens",        # nested read
            "withholdings_input",  # write
            "withholdings", # nested read
            "contact_person",
            "phone",
            "email",
            "website",
            "is_active",  
        ]

    # ------------------------------
    # REPRESENTACIÓN
    # ------------------------------
    def to_representation(self, instance):
        data = super().to_representation(instance)
        Formatter.capitalize_fields(data, ["name"], mode="title")
        return data

    def get_tax_condition(self, obj):
        return {"id": obj.tax_condition, "name": obj.get_tax_condition_display()}

    def get_document_type(self, obj):
        return {"id": obj.document_type, "name": obj.get_document_type_display()}

    # ------------------------------
    # CREATE / UPDATE delegados al service
    # ------------------------------
    def create(self, validated_data):
        regimens_data = validated_data.pop("regimens_input", [])
        addresses_data = validated_data.pop("addresses_input", [])
        withholdings_data = validated_data.pop("withholdings_input", [])
        service = SupplierService()
        return service.create_supplier(validated_data, regimens_data, withholdings_data,addresses_data )

    def update(self, instance, validated_data):
        print("valid",validated_data)
        regimens_data = validated_data.pop("regimens_input", [])
        addresses_data = validated_data.pop("addresses_input", [])
        withholdings_data = validated_data.pop("withholdings_input", [])
        return SupplierService().update_supplier(
            instance,
            validated_data,
            regimens_data,
            withholdings_data,
            addresses_data 
        )
