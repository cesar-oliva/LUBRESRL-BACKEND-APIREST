from rest_framework import viewsets
from apps.enterprise.models.workstationRotation import WorkstationRotation
from apps.enterprise.serializers.workstationRotation import SerializerWorkstationRotation

# Create your views here.
class WorkstationRotationViewSet(viewsets.ModelViewSet):
    queryset =WorkstationRotation.objects.all()
    serializer_class = SerializerWorkstationRotation
