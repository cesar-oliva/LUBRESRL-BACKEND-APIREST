from rest_framework import serializers
from rrhh.models.contract import Contract

class SerializerContract(serializers.ModelSerializer):
    class Meta:
        model = Contract
        fields = '__all__'
        depth = 2 # indica que debe mostrar las realaciones