from rest_framework import viewsets
from rrhh.models.workstation import Workstation
from rrhh.serializers.workstation import SerializerWorkstation

# Create your views here.
class WorkstationViewSet(viewsets.ModelViewSet):
    queryset =Workstation.objects.all()
    serializer_class = SerializerWorkstation
