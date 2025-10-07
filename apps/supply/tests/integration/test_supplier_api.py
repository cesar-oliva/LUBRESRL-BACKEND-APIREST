import pytest

@pytest.mark.django_db
def test_create_supplier_api_authenticated(auth_client, valid_payload):
    client = auth_client("add_supplier")
    response = client.post("/api/supply/suppliers/", data=valid_payload, format="json")
    assert response.status_code == 201