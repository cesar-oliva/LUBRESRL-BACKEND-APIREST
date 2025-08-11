from abc import ABC, abstractmethod
from datetime import datetime, date, time
from apps.rrhh.services.antiqueCalculatorService import (
    StandardAntiqueCalculator,
)


class VacationCalculator(ABC):

    @abstractmethod
    def calculate_granted_days(self, start_date, end_date=None):
        pass


class StandardVacationCalculator(VacationCalculator):
    def calculate_granted_days(self, start_date, current_date=None):
        if current_date is None:
            current_date = date.today()

        year = current_date.year

        if current_date < date(year, 10, 1):
            reference_year = year - 1
        else:
            reference_year = year

        reference_date = date(reference_year, 12, 31)
        antique_calculator = StandardAntiqueCalculator()

        if start_date > reference_date:
            return 0

        proportional_cutoff = date(reference_year, 7, 3)
        if start_date >= proportional_cutoff:

            end = reference_date
            total_days = (end - start_date).days + 1
            weeks = total_days / 7
            business_days = int(weeks * 5)

            if business_days < 130:
                proportional_vacation = business_days // 20
                return max(proportional_vacation, 1)

        antique_years = antique_calculator.calculate(
            start_date, reference_date
        )

        if antique_years < 5:
            return 14
        elif 5 <= antique_years < 10:
            return 21
        elif 10 <= antique_years < 20:
            return 28
        else:
            return 35
