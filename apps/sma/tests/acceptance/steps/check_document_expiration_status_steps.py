from behave import given, when, then
from datetime import datetime
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.sma.models.document_model import Document

@given("documents are registered with completion and expiration dates")
def step_impl(context):
    for row in context.table:
        business_unit, _ = BusinessUnit.objects.get_or_create(nombre=row["Business unit"])
        Document.objects.create(
            nombre=row["Document name"],
            unidad_negocio=business_unit,
            fecha_realizacion=datetime.strptime(row["Completion date"], "%m/%d/%Y").date(),
            fecha_vencimiento=datetime.strptime(row["Expiration date"], "%m/%d/%Y").date()
        )

@given("each document is associated with a business unit")
def step_impl(context):

    pass

@when("I check the expiration status of all documents")
def step_impl(context):
    context.result = Document.objects.all().values_list(
        "nombre", "unidad_negocio__nombre", "fecha_realizacion", "fecha_vencimiento"
    )

@then("I should see a list with:")
def step_impl(context):
    expected = []
    for row in context.table:
        expected.append((
            row["Document name"],
            row["Business unit"],
            datetime.strptime(row["Completion date"], "%m/%d/%Y").date(),
            datetime.strptime(row["Expiration date"], "%m/%d/%Y").date()
        ))

    actual = list(context.result)

    assert actual == expected, f"Expected: {expected}, but got: {actual}"