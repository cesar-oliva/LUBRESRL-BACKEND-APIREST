from import_export import resources
from rrhh.models.employmentAgreement import EmploymentAgreement

class EmploymentAgreementResource(resources.ModelResource):

    class Meta:
        model = EmploymentAgreement