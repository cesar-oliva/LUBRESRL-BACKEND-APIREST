from rest_framework import viewsets
from apps.sma.models.execution_control_model import ExecutionControl
from apps.sma.serializers.execution_control_serializer import SerializerExecutionControl

# Create your views here.
class ExecutionControlViewSet(viewsets.ModelViewSet):
    queryset = ExecutionControl.objects.all()
    serializer_class = SerializerExecutionControl
