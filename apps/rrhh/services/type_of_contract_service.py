from django.db.models import QuerySet

from apps.rrhh.models.type_of_contract_model import TypeOfContract
from apps.rrhh.repositories.type_of_contract_repository import (
    TypeOfContractRepository,
)
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class TypeOfContractService:
    @staticmethod
    def get_all_types() -> QuerySet[TypeOfContract]:
        return TypeOfContractRepository(getCurrentTenant()).get_all()
