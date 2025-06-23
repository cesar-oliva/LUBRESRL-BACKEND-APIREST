from rest_framework import serializers
from apps.rrhh.models.typeOfContract import TypeOfContract

class SerializerTypeOfContract(serializers.ModelSerializer):
    class Meta:
        model = TypeOfContract
        fields = '__all__'