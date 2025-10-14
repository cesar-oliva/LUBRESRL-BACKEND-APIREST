from rest_framework import serializers
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.common.utils.formatting_text_util import FormatterText


class IncomeTaxRegimenSerializer(serializers.ModelSerializer):
    class Meta:
        model = IncomeTaxRegimen
        fields = ["code_regimen", "description",]
        
        
    # ------------------------------
    # REPRESENTACIÓN
    # ------------------------------ 
    def to_representation(self, instance):
        data = super().to_representation(instance)
        if data:
            FormatterText.capitalize_fields(data, ['description'], mode='title')
        return data



