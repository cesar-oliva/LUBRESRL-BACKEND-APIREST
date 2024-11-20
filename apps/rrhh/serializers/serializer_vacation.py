from rest_framework import serializers
from rrhh.models.models_vacation import Vacation

class SerializerVacation(serializers.ModelSerializer):
    class Meta:
        model = Vacation
        fields = '__all__'