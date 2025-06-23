from rest_framework import viewsets
from apps.sma.models.riskAnalysis import RiskAnalysis
from apps.sma.serializers.riskAnalysis import SerializerRiskAnalysis

# Create your views here.
class RiskAnalysisViewSet(viewsets.ModelViewSet):
    queryset = RiskAnalysis.objects.all()
    serializer_class = SerializerRiskAnalysis
