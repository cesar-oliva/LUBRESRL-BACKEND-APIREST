

class ContractService:
    """
    Servicio central de negocio para Contract.

    Responsabilidad:
        - Antigüedad
        - Legajo (si lo reimplementas ahí)
        - Reglas de contratos
    """

    @staticmethod
    def get_antique(contract):
        from apps.rrhh.services.antique_calculator_service import StandardAntiqueCalculator

        if contract.is_active or not contract.end_date:
            return StandardAntiqueCalculator.calculate_antique_standard(
                contract.start_date
            )

        return StandardAntiqueCalculator.calculate_antique_standard(
            contract.start_date,
            contract.end_date
        )