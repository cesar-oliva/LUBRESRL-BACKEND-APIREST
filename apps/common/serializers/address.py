from rest_framework import serializers
from common.models.address import Address

class SerializerAddress(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'