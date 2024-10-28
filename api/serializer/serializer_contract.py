from rest_framework import serializers
from api.models.models_contract import Contract

class SerializerContract(serializers.ModelSerializer):
    class Meta:
        model = Contract
        fields = '__all__'