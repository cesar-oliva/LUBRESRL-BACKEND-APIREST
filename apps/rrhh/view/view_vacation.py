from rest_framework import viewsets
from rrhh.models.models_vacation import Vacation
from rrhh.serializers.serializer_vacation import SerializerVacation

# Create your views here.
class VacationViewSet(viewsets.ModelViewSet):
    queryset =Vacation.objects.all()
    serializer_class = SerializerVacation
