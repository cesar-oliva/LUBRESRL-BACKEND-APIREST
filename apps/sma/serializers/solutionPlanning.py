from datetime import datetime
from rest_framework import serializers
from apps.sma.models.solutionPlanning import SolutionPlanning

class SerializerSolutionPlanning(serializers.ModelSerializer):
    
    class Meta:
        model = SolutionPlanning
        fields = ['']
        depth = 2 # indica que debe mostrar las relaciones
        
    