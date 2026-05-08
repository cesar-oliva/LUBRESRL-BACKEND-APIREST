from apps.rrhh.repositories.contract_repository import ContractRepository

class ContractQueryService:
    """
    Servicio de consultas de contratos.

    Responsabilidad:
        - SOLO lectura
        - Delegar al repository
        - No contiene reglas de negocio
    """

    @staticmethod
    def get_all():
        return ContractRepository.get_all()

    @staticmethod
    def get_active():
        return ContractRepository.get_active()

    @staticmethod
    def get_by_type(type_id):
        return ContractRepository.get_by_type(type_id)

    @staticmethod
    def get_expired():
        return ContractRepository.get_expired()

    @staticmethod
    def count_all():
        return ContractRepository.count_all()

    @staticmethod
    def count_by_status():
        return ContractRepository.count_by_status()

    @staticmethod
    def get_between_dates(start, end):
        return ContractRepository.get_active_between_dates(start, end)