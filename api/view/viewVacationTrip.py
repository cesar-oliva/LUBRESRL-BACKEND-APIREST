from rest_framework import viewsets
from api.models.vacationTrip import VacationTrip
from api.serializer.serializerVacationTrip import SerializerVacationTrip

# Create your views here.
class VacationTripViewSet(viewsets.ModelViewSet):
    queryset =VacationTrip.objects.all()
    serializer_class = SerializerVacationTrip
