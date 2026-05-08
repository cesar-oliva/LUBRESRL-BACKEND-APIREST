from apps.rrhh.models.business_unit_sequence_model import (
    BusinessUnitSequence,
)

class BusinessUnitSequenceRepository:

    @staticmethod
    def get_by_business_unit(business_unit):
        return (
            BusinessUnitSequence.objects
            .select_for_update()
            .get(business_unit=business_unit)
        )
    