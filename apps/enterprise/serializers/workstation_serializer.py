from rest_framework import serializers
from apps.enterprise.models.workstation_model import Workstation

class SerializerWorkstation(serializers.ModelSerializer):
    class Meta:
        model = Workstation
        fields = '__all__'