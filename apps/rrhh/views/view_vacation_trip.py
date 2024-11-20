from rest_framework import viewsets
from rrhh.models.models_vacation_trip import VacationTrip
from rrhh.serializers.serializer_vacation_trip import SerializerVacationTrip

# Create your views here.
class VacationTripViewSet(viewsets.ModelViewSet):
    queryset =VacationTrip.objects.all()
    serializer_class = SerializerVacationTrip
