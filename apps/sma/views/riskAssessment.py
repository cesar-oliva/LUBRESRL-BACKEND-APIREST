from rest_framework import viewsets
from apps.sma.models.riskAssessment import RiskAssessment
from apps.sma.serializers.riskAssessment import SerializerRiskAssessment

# Create your views here.
class RiskAssessmentViewSet(viewsets.ModelViewSet):
    queryset = RiskAssessment.objects.all()
    serializer_class = SerializerRiskAssessment
