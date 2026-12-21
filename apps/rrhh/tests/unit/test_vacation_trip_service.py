from datetime import date
from unittest.mock import patch

from apps.rrhh.services.vacation_trip_service import VacationTripService


class DummyVacationSummary:
    pass


class DummyTrip:
    def __init__(self, start_date: date, end_date: date) -> None:
        self.start_date = start_date
        self.end_date = end_date


@patch(
    "apps.rrhh.services.vacation_trip_service.VacationTripRepository.get_approved_trips"
)
def test_approved_days_include_both_start_and_end_dates(
    get_approved_trips,
):
    get_approved_trips.return_value = [
        DummyTrip(date(2025, 7, 1), date(2025, 7, 5))
    ]

    result = VacationTripService.calculate_total_approved_days_value(
        DummyVacationSummary()
    )

    assert result == 5


@patch(
    "apps.rrhh.services.vacation_trip_service.VacationTripRepository.get_requested_trips"
)
def test_pending_days_include_both_start_and_end_dates(
    get_requested_trips,
):
    get_requested_trips.return_value = [
        DummyTrip(date(2025, 7, 10), date(2025, 7, 12))
    ]

    result = VacationTripService.calculate_total_requested_days_value(
        DummyVacationSummary()
    )

    assert result == 3
