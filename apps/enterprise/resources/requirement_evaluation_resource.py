from import_export import resources
from apps.enterprise.models.requirement_evaluation_model import (
    RequirementEvaluation,
)


class RequirementEvaluationResource(resources.ModelResource):

    class Meta:
        model = RequirementEvaluation
