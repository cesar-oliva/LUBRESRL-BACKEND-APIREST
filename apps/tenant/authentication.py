from typing import Any

from rest_framework.exceptions import AuthenticationFailed
from rest_framework.request import Request
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import Token


class TenantBoundJWTAuthentication(JWTAuthentication):
    def authenticate(self, request: Request) -> tuple[Any, Token] | None:
        header = self.get_header(request)
        if header is None:
            return None

        raw_token = self.get_raw_token(header)
        if raw_token is None:
            return None

        token = self.get_validated_token(raw_token)
        tenant_alias = getattr(request, "tenant_db", None)
        if not tenant_alias or token.get("tenant_db") != tenant_alias:
            raise AuthenticationFailed("Invalid token.", code="invalid")

        return self.get_user(token), token
