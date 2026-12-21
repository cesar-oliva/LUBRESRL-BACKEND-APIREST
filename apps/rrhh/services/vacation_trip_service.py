from collections.abc import Iterable

from django.db.models import QuerySet

from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.repositories.vacation_trip_repository import VacationTripRepository
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class VacationTripService:
    @staticmethod
    def get_all_vacation_trips() -> QuerySet[VacationTrip]:
        return VacationTripRepository(getCurrentTenant()).get_all()

    @staticmethod
    def _calculate_total_days(trips: Iterable[VacationTrip]) -> int:
        return sum(
            (trip.end_date - trip.start_date).days + 1
            for trip in trips
            if trip.start_date and trip.end_date
        )

    @staticmethod
    def calculate_total_requested_days_value(
        vacation_summary: VacationSummary,
    ) -> int:
        """Return inclusive calendar days for pending vacation requests."""
        trips = VacationTripRepository(
            getCurrentTenant()
        ).get_requested_trips(vacation_summary)
        return VacationTripService._calculate_total_days(trips)

    @staticmethod
    def calculate_total_approved_days_value(
        vacation_summary: VacationSummary,
    ) -> int:
        """Return inclusive calendar days for approved vacation requests."""
        trips = VacationTripRepository(
            getCurrentTenant()
        ).get_approved_trips(vacation_summary)
        return VacationTripService._calculate_total_days(trips)
