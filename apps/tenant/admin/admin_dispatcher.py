from django.http import HttpResponse, HttpResponseRedirect
from django.urls import resolve
from apps.tenant.utils.tenant_context import set_current_tenant
import apps.tenant.admin.admin_urls as tenant_admin_urls  

def tenant_admin_dispatcher(request, tenant, path=''):
    set_current_tenant(tenant)
    
    if not path:
        if not request.user.is_authenticated:
            return HttpResponseRedirect(f'/{tenant}/admin/login/?next=/{tenant}/admin/')
        #return HttpResponse(f"Admin root para tenant: {tenant}")
        return HttpResponseRedirect(f'/{tenant}/admin/rrhh/') 

    request.path_info = '/' + path.lstrip('/')

    try:
        match = resolve(request.path_info, urlconf=tenant_admin_urls)
        print(f"[admin_dispatcher] Resolved URL '{request.path_info}' to view: {match.func.__name__} with args {match.args} and kwargs {match.kwargs}")
        return match.func(request, *match.args, **match.kwargs)
    
    except Exception as e:
        import traceback
        tb = traceback.format_exc()
        print(f"[admin_dispatcher] Error en tenant_admin_dispatcher:\n{tb}")
        return HttpResponse(f"[admin_dispatcher] Error en tenant_admin_dispatcher:\n{tb}", content_type='text/plain', status=500)