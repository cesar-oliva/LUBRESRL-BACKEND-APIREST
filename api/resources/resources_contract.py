from import_export import resources
from api.models.models_contract import Contract

class ContractResource(resources.ModelResource):

    class Meta:
        model = Contract