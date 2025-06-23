from import_export import resources
from apps.sma.models.riskAssessment import RiskAssessment

class RiskAssessmentResource(resources.ModelResource):

    class Meta:
        model = RiskAssessment