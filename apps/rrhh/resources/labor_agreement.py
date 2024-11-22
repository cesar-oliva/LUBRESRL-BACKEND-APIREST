from import_export import resources
from rrhh.models.labor_agreement import LaborAgreement

class LaborAgreementResource(resources.ModelResource):

    class Meta:
        model = LaborAgreement