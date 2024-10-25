from import_export import resources
from api.models.laborAgreement import LaborAgreement

class LaborAgreementResource(resources.ModelResource):

    class Meta:
        model = LaborAgreement