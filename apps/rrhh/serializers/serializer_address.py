from rest_framework import serializers
from rrhh.models.models_address import Address

class SerializerAddress(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'