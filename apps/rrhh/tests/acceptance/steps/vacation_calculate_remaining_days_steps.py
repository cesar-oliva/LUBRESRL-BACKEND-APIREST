from behave import given, when, then
from datetime import datetime
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.tests.acceptance.factories.contract_factory import (
    ContractFactory,
)
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.services.vacationSummaryService import VacationSummaryService
from unittest.mock import MagicMock


@given("un VacationSummary con {total_dias:d} días totales de vacaciones")
def step_given_vacation_summary(context, total_dias):
    # 🧪 Crear un contrato único
    contract = ContractFactory()
    # 🧹 Limpiar cualquier VacationSummary previo para ese contrato y período
    VacationSummary.objects.filter(contract=contract, period="2024").delete()
    # ✅ Crear nuevo resumen
    context.vacation_summary = VacationSummary.objects.create(
        contract=contract, period="2024", total_vacation_days=total_dias
    )
    context.trips = []


@given("viajes con los siguientes datos:")
def step_given_travels(context):
    for row in context.table:
        trip = VacationTrip.objects.create(
            start_date=datetime.strptime(row["start_date"], "%Y-%m-%d").date(),
            end_date=datetime.strptime(row["end_date"], "%Y-%m-%d").date(),
            state=row["state"],
            vacation_summary=context.vacation_summary,
        )
        context.trips.append(trip)


@when("calculo los días restantes de vacaciones para el empleado")
def step_when_calculate_remaining_days(context):
    from apps.rrhh.repositories import vacationSummaryRepository

    vacationSummaryRepository.get_approved_and_pending_trips = MagicMock(
        return_value=[
            trip for trip in context.trips if trip.state in ["A", "R"]
        ]
    )

    context.remaining_days = (
        VacationSummaryService.calculate_remaining_days_value(
            context.vacation_summary
        )
    )


@then("el resultado debería ser {dias_restantes:g}")
def step_then_verify_result(context, dias_restantes):
    assert (
        abs(context.remaining_days - dias_restantes) < 0.01
    ), f"Esperado {dias_restantes}, pero fue {context.remaining_days}"
