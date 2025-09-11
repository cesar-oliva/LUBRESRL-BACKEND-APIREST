from rest_framework import serializers
from apps.supply.models.tax_regimen_model import TaxRegimen
from apps.common.utils.formatting_util import Formatter

class TaxRegimenSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaxRegimen
        fields = ["id", "code_regimen", "description","exclusion_value"]
        
    def to_representation(self, instance):
        data = super().to_representation(instance)
        if data:
            Formatter.capitalize_fields(data, ['description'], mode='title')
        return data



