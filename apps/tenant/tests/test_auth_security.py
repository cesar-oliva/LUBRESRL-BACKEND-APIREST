from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from django.core.cache import cache
from django.test import RequestFactory, override_settings
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.request import Request
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken

from apps.tenant.authentication import TenantBoundJWTAuthentication
from apps.tenant.token_serializers import (
    TenantTokenObtainPairSerializer,
    TenantTokenRefreshSerializer,
)
from apps.tenant.throttles import (
    LoginIPRateThrottle,
    LoginUsernameRateThrottle,
)
from apps.tenant.utils.tenant_context_util import (
    resetCurrentTenant,
    setCurrentTenant,
)


@pytest.fixture(autouse=True)
def clear_cache():
    cache.clear()
    yield
    cache.clear()


def _access_token(tenant_alias: str) -> str:
    token = AccessToken()
    token["user_id"] = "1"
    token["tenant_db"] = tenant_alias
    return str(token)


def test_jwt_authentication_rejects_token_from_another_tenant(monkeypatch):
    request = RequestFactory().get(
        "/", HTTP_AUTHORIZATION=f"Bearer {_access_token('tenant-a')}"
    )
    request.tenant_db = "tenant-b"
    authentication = TenantBoundJWTAuthentication()
    get_user = Mock(return_value=SimpleNamespace(id=1))
    monkeypatch.setattr(authentication, "get_user", get_user)

    with pytest.raises(AuthenticationFailed, match="Invalid token"):
        authentication.authenticate(Request(request))
    get_user.assert_not_called()


def test_jwt_authentication_accepts_token_for_request_tenant(monkeypatch):
    request = RequestFactory().get(
        "/", HTTP_AUTHORIZATION=f"Bearer {_access_token('tenant-a')}"
    )
    request.tenant_db = "tenant-a"
    authentication = TenantBoundJWTAuthentication()
    user = SimpleNamespace(id=1)
    get_user = Mock(return_value=user)
    monkeypatch.setattr(authentication, "get_user", get_user)

    result = authentication.authenticate(Request(request))

    assert result is not None
    assert result[0] is user
    assert result[1]["tenant_db"] == "tenant-a"
    get_user.assert_called_once()


def test_issued_refresh_and_access_tokens_include_tenant_claim():
    context_token = setCurrentTenant("tenant-a")
    try:
        refresh = TenantTokenObtainPairSerializer.get_token(
            SimpleNamespace(id=1, is_active=True)
        )
    finally:
        resetCurrentTenant(context_token)

    assert refresh["tenant_db"] == "tenant-a"
    assert refresh.access_token["tenant_db"] == "tenant-a"


def test_refresh_token_is_rejected_for_another_tenant():
    refresh = RefreshToken()
    refresh["user_id"] = "1"
    refresh["tenant_db"] = "tenant-a"
    request = SimpleNamespace(tenant_db="tenant-b")
    serializer = TenantTokenRefreshSerializer(
        data={"refresh": str(refresh)}, context={"request": request}
    )

    with pytest.raises(AuthenticationFailed, match="Invalid token"):
        serializer.is_valid(raise_exception=True)


def test_login_lockout_returns_generic_error_after_five_failures(monkeypatch):
    request = RequestFactory().post(
        "/api/token/", {"username": "alice", "password": "wrong"}
    )
    request.tenant_db = "tenant-a"
    context_token = setCurrentTenant("tenant-a")
    calls = 0

    def reject_credentials(self, attrs):
        nonlocal calls
        calls += 1
        raise AuthenticationFailed(
            self.error_messages["no_active_account"], code="no_active_account"
        )

    monkeypatch.setattr(
        TokenObtainPairSerializer, "validate", reject_credentials
    )
    try:
        for _ in range(5):
            serializer = TenantTokenObtainPairSerializer(
                data={"username": "alice", "password": "wrong"},
                context={"request": request},
            )
            with pytest.raises(AuthenticationFailed) as error:
                serializer.is_valid(raise_exception=True)
            assert (
                str(error.value.detail)
                == "No active account found with the given credentials"
            )

        serializer = TenantTokenObtainPairSerializer(
            data={"username": "alice", "password": "wrong"},
            context={"request": request},
        )
        with pytest.raises(AuthenticationFailed) as locked_error:
            serializer.is_valid(raise_exception=True)
    finally:
        resetCurrentTenant(context_token)

    assert calls == 5
    assert (
        str(locked_error.value.detail)
        == "No active account found with the given credentials"
    )


def test_login_lockout_applies_to_ip_after_failures_across_users(monkeypatch):
    base_validate = TokenObtainPairSerializer.validate
    calls = 0

    def reject_credentials(self, attrs):
        nonlocal calls
        calls += 1
        raise AuthenticationFailed(
            self.error_messages["no_active_account"], code="no_active_account"
        )

    monkeypatch.setattr(
        TokenObtainPairSerializer, "validate", reject_credentials
    )
    context_token = setCurrentTenant("tenant-a")
    try:
        with override_settings(LOGIN_IP_LOCKOUT_FAILURE_LIMIT=2):
            for username in ("alice", "bob"):
                request = RequestFactory().post(
                    "/api/token/", {"username": username, "password": "wrong"}
                )
                request.tenant_db = "tenant-a"
                serializer = TenantTokenObtainPairSerializer(
                    data={"username": username, "password": "wrong"},
                    context={"request": request},
                )
                with pytest.raises(AuthenticationFailed):
                    serializer.is_valid(raise_exception=True)

            request = RequestFactory().post(
                "/api/token/", {"username": "charlie", "password": "wrong"}
            )
            request.tenant_db = "tenant-a"
            serializer = TenantTokenObtainPairSerializer(
                data={"username": "charlie", "password": "wrong"},
                context={"request": request},
            )
            with pytest.raises(AuthenticationFailed) as locked_error:
                serializer.is_valid(raise_exception=True)
    finally:
        resetCurrentTenant(context_token)

    assert calls == 2
    assert (
        str(locked_error.value.detail)
        == "No active account found with the given credentials"
    )


def test_login_ip_throttle_limits_requests_by_ip():
    request = Request(RequestFactory().post("/api/token/"))
    throttle = LoginIPRateThrottle()

    assert all(throttle.allow_request(request, None) for _ in range(20))
    assert not throttle.allow_request(request, None)


def test_login_username_throttle_limits_requests_by_username():
    request = SimpleNamespace(data={"username": "alice", "password": "unused"})
    throttle = LoginUsernameRateThrottle()

    assert all(throttle.allow_request(request, None) for _ in range(5))
    assert not throttle.allow_request(request, None)
