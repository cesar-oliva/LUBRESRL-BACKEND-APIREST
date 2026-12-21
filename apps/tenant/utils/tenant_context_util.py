from contextvars import ContextVar, Token
import logging

logger = logging.getLogger(__name__)

_current_tenant = ContextVar("current_tenant", default="default")


def setCurrentTenant(tenant_alias: str) -> Token[str]:
    # logger.debug(f"[CONTEXT] Setting tenant: {tenant_alias}")
    return _current_tenant.set(tenant_alias)


def resetCurrentTenant(token: Token[str]) -> None:
    _current_tenant.reset(token)


def getCurrentTenant() -> str:
    value = _current_tenant.get()
    # logger.debug(f"[CONTEXT] Getting tenant: {value}")
    return value
