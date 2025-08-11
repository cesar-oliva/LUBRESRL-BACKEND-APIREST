from contextvars import ContextVar
import logging

logger = logging.getLogger(__name__)

_current_tenant = ContextVar("current_tenant", default="default")


def setCurrentTenant(tenant_alias):
    # logger.debug(f"[CONTEXT] Setting tenant: {tenant_alias}")
    _current_tenant.set(tenant_alias)


def getCurrentTenant():
    value = _current_tenant.get()
    # logger.debug(f"[CONTEXT] Getting tenant: {value}")
    return value
