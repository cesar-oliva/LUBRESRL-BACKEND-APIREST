from rest_framework import serializers
from apps.enterprise.models.business_unit_model import BusinessUnit


class BusinessUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessUnit
        fields = "__all__"
