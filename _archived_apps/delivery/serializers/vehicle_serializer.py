from rest_framework import serializers
from apps.delivery.models.vehicle_model import Vehicle


class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = "__all__"
