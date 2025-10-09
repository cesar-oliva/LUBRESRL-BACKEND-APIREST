
from rest_framework import serializers
from apps.supply.models.supplier_regimen_model import SupplierRegimen

class SupplierRegimenSerializer(serializers.ModelSerializer):
    code_regimen = serializers.CharField(source='income_tax_regimen.code_regimen', read_only=True)
    description = serializers.CharField(source='income_tax_regimen.description', read_only=True)

    class Meta:
        model = SupplierRegimen
        fields = ['code_regimen', 'description']
        
