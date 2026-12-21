from rest_framework import serializers
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.services.vacation_summary_service import VacationSummaryService


class SerializerVacationSummary(serializers.ModelSerializer):
    total_requested_days_aproved_value = serializers.SerializerMethodField()
    total_requested_days_pendding_value = serializers.SerializerMethodField()
    remaining_days_value = serializers.SerializerMethodField()

    class Meta:
        model = VacationSummary
        fields = (
            "contract",
            "period",
            "total_vacation_days",
            "total_requested_days_aproved_value",
            "total_requested_days_pendding_value",
            "remaining_days_value",
            "trips",
        )
        depth = 1

    def get_total_requested_days_aproved_value(self, obj):
        return VacationSummaryService.calculate_total_requested_days_approved_value(
            obj
        )

    def get_total_requested_days_pendding_value(self, obj):
        return VacationSummaryService.calculate_total_requested_days_pending_value(
            obj
        )

    def get_remaining_days_value(self, obj):
        return VacationSummaryService.calculate_total_remaining_days_value(obj)
