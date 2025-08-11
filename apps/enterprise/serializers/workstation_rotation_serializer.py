from rest_framework import serializers
from apps.enterprise.models.workstation_rotation_model import (
    WorkstationRotation,
)


class WorkstationRotationSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkstationRotation
        fields = "__all__"
        depth = 2
