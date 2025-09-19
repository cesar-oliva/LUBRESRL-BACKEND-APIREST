from rest_framework import serializers

from apps.supply.enums.receipt_type_choice_enum import ReceiptTypeChoice
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.letter_type_choice_enum import LetterTypeChoice
from apps.supply.enums.tax_code_choice_enum import TaxCodeChoice
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.common.utils.formatting_util import Formatter

class ChoiceOptionSerializer(serializers.Serializer):
    id = serializers.CharField() 
    name = serializers.CharField()
    
class IncomeTaxRegimenSerializer(serializers.ModelSerializer):
    class Meta:
        model = IncomeTaxRegimen
        fields = ["code_regimen", "description"]

    def to_representation(self, instance):
        data = super().to_representation(instance)
        if data:
            Formatter.capitalize_fields(data, ["description"], mode="title")
        return data

class SupplierChoicesSerializer(serializers.Serializer):
    receipt_types = ChoiceOptionSerializer(many=True)
    document_types = ChoiceOptionSerializer(many=True)
    letter_types = ChoiceOptionSerializer(many=True)
    tax_codes = ChoiceOptionSerializer(many=True)
    tax_conditions = ChoiceOptionSerializer(many=True)
    income_tax_regimens = IncomeTaxRegimenSerializer(many=True)
