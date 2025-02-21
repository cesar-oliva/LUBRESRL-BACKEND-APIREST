from datetime import datetime
from rest_framework import serializers
from sma.models.task import Task

class SerializerTask(serializers.ModelSerializer):
    
    class Meta:
        model = Task
        fields = ['']
        depth = 2 # indica que debe mostrar las relaciones
        
    