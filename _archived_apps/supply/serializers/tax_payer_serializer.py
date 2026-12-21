from rest_framework import serializers
from apps.supply.enums.tax_payer_choice_enum import TaxPayerChoice

class TaxPayerSerializer(serializers.Serializer):
    id = serializers.CharField()
    name = serializers.CharField()