from import_export import resources
from rrhh.models.models_business_unit import BusinessUnit

class BusinessUnitResource(resources.ModelResource):

    class Meta:
        model = BusinessUnit