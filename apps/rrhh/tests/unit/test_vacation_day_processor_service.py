from datetime import date
import pytest
from apps.rrhh.services.vacation_day_processor_service import (
    calculate_trip_days_excluding_sundays,
    calculate_adjustment,
    calculate_trip_days_full_week,
)


class DummyTrip:
    def __init__(self, start_date, end_date):
        self.start_date = start_date
        self.end_date = end_date


@pytest.mark.parametrize(
    "start_date, end_date, expected_days_used, expected_weekdays, expected_saturdays,expected_sundays",
    [
        (date(2025, 8, 11), date(2025, 8, 17), 7, 5, 1, 1),
        (date(2025, 8, 5), date(2025, 8, 9), 6, 4, 1, 0),
    ],
)
# Lunes a Domingos
def test_calculate_trip_days_full_week(
    start_date,
    end_date,
    expected_days_used,
    expected_weekdays,
    expected_saturdays,
    expected_sundays,
):
    trip = DummyTrip(start_date, end_date)
    days_used, weekdays, saturdays, sundays = calculate_trip_days_full_week(
        trip
    )
    assert days_used == expected_days_used
    assert weekdays == expected_weekdays
    assert saturdays == expected_saturdays
    assert sundays == expected_sundays


@pytest.mark.parametrize(
    "start_date, end_date, expected_days_used, expected_weekdays, expected_saturdays",
    [
        (date(2025, 7, 1), date(2025, 7, 5), 4.5, 4, 0.5),
        (date(2025, 8, 15), date(2025, 8, 16), 1.5, 1, 0.5),
        (date(2025, 8, 25), date(2025, 8, 30), 5.5, 5, 0.5),
    ],
)
# Lunes a Sabados
def test_calculate_trip_days_excluding_sundays(
    start_date,
    end_date,
    expected_days_used,
    expected_weekdays,
    expected_saturdays,
):
    trip = DummyTrip(start_date, end_date)
    days_used, weekdays, saturdays = calculate_trip_days_excluding_sundays(
        trip
    )
    assert days_used == expected_days_used
    assert weekdays == expected_weekdays
    assert saturdays == expected_saturdays


@pytest.mark.parametrize(
    "start_date, end_date, expected_days_used, expected_weekdays, expected_saturdays",
    [
        (date(2025, 7, 1), date(2025, 7, 3), 3, 3, 0),
        (date(2025, 8, 5), date(2025, 8, 5), 1, 1, 0),
        (date(2025, 7, 21), date(2025, 7, 22), 2, 2, 0),
    ],
)
# Lunes a Viernes
def test_calculate_trip_days_excluding_weekends(
    start_date,
    end_date,
    expected_days_used,
    expected_weekdays,
    expected_saturdays,
):
    trip = DummyTrip(start_date, end_date)
    days_used, weekdays, saturdays = calculate_trip_days_excluding_sundays(
        trip
    )
    assert days_used == expected_days_used
    assert weekdays == expected_weekdays
    assert saturdays == expected_saturdays


@pytest.mark.parametrize(
    "start_date, end_date, expected_days_used, expected_weekdays, expected_saturdays",
    [
        (date(2025, 8, 25), date(2025, 8, 31), 7, 0, 0),
        (date(2025, 7, 7), date(2025, 7, 13), 7, 0, 0),
    ],
)
# Lunes a Domingo
def test_calculate_trip_days_full_week(
    start_date,
    end_date,
    expected_days_used,
    expected_weekdays,
    expected_saturdays,
):
    trip = DummyTrip(start_date, end_date)
    days_used, weekdays, saturdays = calculate_trip_days_excluding_sundays(
        trip
    )
    assert days_used == expected_days_used
    assert weekdays == expected_weekdays
    assert saturdays == expected_saturdays


@pytest.mark.parametrize(
    "weekdays, saturdays, expected",
    [
        (10, 1, 3),  # 2 sabados
        (3, 0.5, 1.5),  # 1 sabados
        (4, 3, 3),  # 3 sabados
        (8, 1, 3),
    ],  # 1 sabados
)
def test_calculate_adjustment(weekdays, saturdays, expected):
    assert calculate_adjustment(weekdays, saturdays) == expected
