from abc import ABC, abstractmethod
from datetime import date
from apps.rrhh.services.antique_calculator_service import (
    StandardAntiqueCalculator,
)


def get_reference_year(current_date):
    return (
        current_date.year - 1
        if current_date < date(current_date.year, 7, 4)
        else current_date.year
    )


def starts_after_reference(start_date, reference_date):
    return start_date > reference_date


def is_proportional(start_date, reference_year):
    proportional_cutoff = date(reference_year, 7, 3)
    return start_date >= proportional_cutoff


def calculate_proportional_days(start_date, reference_date):
    total_days = (reference_date - start_date).days + 1
    business_days = int((total_days / 7) * 5)
    if business_days < 130:
        proportional_vacation = business_days // 20
        return max(proportional_vacation, 1)
    return 0


def calculate_by_antique(start_date, reference_date):
    antique_years = StandardAntiqueCalculator.calculate_antique_standard(
        start_date, reference_date
    )
    match antique_years:
        case years if years < 5:
            return 14
        case years if years < 10:
            return 21
        case years if years < 20:
            return 28
        case _:
            return 35


class VacationCalculator(ABC):

    @abstractmethod
    def calculate_granted_days(self, start_date, end_date=None):
        pass


class StandardVacationCalculator(VacationCalculator):

    @staticmethod
    def calculate_granted_days(start_date, current_date=None):
        current_date = current_date or date.today()
        reference_year = get_reference_year(current_date)
        reference_date = date(reference_year, 12, 31)

        if starts_after_reference(start_date, reference_date):
            return 0

        if is_proportional(start_date, reference_year):
            return calculate_proportional_days(start_date, reference_date)

        return calculate_by_antique(start_date, reference_date)
