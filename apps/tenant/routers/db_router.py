from apps.tenant.utils.tenant_context_util import getCurrentTenant
import logging

logger = logging.getLogger(__name__)

APPS_ON_DEFAULT = [
    "auth",
    "contenttypes",
    "sessions",
    "admin",
    "tenant",
    "easyaudit",
]

APPS_ON_TENANTS = [
    "auth",
    "contenttypes",
    "sessions",
    "admin",
    "common",
    "enterprise",
    "rrhh",
    "sma",
    "training",
    "easyaudit",
    "delivery",
    "supply",
    "requirement",
]


class TenantRouter:
    def db_for_read(self, model, **hints):
        tenant_db = getCurrentTenant()
        # logger.debug(f"[Router] db_for_read: tenant_db={tenant_db} model={model.__name__}")
        return tenant_db

    def db_for_write(self, model, **hints):
        tenant_db = getCurrentTenant()
        # logger.debug(f"[Router] db_for_write: tenant_db={tenant_db} model={model.__name__}")
        return tenant_db

    def allow_relation(self, obj1, obj2, **hints):
        db1 = obj1._state.db
        db2 = obj2._state.db
        allow = db1 == db2
        # logger.debug(f"[Router] allow_relation: {db1} <-> {db2} => {allow}")
        return allow

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        # logger.debug(f"[Router] allow_migrate: db={db}, app_label={app_label}, model={model_name}")

        # Migraciones solo en la base de datos correspondiente
        if db == "default":
            return app_label in APPS_ON_DEFAULT
        else:
            # En otras bases de datos (tenants)
            return app_label in APPS_ON_TENANTS
