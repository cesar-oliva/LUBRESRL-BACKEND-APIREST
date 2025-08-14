from rest_framework import serializers
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.services.vacation_trip_service import VacationTripService


class SerializerVacationTrip(serializers.ModelSerializer):
    days_requested = serializers.SerializerMethodField()

    class Meta:
        model = VacationTrip
        fields = "__all__"
        read_only_fields = ["days_requested"]

    def get_days_requested(self, obj):
        return VacationTripService.number_of_days_requested(obj)
