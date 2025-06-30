from rest_framework import viewsets
from apps.sma.models.solution_planning_model import SolutionPlanning
from apps.sma.serializers.solution_planning_serializer import SerializerSolutionPlanning

# Create your views here.
class SolutionPlanningViewSet(viewsets.ModelViewSet):
    queryset = SolutionPlanning.objects.all()
    serializer_class = SerializerSolutionPlanning
