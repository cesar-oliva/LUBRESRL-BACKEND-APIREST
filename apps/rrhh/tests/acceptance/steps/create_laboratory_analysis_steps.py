from behave import given, when, then
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.models.department_model import Department
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis

@given('que existe una unidad de negocio llamada "{unidad_negocio}"')
def step_given_business_unit(context, unidad_negocio):
    context.business_unit, _ = BusinessUnit.objects.get_or_create(name=unidad_negocio)

@given('un departamento llamado "{departamento}"')
def step_given_department(context, departamento):
    # Asumo que la unidad de negocio ya está creada y está en context
    context.department, _ = Department.objects.get_or_create(
        name=departamento,
        business_unit=context.business_unit
    )

@when('el usuario crea un nuevo análisis de laboratorio con la descripción "{analisis}"')
def step_when_create_lab_analysis(context, analisis):
    LaboratoryAnalysis.objects.create(
        description=analisis,
        business_unit=context.business_unit,
        department=context.department
    )

@then('el sistema debe tener registrado "{cantidad:d}" análisis')
def step_then_check_lab_analysis_count(context, cantidad):
    count = LaboratoryAnalysis.objects.count()
    assert count == cantidad, f"Esperado {cantidad} análisis, pero se encontraron {count}"