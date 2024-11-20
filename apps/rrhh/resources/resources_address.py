from import_export import resources
from rrhh.models.models_address import Address

class AddressResource(resources.ModelResource):

    class Meta:
        model = Address