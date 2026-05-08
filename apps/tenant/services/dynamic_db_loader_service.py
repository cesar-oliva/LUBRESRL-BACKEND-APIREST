import logging
import sys
from django.core.cache import cache
from django.conf import settings
from apps.common.utils.encryption_reverse_util import decrypt_password

from apps.tenant.services.tenant_db_registry_service import TenantDatabaseService
from apps.tenant.infrastructure.db_registry_infrastructure import DatabaseRegistry

logger = logging.getLogger(__name__)


class DynamicDatabaseLoaderService:
    """
    Orquestador de carga dinámica de bases de datos.

    Responsabilidad:
        - Coordinar carga de tenants
        - Evitar duplicados
        - Controlar entorno (DEV vs PROD)
        - Aplicar cache
    """

    def __init__(self):
        self.tenant_service = TenantDatabaseService()
        self.registry = DatabaseRegistry()

    def load(self, force_reload=False):
        """
        Carga todas las bases de datos dinámicas.

        Flujo:
            1. Verifica entorno
            2. Evita migraciones
            3. Revisa cache
            4. Obtiene tenants
            5. Registra conexiones
        """

        if settings.DEBUG:
            logger.debug("[DYNAMIC] DEV mode -> solo default SQLite")
            return

        if self._is_migration_command():
            logger.debug("[DYNAMIC] Migración detectada -> skip")
            return

        if cache.get("dynamic_dbs_loaded") and not force_reload:
            logger.debug("[DYNAMIC] Cache activa -> skip")
            return

        self._load_tenants()
        cache.set("dynamic_dbs_loaded", True, timeout=300)

    def _load_tenants(self):
        for tenant in self.tenant_service.get_all_active_tenants():

            if not self.tenant_service.is_valid_tenant(tenant):
                logger.warning(f"[DYNAMIC] Tenant inválido: {tenant.pk}")
                continue

            try:
                password = decrypt_password(tenant.encrypted_password)
                tenant.db_password = password
            except Exception as e:
                logger.error(f"[DYNAMIC] Error decrypt {tenant.pk}: {e}")
                continue

            if tenant.db_alias not in settings.DATABASES:
                self.registry.register_mysql_db(tenant.db_alias, tenant)
                logger.info(f"[DYNAMIC] DB registrada: {tenant.db_alias}")

    def _is_migration_command(self):
        return any(cmd in sys.argv for cmd in ["makemigrations", "migrate"])