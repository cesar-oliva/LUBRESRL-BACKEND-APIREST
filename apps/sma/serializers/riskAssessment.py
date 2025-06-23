from datetime import datetime
from rest_framework import serializers
from apps.sma.models.riskAssessment import RiskAssessment

class SerializerRiskAssessment(serializers.ModelSerializer):
    
    class Meta:
        model = RiskAssessment
        fields = ['']
        depth = 2 # indica que debe mostrar las relaciones
        
    