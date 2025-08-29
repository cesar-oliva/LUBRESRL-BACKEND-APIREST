from rest_framework import serializers
from apps.supply.enums.tax_code_choice_enum import TaxCodeChoice

class TaxCodeSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()