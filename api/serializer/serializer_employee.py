from rest_framework import serializers
from api.models.models_employee import Employee

class SerializerEmployee(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'

