from datetime import datetime
from rest_framework import serializers
from apps.rrhh.models.contract_model import Contract


class SerializerContract(serializers.ModelSerializer):

    class Meta:
        model = Contract
        fields = [
            "employee",
            "type_contract",
            "employment_agreement",
            "social_security",
            "start_date",
            "end_date",
            "is_active",
        ]
        depth = 3  # indica que debe mostrar las relaciones
