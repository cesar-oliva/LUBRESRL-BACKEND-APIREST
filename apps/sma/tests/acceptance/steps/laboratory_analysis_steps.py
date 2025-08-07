from behave import given, when, then
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis
from django.db import IntegrityError

@given('el sistema está preparado para registrar análisis de laboratorio')
def step_prep_system(context):
    # Aquí podés limpiar la base o asegurar estado inicial si querés
    LaboratoryAnalysis.objects.all().delete()

@when('intento crear un análisis con descripción "{descripcion}"')
def step_create_analysis(context, descripcion):
    try:
        analysis = LaboratoryAnalysis.objects.create(description=descripcion)
        context.analysis = analysis
        context.error = None
    except IntegrityError as e:
        context.error = e

@then('el análisis se guarda correctamente')
def step_analysis_saved(context):
    assert context.error is None, f"Hubo un error al guardar: {context.error}"
    assert context.analysis.id is not None

@then('su representación como string es "{descripcion}"')
def step_str_representation(context, descripcion):
    assert str(context.analysis) == descripcion

@given('ya existe un análisis con descripción "{descripcion}"')
def step_existing_analysis(context, descripcion):
    LaboratoryAnalysis.objects.create(description=descripcion)

@when('intento crear otro análisis con la misma descripción "{descripcion}"')
def step_create_duplicate_analysis(context, descripcion):
    try:
        LaboratoryAnalysis.objects.create(description=descripcion)
        context.error = None
    except IntegrityError as e:
        context.error = e

@then('se lanza un error por descripción duplicada')
def step_error_duplicate(context):
    assert context.error is not None
    assert 'unique' in str(context.error).lower() or 'duplicate' in str(context.error).lower()