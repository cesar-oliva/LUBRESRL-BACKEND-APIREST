from rest_framework import serializers
from apps.supply.models.supplier_withholding_model import SupplierWithholding

class SupplierWithholdingSerializer(serializers.ModelSerializer):
    withholding_name = serializers.CharField(source='withholding.name', read_only=True)
    withholding_tax_code = serializers.CharField(source='withholding.tax_code', read_only=True)
    code_regimen = serializers.CharField(source='tax_regimen.code_regimen', read_only=True)
    description = serializers.CharField(source='tax_regimen.description', read_only=True)
    exclusion_value = serializers.DecimalField(source='tax_regimen.exclusion_value', max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = SupplierWithholding
        fields = [
            'id',
            'withholding',
            'withholding_tax_code',
            'withholding_name',
            'applied_tax_rate',
            'start_date',
            'valid_until',
            'is_exclusion',
            'tax_regimen',
            'code_regimen',
            'description',
            'exclusion_value',
        ]