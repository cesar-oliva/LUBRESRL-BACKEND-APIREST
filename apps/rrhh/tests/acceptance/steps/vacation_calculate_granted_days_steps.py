from behave import given, when, then
from datetime import datetime
from apps.rrhh.tests.acceptance.factories.contract_factory import (
    ContractFactory,
)
from apps.rrhh.tests.acceptance.factories.type_contract_factory import (
    TypeOfContractFactory,
)
from apps.rrhh.services.vacationCalculatorService import (
    StandardVacationCalculator,
)
from apps.rrhh.models.contract_model import Contract


@given(
    "un contrato con fecha de inicio dada {fecha_inicio} y estado activo {is_active}"
)
def step_given_contract_initial(context, fecha_inicio, is_active):
    start_date = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
    Contract.objects.filter(
        start_date=start_date
    ).delete()  # 🔥 Limpiar antes de crear
    type_contract = TypeOfContractFactory()  # 👈 Crear tipo de contrato válido
    contract = ContractFactory(
        start_date=start_date, type_contract=type_contract
    )
    contract.is_active = is_active.lower() == "true"
    contract.save()
    context.contract = contract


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
