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
    
        # Convertir ambos a datetime
        if isinstance(start_date, date) and not isinstance(start_date, datetime):
            start_date = datetime.combine(start_date, time.min)
        if end_date:
            if isinstance(end_date, date) and not isinstance(end_date, datetime):
                end_date = datetime.combine(end_date, time.min)
        else:
            end_date = datetime.now()

        # Ahora sí puedes restar
        antique = end_date - start_date
        return int(antique.days / 365.25)