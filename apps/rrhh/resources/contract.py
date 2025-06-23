from import_export import resources
from apps.rrhh.models.contract import Contract

class ContractResource(resources.ModelResource):

    class Meta:
        model = Contract