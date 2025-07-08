from datetime import datetime
from rest_framework import serializers
from apps.sma.models.risk_assessment_model import RiskAssessment

class RiskAssessmentSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = RiskAssessment
        fields = '__all__'
        depth = 2 # indica que debe mostrar las relaciones
        
    