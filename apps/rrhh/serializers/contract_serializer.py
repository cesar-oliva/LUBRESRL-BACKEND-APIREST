from datetime import datetime
from rest_framework import serializers
from apps.rrhh.models.contract_model import Contract


class SerializerContract(serializers.ModelSerializer):
    employee_name = serializers.SerializerMethodField()
    employee_cuit = serializers.SerializerMethodField()

    class Meta:
        model = Contract
        fields = [
            "id",
            "employee_record_number",
            "business_unit",
            "employee",
            "type_contract",
            "employment_agreement",
            "social_security",
            "start_date",
            "end_date",
            "is_active",
            "employee_name",
            "employee_cuit",
        ]
        read_only_fields = ["id", "employee_record_number", "employee_name", "employee_cuit", "is_active"]
        depth = 3  # indica que debe mostrar las relaciones

    def get_employee_name(self, obj):
        if obj.employee:
            return obj.employee.get_full_name()
        return None

    def get_employee_cuit(self, obj):
        if obj.employee:
            return obj.employee.cuil
        return None
