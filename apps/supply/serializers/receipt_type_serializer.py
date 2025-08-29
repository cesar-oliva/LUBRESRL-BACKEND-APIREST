from rest_framework import serializers
from apps.supply.enums.receipt_type_choice_enum import ReceiptTypeChoice

class ReceiptTypeSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()