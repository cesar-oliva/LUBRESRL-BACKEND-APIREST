from django.core.cache import cache
from apps.tenant.models.tenant_model import Tenant
import logging

logger = logging.getLogger(__name__)

def getTenantByAlias(alias):
    key = f"tenant_by_alias:{alias}"
    tenant = cache.get(key)
    if tenant is None:
        try:
            tenant = Tenant.objects.using('default').get(db_alias=alias)
            cache.set(key, tenant, timeout=300)
        except Tenant.DoesNotExist:
            logger.warning(f"No se encontró tenant para alias: {alias}")
            tenant = None
    return tenant