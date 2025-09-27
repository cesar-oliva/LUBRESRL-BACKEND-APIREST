from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.supply.services.supplier_service import SupplierService
from apps.common.utils.formatting_util import Formatter
from apps.supply.serializers.supplier_withholding_serializer import SupplierWithholdingSerializer
from apps.common.serializers.address_serializer import AddressSerializer   
from apps.supply.serializers.supplier_address_serializer import SupplierAddressSerializer


# ------------------------------
# SUPPLIER SERIALIZER
# ------------------------------
class SupplierSerializer(serializers.ModelSerializer):
    # Lectura
    tax_condition = serializers.SerializerMethodField(read_only=True)
    document_type = serializers.SerializerMethodField(read_only=True)
    regimens_detail = serializers.SerializerMethodField(read_only=True)
    withholdings_detail = serializers.SerializerMethodField(read_only=True)

    # Escritura
    regimens = serializers.ListField(
        child=serializers.CharField(), write_only=True, required=False
    )
    withholdings = SupplierWithholdingSerializer(
        many=True, write_only=True, required=False
    )
    # Addresses nested con relación intermedia
    addresses = SupplierAddressSerializer(
        source='supplier_addresses',  # reemplazar si tu related_name es distinto
        many=True,
        read_only=True
    )

    class Meta:
        model = Supplier
        fields = [
            "document_number",
            "name",
            "tax_condition",
            "document_type",
            "addresses",
            "regimens",       # write
            "regimens_detail",# read
            "withholdings",       # write
            "withholdings_detail",# read
            "is_active",
        ]
    
    def create(self, validated_data):
        regimens_data = validated_data.pop("regimens", [])
        withholdings_data = validated_data.pop("withholdings", [])
        service = SupplierService()
        return service.create_supplier(validated_data, regimens_data, withholdings_data)
    
    def update(self, instance, validated_data):
        # Extraer campos especiales
        regimens_data = validated_data.pop('regimens_data', None)
        withholdings_data = validated_data.pop('withholdings_data', None)

        # Llamar al service
        return SupplierService().update_supplier(
            instance,
            validated_data,
            regimens_data,
            withholdings_data
        )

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

    def get_regimens_detail(self, obj):
        return [
            {
                "code_regimen": sr.income_tax_regimen.code_regimen,
                "description": sr.income_tax_regimen.description,
            }
            for sr in obj.supplierregimen_set.select_related("income_tax_regimen").all()
        ]

    def get_withholdings_detail(self, obj):
        qs = obj.supplierwithholding_set.select_related(
            "withholding", "income_tax_regimen"
        ).all()
        result = []
        for w in qs:
            result.append({
                "withholding": w.withholding.tax_code,
                "withholding_name": w.withholding.name,
                "income_tax_regimen": {
                    "code_regimen": w.income_tax_regimen.code_regimen if w.income_tax_regimen else None,
                    "description": w.income_tax_regimen.description if w.income_tax_regimen else None,
                },
                "tax_detail": {
                    "id": w.id,
                    "default_tax_rate": str(w.default_tax_rate),
                    "start_date": w.start_date,
                    "valid_until": w.valid_until,
                    "is_active": w.is_active,
                    "supplier": str(obj.document_number),
                }
            })
        return result
    
 