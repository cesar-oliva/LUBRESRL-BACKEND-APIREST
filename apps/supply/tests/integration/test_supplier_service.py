import pytest
import logging
from django.core.exceptions import ValidationError
from apps.supply.services.supplier_service import SupplierService
from apps.supply.tests.integration.utils.supplier_data import supplier_data as generate_supplier_data
from apps.common.tests.integration.utils.town_data import town_data as generate_town_data

logger = logging.getLogger(__name__)

@pytest.fixture
def town_data():
    return generate_town_data()

@pytest.fixture
def supplier_data(town_data):  
    return generate_supplier_data(town_data)

""" crear proveedor con los datos válidos """
@pytest.mark.django_db
def test_create_supplier_valid_data(supplier_data):
    service = SupplierService()
    logger.info(f"Validated data: {supplier_data}")
    created_supplier = service.create_supplier(supplier_data)
    assert created_supplier and created_supplier.pk, "El proveedor no fue creado correctamente"

""" crear proveedor sin número de documento o cuit """
@pytest.mark.django_db
def test_create_supplier_without_document_number(supplier_data):
    service = SupplierService()
    supplier_data["document_number"] = None
    
    with pytest.raises(ValidationError) as exc_info: 
        service.create_supplier(supplier_data)
    
    assert "The document number is mandatory" in str(exc_info.value)


        