from rest_framework import serializers
from apps.enterprise.models.department_model import Department

class SerializerDepartment(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'