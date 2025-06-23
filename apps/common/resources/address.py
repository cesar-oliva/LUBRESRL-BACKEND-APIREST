from import_export import resources
from apps.common.models.address import Address

class AddressResource(resources.ModelResource):

    class Meta:
        model = Address