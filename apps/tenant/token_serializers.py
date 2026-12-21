import hashlib
from typing import Any

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.request import Request
from rest_framework.throttling import BaseThrottle
from rest_framework_simplejwt.serializers import (
    TokenObtainPairSerializer,
    TokenRefreshSerializer,
)
from rest_framework_simplejwt.tokens import RefreshToken

from apps.tenant.utils.tenant_context_util import getCurrentTenant


def _cache_key(namespace: str, value: str) -> str:
    digest = hashlib.sha256(value.encode("utf-8")).hexdigest()
    return f"auth:login:{namespace}:{digest}"


def _request_ip(request: Request) -> str:
    return BaseThrottle().get_ident(request) or "unknown"


def _increment_counter(key: str) -> int:
    if cache.add(key, 1, timeout=settings.LOGIN_LOCKOUT_DURATION):
        return 1

    try:
        return cache.incr(key)
    except ValueError:
        if cache.add(key, 1, timeout=settings.LOGIN_LOCKOUT_DURATION):
            return 1
        return cache.incr(key)


class TenantTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs: dict[str, Any]) -> dict[str, str]:
        request = self.context.get("request")
        tenant_alias = getattr(request, "tenant_db", None)
        if not tenant_alias or tenant_alias != getCurrentTenant():
            raise AuthenticationFailed(
                self.error_messages["no_active_account"],
                code="no_active_account",
            )

        username = str(attrs[self.username_field]).strip().casefold()
        ip_address = _request_ip(request)
        user_ip_identifier = f"{username}:{ip_address}"
        user_ip_failure_key = _cache_key(
            "failures:user-ip", user_ip_identifier
        )
        user_ip_lock_key = _cache_key("lock:user-ip", user_ip_identifier)
        ip_failure_key = _cache_key("failures:ip", ip_address)
        ip_lock_key = _cache_key("lock:ip", ip_address)

        if cache.get(user_ip_lock_key) or cache.get(ip_lock_key):
            raise AuthenticationFailed(
                self.error_messages["no_active_account"],
                code="no_active_account",
            )

        try:
            data = super().validate(attrs)
        except AuthenticationFailed:
            user_ip_failures = _increment_counter(user_ip_failure_key)
            ip_failures = _increment_counter(ip_failure_key)

            if user_ip_failures >= settings.LOGIN_LOCKOUT_FAILURE_LIMIT:
                cache.set(
                    user_ip_lock_key,
                    True,
                    timeout=settings.LOGIN_LOCKOUT_DURATION,
                )
            if ip_failures >= settings.LOGIN_IP_LOCKOUT_FAILURE_LIMIT:
                cache.set(
                    ip_lock_key, True, timeout=settings.LOGIN_LOCKOUT_DURATION
                )

            raise AuthenticationFailed(
                self.error_messages["no_active_account"],
                code="no_active_account",
            )

        cache.delete(user_ip_failure_key)
        cache.delete(user_ip_lock_key)
        return data

    @classmethod
    def get_token(cls, user: Any) -> RefreshToken:
        token = super().get_token(user)
        token["tenant_db"] = getCurrentTenant()
        return token


class TenantTokenRefreshSerializer(TokenRefreshSerializer):
    def validate(self, attrs: dict[str, Any]) -> dict[str, str]:
        request = self.context.get("request")
        tenant_alias = getattr(request, "tenant_db", None)
        if not tenant_alias:
            raise AuthenticationFailed("Invalid token.", code="invalid")

        refresh = RefreshToken(attrs["refresh"])
        if refresh.get("tenant_db") != tenant_alias:
            raise AuthenticationFailed("Invalid token.", code="invalid")

        return super().validate(attrs)
