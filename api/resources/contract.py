from import_export import resources
from api.models.contract import Contract

class ContractResource(resources.ModelResource):

    class Meta:
        model = Contract