from rest_framework import viewsets
from apps.rrhh.serializers.vacation_trip_serializer import (
    SerializerVacationTrip,
)
from apps.rrhh.services.vacation_trip_service import VacationTripService


class VacationTripViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerVacationTrip

    def get_queryset(self):
        return VacationTripService.get_all_vacation_trips()
