from behave import given, when, then
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis
from apps.sma.tests.acceptance.factories import laboratory_analysis_factory
from django.db import IntegrityError


@given("el sistema está preparado para registrar análisis de laboratorio")
def step_prep_system(context):
    context.laboratory_analysis = laboratory_analysis_factory()


@when('intento crear un análisis con descripción "{descripcion}"')
def step_create_analysis(context, descripcion):
    try:
        context.laboratory_analysis.description = descripcion
        context.error = None
    except IntegrityError as e:
        context.error = e


@then("el análisis se guarda correctamente")
def step_analysis_saved(context):
    assert context.error is None, f"Hubo un error al guardar: {context.error}"
    assert context.laboratory_analysis.id is not None


@then('su representación como string es "{descripcion}"')
def step_str_representation(context, descripcion):
    assert str(context.laboratory_analysis) == descripcion


@given('ya existe un análisis con descripción "{descripcion}"')
def step_existing_analysis(context, descripcion):
    context.laboratory_analysis = laboratory_analysis_factory(
        description=descripcion
    )


@when('intento crear otro análisis con la misma descripción "{descripcion}"')
def step_create_duplicate_analysis(context, descripcion):
    try:
        context.laboratory_analysis = laboratory_analysis_factory(
            description=descripcion
        )
        context.error = None
    except IntegrityError as e:
        context.error = e


@then("se lanza un error por descripción duplicada")
def step_error_duplicate(context):
    assert context.error is not None
    assert (
        "unique" in str(context.error).lower()
        or "duplicate" in str(context.error).lower()
    )
