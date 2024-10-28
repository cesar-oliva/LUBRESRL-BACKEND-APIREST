from rest_framework import viewsets
from api.models.models_vacation_trip import VacationTrip
from api.serializer.serializer_vacation_trip import SerializerVacationTrip

# Create your views here.
class VacationTripViewSet(viewsets.ModelViewSet):
    queryset =VacationTrip.objects.all()
    serializer_class = SerializerVacationTrip
