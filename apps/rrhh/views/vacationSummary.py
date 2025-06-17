from rest_framework import viewsets
from rrhh.models.vacationTrip import VacationTrip
from rrhh.serializers.vacationTrip import SerializerVacationTrip

# Create your views here.
class VacationTripViewSet(viewsets.ModelViewSet):
    queryset =VacationTrip.objects.all()
    serializer_class = SerializerVacationTrip
