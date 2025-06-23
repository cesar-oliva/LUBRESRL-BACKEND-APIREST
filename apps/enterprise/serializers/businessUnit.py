from rest_framework import serializers
from apps.enterprise.models.businessUnit import BusinessUnit

class SerializerBusinessUnit(serializers.ModelSerializer):
    class Meta:
        model = BusinessUnit
        fields = '__all__'