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
# SUPPLIER DETAIL SERIALIZER
# ------------------------------
class SupplierDetailSerializer(serializers.ModelSerializer):
    """
    Serializer de Detalle de Supplier.
    Versión completa para details endpoint.
    """
    document_type = serializers.SerializerMethodField()
    tax_condition = serializers.SerializerMethodField()
    tax_payer = serializers.SerializerMethodField()
    suspended_subjects = serializers.SerializerMethodField()

    withholdings = SupplierWithholdingSerializer(
        source='supplier_withholdings',
        many=True,
        read_only=True
    )

    addresses = serializers.SerializerMethodField()
    regimens = serializers.SerializerMethodField()

    class Meta:
        model = Supplier
        fields = "__all__"

    def get_document_type(self, obj):
        return {
            "id": obj.document_type,
            "name": obj.get_document_type_display()
        }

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

    def get_suspended_subjects(self, obj):
        return obj.get_suspended_subjects_display()

    def get_addresses(self, obj):
        return SupplierAddressSerializer(
            obj.supplier_addresses.all().select_related("address"),
            many=True
        ).data

    def get_regimens(self, obj):
        return IncomeTaxRegimenSerializer(
            obj.supplier_regimens.all().select_related("income_tax_regimen"),
            many=True
        ).data