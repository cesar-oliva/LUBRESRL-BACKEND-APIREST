from import_export import resources
from apps.sma.models.solutionPlanning import SolutionPlanning

class SolutionPlanningResource(resources.ModelResource):

    class Meta:
        model = SolutionPlanning