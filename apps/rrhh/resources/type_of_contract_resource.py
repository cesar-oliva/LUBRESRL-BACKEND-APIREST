from import_export import resources
from apps.rrhh.models.type_of_contract_model import TypeOfContract


class TypeOfContractResource(resources.ModelResource):

    class Meta:
        model = TypeOfContract
