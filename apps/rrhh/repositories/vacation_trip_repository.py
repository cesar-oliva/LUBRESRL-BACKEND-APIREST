from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.tenant.utils.tenant_context_util import getCurrentTenant
from django.db.models import Q

class VacationTripRepository:

    @staticmethod
    def get_all():
        return VacationTrip.objects.using(getCurrentTenant()).all()
    
    
    @staticmethod
    def get_approved_trips(vacation_summary):
        return vacation_summary.trips.filter(state="AP")

    @staticmethod
    def get_requested_trips(vacation_summary):
        return vacation_summary.trips.filter(state="RE")

    @staticmethod
    def get_approved_and_pending_trips(vacation_summary):
        return vacation_summary.trips.filter(Q(state="AP") | Q(state="RE"))
