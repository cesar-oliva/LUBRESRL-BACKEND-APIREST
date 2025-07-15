from behave import given, when, then
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.models.contract_model import Contract
from apps.rrhh.models.employee_model import Employee
from apps.rrhh.services.vacationSummaryService import VacationSummaryService
from datetime import date

@given("a VacationSummary with 20 total vacation days")
def step_impl(context):
    employee = Employee.objects.create(first_name="Juan", last_name="Pérez")
    contract = Contract.objects.create(employee=employee, start_date=date(2023, 1, 1))
    context.vacation_summary = VacationSummary.objects.create(
        contract=contract,
        period="2024",
        total_vacation_days=20
    )

@given("approved and pending trips")
def step_impl(context):
    VacationTrip.objects.create(
        summary=context.vacation_summary,
        start_date=date(2024, 7, 1),
        end_date=date(2024, 7, 5),
        status="approved"
    )
    VacationTrip.objects.create(
        summary=context.vacation_summary,
        start_date=date(2024, 7, 8),
        end_date=date(2024, 7, 9),
        status="pending"
    )

@when("I calculate the remaining vacation days")
def step_impl(context):
    context.vacation_summary.remaining_days = VacationSummaryService.calculate_remaining_days_value(
        context.vacation_summary
    )

@then("the result should match the expected calculation logic")
def remaining_days_step(context):
    expected = 20 - 7  # 5 días aprobados + 2 días pendientes
    actual = context.vacation_summary.remaining_days
    assert actual == expected, f"Expected {expected}, but got {actual}"