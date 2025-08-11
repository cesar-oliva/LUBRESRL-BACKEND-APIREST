from apps.rrhh.repositories.typeOfContractRepository import (
    TypeOfContractRepository,
)


class TypeOfContractService:

    @staticmethod
    def get_all_types():
        return TypeOfContractRepository.get_all()
