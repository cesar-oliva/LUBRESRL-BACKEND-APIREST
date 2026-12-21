from datetime import date
from abc import ABC, abstractmethod
from django.db.models import QuerySet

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
from apps.rrhh.models.vacation_summary_model import VacationSummary
from .vacation_trip_service import VacationTripService
from apps.tenant.utils.tenant_context_util import getCurrentTenant

import logging

logger = logging.getLogger(__name__)



def get_current_period() -> str:
    """Devuelve el año en curso si estamos en el mes 10 en adelante sino el año anterior"""
    today = date.today()
    year = today.year
    if today < date(year, 8, 1):
        return str(year - 1)
    return str(year)


class VacationSummaryCalculator(ABC):
    @abstractmethod
    def update_vacation_summaries_period():
        pass

    @staticmethod
    def calculate_total_days_taken_value(vacation_summary):
        pass

    @abstractmethod
    def calculate_total_remaining_days_value(vacation_summary):
        pass


class VacationSummaryService(VacationSummaryCalculator):


    @staticmethod
    def get_all_vacation_Summary() -> QuerySet[VacationSummary]:
        """Devuelve el resumen de vacaciones otorgados para todos los empleados."""
        return VacationSummaryRepository(getCurrentTenant()).get_all()

    @staticmethod
    def calculate_total_requested_days_approved_value(
        vacation_summary: VacationSummary,
    ) -> int:
        return VacationTripService.calculate_total_approved_days_value(
            vacation_summary
        )

    @staticmethod
    def calculate_total_requested_days_pending_value(
        vacation_summary: VacationSummary,
    ) -> int:
        return VacationTripService.calculate_total_requested_days_value(
            vacation_summary
        )

    @staticmethod
    def update_vacation_summaries_period():
        """Devuelve los dias de vacaciones otorgados de acuerdo a la fecha de inicio del contrato
        y para el periodo en que se ejecuta calculando al 31/12 del año evaluado
        """
        calculator = StandardVacationCalculator()
        period = get_current_period()
        repository = VacationSummaryRepository(getCurrentTenant())
        active_contracts = repository.get_active_contracts()

        for contract in active_contracts:
            contract = contract
            end_of_year = date(int(period), 12, 31)
            total_days = calculator.calculate_granted_days(
                contract.start_date, end_of_year
            )
            print("creando para el periodo {end_of_year}")
            repository.update_or_create_summary(contract, period, total_days)

    @staticmethod
    def calculate_total_days_taken_value(vacation_summary):
        """Devuelve la cantidad de dias tomados de vacaciones"""
        pending_days = (
            VacationSummaryService.calculate_total_remaining_days_value(
                vacation_summary
            )
        )
        requested_days = (
            VacationTripService.calculate_total_requested_days_value(
                vacation_summary
            )
        )
        granted_days = vacation_summary.total_vacation_days
        return (granted_days - pending_days) - requested_days

    @staticmethod
    def calculate_total_remaining_days_value(
        vacation_summary: VacationSummary,
    ) -> int:
        """Devuelve la cantidad de dias pendientes de vacaciones"""
        trips = VacationTripRepository(
            getCurrentTenant()
        ).get_approved_and_pending_trips(vacation_summary)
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
                f"Trip {trip.start_date} to {trip.end_date}: Used Days={used_days}, Weekdays={weekdays}, Saturdays={saturdays}"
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
