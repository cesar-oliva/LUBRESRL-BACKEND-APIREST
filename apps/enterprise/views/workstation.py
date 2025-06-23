from rest_framework import viewsets
from apps.enterprise.models.workstation import Workstation
from apps.enterprise.serializers.workstation import SerializerWorkstation

# Create your views here.
class WorkstationViewSet(viewsets.ModelViewSet):
    queryset =Workstation.objects.all()
    serializer_class = SerializerWorkstation
