from behave import given, when, then
from datetime import datetime
from apps.rrhh.tests.acceptance.factories.contract_factory import (
    ContractFactory,
)
from apps.rrhh.services.vacationCalculatorService import (
    StandardVacationCalculator,
)
from apps.rrhh.models.contract_model import Contract
from unittest.mock import MagicMock


@given("un contrato con fecha de inicio dada {fecha_inicio}")
def step_given_contract_initial(context, fecha_inicio):
    start_date = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
    context.contract = ContractFactory(start_date=start_date)


@given("el contrato está activo {is_active}")
def step_given_contract_is_active_true(context, is_active):
    context.contract.is_active = is_active.lower() == "true"
    context.contract.save()


@when("calculo los días otorgados por vacaciones")
def step_when_calculo_dias_restantes(context):
    calculator = StandardVacationCalculator()
    context.granted_days = calculator.calculate_granted_days(
        context.contract.start_date
    )


@then(
    "el empleado debería tener {dias_otorgados:d} días de vacaciones otorgados"
)
def step_then_verifico_resultado(context, dias_otorgados):
    assert (
        context.granted_days == dias_otorgados
    ), f"Esperado {dias_otorgados}, pero fue {context.granted_days}"
