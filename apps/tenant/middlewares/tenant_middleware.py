
from apps.tenant.utils.tenant_context import set_current_tenant 
from django.utils.deprecation import MiddlewareMixin
from apps.tenant.models.tenant_model import Tenant

class TenantMiddleware(MiddlewareMixin):
    def process_request(self, request):
        path_parts = request.path.strip("/").split("/")
        tenant_slug = path_parts[0] if path_parts else "default"

        try:
            tenant = Tenant.objects.get(slug=tenant_slug)
            set_current_tenant(tenant.database_name)
            request.tenant = tenant
            print(f"[TENANT] Tenant activo: {tenant.slug} (DB: {tenant.database_name})")
        except Tenant.DoesNotExist:
            set_current_tenant("default")
            request.tenant = None
            print(f"[TENANT] Tenant por defecto (no encontrado)")