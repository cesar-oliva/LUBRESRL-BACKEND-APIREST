from django.db import transaction

from apps.rrhh.models.contract_model import Contract
from apps.rrhh.repositories.business_unit_sequence_repository import (
    BusinessUnitSequenceRepository,
)
from apps.rrhh.exceptions.business_unit_sequence_exception import (
    SequenceRangeExceeded,
)


class ContractDomainService:
    """
    Servicio de dominio de contratos.

    Responsabilidad:
        - Generación de legajo
        - Reglas de negocio
        - Consistencia de secuencias
    """

    @staticmethod
    def generate_employee_record_number(contract: Contract) -> str:
        """
        Genera legajo incremental por unidad + convenio.

        Formato:
            BU-CONVENIO-SECUENCIAL
        """

        # =========================
        # VALIDACIONES DE DOMINIO
        # =========================
        if not contract.business_unit:
            raise ValueError("El contrato requiere unidad de negocio.")

        if not contract.employment_agreement:
            raise ValueError("El contrato requiere convenio.")

        # =========================
        # BLOQUE CONCURRENTE
        # =========================
        with transaction.atomic():

            sequence = (
                BusinessUnitSequenceRepository
                .get_by_business_unit(contract.business_unit)
            )

            # obtener siguiente número
            if sequence.current_number == 0:
                next_number = sequence.start_number
            else:
                next_number = sequence.current_number + 1

            # validar rango
            if (
                sequence.end_number
                and next_number > sequence.end_number
            ):
                raise SequenceRangeExceeded(
                    f"Unidad {contract.business_unit} sin rango disponible"
                )

            # persistir secuencia
            sequence.current_number = next_number
            sequence.save(update_fields=["current_number"])

        # =========================
        # RETORNO FINAL
        # =========================
        return (
            f"{contract.business_unit.acronym}-"
            f"{contract.employment_agreement.code}-"
            f"{str(next_number).zfill(5)}"
        )

    @staticmethod
    def is_contract_active(contract: Contract) -> bool:
        """
        Determina estado activo del contrato.
        """

        if not contract.end_date:
            return True

        return contract.end_date > contract.start_date