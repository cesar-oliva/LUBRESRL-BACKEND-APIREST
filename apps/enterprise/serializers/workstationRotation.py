from rest_framework import serializers
from apps.enterprise.models.workstationRotation import WorkstationRotation

class SerializerWorkstationRotation(serializers.ModelSerializer):
    class Meta:
        model = WorkstationRotation
        fields = '__all__'
        depth = 2