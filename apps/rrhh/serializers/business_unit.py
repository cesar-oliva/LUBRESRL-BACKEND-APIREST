from rest_framework import serializers
from rrhh.models.business_unit import BusinessUnit

class SerializerBusinessUnit(serializers.ModelSerializer):
    class Meta:
        model = BusinessUnit
        fields = '__all__'