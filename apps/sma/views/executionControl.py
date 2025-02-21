from rest_framework import viewsets
from sma.models.executionControl import ExecutionControl
from sma.serializers.executionControl import SerializerExecutionControl

# Create your views here.
class ExecutionControlViewSet(viewsets.ModelViewSet):
    queryset = ExecutionControl.objects.all()
    serializer_class = SerializerExecutionControl
