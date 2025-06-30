from datetime import date
from apps.rrhh.models.contract_model import Contract
from apps.rrhh.services.vacationCalculatorService import StandardVacationCalculator
from apps.rrhh.repositories.vacationSummaryRepository import VacationSummaryRepository
from django.utils.html import format_html

class VacationSummaryService:
    
    @staticmethod
    def get_all_vacation_Summary():
        return VacationSummaryRepository.get_all()

    @staticmethod
    def get_current_period():
        today = date.today()
        year = today.year
        if today < date(year, 10, 1):
            return str(year - 1)
        return str(year)
    
    @staticmethod
    def get_total_vacation_days(vacation_summary):
        return getattr(vacation_summary, 'get_vacation_days', '-')

    @staticmethod
    def get_employee_full_name(vacation_summary):
        try:
            return vacation_summary.contract.employee.get_full_name()
        except AttributeError:
            return "-"

    @staticmethod
    def update_vacation_summaries_period():
        calculator = StandardVacationCalculator()
        period = VacationSummaryService.get_current_period()
        active_contracts = VacationSummaryRepository.get_active_contracts()

        for contract in active_contracts:
            employee = contract.employee
            end_of_year = date(int(period), 12, 31)
            total_days = calculator.calculate(contract.start_date, end_of_year)

            VacationSummaryRepository.update_or_create_summary(employee, period, total_days)

    @staticmethod
    def calculate_total_requested_days_aproved_value(vacation_summary):
        total_days = 0
        for trip in VacationSummaryRepository.get_approved_trips(vacation_summary):
            if trip.start_date and trip.end_date:
                total_days += (trip.end_date - trip.start_date).days + 1
        return total_days

    @staticmethod
    def calculate_total_requested_days_aproved_html(vacation_summary):
        total_days = VacationSummaryService.calculate_total_requested_days_aproved_value(vacation_summary)
        return format_html('<span style="color: green;">{}</span>', '-' if total_days == 0 else total_days)

    @staticmethod
    def calculate_total_requested_days_pendding_value(vacation_summary):
        total_days = 0
        for trip in VacationSummaryRepository.get_pending_trips(vacation_summary):
            if trip.start_date and trip.end_date:
                total_days += (trip.end_date - trip.start_date).days + 1
        return total_days

    @staticmethod
    def calculate_total_requested_days_pendding_html(vacation_summary):
        total_days = VacationSummaryService.calculate_total_requested_days_pendding_value(vacation_summary)
        return format_html('<span style="color: yellow;">{}</span>', '-' if total_days == 0 else total_days)

    @staticmethod
    def calculate_remaining_days_value(vacation_summary):
        approved = VacationSummaryService.calculate_total_requested_days_aproved_value(vacation_summary)
        pending = VacationSummaryService.calculate_total_requested_days_pendding_value(vacation_summary)
        return vacation_summary.total_vacation_days - approved - pending

    @staticmethod
    def calculate_remaining_days_html(vacation_summary):
        total_days = VacationSummaryService.calculate_remaining_days_value(vacation_summary)
        return format_html('<span style="color: red;">{}</span>', '-' if total_days == 0 else total_days)
    
  

 