from apps.rrhh.repositories.type_of_contract_repository import (
    TypeOfContractRepository,
)


class TypeOfContractService:

    @staticmethod
    def get_all_types():
        return TypeOfContractRepository.get_all()
