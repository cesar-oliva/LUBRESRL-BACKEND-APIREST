from import_export import resources
from apps.common.models.zipcode_model import ZipCode


class ZipCodeResource(resources.ModelResource):

    class Meta:
        model = ZipCode
