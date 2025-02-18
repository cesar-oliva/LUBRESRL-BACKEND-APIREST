from rest_framework import serializers
from rrhh.models.employment_agreement import EmploymentAgreement

class SerializerEmploymentAgreement(serializers.ModelSerializer):
    class Meta:
        model = EmploymentAgreement
        fields = '__all__'