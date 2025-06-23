from django.contrib.admin import AdminSite
from apps.tenant.utils.tenant_context import get_current_tenant

class TenantAdminSite(AdminSite):
    def each_context(self, request):
        context = super().each_context(request)
        tenant_db = get_current_tenant() or "default"
        context['site_header'] = f"Admin root para tenant: {tenant_db}"
        context['site_title'] = f"{tenant_db} Admin"
        context['index_title'] = f"Panel de Administración {tenant_db}"
        context['tenant_db'] = tenant_db  # para usar en templates personalizados
        return context

tenant_admin_site = TenantAdminSite(name='tenant_admin')
