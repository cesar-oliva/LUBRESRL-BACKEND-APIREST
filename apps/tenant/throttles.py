import hashlib
from collections.abc import Mapping
from typing import Any

from django.contrib.auth import get_user_model
from rest_framework.request import Request
from rest_framework.throttling import SimpleRateThrottle


class LoginIPRateThrottle(SimpleRateThrottle):
    scope = "login_ip"

    def get_cache_key(self, request: Request, view: Any) -> str:
        return self.cache_format % {
            "scope": self.scope,
            "ident": self.get_ident(request),
        }


class LoginUsernameRateThrottle(SimpleRateThrottle):
    scope = "login_user"

    def get_cache_key(self, request: Request, view: Any) -> str | None:
        data = request.data
        if not isinstance(data, Mapping):
            return None

        username = data.get(get_user_model().USERNAME_FIELD)
        if not isinstance(username, str) or not username.strip():
            return None

        normalized_username = username.strip().casefold()
        ident = hashlib.sha256(normalized_username.encode("utf-8")).hexdigest()
        return self.cache_format % {"scope": self.scope, "ident": ident}
