from rest_framework import viewsets
from apps.sma.models.executionControl import ExecutionControl
from apps.sma.serializers.executionControl import SerializerExecutionControl

# Create your views here.
class ExecutionControlViewSet(viewsets.ModelViewSet):
    queryset = ExecutionControl.objects.all()
    serializer_class = SerializerExecutionControl
