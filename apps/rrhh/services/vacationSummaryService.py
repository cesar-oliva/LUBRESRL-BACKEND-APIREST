from datetime import date
from rrhh.models.contract import Contract
from rrhh.services.vacationCalculator import StandardVacationCalculator
from django.utils.html import format_html

def get_current_period():
    today = date.today()
    year = today.year
    if today < date(year, 10, 1):
        return str(year - 1)
    return str(year)

def update_vacation_summaries_period():
    from rrhh.models.vacationSummary import VacationSummary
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

def calculate_total_requested_days_value(vacation_summary):
    total_days = 0
    for trip in vacation_summary.trips.filter(state='A'):
        if trip.start_date and trip.end_date:
            delta = (trip.end_date - trip.start_date).days + 1
            total_days += delta
    return total_days

def calculate_total_requested_days_html(vacation_summary):
    total_days = calculate_total_requested_days_value(vacation_summary)
    return format_html('<span style="color: red;">{}</span>', total_days)

def calculate_remaining_days(vacation_summary):
    return vacation_summary.total_vacation_days - calculate_total_requested_days_value(vacation_summary)