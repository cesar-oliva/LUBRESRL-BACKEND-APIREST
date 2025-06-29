""" from django.http import HttpResponse, HttpResponseRedirect
from django.urls import resolve
from apps.tenant.models.tenant_model import Tenant
from apps.tenant.utils.tenant_context import set_current_tenant
import apps.tenant.admin.admin_urls as tenant_admin_urls
import logging

logger = logging.getLogger(__name__)

_tenant_cache = {}  # alias -> Tenant instance


def get_tenant(alias):
    global _tenant_cache
    tenant = _tenant_cache.get(alias)
    if tenant:
        return tenant

    tenant = Tenant.objects.filter(db_alias=alias).first()
    if tenant:
        _tenant_cache[alias] = tenant
    return tenant

def tenant_admin_dispatcher(request, tenant, path=''):
    tenant_obj = get_tenant(tenant)
    if not tenant_obj:
        return HttpResponse(f"[Dispatcher] Tenant no encontrado: {tenant}", status=404)

    set_current_tenant(tenant_obj.db_alias)
    request.tenant = tenant
    request.tenant_db = tenant_obj.db_alias

    if not path:
        if not request.user.is_authenticated:
            return HttpResponseRedirect(f'/{tenant}/admin/login/?next=/{tenant}/admin/')
        return HttpResponseRedirect(f'/{tenant}/admin/')

    request.path_info = '/' + path.lstrip('/')
    try:
        match = resolve(request.path_info, urlconf=tenant_admin_urls)
        return match.func(request, *match.args, **match.kwargs)
    except Exception as e:
        import traceback
        tb = traceback.format_exc()
        logger.error(f"[Dispatcher] Error resolviendo URL:\n{tb}")
        return HttpResponse(f"[Dispatcher] Error resolviendo URL:\n{tb}", status=500, content_type='text/plain')

 """
