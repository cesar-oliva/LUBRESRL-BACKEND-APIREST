from rest_framework import serializers
from rrhh.models.vacationTrip import VacationTrip
from rrhh.services.vacationTripService import VacationTripService

class SerializerVacationTrip(serializers.ModelSerializer):
    days_requested = serializers.SerializerMethodField()

    class Meta:
        model = VacationTrip
        fields = '__all__'  
        read_only_fields = ['days_requested']

    def get_days_requested(self, obj):
        return VacationTripService.number_of_days_requested(obj)