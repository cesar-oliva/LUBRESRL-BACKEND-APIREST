from import_export import resources
from api.models.address import Address

class AddressResource(resources.ModelResource):

    class Meta:
        model = Address