from rest_framework import serializers
from api.models.address import Address

class SerializerAddress(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'