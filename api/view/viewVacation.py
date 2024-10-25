from rest_framework import viewsets
from api.models.vacation import Vacation
from api.serializer.serializerVacation import SerializerVacation

# Create your views here.
class VacationViewSet(viewsets.ModelViewSet):
    queryset =Vacation.objects.all()
    serializer_class = SerializerVacation
