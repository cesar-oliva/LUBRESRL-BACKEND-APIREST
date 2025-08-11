from rest_framework import viewsets
from apps.enterprise.models.workstation_model import Workstation
from apps.enterprise.serializers.workstation_serializer import (
    WorkstationSerializer,
)


# Create your views here.
class WorkstationViewSet(viewsets.ModelViewSet):
    queryset = Workstation.objects.all()
    serializer_class = WorkstationSerializer
