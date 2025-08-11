from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class VacationTripRepository:

    @staticmethod
    def get_all():
        return VacationTrip.objects.using(getCurrentTenant()).all()
