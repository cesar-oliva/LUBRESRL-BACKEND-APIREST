from rest_framework import serializers
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.common.utils.formatting_util import Formatter


class IncomeTaxRegimenSerializer(serializers.ModelSerializer):
    class Meta:
        model = IncomeTaxRegimen
        fields = ["code_regimen", "description"]
        
    def to_representation(self, instance):
        data = super().to_representation(instance)
        if data:
            Formatter.capitalize_fields(data, ['description'], mode='title')
        return data



