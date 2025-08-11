from import_export import resources
from apps.sma.models.risk_assessment_model import RiskAssessment


class RiskAssessmentResource(resources.ModelResource):

    class Meta:
        model = RiskAssessment
