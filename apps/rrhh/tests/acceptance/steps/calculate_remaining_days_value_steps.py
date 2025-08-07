from behave import given, when, then
from datetime import datetime

from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.models.contract_model import Contract
from apps.rrhh.services.vacationSummaryService import VacationSummaryService

DATE_FORMAT = "%Y-%m-%d"

@given('un VacationSummary con {total_dias:d} días totales de vacaciones')
def step_impl(context, total_dias):
    context.contract = Contract.objects.create(
        employee_id='test-user',             
        start_date='2024-01-01',
        end_date='2024-12-31',
        contract_type='PERMANENT'            
    )
    context.vacation_summary = VacationSummary.objects.create(
        contract=context.contract,
        period='2024',
        total_vacation_days=total_dias
    )

@given('viajes aprobados y pendientes con los siguientes viajes:')
def step_impl(context):
    for row in context.table:
        start_date = datetime.strptime(row['start_date'], DATE_FORMAT).date()
        end_date = datetime.strptime(row['end_date'], DATE_FORMAT).date()

        VacationTrip.objects.create(
            contract=context.contract,    # Asegúrate de que VacationTrip tenga FK a Contract
            start_date=start_date,
            end_date=end_date,
            state=row['state'],
        )

@when('calculo los días restantes de vacaciones para cada uno')
def step_impl(context):
    context.dias_restantes = calculate_remaining_days_value(context.vacation_summary)

@then('el resultado debería ser {expected_dias_restantes:g}')
def step_impl(context, expected_dias_restantes):
    esperado = float(expected_dias_restantes)
    actual = context.dias_restantes
    assert abs(actual - esperado) < 0.01, f"Esperado {esperado} pero se obtuvo {actual}"