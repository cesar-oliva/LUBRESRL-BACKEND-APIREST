from rest_framework import serializers
from apps.enterprise.models.department import Department

class SerializerDepartment(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'