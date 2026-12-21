import pytest
import logging
from rest_framework.test import APIRequestFactory
from apps.common.tests.factories.town_factory import TownFactory
from apps.common.tests.factories.address_factory import AddressFactory
from apps.common.views.address_viewset import AddressViewSet

logger = logging.getLogger(__name__)


def test_create_address_api_rejects_anonymous_write():
    request = APIRequestFactory().post(
        "/api/common/address/",
        {},
        format="json",
    )
    response = AddressViewSet.as_view({"post": "create"})(request)

    assert response.status_code == 401


@pytest.fixture
def town():
    return TownFactory()

@pytest.mark.django_db
@pytest.mark.parametrize("street,number", [("Sarmiento", "785"), ("Mitre", "123")])
def test_create_address_api_authenticated_with_parametrize(auth_client, street, number, town):
    payload = {
        "town": town.id,
        "street_type": "av",
        "street": street,
        "number": number,
        "floor": "5",
        "apartment": "A",
        "neighborhood": "",
        "block": "",
        "lot": "",
        "house": "",
        "additional_reference": "",
    }
    client = auth_client("add_address")
    response = client.post("/api/common/address/", data=payload, format="json")
    assert response.status_code == 201
    
@pytest.fixture
def address_payload(town):
    address = AddressFactory()  
    return {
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
        "additional_reference": address.additional_reference,
    }

@pytest.mark.django_db
def test_create_address_api_authenticate_with_factories(auth_client, address_payload):
    client = auth_client("add_address")
    response = client.post("/api/common/address/", data=address_payload, format="json")
    assert response.status_code == 201
