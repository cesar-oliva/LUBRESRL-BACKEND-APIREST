from abc import ABC, abstractmethod
from datetime import datetime, date, time
from apps.rrhh.services.antique_calculator import StandardAntiqueCalculator

class VacationCalculator(ABC):

    @abstractmethod
    def calculate(self, start_date, end_date=None):
        pass

class StandardVacationCalculator(VacationCalculator):
    def calculate(start_date, end_date=None):
        antique_years = StandardAntiqueCalculator(start_date, end_date)

        if antique_years < 5:
            return 14
        elif 5 <= antique_years < 10:
            return 21
        elif 10 <= antique_years < 20:
            return 28
        else:
            return 35