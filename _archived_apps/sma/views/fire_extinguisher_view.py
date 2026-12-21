from rest_framework import viewsets
from apps.sma.models.fire_extinguisher_model import FireExtinguisher
from apps.sma.serializers.fire_extinguisher_serializer import (
    FireExtinguisherSerializer,
)


# Create your views here.
class ExecutionControlViewSet(viewsets.ModelViewSet):
    queryset = FireExtinguisher.objects.all()
    serializer_class = FireExtinguisherSerializer
