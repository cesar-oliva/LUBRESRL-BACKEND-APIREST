from import_export import resources
from apps.rrhh.models.contract_model import Contract


class ContractResource(resources.ModelResource):

    class Meta:
        model = Contract
