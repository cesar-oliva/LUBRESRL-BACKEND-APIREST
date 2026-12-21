import pytest
from datetime import date
from unittest.mock import patch
from apps.rrhh.services.vacation_summary_service import VacationSummaryService


class DummyTrip:
    def __init__(self, start_date, end_date):
        self.start_date = start_date
        self.end_date = end_date


class DummyVacationSummary:
    def __init__(self, total_vacation_days):
        self.total_vacation_days = total_vacation_days


@pytest.mark.parametrize(
    "total_days, trips, expected",
    [
        (
            21,
            [
                DummyTrip(
                    date(2025, 7, 1), date(2025, 7, 5)
                ),  # 5.5 días usados
            ],
            15,
        ),
        (
            21,
            [
                DummyTrip(
                    date(2025, 7, 1), date(2025, 7, 7)
                ),  # semana completa
                DummyTrip(date(2025, 7, 10), date(2025, 7, 15)),  # 6 días
            ],
            8,
        ),
    ],
)
@patch(
    "apps.rrhh.services.vacation_summary_service.VacationTripRepository.get_approved_and_pending_trips"
)
def test_remaining_days(mock_get_trips, total_days, trips, expected):
    mock_get_trips.return_value = trips
    summary = DummyVacationSummary(total_days)
    result = VacationSummaryService.calculate_total_remaining_days_value(
        summary
    )
    assert result == expected
