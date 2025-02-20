from import_export import resources
from sma.models.risk import Risk

class RiskResource(resources.ModelResource):

    class Meta:
        model = Risk