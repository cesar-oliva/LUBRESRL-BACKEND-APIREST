from import_export import resources
from apps.sma.models.solution_planning_model import SolutionPlanning


class SolutionPlanningResource(resources.ModelResource):

    class Meta:
        model = SolutionPlanning
