from datetime import timedelta
from rrhh.services.vacationCalculator import StandardVacationCalculator


def number_of_days_requested(self):
    return (self.end_date - self.start_date).days + 1

def working_days(self):
    days = 0
    for n in range(self.number_of_days_requested):
        if (self.start_date + timedelta(n)).weekday() < 5:
            days += 1
    return days


def get_vacation_days(self):
    if(self.is_active):
        vacation_days = StandardVacationCalculator()
        return vacation_days.calculate(self.contract.start_date, self.contract.end_date)


def vacation_days_remaining(self):
    try:
        return self.get_vacation_days - self.number_of_days_requested
    except:
        return 0