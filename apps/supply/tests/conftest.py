import pytest
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from django.contrib.auth.models import Permission

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def create_user_with_permission(db):
    def make_user_with_perm(codename):
        user = User.objects.create_user(username="testuser", password="password123")
        permission = Permission.objects.get(codename=codename)
        user.user_permissions.add(permission)
        user.save()
        return user
    return make_user_with_perm

@pytest.fixture
def get_access_token(client):
    def get_token(user):
        response = client.post("/api/token/", data={
            "username": user.username,
            "password": "password123"
        }, format="json")
        assert response.status_code == 200
        return response.data["access"]
    return get_token

@pytest.fixture
def auth_client(client, create_user_with_permission, get_access_token):
    def _auth_client(codename):
        user = create_user_with_permission(codename)
        token = get_access_token(user)
        client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        return client
    return _auth_client

@pytest.fixture
def valid_payload():
    return {
        "document_type": 80,
        "document_number": "12345678901",
        "name": "Empresa SA",
        "tax_condition": 1,
        "tax_payer": "cl",
        "suspended_subjects": 0,
        "addresses": [
            {
            "town": 1,
            "street_type": "av",
            "street": "Sarmiento",
            "number": "785",
            "floor": "5",
            "apartment": "A",
            "neighborhood": None,
            "block": None,
            "lot": None,
            "house": None,
            "additional_reference": None,
            "raw_address": None,
            }
        ],
        "contact_person": "Cesar Oscar Oliva",
        "phone": "3814192479",
        "email": "user@example.com",
        "website": None,
        "is_active": True
    }


  