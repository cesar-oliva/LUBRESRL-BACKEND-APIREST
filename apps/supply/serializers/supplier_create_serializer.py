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
# SUPPLIER CREATE SERIALIZER
# ------------------------------
class SupplierCreateSerializer(serializers.ModelSerializer):    
    withholdings = SupplierWithholdingSerializer(
        source='supplier_withholdings',
        many=True,
        read_only=True
    )
    addresses = SupplierAddressSerializer(many=True, required=False, write_only=True)
    regimens = serializers.PrimaryKeyRelatedField(
        queryset=IncomeTaxRegimen.objects.all(),
        many=True,
        required=False,
        write_only=True
    )
    class Meta:
        model = Supplier
        fields = "__all__"
