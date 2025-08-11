from rest_framework import serializers
from apps.rrhh.models.employment_agreement_model import EmploymentAgreement


class SerializerEmploymentAgreement(serializers.ModelSerializer):
    class Meta:
        model = EmploymentAgreement
        fields = "__all__"
