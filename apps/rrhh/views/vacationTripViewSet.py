from rest_framework import viewsets
from apps.rrhh.serializers.vacationTrip import SerializerVacationTrip
from apps.rrhh.services.vacationTripService import VacationTripService

class VacationTripViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerVacationTrip

    def get_queryset(self):
        return VacationTripService.get_all_vacation_trips()
