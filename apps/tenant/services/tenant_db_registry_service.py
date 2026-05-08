import logging
from apps.tenant.models.tenant_model import Tenant

logger = logging.getLogger(__name__)


class TenantDatabaseService:
    """
    Servicio encargado de proveer información de tenants
    desde la base de datos.

    Responsabilidad:
        - Leer tenants activos
        - Validar datos mínimos
        - No interactuar con Django connections
    """

    def get_all_active_tenants(self):
        """
        Retorna todos los tenants válidos.

        Returns:
            QuerySet[Tenant]
        """
        return Tenant.objects.using("default").all()

    def is_valid_tenant(self, tenant):
        """
        Valida si un tenant tiene datos suficientes.

        Returns:
            bool
        """
        return bool(tenant.db_alias and tenant.db_name)