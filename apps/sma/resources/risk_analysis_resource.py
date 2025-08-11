from import_export import resources
from apps.sma.models.risk_analysis_model import RiskAnalysis


class RiskAnalysisResource(resources.ModelResource):

    class Meta:
        model = RiskAnalysis
