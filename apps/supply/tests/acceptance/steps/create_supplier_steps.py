from behave import given, when, then
from apps.supply.services.supplier_service import SupplierService
from apps.supply.repositories.supplier_repository import SupplierRepository
from django.test.client import Client

@given('que no existe un proveedor con document_number "{document_number}"')
def step_supplier_does_not_exist(context, document_number):
    exists = SupplierRepository.exists_by_document_number(document_number)
    assert not exists, f"Ya existe un proveedor con document_number {document_number}"

@given('tengo los siguientes datos obligatorios completos:')
def step_required_fields(context):
    context.proveedor_data = {}
    for row in context.table:
        context.proveedor_data[row['Campo']] = row['Valor']
    
@given('tengo al menos un domicilio con los siguientes datos:')
def step_address(context):
    context.domicilios = []
    for row in context.table:
        domicilio = {row['Campo']: row['Valor']}
        context.domicilios.append(domicilio)

@when('intento registrar un nuevo proveedor')
def step_register_supplier(context):
    context.proveedor_data['document_type'] = int(context.proveedor_data['document_type'])
    context.proveedor_data['tax_condition'] = int(context.proveedor_data['tax_condition'])

    url = "/api/supply/suppliers/"
    full_url = context.client._base_environ()['SERVER_NAME'] + url
    print(f"[DEBUG] Full URL: {full_url}")

    print(f"\n[DEBUG] POST URL: {url}")
    print(f"[DEBUG] Payload: {context.proveedor_data}")
    print(f"[DEBUG] Tenant activo: tenant")
    print(f"[DEBUG] Usuario autenticado: {context.client.handler._force_user}")

    context.response = context.client.post(url, context.proveedor_data, format='json')

    print(f"[DEBUG] Status code: {context.response.status_code}")
    print(f"[DEBUG] Content: {context.response.content}\n")
    
    context.response = response
    print("status:", response.status_code)
    print("content:", response.content.decode())

@then('el proveedor se guarda exitosamente en el sistema')
def step_verify_saved(context):
   assert context.response.status_code == 201, f"Error: {context.response.json()}"

