from rest_framework import serializers
from apps.rrhh.models.type_of_contract_model import TypeOfContract


class SerializerTypeOfContract(serializers.ModelSerializer):
    class Meta:
        model = TypeOfContract
        fields = "__all__"
