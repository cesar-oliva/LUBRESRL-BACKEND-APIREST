import pytest
from datetime import date
from rrhh.services.antique_calculator_service import StandardAntiqueCalculator


class DummyContract:
    def __init__(
        self,
        start_date,
        end_date=None,
    ):

        self.start_date = start_date
        self.end_date = end_date


@pytest.mark.parametrize(
    "start_date, end_date, expected_year_antique",
    [
        (date(2007, 9, 10), date(2025, 8, 16), 17),
        (date(2015, 7, 1), date(2025, 8, 16), 10),
        (date(2020, 1, 1), date(2024, 8, 31), 4),
        (date(2024, 8, 15), date(2025, 8, 16), 1),
    ],
)
def test_calculate_antique_standard_valid_dates(
    start_date,
    end_date,
    expected_year_antique,
):
    contract = DummyContract(start_date, end_date)
    antique = StandardAntiqueCalculator.calculate_antique_standard(
        contract.start_date, contract.end_date
    )
    assert antique == expected_year_antique


@pytest.mark.parametrize(
    "start_date, end_date, expected_year_antique",
    [
        (None, date(2025, 8, 16), 0),
        (None, None, 0),
    ],
)
def test_calculate_antique_standard_invalid_start_date(
    start_date,
    end_date,
    expected_year_antique,
):
    contract = DummyContract(start_date, end_date)
    antique = StandardAntiqueCalculator.calculate_antique_standard(
        contract.start_date, contract.end_date
    )
    assert antique == expected_year_antique


@pytest.mark.parametrize(
    "start_date, end_date, expected_year_antique",
    [
        (date(2005, 2, 1), None, 20),
        (None, None, 0),
    ],
)
def test_calculate_antique_standard_end_date_none(
    start_date,
    end_date,
    expected_year_antique,
):
    contract = DummyContract(start_date, end_date)
    antique = StandardAntiqueCalculator.calculate_antique_standard(
        contract.start_date, contract.end_date
    )
    assert antique == expected_year_antique


@pytest.mark.parametrize(
    "start_date, end_date, expected_year_antique",
    [
        (date(2025, 8, 16), date(2020, 1, 1), 0),
        (date(2010, 3, 15), date(2005, 12, 31), 0),
    ],
)
def test_calculate_antique_standard_invalid_date_range(
    start_date,
    end_date,
    expected_year_antique,
):
    contract = DummyContract(start_date, end_date)
    antique = StandardAntiqueCalculator.calculate_antique_standard(
        contract.start_date, contract.end_date
    )
    assert antique == expected_year_antique
