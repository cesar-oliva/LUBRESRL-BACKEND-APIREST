from rest_framework import serializers
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice

class TaxConditionSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()