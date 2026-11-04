from rest_framework import serializers
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.services.vacation_summary_service import VacationSummaryService
from apps.rrhh.serializers.contract_serializer import SerializerContract
from apps.rrhh.serializers.vacation_trip_serializer import SerializerVacationTrip


class SerializerVacationSummary(serializers.ModelSerializer):
    contract = SerializerContract()
    trips = SerializerVacationTrip(many=True, read_only=True)
    total_requested_days_aproved_value = serializers.SerializerMethodField()
    total_requested_days_pendding_value = serializers.SerializerMethodField()
    remaining_days_value = serializers.SerializerMethodField()

    class Meta:
        model = VacationSummary
        fields = (
            "id",
            "contract",
            "period",
            "total_vacation_days",
            "total_requested_days_aproved_value",
            "total_requested_days_pendding_value",
            "remaining_days_value",
            "trips",
        )
        read_only_fields = ("id",)
        depth = 1

    def get_total_requested_days_aproved_value(self, obj):
        return VacationSummaryService.calculate_total_requested_days_aproved_value(
            obj
        )

    def get_total_requested_days_pendding_value(self, obj):
        return VacationSummaryService.calculate_total_requested_days_pendding_value(
            obj
        )

    def get_remaining_days_value(self, obj):
        return VacationSummaryService.calculate_total_remaining_days_value(obj)
