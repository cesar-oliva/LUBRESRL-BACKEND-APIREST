from rest_framework import serializers
from apps.common.models.address_model import Address


class SerializerAddress(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = "__all__"
