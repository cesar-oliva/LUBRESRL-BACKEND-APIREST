from rest_framework import viewsets
from apps.enterprise.models.workstation_rotation_model import (
    WorkstationRotation,
)
from apps.enterprise.serializers.workstation_rotation_serializer import (
    WorkstationRotationSerializer,
)


# Create your views here.
class WorkstationRotationViewSet(viewsets.ModelViewSet):
    queryset = WorkstationRotation.objects.all()
    serializer_class = WorkstationRotationSerializer
