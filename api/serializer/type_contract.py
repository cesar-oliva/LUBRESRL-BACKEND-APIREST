from rest_framework import serializers
from api.models.type_contract import TypeContract

class SerializerTypeContract(serializers.ModelSerializer):
    class Meta:
        model = TypeContract
        fields = '__all__'