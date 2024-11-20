from rest_framework import serializers
from rrhh.models.models_employee import Employee

class SerializerEmployee(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'
        depth = 1 # indica que debe mostrar las realaciones
