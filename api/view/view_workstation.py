from rest_framework import viewsets
from api.models.models_workstation import Workstation
from api.serializer.serializer_workstation import SerializerWorkstation

# Create your views here.
class WorkstationViewSet(viewsets.ModelViewSet):
    queryset =Workstation.objects.all()
    serializer_class = SerializerWorkstation
