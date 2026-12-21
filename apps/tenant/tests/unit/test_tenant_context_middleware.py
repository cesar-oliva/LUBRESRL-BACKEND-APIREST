from types import SimpleNamespace
from unittest.mock import Mock, patch

import pytest
from django.http import HttpResponse
from django.test import RequestFactory, override_settings

from apps.tenant.middlewares.tenant_context_middleware import (
    TenantContextMiddleware,
)
from apps.tenant.models.tenant_model import Tenant
from apps.tenant.utils.tenant_context_util import (
    getCurrentTenant,
    resetCurrentTenant,
    setCurrentTenant,
)


@override_settings(ALLOWED_HOSTS=[".localhost", "localhost"])
def test_known_tenant_host_uses_tenant_database_and_restores_context():
    request = RequestFactory().get("/", HTTP_HOST="tenant-b.localhost")
    observed_tenants = []
    middleware = TenantContextMiddleware(
        lambda req: (
            observed_tenants.append(getCurrentTenant()) or HttpResponse("ok")
        )
    )

    with patch.object(Tenant.objects, "using") as using:
        using.return_value.get.return_value = SimpleNamespace(
            db_alias="tenant-b",
            db_name="tenant_db",
        )
        response = middleware(request)

    assert response.status_code == 200
    assert request.tenant_db == "tenant-b"
    assert observed_tenants == ["tenant-b"]
    assert getCurrentTenant() == "default"
    using.assert_called_once_with("default")


@override_settings(ALLOWED_HOSTS=[".localhost", "localhost"])
def test_unknown_tenant_host_is_rejected_without_using_default():
    request = RequestFactory().get("/", HTTP_HOST="unknown.localhost")
    get_response = Mock(return_value=HttpResponse("should not be called"))
    middleware = TenantContextMiddleware(get_response)

    with patch.object(Tenant.objects, "using") as using:
        using.return_value.get.side_effect = Tenant.DoesNotExist
        response = middleware(request)

    assert response.status_code == 404
    assert get_response.called is False
    assert getCurrentTenant() == "default"
    using.assert_called_once_with("default")


@override_settings(ALLOWED_HOSTS=[".localhost", "localhost"])
def test_tenant_context_is_restored_when_request_handler_raises():
    request = RequestFactory().get("/", HTTP_HOST="tenant-b.localhost")
    previous_token = setCurrentTenant("previous")

    def raise_request_error(request):
        raise RuntimeError("request failed")

    middleware = TenantContextMiddleware(raise_request_error)

    try:
        with patch.object(Tenant.objects, "using") as using:
            using.return_value.get.return_value = SimpleNamespace(
                db_alias="tenant-b",
                db_name="tenant_db",
            )
            with pytest.raises(RuntimeError, match="request failed"):
                middleware(request)

        assert getCurrentTenant() == "previous"
    finally:
        resetCurrentTenant(previous_token)
