from collections.abc import Callable
from urllib.parse import urlsplit

from django.http import HttpRequest, HttpResponseBase, HttpResponseNotFound

from apps.tenant.models.tenant_model import Tenant
from apps.tenant.repositories.tenant_repository import TenantRepository
from apps.tenant.services.tenant_service import TenantService
from apps.tenant.utils.tenant_context_util import (
    resetCurrentTenant,
    setCurrentTenant,
)
import logging

logger = logging.getLogger(__name__)

DEFAULT_TENANT_HOSTS = frozenset(
    {"localhost", "127.0.0.1", "::1", "testserver"}
)


def _tenant_alias_from_host(host: str) -> str | None:
    parts = host.lower().rstrip(".").split(".")
    if len(parts) >= 3:
        return parts[1]
    if len(parts) == 2:
        return parts[0]
    return None


class TenantContextMiddleware:
    def __init__(
        self, get_response: Callable[[HttpRequest], HttpResponseBase]
    ) -> None:
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponseBase:
        host = urlsplit(f"//{request.get_host()}").hostname
        if host is None:
            logger.warning("[TENANT] Host inválido; se rechaza la petición")
            return HttpResponseNotFound("Tenant not found.")

        normalized_host = host.lower().rstrip(".")
        if normalized_host in DEFAULT_TENANT_HOSTS:
            db_alias = "default"
        else:
            tenant_alias = _tenant_alias_from_host(normalized_host)
            if not tenant_alias or tenant_alias == "default":
                logger.warning(
                    "[TENANT] No se pudo resolver el host a un tenant; "
                    "se rechaza la petición"
                )
                return HttpResponseNotFound("Tenant not found.")

            try:
                tenant_obj = TenantService(
                    TenantRepository(db_alias="default")
                ).get_by_db_alias(tenant_alias)
            except Tenant.DoesNotExist:
                logger.warning(
                    "[TENANT] Alias de tenant desconocido; "
                    "se rechaza la petición"
                )
                return HttpResponseNotFound("Tenant not found.")

            db_alias = tenant_obj.db_alias
            if not db_alias or db_alias == "default":
                logger.error(
                    "[TENANT] Alias de base de datos inválido para el tenant"
                )
                return HttpResponseNotFound("Tenant not found.")

        request.tenant_db = db_alias
        token = setCurrentTenant(db_alias)
        try:
            return self.get_response(request)
        finally:
            resetCurrentTenant(token)
