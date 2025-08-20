import pytest
from datetime import date
from rrhh.services.vacation_calculator_service import (
    StandardVacationCalculator,
)


class DummyContract:
    def __init__(
        self,
        start_date,
        is_active,
    ):

        self.start_date = start_date
        self.is_active = is_active


@pytest.mark.parametrize(
    "start_date, is_active, expected_vacation_days",
    [
        (date(2025, 6, 30), True, 14),  # antiguedad mayor que 6 meses
        (date(2019, 1, 1), True, 21),  # antiguedad mayor que 5 años
        (date(2012, 10, 2), True, 28),  # antiguedad mayor que 10 años
        (date(2005, 4, 9), True, 35),  # antiguedad mayor que 20 años
    ],
)
def test_calculate_vacation_for_tenure_greater_than_6_months(
    start_date,
    is_active,
    expected_vacation_days,
):
    contract = DummyContract(start_date, is_active)
    if contract.is_active:
        vacation_days = StandardVacationCalculator.calculate_granted_days(
            contract.start_date
        )
    else:
        return 0
    assert vacation_days == expected_vacation_days


@pytest.mark.parametrize(
    "start_date, is_active, expected_vacation_days",
    [
        (date(2025, 9, 30), True, 3),  # antiguedad mayor que 1 mes
        (date(2025, 12, 15), True, 0),  # antiguedad menor que 1 mes
    ],
)
def test_calculate_vacation_for_tenure_less_than_6_months(
    start_date,
    is_active,
    expected_vacation_days,
):
    contract = DummyContract(start_date, is_active)
    if contract.is_active:
        vacation_days = StandardVacationCalculator.calculate_granted_days(
            contract.start_date
        )
    else:
        return 0
    assert vacation_days == expected_vacation_days
