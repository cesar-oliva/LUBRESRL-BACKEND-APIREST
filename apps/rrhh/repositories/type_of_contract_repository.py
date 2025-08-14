from apps.rrhh.models.type_of_contract_model import TypeOfContract
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class TypeOfContractRepository:

    @staticmethod
    def get_all():
        return TypeOfContract.objects.using(getCurrentTenant()).all()
