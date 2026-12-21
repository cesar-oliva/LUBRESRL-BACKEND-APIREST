from apps.rrhh.models.vacation_trip_model import VacationTrip
from django.db.models import Q, QuerySet
from apps.rrhh.models.vacation_summary_model import VacationSummary


class VacationTripRepository:
    def __init__(self, db_alias: str) -> None:
        self.db_alias = db_alias

    def get_all(self) -> QuerySet[VacationTrip]:
        return VacationTrip.objects.using(self.db_alias).all()

    def get_approved_trips(
        self, vacation_summary: VacationSummary
    ) -> QuerySet[VacationTrip]:
        return vacation_summary.trips.using(self.db_alias).filter(state="ap")

    def get_requested_trips(
        self, vacation_summary: VacationSummary
    ) -> QuerySet[VacationTrip]:
        return vacation_summary.trips.using(self.db_alias).filter(state="pe")

    def get_approved_and_pending_trips(
        self, vacation_summary: VacationSummary
    ) -> QuerySet[VacationTrip]:
        return vacation_summary.trips.using(self.db_alias).filter(
            Q(state="ap") | Q(state="as") | Q(state="pe")
        )

    # ASIGNED = "AS", "ASIGNADA"
    # REQUESTED = "PE", "SOLICITADA"
    # APPROVED = "AP", "APROBADA"
    # REJECTED = "RE", "RECHAZADA"
    # CANCELLED = "CA", "CANCELADA"