from datetime import datetime
from abc import ABC, abstractmethod

def normalize_to_date(date_obj):
    if isinstance(date_obj, datetime):
        return date_obj.date()
    return date_obj

def is_invalid_date_range(start, end):
    return (end - start).days < 0

def calculate_years_difference(start, end):
    days_difference = (end - start).days
    return int(days_difference / 365.25)

class AntiqueCalculator(ABC):
    @abstractmethod
    def calculate_antique_standard(self, start_date, end_date=None):
        pass
    
    @abstractmethod
    def calculate_antique_proportional(self, start_date, end_date=None):
        pass

class StandardAntiqueCalculator(AntiqueCalculator):
    def calculate_antique_standard(start_date, end_date=None):
        """Devuelve la antiguedad del empleado cuando el ingreso fue dentro de los primeros 6 meses"""
        if not start_date:
            return 0

        start_date = normalize_to_date(start_date)
        end_date = normalize_to_date(end_date or datetime.now())

        if is_invalid_date_range(start_date, end_date):
            return 0

        return calculate_years_difference(start_date, end_date)


