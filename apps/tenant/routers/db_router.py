from apps.tenant.utils.tenant_context_util import getCurrentTenant
import logging
logger = logging.getLogger(__name__)


class TenantRouter:
    def db_for_read(self, model, **hints):
        tenant_db = getCurrentTenant()
        logger.debug(f"[Router] db_for_read: tenant_db={tenant_db} model={model.__name__}")
        return tenant_db

    def db_for_write(self, model, **hints):
        tenant_db = getCurrentTenant()
        logger.debug(f"[Router] db_for_write: tenant_db={tenant_db} model={model.__name__}")
        return tenant_db

    def allow_relation(self, db_obj1, db_obj2, **hints):
        if db_obj1._state.db and db_obj2._state.db:
            return db_obj1._state.db == db_obj2._state.db
        logger.debug(f"[Router] allow_relation: db_obj1={db_obj1} db_obj2={db_obj2}")
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        tenant_db = getCurrentTenant()
        logger.debug(f"[Router] allow_migrate: db={db} app_label={app_label}")
        if db == 'default':
            return app_label in ['auth', 'contenttypes', 'sessions', 'admin', 'abstract', 'tenant', 'easyaudit']
        else:
            return app_label in ['auth', 'contenttypes', 'sessions', 'admin', 'common', 'abstract', 'rrhh', 'enterprise', 'sma', 'training', 'easyaudit']
        return False 


