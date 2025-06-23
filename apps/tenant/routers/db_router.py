import threading
from apps.tenant.utils.tenant_context import get_current_tenant, set_current_tenant
from apps.tenant.models.tenant_model import Tenant

_thread_locals = threading.local()

def set_current_tenant(db_alias):
    _thread_locals.tenant_db = db_alias

def get_current_tenant():
    return getattr(_thread_locals, 'tenant_db', 'default')

_tenant_dbs_cache = None

def load_tenant_dbs():
    global _tenant_dbs_cache
    if _tenant_dbs_cache is None:
        try:
            # Carga la lista de aliases de bases
            _tenant_dbs_cache = list(Tenant.objects.values_list('database_name', flat=True))
        except Exception:
            # En caso de error (p.ej. en migraciones iniciales), devolvemos lista vacía
            _tenant_dbs_cache = []
    return _tenant_dbs_cache


class TenantRouter:
    def db_for_read(self, model, **hints):
        tenant_db = get_current_tenant()
        tenant_dbs = load_tenant_dbs()
        if tenant_db in tenant_dbs:
            return tenant_db
        return 'default'

    def db_for_write(self, model, **hints):
        tenant_db = get_current_tenant()
        tenant_dbs = load_tenant_dbs()
        if tenant_db in tenant_dbs:
            return tenant_db
        return 'default'
    
    def allow_relation(self, obj1, obj2, **hints):
        db_obj1 = self.db_for_read(obj1)
        db_obj2 = self.db_for_read(obj2)
        if db_obj1 and db_obj2:
            return db_obj1 == db_obj2
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        tenant_dbs = load_tenant_dbs()
        allowed = False
        if db == 'default':
            allowed = app_label in ['auth', 'contenttypes', 'sessions', 'admin','abstract','tenant', 'easyaudit']
        elif db in tenant_dbs:
            allowed = app_label in ['auth', 'contenttypes', 'sessions', 'admin','common','abstract','rrhh', 'enterprise','sma', 'training','easyaudit']
        return allowed
