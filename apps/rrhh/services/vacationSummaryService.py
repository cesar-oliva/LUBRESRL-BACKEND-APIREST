from datetime import date
from apps.rrhh.services.vacation_day_processor_service import (
    calculate_trip_days,
    calculate_adjustment,
)
from apps.rrhh.services.vacationCalculatorService import (
    StandardVacationCalculator,
)
from apps.rrhh.repositories.vacationSummaryRepository import (
    VacationSummaryRepository,
)
from django.utils.html import format_html
import logging

logger = logging.getLogger(__name__)


class VacationSummaryService:

    @staticmethod
    def get_all_vacation_Summary():
        return VacationSummaryRepository.get_all()

    @staticmethod
    def get_current_period():
        today = date.today()
        year = today.year
        if today < date(year, 6, 1):
            return str(year - 1)
        return str(year)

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
            contract = contract
            end_of_year = date(int(period), 12, 31)
            total_days = calculator.calculate_granted_days(
                contract.start_date, end_of_year
            )
            print("creando para el periodo {end_of_year}")
            VacationSummaryRepository.update_or_create_summary(
                contract, period, total_days
            )

    @staticmethod
    def calculate_total_days_taken_value(vacation_summary):
        pending_days = VacationSummaryService.calculate_remaining_days_value(
            vacation_summary
        )
        requested_days = (
            VacationSummaryService.calculate_total_requested_days_value(
                vacation_summary
            )
        )
        granted_days = vacation_summary.total_vacation_days
        return (granted_days - pending_days) - requested_days

    @staticmethod
    def calculate_total_taken_html(vacation_summary):
        total_days = VacationSummaryService.calculate_total_days_taken_value(
            vacation_summary
        )
        return format_html(
            '<span style="color: green;">{}</span>',
            "-" if total_days == 0 else total_days,
        )

    @staticmethod
    def calculate_total_requested_days_value(vacation_summary):
        total_days = 0
        for trip in VacationSummaryRepository.get_requested_trips(
            vacation_summary
        ):
            if trip.start_date and trip.end_date:
                total_days += (trip.end_date - trip.start_date).days + 1
        return total_days

    @staticmethod
    def calculate_total_requested_days_html(vacation_summary):
        total_days = (
            VacationSummaryService.calculate_total_requested_days_value(
                vacation_summary
            )
        )
        return format_html(
            '<span style="color: yellow;">{}</span>',
            "-" if total_days == 0 else total_days,
        )

    @staticmethod
    def calculate_remaining_days_html(vacation_summary):
        total_days = VacationSummaryService.calculate_remaining_days_value(
            vacation_summary
        )
        match total_days:
            case d if d < 0:
                color = "gray"
            case 0:
                color = "green"
            case _:
                color = "red"
        return format_html(
            '<span style="color: {};">{}</span>',
            color,
            "-" if total_days == 0 else total_days,
        )

    # @staticmethod
    # def calculate_remaining_days_value(vacation_summary):
    #     total_vacation_days = 0
    #     total_weekdays = 0
    #     total_saturdays = 0

    #     def is_weekday(weekday):
    #         return weekday < 5  # Monday to Friday

    #     def is_saturday(weekday):
    #         return weekday == 5

    #     for trip in VacationSummaryRepository.get_approved_and_pending_trips(
    #         vacation_summary
    #     ):
    #         if not trip.start_date or not trip.end_date:
    #             continue

    #         trip_length = (trip.end_date - trip.start_date).days + 1
    #         full_weeks = trip_length // 7
    #         remaining_days = trip_length % 7

    #         trip_days_used = full_weeks * 7
    #         weekdays = 0
    #         saturdays = 0

    #         for i in range(remaining_days):
    #             current_day = trip.start_date + timedelta(days=i)
    #             weekday = current_day.weekday()

    #             if is_weekday(weekday):
    #                 trip_days_used += 1
    #                 weekdays += 1
    #             elif is_saturday(weekday):
    #                 trip_days_used += 0.5
    #                 saturdays += 0.5

    #         total_vacation_days += trip_days_used
    #         total_weekdays += weekdays
    #         total_saturdays += saturdays

    #     laborable_sum = total_weekdays + total_saturdays
    #     if 0 < laborable_sum <= 5.5:
    #         total_vacation_days += 1.5
    #     elif laborable_sum > 5.5:
    #         full_blocks = int(laborable_sum // 5.5)
    #         remainder = laborable_sum % 5.5
    #         total_vacation_days += full_blocks * 1.5
    #         if remainder > 0:
    #             total_vacation_days += 1.5

    #         print(f"Trip: {trip.start_date} to {trip.end_date}")
    #         print(f"Days requested: {trip_length}")
    #         print(
    #             f"Weekdays: {weekdays}, Saturdays: {saturdays}, Total used: {trip_days_used}\n"
    #         )

    #     return vacation_summary.total_vacation_days - (
    #         int(total_vacation_days)
    #         if total_vacation_days % 1 == 0
    #         else total_vacation_days
    #     )

    @staticmethod
    def calculate_remaining_days_value(vacation_summary):
        trips = VacationSummaryRepository.get_approved_and_pending_trips(
            vacation_summary
        )

        total_vacation_days = 0
        total_weekdays = 0
        total_saturdays = 0

        for trip in trips:
            used_days, weekdays, saturdays = calculate_trip_days(trip)
            total_vacation_days += used_days
            total_weekdays += weekdays
            total_saturdays += saturdays

            logger.debug(
                f"Trip {
                    trip.start_date} to {
                    trip.end_date}: Used Days={used_days}, Weekdays={weekdays}, Saturdays={saturdays}"
            )

        total_vacation_days += calculate_adjustment(
            total_weekdays, total_saturdays
        )
        logger.debug(
            f"Total vacation days after adjustment: {total_vacation_days}"
        )
        return vacation_summary.total_vacation_days - (
            int(total_vacation_days)
            if total_vacation_days % 1 == 0
            else total_vacation_days
        )
