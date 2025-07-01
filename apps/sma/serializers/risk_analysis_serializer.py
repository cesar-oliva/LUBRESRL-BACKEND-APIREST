from datetime import datetime
from rest_framework import serializers
from apps.sma.models.risk_analysis_model import RiskAnalysis

class SerializerRiskAnalysis(serializers.ModelSerializer):
    
    class Meta:
        model = RiskAnalysis
        fields = '__all__'
        depth = 2 # indica que debe mostrar las relaciones
        
    