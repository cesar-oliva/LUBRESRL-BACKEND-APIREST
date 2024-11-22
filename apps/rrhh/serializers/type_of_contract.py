from rest_framework import serializers
from rrhh.models.type_of_contract import TypeOfContract

class SerializerTypeOfContract(serializers.ModelSerializer):
    class Meta:
        model = TypeOfContract
        fields = '__all__'