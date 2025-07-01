from datetime import datetime
from rest_framework import serializers
from apps.sma.models.task_to_do_model import TaskToDo

class SerializerTaskToDo(serializers.ModelSerializer):
    
    class Meta:
        model = TaskToDo
        fields = '__all__'
        depth = 2 # indica que debe mostrar las relaciones
        
    