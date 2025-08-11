from abc import ABC, abstractmethod
from datetime import datetime, date, time


class AntiqueCalculator(ABC):

    @abstractmethod
    def calculate(self, start_date, end_date=None):
        pass


class StandardAntiqueCalculator(AntiqueCalculator):
    def calculate(self, start_date, end_date=None):
        if not start_date:
            return 0

        # Usar la fecha actual si no se pasa end_date
        if end_date is None:
            end_date = datetime.now().date()

        # Asegurarse de trabajar con objetos date
        if isinstance(start_date, datetime):
            start_date = start_date.date()
        if isinstance(end_date, datetime):
            end_date = end_date.date()

        # Calcular diferencia de días
        days_difference = (end_date - start_date).days

        if days_difference < 0:
            return (
                0  # Evitar negativos si por error las fechas están invertidas
            )

        # Convertir a años con precisión y redondeo
        return int(days_difference / 365.25)
