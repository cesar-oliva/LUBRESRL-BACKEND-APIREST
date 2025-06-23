from datetime import datetime
from rest_framework import serializers
from apps.sma.models.taskToDo import TaskToDo

class SerializerTaskToDo(serializers.ModelSerializer):
    
    class Meta:
        model = TaskToDo
        fields = ['']
        depth = 2 # indica que debe mostrar las relaciones
        
    