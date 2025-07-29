from behave import given, when, then
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.services.vacationSummaryService import VacationSummaryService
from datetime import date
from datetime import datetime
from apps.rrhh.tests.acceptance.factories.contract import create_test_contract

DATE_FORMAT = "%Y-%m-%d"


@given("un VacationSummary con {total_dias:d} días totales de vacaciones")
def step_impl_given_total_days(context, total_dias):
    contract = create_test_contract()
    context.vacation_summary = VacationSummary.objects.create(
        contract=contract, period="2024", total_vacation_days=total_dias
    )


@given("viajes aprobados y pendientes con los siguientes viajes:")
def step_impl_given_trips_table(context):
    for row in context.table:
        start_date = (
            datetime.strptime(row["start_date"], DATE_FORMAT)
            if row["start_date"]
            else None
        )
        end_date = (
            datetime.strptime(row["end_date"], DATE_FORMAT) if row["end_date"] else None
        )
        state = row["state"]

        VacationTrip.objects.create(
            vacation_summary=context.vacation_summary,
            start_date=start_date,
            end_date=end_date,
            state=state,
        )


@when("calculo los días restantes de vacaciones para cada uno")
def step_impl(context):
    context.vacation_summary.remaining_days = (
        VacationSummaryService.calculate_remaining_days_value(context.vacation_summary)
    )


@then("el resultado debería ser {expected_days:g}")
def step_impl_then_check_remaining_days(context, expected_days):
    actual = round(context.vacation_summary.remaining_days, 1)
    expected = round(float(expected_days), 1)
    assert actual == expected, f"Esperado {expected} pero se obtuvo {actual}"
