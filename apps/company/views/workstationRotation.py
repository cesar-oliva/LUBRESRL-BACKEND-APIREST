from rest_framework import viewsets
from company.models.workstationRotation import WorkstationRotation
from company.serializers.workstationRotation import SerializerWorkstationRotation

# Create your views here.
class WorkstationRotationViewSet(viewsets.ModelViewSet):
    queryset =WorkstationRotation.objects.all()
    serializer_class = SerializerWorkstationRotation
