from rest_framework import viewsets
from api.models.workstation import Workstation
from api.serializer.serializerWorkstation import SerializerWorkstation

# Create your views here.
class WorkstationViewSet(viewsets.ModelViewSet):
    queryset =Workstation.objects.all()
    serializer_class = SerializerWorkstation
