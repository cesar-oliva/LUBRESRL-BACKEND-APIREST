from rest_framework import serializers
from apps.supply.models.supplier_model import Supplier
from apps.supply.services.supplier_service import SupplierService
from apps.common.utils.formatting_text_util import FormatterText
from apps.common.enums.address_type_choice_enum import AddressTypeChoice
from apps.common.serializers.address_serializer import AddressSerializer
from apps.supply.serializers.supplier_address_serializer import SupplierAddressSerializer
from apps.supply.serializers.supplier_withholding_serializer import SupplierWithholdingSerializer
from apps.supply.serializers.income_tax_regimen_serializer import IncomeTaxRegimenSerializer
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.supply.enums.suspended_subjects_choice_enum import SuspendedSubjectsChoice
from apps.supply.enums.tax_payer_choice_enum import TaxPayerChoice
from rest_framework.exceptions import ValidationError

# ------------------------------
# SUPPLIER SERIALIZER
# ------------------------------
class SupplierSerializer(serializers.ModelSerializer):
    service = SupplierService()
    withholdings = SupplierWithholdingSerializer(source='supplier_withholdings', many=True, read_only=True)
    addresses = SupplierAddressSerializer(many=True, write_only=True, required=False)
    regimens = serializers.PrimaryKeyRelatedField(
        queryset=IncomeTaxRegimen.objects.all(),
        many=True,
        write_only=True,
        required=False
    )
    
    class Meta:
        model = Supplier
        fields = [
            "document_type",
            "document_number",
            "name",
            "tax_condition",
            "tax_payer",
            "suspended_subjects",
            "regimens",
            "addresses",
            "withholdings",
            "contact_person",
            "phone",
            "email",
            "website",
            "creation_date",
            "updated_date",
            "is_active",  
        ]

    # ------------------------------
    # REPRESENTACIÓN
    # ------------------------------
    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['document_type'] = {
            "id": DocumentTypeChoice(instance.document_type).value, 
            "name": DocumentTypeChoice(instance.document_type).label
        }
        data['tax_condition'] = {
            "id": TaxConditionChoice(instance.tax_condition).value,
            "name": TaxConditionChoice(instance.tax_condition).label,
        }
        data['tax_payer'] = {
            "id": TaxPayerChoice(instance.tax_payer).value,
            "name": TaxPayerChoice(instance.tax_payer).label
        }
        data['suspended_subjects'] = SuspendedSubjectsChoice(instance.suspended_subjects).label
        supplier_addresses = instance.supplier_addresses.select_related('address')
        data['addresses'] = [
            {
                "is_primary": sa.is_primary,
                "address_type": {
                    "id": AddressTypeChoice(sa.address_type).value,
                    "name": AddressTypeChoice(sa.address_type).label,
                },
                "address": AddressSerializer(sa.address).data,
            }
            for sa in supplier_addresses
        ]
        supplier_regimens = instance.supplier_regimens.select_related('income_tax_regimen')
        data['regimens'] = [
            IncomeTaxRegimenSerializer(sa.income_tax_regimen).data
            for sa in supplier_regimens
        ]
        FormatterText.capitalize_fields(data, ["name", "contact_person"], mode="title")
        return data
    
    # ------------------------------
    # CREATE / UPDATE delegados al service
    # ------------------------------
    def create(self, validated_data):
        supplier_addresses_data = validated_data.pop('addresses', [])
        supplier_regimens_data = validated_data.pop('regimens', [])
        return self.service.create_supplier(
                                    validated_data, 
                                    supplier_addresses_data, 
                                    supplier_regimens_data)

    def update(self, instance, validated_data):
        supplier_addresses_data = validated_data.pop('addresses', None)
        instance = super().update(instance, validated_data)

        if supplier_addresses_data is not None:
            self.service.update_supplier_addresses(instance, supplier_addresses_data)

        return instance