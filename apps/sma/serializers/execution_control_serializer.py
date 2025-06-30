from datetime import datetime
from rest_framework import serializers
from apps.sma.models.execution_control_model import ExecutionControl

class SerializerExecutionControl(serializers.ModelSerializer):
    
    class Meta:
        model = ExecutionControl
        fields = ['']
        depth = 2 # indica que debe mostrar las relaciones
        
    