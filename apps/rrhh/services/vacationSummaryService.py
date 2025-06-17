from datetime import date
from rrhh.models.vacationSummary import VacationSummary
from rrhh.models.contract import Contract
from rrhh.models.vacationTrip import VacationTrip
from rrhh.services.vacationCalculator import StandardVacationCalculator

def get_current_period():
    today = date.today()
    year = today.year
    if today < date(year, 10, 1):
        return str(year - 1)
    return str(year)

def update_vacation_summaries_period():
    calculator = StandardVacationCalculator()
    period = get_current_period()
    active_contracts = Contract.objects.filter(is_active=True)

    for contract in active_contracts:
        employee = contract.employee
        end_of_year = date(int(period), 12, 31)
        total_days = calculator.calculate(contract.start_date, end_of_year)

        summary, created = VacationSummary.objects.update_or_create(
            employee=employee,
            period=period,
            defaults={
                'total_vacation_days': total_days,
            }
        )