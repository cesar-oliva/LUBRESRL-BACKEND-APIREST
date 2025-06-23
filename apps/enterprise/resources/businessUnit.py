from import_export import resources
from apps.enterprise.models.businessUnit import BusinessUnit

class BusinessUnitResource(resources.ModelResource):

    class Meta:
        model = BusinessUnit