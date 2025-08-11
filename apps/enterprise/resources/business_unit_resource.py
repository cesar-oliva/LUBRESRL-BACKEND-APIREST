from import_export import resources
from apps.enterprise.models.business_unit_model import BusinessUnit


class BusinessUnitResource(resources.ModelResource):

    class Meta:
        model = BusinessUnit
