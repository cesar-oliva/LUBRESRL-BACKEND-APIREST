from rest_framework import serializers
from api.models.models_labor_agreement import LaborAgreement

class SerializerLaborAgreement(serializers.ModelSerializer):
    class Meta:
        model = LaborAgreement
        fields = '__all__'