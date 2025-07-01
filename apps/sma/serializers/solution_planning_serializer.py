from datetime import datetime
from rest_framework import serializers
from apps.sma.models.solution_planning_model import SolutionPlanning

class SerializerSolutionPlanning(serializers.ModelSerializer):
    
    class Meta:
        model = SolutionPlanning
        fields = '__all__'
        depth = 2 # indica que debe mostrar las relaciones
        
    