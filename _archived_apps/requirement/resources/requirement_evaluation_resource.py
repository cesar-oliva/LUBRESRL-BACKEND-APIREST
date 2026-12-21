from import_export import resources, fields
from apps.requirement.models.requirement_evaluation_model import (
    RequirementEvaluation,
)


class RequirementEvaluationResource(resources.ModelResource):

    class Meta:
        model = RequirementEvaluation
