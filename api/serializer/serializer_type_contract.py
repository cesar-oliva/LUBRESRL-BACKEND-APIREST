from rest_framework import serializers
from api.models.models_type_contract import TypeContract

class SerializerTypeContract(serializers.ModelSerializer):
    class Meta:
        model = TypeContract
        fields = '__all__'