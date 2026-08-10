from datetime import date
from apps.rrhh.services.vacation_day_processor_service import (
    calculate_trip_days_excluding_sundays,
    calculate_adjustment,
)
from apps.rrhh.services.vacation_calculator_service import (
    StandardVacationCalculator,
)
from apps.rrhh.repositories.vacation_trip_repository import (
    VacationTripRepository,
)
from apps.rrhh.repositories.vacation_summary_repository import (
    VacationSummaryRepository,
)
from .vacation_trip_service import VacationTripService

import logging

logger = logging.getLogger(__name__)


def get_current_period():
    """Devuelve el año en curso si estamos en el mes 10 en adelante sino el año anterior"""
    today = date.today()
    year = today.year
    if today < date(year, 8, 1):
        return str(year - 1)
    return str(year)


class VacationSummaryService:

    @staticmethod
    def get_all_vacation_summaries():
        """Devuelve el resumen de vacaciones otorgados para todos los empleados."""
        return VacationSummaryRepository.get_all()

    @staticmethod
    def update_vacation_summaries_period():
        """Actualiza los días de vacaciones otorgados para el período actual."""
        calculator = StandardVacationCalculator()
        period = get_current_period()
        active_contracts = VacationSummaryRepository.get_active_contracts()

        for contract in active_contracts:
            end_of_year = date(int(period), 12, 31)
            total_days = calculator.calculate_granted_days(
                contract.start_date, end_of_year
            )
            logger.info("Creando resumen de vacaciones para el período %s", end_of_year)
            VacationSummaryRepository.update_or_create_summary(
                contract, period, total_days
            )

    @staticmethod
    def calculate_total_days_taken_value(vacation_summary):
        """Devuelve la cantidad de días tomados de vacaciones."""
        pending_days = VacationSummaryService.calculate_total_remaining_days_value(
            vacation_summary
        )
        requested_days = VacationTripService.calculate_total_requested_days_value(
            vacation_summary
        )
        granted_days = vacation_summary.total_vacation_days
        return (granted_days - pending_days) - requested_days

    @staticmethod
    def calculate_total_requested_days_aproved_value(vacation_summary):
        approved_trips = VacationTripRepository.get_approved_trips(vacation_summary)
        total_days = 0
        for trip in approved_trips:
            if trip.start_date and trip.end_date:
                total_days += (trip.end_date - trip.start_date).days + 1
        return total_days

    @staticmethod
    def calculate_total_requested_days_pendding_value(vacation_summary):
        requested_trips = VacationTripRepository.get_requested_trips(vacation_summary)
        total_days = 0
        for trip in requested_trips:
            if trip.start_date and trip.end_date:
                total_days += (trip.end_date - trip.start_date).days + 1
        return total_days

    @staticmethod
    def calculate_total_remaining_days_value(vacation_summary):
        """Devuelve la cantidad de días pendientes de vacaciones."""
        trips = VacationTripRepository.get_approved_and_pending_trips(
            vacation_summary
        )
        total_vacation_days = 0
        total_weekdays = 0
        total_saturdays = 0

        for trip in trips:
            used_days, weekdays, saturdays = (
                calculate_trip_days_excluding_sundays(trip)
            )
            total_vacation_days += used_days
            total_weekdays += weekdays
            total_saturdays += saturdays

            logger.debug(
                "Trip %s to %s: Used Days=%s, Weekdays=%s, Saturdays=%s",
                trip.start_date,
                trip.end_date,
                used_days,
                weekdays,
                saturdays,
            )

        total_vacation_days += calculate_adjustment(
            total_weekdays, total_saturdays
        )
        logger.debug(
            "Total vacation days after adjustment: %s",
            total_vacation_days,
        )
        return vacation_summary.total_vacation_days - (
            int(total_vacation_days)
            if total_vacation_days % 1 == 0
            else total_vacation_days
        )
