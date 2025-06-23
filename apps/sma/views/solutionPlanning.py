from rest_framework import viewsets
from apps.sma.models.solutionPlanning import SolutionPlanning
from apps.sma.serializers.solutionPlanning import SerializerSolutionPlanning

# Create your views here.
class SolutionPlanningViewSet(viewsets.ModelViewSet):
    queryset = SolutionPlanning.objects.all()
    serializer_class = SerializerSolutionPlanning
