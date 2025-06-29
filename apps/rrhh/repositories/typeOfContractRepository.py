from apps.rrhh.models.typeOfContract import TypeOfContract
from apps.tenant.utils.tenant_context_util import getCurrentTenant

class TypeOfContractRepository:

    @staticmethod
    def get_all():
        return TypeOfContract.objects.using(getCurrentTenant()).all()