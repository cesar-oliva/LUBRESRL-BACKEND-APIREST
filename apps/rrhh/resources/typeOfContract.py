from import_export import resources
from apps.rrhh.models.typeOfContract import TypeOfContract

class TypeOfContractResource(resources.ModelResource):

    class Meta:
        model = TypeOfContract