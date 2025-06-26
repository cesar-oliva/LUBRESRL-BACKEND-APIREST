from django.contrib.admin import AdminSite
from apps.tenant.utils.tenant_context import get_current_tenant

class TenantAdminSite(AdminSite):
    def each_context(self, request):
        context = super().each_context(request)
        tenant = get_current_tenant()
        context['site_header'] = f"Admin de {tenant}"
        context['site_title'] = f"{tenant.upper()} Admin"
        context['index_title'] = f"Panel de administración para {tenant}"
        return context

tenant_admin_site = TenantAdminSite(name='tenant_admin')

