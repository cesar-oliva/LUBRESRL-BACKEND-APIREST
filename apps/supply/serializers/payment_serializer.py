from rest_framework import serializers
from apps.supply.models.payment_model import Payment

class PaymentSerializer(serializers.Serializer):
    
     class Meta:
        model = Payment
        fields = "__all__"

