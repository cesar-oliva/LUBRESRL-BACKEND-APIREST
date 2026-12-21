import pytest
import logging
import factory
import random
from faker import Faker
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.enums.suspended_subjects_choice_enum import SuspendedSubjectsChoice
from apps.supply.enums.tax_payer_choice_enum import TaxPayerChoice
from apps.common.tests.factories.address_factory import AddressFactory
from apps.common.tests.factories.town_factory import TownFactory
from apps.supply.tests.factories.income_tax_regimen_factory import IncomeTaxRegimenFactory
from apps.supply.tests.factories.withholding_factory import WithholdingFactory

logger = logging.getLogger(__name__)
fake = Faker()

@pytest.fixture
def address():
    return AddressFactory()

@pytest.fixture
def town():
    return TownFactory()

@pytest.fixture
def regimen():
    return IncomeTaxRegimenFactory()

@pytest.fixture
def withholding():
    return WithholdingFactory()


@pytest.fixture
def supplier_payload(town, address, regimen):
    document_number = fake.unique.numerify(text='###########')  
    contact_person = f"{fake.first_name()} {fake.last_name()}"

    addresses = [{
        "address": {
            "town": town.id,
            "street_type": address.street_type,
            "street": address.street,
            "number": address.number,
            "floor": address.floor,
            "apartment": address.apartment,
            "neighborhood": address.neighborhood,
            "block": address.block,
            "lot": address.lot,
            "house": address.house,
            "raw_address": f"{address.street_type}, {address.street}, N° {address.number}, Piso {address.floor}, Dpto {address.apartment}, {town.name}"
        },
        "is_primary": True,
        "address_type": "fi"
    }]

    return {
        "document_type": random.choice([choice.value for choice in DocumentTypeChoice]),
        "document_number": document_number,
        "tax_condition": random.choice([choice.value for choice in TaxConditionChoice]),
        "tax_payer": random.choice([choice.value for choice in TaxPayerChoice]),
        "name": fake.company(),
        "website": f"https://{fake.domain_name()}",
        "phone": fake.numerify(text="##########"), 
        "email": fake.email(),
        "contact_person": contact_person,
        "suspended_subjects": random.choice([choice.value for choice in SuspendedSubjectsChoice]),
        "addresses": addresses,
        "regimens": [regimen.code_regimen],
        "is_active": True
    }


@pytest.mark.django_db(transaction=True)
def test_create_supplier_api_authenticated_validated_data(auth_client, supplier_payload):
    logger.info(f"supplier_payload: {supplier_payload}")
    client = auth_client("add_supplier")
    response = client.post("/api/supply/suppliers/", data=supplier_payload, format="json")

    if response.status_code != 201:
            logger.error(f"Response error: {response.status_code} - {response.data}")

    assert response.status_code == 201
    
    
@pytest.mark.django_db(transaction=True)
def test_create_supplier_without_regimens(auth_client, supplier_payload):
    supplier_payload["regimens"] = []
    client = auth_client("add_supplier")
    response = client.post("/api/supply/suppliers/", data=supplier_payload, format="json")

    logger.info(f"Response: {response.status_code} - {response.data}")
    assert response.status_code == 201  
    
@pytest.mark.django_db(transaction=True)
def test_create_supplier_with_empty_address(auth_client, supplier_payload):
    supplier_payload["addresses"] = [{}]
    client = auth_client("add_supplier")
    response = client.post("/api/supply/suppliers/", data=supplier_payload, format="json")

    logger.info(f"Response: {response.status_code} - {response.data}")
    assert response.status_code == 400
    assert "addresses" in response.data

@pytest.mark.django_db(transaction=True)
def test_create_supplier_without_document_number(auth_client, supplier_payload):
    supplier_payload.pop("document_number")
    client = auth_client("add_supplier")
    response = client.post("/api/supply/suppliers/", data=supplier_payload, format="json")

    logger.info(f"Response: {response.status_code} - {response.data}")
    assert response.status_code == 400
    assert "document_number" in response.data
    
@pytest.mark.django_db(transaction=True)
def test_create_supplier_with_duplicate_document_number(auth_client, supplier_payload):
    client = auth_client("add_supplier")
    response1 = client.post("/api/supply/suppliers/", data=supplier_payload, format="json")
    assert response1.status_code == 201
    
    response2 = client.post("/api/supply/suppliers/", data=supplier_payload, format="json")
    
    logger.info(f"Response: {response2.status_code} - {response2.data}")
    assert response2.status_code == 400
    assert "document_number" in response2.data or "non_field_errors" in response2.data