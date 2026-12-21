from datetime import date
from typing import Any

from django.db.models import QuerySet

from apps.rrhh.models.contract_model import Contract
from apps.rrhh.repositories.contract_repository import ContractRepository
from apps.rrhh.services.antique_calculator_service import (
    StandardAntiqueCalculator,
)
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class ContractService:
    @staticmethod
    def get_all_contracts() -> QuerySet[Contract]:
        return ContractRepository(getCurrentTenant()).get_all()

    @staticmethod
    def get_active_contracts() -> QuerySet[Contract]:
        return ContractRepository(getCurrentTenant()).get_active()

    @staticmethod
    def get_total_contract_count() -> int:
        return ContractRepository(getCurrentTenant()).count_all()

    @staticmethod
    def get_contracts_by_type(type_id: int) -> QuerySet[Contract]:
        return ContractRepository(getCurrentTenant()).get_by_type(type_id)

    @staticmethod
    def get_expired_contracts() -> QuerySet[Contract]:
        return ContractRepository(getCurrentTenant()).get_expired()

    @staticmethod
    def get_contracts_active_between(
        start: date, end: date
    ) -> QuerySet[Contract]:
        return ContractRepository(getCurrentTenant()).get_active_between_dates(
            start, end
        )

    @staticmethod
    def get_contract_count_by_status() -> QuerySet[dict[str, Any]]:
        return ContractRepository(getCurrentTenant()).count_by_status()

    @staticmethod
    def get_antique(obj: Contract) -> int:
        if obj.is_active or not obj.end_date:
            return StandardAntiqueCalculator.calculate_antique_standard(
                obj.start_date
            )
        return StandardAntiqueCalculator.calculate_antique_standard(
            obj.start_date, obj.end_date
        )
