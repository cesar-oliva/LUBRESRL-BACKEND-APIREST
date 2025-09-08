from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.tenant.utils.tenant_context_util import getCurrentTenant
from django.db.models import Q


class VacationTripRepository:

    @staticmethod
    def get_all():
        return VacationTrip.objects.using(getCurrentTenant()).all()

    @staticmethod
    def get_approved_trips(vacation_summary):
        return vacation_summary.trips.filter(state="ap")

    @staticmethod
    def get_requested_trips(vacation_summary):
        return vacation_summary.trips.filter(state="pe")

    @staticmethod
    def get_approved_and_pending_trips(vacation_summary):
        return vacation_summary.trips.filter(Q(state="ap") | Q(state="as" ) | Q(state="pe" ))


    # ASIGNED = "AS", "ASIGNADA"
    # REQUESTED = "PE", "SOLICITADA"
    # APPROVED = "AP", "APROBADA"
    # REJECTED = "RE", "RECHAZADA"
    # CANCELLED = "CA", "CANCELADA"