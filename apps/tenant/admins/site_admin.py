from django.contrib.admin import AdminSite
from django.template.response import TemplateResponse
from apps.tenant.utils.tenant_context_util import getCurrentTenant  


class CustomAdminSite(AdminSite):
    site_header = "Admin Sarha"  
    site_title = "Admin Sarha"
    index_title = "Bienvenido Sarha"

    def each_context(self, request):
        context = super().each_context(request)
        tenant = getCurrentTenant(request)
        context['tenant_name'] = getattr(tenant, 'name', 'Tenant')  
        return context