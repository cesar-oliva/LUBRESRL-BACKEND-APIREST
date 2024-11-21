from import_export import resources
from common.models.models_address import Address

class AddressResource(resources.ModelResource):

    class Meta:
        model = Address