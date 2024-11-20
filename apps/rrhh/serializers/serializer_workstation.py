from rest_framework import serializers
from rrhh.models.models_workstation import Workstation

class SerializerWorkstation(serializers.ModelSerializer):
    class Meta:
        model = Workstation
        fields = '__all__'