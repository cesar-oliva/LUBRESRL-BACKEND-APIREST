from import_export import resources
from rrhh.models.employment_agreement import EmploymentAgreement

class EmploymentAgreementResource(resources.ModelResource):

    class Meta:
        model = EmploymentAgreement