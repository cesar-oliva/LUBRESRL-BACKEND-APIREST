from rest_framework import viewsets
from api.models.models_vacation import Vacation
from api.serializer.serializer_vacation import SerializerVacation

# Create your views here.
class VacationViewSet(viewsets.ModelViewSet):
    queryset =Vacation.objects.all()
    serializer_class = SerializerVacation
