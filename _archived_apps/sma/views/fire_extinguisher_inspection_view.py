from rest_framework import viewsets
from apps.sma.models.fire_extinguisher_inspection_model import (
    FireExtinguisherInspection,
)
from apps.sma.serializers.fire_extinguisher_inspection_serializer import (
    FireExtinguisherInspectionSerializer,
)


# Create your views here.
class ExecutionControlViewSet(viewsets.ModelViewSet):
    queryset = FireExtinguisherInspection.objects.all()
    serializer_class = FireExtinguisherInspectionSerializer
