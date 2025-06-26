from apps.tenant.utils.tenant_context import get_current_tenant
from apps.tenant.models.tenant_model import Tenant  # Ajusta la ruta si es necesario

_tenant_dbs_cache = None

def load_tenant_dbs():
    global _tenant_dbs_cache
    if _tenant_dbs_cache is None:
        try:
            _tenant_dbs_cache = list(Tenant.objects.values_list('database_name', flat=True))
        except Exception:
            _tenant_dbs_cache = []
    return _tenant_dbs_cache

class TenantRouter:
    def db_for_read(self, model, **hints):
        tenant_db = get_current_tenant()
        print(f"[Router] db_for_read: tenant_db={tenant_db} model={model.__name__}")
        tenant_dbs = load_tenant_dbs()
        if tenant_db in tenant_dbs:
            return tenant_db
        return 'default'

    def db_for_write(self, model, **hints):
        tenant_db = get_current_tenant()
        print(f"[Router] db_for_write: tenant_db={tenant_db} model={model.__name__}")
        tenant_dbs = load_tenant_dbs()
        if tenant_db in tenant_dbs:
            return tenant_db
        return 'default'


    def allow_relation(self, obj1, obj2, **hints):
        db_obj1 = self.db_for_read(obj1)
        db_obj2 = self.db_for_read(obj2)
        print(f"[Router] allow_relation: db_obj1={db_obj1} db_obj2={db_obj2}")
        if db_obj1 and db_obj2:
            return db_obj1 == db_obj2
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        tenant_dbs = load_tenant_dbs()
        print(f"[Router] allow_migrate: db={db} app_label={app_label}")
        if db == 'default':
            return app_label in ['auth', 'contenttypes', 'sessions', 'admin', 'abstract', 'tenant', 'easyaudit']
        elif db in tenant_dbs:
            return app_label in ['auth', 'contenttypes', 'sessions', 'admin', 'common', 'abstract', 'rrhh', 'enterprise', 'sma', 'training', 'easyaudit']
        return False