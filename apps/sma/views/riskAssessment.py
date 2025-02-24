from rest_framework import viewsets
from sma.models.riskAssessment import RiskAssessment
from sma.serializers.riskAssessment import SerializerRiskAssessment

# Create your views here.
class RiskAssessmentViewSet(viewsets.ModelViewSet):
    queryset = RiskAssessment.objects.all()
    serializer_class = SerializerRiskAssessment
