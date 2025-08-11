from rest_framework import viewsets
from apps.sma.models.risk_assessment_model import RiskAssessment
from apps.sma.serializers.risk_assessment_serializer import (
    RiskAssessmentSerializer,
)


# Create your views here.
class RiskAssessmentViewSet(viewsets.ModelViewSet):
    queryset = RiskAssessment.objects.all()
    serializer_class = RiskAssessmentSerializer
