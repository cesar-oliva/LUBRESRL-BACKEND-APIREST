from datetime import datetime
from rest_framework import serializers
from apps.sma.models.riskAnalysis import RiskAnalysis

class SerializerRiskAnalysis(serializers.ModelSerializer):
    
    class Meta:
        model = RiskAnalysis
        fields = ['']
        depth = 2 # indica que debe mostrar las relaciones
        
    