from rest_framework import viewsets
from apps.sma.models.risk_analysis_model import RiskAnalysis
from apps.sma.serializers.risk_analysis_serializer import (
    RiskAnalysisSerializer,
)


# Create your views here.
class RiskAnalysisViewSet(viewsets.ModelViewSet):
    queryset = RiskAnalysis.objects.all()
    serializer_class = RiskAnalysisSerializer
