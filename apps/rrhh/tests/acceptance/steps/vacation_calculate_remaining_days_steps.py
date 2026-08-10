from behave import given, when, then
from datetime import datetime
from unittest.mock import MagicMock

from apps.rrhh.services.vacation_summary_service import VacationSummaryService
from apps.rrhh.tests.acceptance.factories.vacation_summary_factory import (
    VacationSummaryFactory,
)
from apps.rrhh.tests.acceptance.factories.vacation_trip_factory import (
    VacationTripFactory,
)


@given("un VacationSummary con {total_dias:d} días totales de vacaciones")
def step_given_vacation_summary(context, total_dias):
    context.vacation_summary = VacationSummaryFactory(
        total_vacation_days=total_dias
    )
    context.trips = []


@given("viajes con los siguientes datos:")
def step_given_travels(context):
    for row in context.table:
        start_date = datetime.strptime(row["start_date"], "%Y-%m-%d").date()
        end_date = datetime.strptime(row["end_date"], "%Y-%m-%d").date()
        state = row["state"]

        trip = VacationTripFactory.create(
            vacation_summary=context.vacation_summary,
            start_date=start_date,
            end_date=end_date,
            state=state,
        )
        context.trips.append(trip)


@when("calculo los días restantes de vacaciones para el empleado")
def step_when_calculate_remaining_days(context):
    from apps.rrhh.repositories import vacationSummaryRepository

    vacationSummaryRepository.get_approved_and_pending_trips = MagicMock(
        return_value=[
            trip for trip in context.trips if trip.state in ["AP", "RE"]
        ]
    )

    context.remaining_days = (
        VacationSummaryService.calculate_total_remaining_days_value(
            context.vacation_summary
        )
    )


@then("el resultado debería ser {dias_restantes:g}")
def step_then_verify_result(context, dias_restantes):
    assert (
        abs(context.remaining_days - dias_restantes) < 0.01
    ), f"Esperado {dias_restantes}, pero fue {context.remaining_days}"
