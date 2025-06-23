from rest_framework import serializers
from apps.rrhh.models.employmentAgreement import EmploymentAgreement

class SerializerEmploymentAgreement(serializers.ModelSerializer):
    class Meta:
        model = EmploymentAgreement
        fields = '__all__'