from import_export import resources
from api.models.business_unit import BusinessUnit

class BusinessUnitResource(resources.ModelResource):

    class Meta:
        model = BusinessUnit