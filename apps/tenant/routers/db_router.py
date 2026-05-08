from apps.tenant.utils.tenant_context_util import getCurrentTenant
from config.settings import DJANGO_APPS, LOCAL_APPS
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


def app_labels(app_list):
    """
    Convierte una lista de paths de apps en labels simples.

    Ejemplo:
        Entrada:
            [
                "apps.users",
                "apps.supply",
                "apps.rrhh"
            ]

        Salida:
            [
                "users",
                "supply",
                "rrhh"
            ]

    Objetivo:
        Django utiliza app_label internamente para:
            - migraciones
            - routers
            - relaciones
            - permisos

    Args:
        app_list (list[str]):
            Lista de paths completos de apps Django.

    Returns:
        list[str]:
            Lista de labels simplificados.
    """
    return [app.split(".")[-1] for app in app_list]

APPS_ON_DEFAULT = app_labels(settings.DJANGO_APPS + ["apps.tenant", "easyaudit"])
APPS_ON_TENANTS = app_labels(settings.DJANGO_APPS + settings.LOCAL_APPS + ["easyaudit"])

class TenantRouter:
    """
    Router de bases de datos.

    Responsabilidad:
        - Usar el tenant ya resuelto en contexto
        - NO resolver tenant
        - NO leer request
        - NO interpretar host
    """

    def db_for_read(self, model, **hints):
        """
        Retorna DB de lectura según tenant activo.
        """
        return getCurrentTenant()

    def db_for_write(self, model, **hints):
        """
        Retorna DB de escritura según tenant activo.
        """
        return getCurrentTenant()

    def allow_relation(self, obj1, obj2, **hints):
        """
        Permite relaciones solo dentro del mismo tenant.
        """
        return obj1._state.db == obj2._state.db

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Control de migraciones por entorno.

        SQLite:
            todo en default

        Multi-DB:
            default → apps globales
            tenant → apps funcionales
        """

        from django.conf import settings

        if settings.DB_ENGINE == "sqlite":
            return True  # simplificación dev

        if db == "default":
            return app_label in APPS_ON_DEFAULT

        return app_label in APPS_ON_TENANTS
