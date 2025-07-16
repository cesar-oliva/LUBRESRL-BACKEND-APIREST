from behave import given, when, then
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.models.contract_model import Contract
from apps.rrhh.services.vacationSummaryService import VacationSummaryService
from datetime import date
from apps.rrhh.tests.acceptance.factories import create_test_contract

@given("a VacationSummary with 21 total vacation days")
def step_impl(context):
    contract = create_test_contract()
    context.vacation_summary = VacationSummary.objects.create(
        contract=contract,
        period="2024",
        total_vacation_days=21
    )

@given("approved and pending trips")
def step_impl(context):
    VacationTrip.objects.create(
        vacation_summary=context.vacation_summary,
        start_date=date(2025, 7, 1),
        end_date=date(2025, 7, 5),
        state="A"
    )
    VacationTrip.objects.create(
        vacation_summary=context.vacation_summary,
        start_date=date(2025, 7, 8),
        end_date=date(2025, 7, 9),
        state="R"
    )

@when("I calculate the remaining vacation days")
def step_impl(context):
    context.vacation_summary.remaining_days = VacationSummaryService.calculate_remaining_days_value(
        context.vacation_summary
    )

@then("the result should match the expected calculation logic")
def remaining_days_step(context):
    expected = 21 - 9.5  # (4.5 laborables + 1.5 extra)+ (2 laborables + 1.5 extra) = 9.5 usados, 21 - 9.5 = 11.5 restantes
    actual = context.vacation_summary.remaining_days
    assert actual == expected, f"Expected {expected}, but got {actual}"