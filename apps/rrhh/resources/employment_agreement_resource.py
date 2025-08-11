from import_export import resources
from apps.rrhh.models.employment_agreement_model import EmploymentAgreement


class EmploymentAgreementResource(resources.ModelResource):

    class Meta:
        model = EmploymentAgreement
