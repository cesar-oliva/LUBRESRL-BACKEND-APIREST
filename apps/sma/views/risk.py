from rest_framework import viewsets
from sma.models.risk import Risk
from sma.serializers.risk import SerializerRisk

# Create your views here.
class RiskViewSet(viewsets.ModelViewSet):
    queryset = Risk.objects.all()
    serializer_class = SerializerRisk
