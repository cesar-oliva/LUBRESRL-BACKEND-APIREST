from datetime import date
from apps.rrhh.services.vacation_day_processor_service import (
    calculate_trip_days,
    calculate_adjustment,
)


class DummyTrip:
    def __init__(self, start_date, end_date):
        self.start_date = start_date
        self.end_date = end_date


def test_calculate_trip_days_week_only():
    trip = DummyTrip(date(2025, 7, 1), date(2025, 7, 5))  # Martes a Sábado
    days_used, weekdays, saturdays = calculate_trip_days(trip)
    assert days_used == 4.5
    assert weekdays == 4
    assert saturdays == 0.5


def test_calculate_adjustment_small_block():
    adjustment = calculate_adjustment(3, 0.5)  # Total 3.5 < 5.5
    assert adjustment == 1.5


def test_calculate_adjustment_multiple_blocks():
    adjustment = calculate_adjustment(10, 1)  # 11 total → 2 blocks
    assert adjustment == 3.0
