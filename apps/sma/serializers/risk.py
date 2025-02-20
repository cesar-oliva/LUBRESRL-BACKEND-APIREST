from datetime import datetime
from rest_framework import serializers
from sma.models.risk import Risk

class SerializerRisk(serializers.ModelSerializer):
    
    class Meta:
        model = Risk
        fields = ['']
        depth = 2 # indica que debe mostrar las relaciones
        
    