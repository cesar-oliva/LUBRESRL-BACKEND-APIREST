from rest_framework import serializers
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.serializers.withholding_serializer import WithholdingSerializer
from apps.supply.serializers.tax_exemption_serializer import TaxExemptionSerializer
from apps.supply.serializers.income_tax_regimen_serializer import IncomeTaxRegimenSerializer


class SupplierWithholdingSerializer(serializers.ModelSerializer):
    withholding = WithholdingSerializer(read_only=True)
    income_tax_regimen = IncomeTaxRegimenSerializer(read_only=True)
    tax_exemption = TaxExemptionSerializer(read_only=True)

    class Meta:
        model = SupplierWithholding
        fields = [
            "id",
            "withholding",
            "income_tax_regimen",
            "default_tax_rate",
            "start_date",
            "valid_until",
            "tax_exemption"
        ]

