from apps.rrhh.repositories.contract_repository import ContractRepository
from apps.rrhh.services.antique_calculator_service import (
    StandardAntiqueCalculator,
)


class ContractService:

    @staticmethod
    def get_all_contracts():
        return ContractRepository.get_all()

    @staticmethod
    def get_active_contracts():
        return ContractRepository.get_active()

    @staticmethod
    def get_total_contract_count():
        return ContractRepository.count_all()

    @staticmethod
    def get_contracts_by_type(type_id):
        return ContractRepository.get_by_type(type_id)

    @staticmethod
    def get_expired_contracts():
        return ContractRepository.get_expired()

    @staticmethod
    def get_contracts_active_between(start, end):
        return ContractRepository.get_active_between_dates(start, end)

    @staticmethod
    def get_contract_count_by_status():
        return ContractRepository.count_by_status()

    @staticmethod
    def get_antique(obj):
        if obj.is_active or not obj.end_date:
            return StandardAntiqueCalculator.calculate_antique_standard(
                obj.start_date
            )
        return StandardAntiqueCalculator.calculate_antique_standard(
            obj.start_date, obj.end_date
        )
