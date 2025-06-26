from django.conf import settings
from apps.tenant.models.tenant_model import Tenant
import logging
from django.db import connections

logger = logging.getLogger(__name__)



def loadDynamicDatabases():
    try:
        for tenant in Tenant.objects.using('default').all():
            alias = tenant.db_alias
            print(f"[DYNAMIC] Procesando tenant: {tenant.pk} - Alias: {alias}")
            if not alias or not tenant.db_name:
                logger.warning(f"Tenant {tenant.pk} tiene datos incompletos, se omite.")
                continue

            # Sólo añadir si no existe para evitar sobreescribir
            if alias not in connections.databases:
                connections.databases[alias] = {
                    'ENGINE': 'django.db.backends.mysql',
                    'NAME': tenant.db_name,
                    'USER': tenant.db_user,
                    'PASSWORD': tenant.encrypted_password,
                    'HOST': tenant.db_host or 'localhost',
                    'PORT': tenant.db_port or '3306',
                    'TIME_ZONE': 'America/Argentina/Buenos_Aires',
                    'CONN_HEALTH_CHECKS': True,
                    'CONN_MAX_AGE': 0,
                    'OPTIONS': {},
                    'ATOMIC_REQUESTS': False,
                    'AUTOCOMMIT': True,
                }
                logger.info(f"[DYNAMIC] DB dinámica cargada para tenant: {alias}")
            else:
                logger.debug(f"[DYNAMIC] DB {alias} ya existe en conexiones dinámicas, se omite.")
    except Exception as e:
        logger.error("[DYNAMIC] Error al cargar bases de datos dinámicas", exc_info=e)