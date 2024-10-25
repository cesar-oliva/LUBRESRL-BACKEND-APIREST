from rest_framework import serializers
from api.models.typeContract import TypeContract

class SerializerTypeContract(serializers.ModelSerializer):
    class Meta:
        model = TypeContract
        fields = '__all__'