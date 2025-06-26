""" from apps.tenant.models.tenant_model import Tenant
from apps.tenant.utils.tenant_context import set_current_tenant

_tenants_cache = {}

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.load_tenants_cache()

    def load_tenants_cache(self):
        global _tenants_cache
        _tenants_cache = {t.database_name: t for t in Tenant.objects.all()}
        print(f"[TENANT] Cache de tenants cargada: {_tenants_cache.keys()}")

    def __call__(self, request):
        path_parts = request.path.strip('/').split('/')
        tenant_alias = path_parts[0] if path_parts else 'default'

        tenant_obj = _tenants_cache.get(tenant_alias)
        if tenant_obj:
            db_alias = tenant_obj.db_name
            print(f"[TENANT] Tenant encontrado: {tenant_obj.database_name} (DB: {db_alias})")
        else:
            db_alias = 'default'
            print(f"[TENANT] Tenant no encontrado: {tenant_alias}, usando 'default'")

        request.tenant_db = db_alias
        set_current_tenant(db_alias)

        print(f"[TENANT] Tenant activo: {tenant_alias} (DB: {db_alias}) (URL: {request.path})")
        return self.get_response(request) """