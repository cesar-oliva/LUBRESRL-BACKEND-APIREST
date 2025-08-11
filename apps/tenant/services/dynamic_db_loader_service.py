import logging
import sys
from django.core.cache import cache
from django.db import connections
from apps.tenant.models.tenant_model import Tenant

logger = logging.getLogger(__name__)


def loadDynamicDatabases(force_reload=False):
    # Evitar ejecutar si estamos haciendo makemigrations o migrate
    if any(cmd in sys.argv for cmd in ["makemigrations", "migrate"]):
        # logger.debug("[DYNAMIC] Evitando carga dinámica en migraciones.")
        return

    if cache.get("dynamic_dbs_loaded") and not force_reload:
        # logger.debug("[DYNAMIC] DBs ya cargadas, se omite recarga.")
        return

    try:
        for tenant in Tenant.objects.using("default").all():
            alias = tenant.db_alias
            if not alias or not tenant.db_name:
                # logger.warning(f"Tenant {tenant.pk} tiene datos incompletos, se omite.")
                continue

            if alias not in connections.databases:
                connections.databases[alias] = {
                    "ENGINE": "django.db.backends.mysql",
                    "NAME": tenant.db_name,
                    "USER": tenant.db_user,
                    "PASSWORD": tenant.encrypted_password,
                    "HOST": tenant.db_host or "localhost",
                    "PORT": tenant.db_port or "3306",
                    "TIME_ZONE": "America/Argentina/Buenos_Aires",
                    "CONN_HEALTH_CHECKS": True,
                    "CONN_MAX_AGE": 0,
                    "OPTIONS": {},
                    "ATOMIC_REQUESTS": False,
                    "AUTOCOMMIT": True,
                    "TEST": {
                        "NAME": f"test_{tenant.db_name}",
                        "CHARSET": "utf8mb4",
                        "COLLATION": "utf8mb4_unicode_ci",
                        "MIGRATE": True,
                        "MIRROR": None,
                    },
                }
                # logger.info(f"[DYNAMIC] DB dinámica cargada para tenant: {alias}")
            else:
                logger.debug(f"[DYNAMIC] DB {alias} ya existe, se omite.")

        cache.set("dynamic_dbs_loaded", True, timeout=300)
    except Exception as e:
        logger.error(
            "[DYNAMIC] Error al cargar bases de datos dinámicas", exc_info=e
        )
