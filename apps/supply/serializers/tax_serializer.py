from rest_framework import serializers
from apps.supply.models.tax_model import Tax
from apps.supply.models.gross_tax_model import GrossTax
from apps.supply.models.income_tax_model import IncomeTax


class BaseTaxSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tax
        fields = ["id", "default_tax_rate", "start_date", "valid_until", "is_active"]


class GrossTaxSerializer(BaseTaxSerializer):
    class Meta(BaseTaxSerializer.Meta):
        model = GrossTax
        fields = BaseTaxSerializer.Meta.fields + ["supplier"]


class IncomeTaxSerializer(BaseTaxSerializer):
    code_regimen = serializers.CharField(source="code_regimen.code_regimen", read_only=True)

    class Meta(BaseTaxSerializer.Meta):
        model = IncomeTax
        fields = BaseTaxSerializer.Meta.fields + ["code_regimen", "tax_condition", "amount_not_subject"]