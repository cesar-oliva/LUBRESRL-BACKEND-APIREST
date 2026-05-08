from apps.tenant.models.tenant_model import Tenant
from apps.tenant.utils.tenant_context_util import setCurrentTenant
from apps.tenant.services.tenant_resolver_service import TenantResolverService
import logging

logger = logging.getLogger(__name__)


class TenantContextMiddleware:
    """
    Middleware encargado de setear el tenant activo por request.

    Responsabilidad:
        - Obtener host del request
        - Delegar resolución al TenantResolverService
        - Persistir tenant en contexto global
        - Limpiar contexto al finalizar request
    """
    def __init__(self, get_response):
        """
        Inicializa el middleware.

        Args:
            get_response:
                Función de siguiente capa del middleware stack.
        """
        self.get_response = get_response
        self.resolver = TenantResolverService()

    def __call__(self, request):
        host = request.get_host()

        tenant_alias = self.resolver.resolve_from_host(host)

        try:
            tenant = Tenant.objects.get(db_alias=tenant_alias)
            db_alias = tenant.db_alias
        except Tenant.DoesNotExist:
            db_alias = "default"
            logger.warning(f"[TENANT] No existe tenant: {tenant_alias}")

        request.tenant_db = db_alias
        setCurrentTenant(db_alias)

        response = self.get_response(request)

        setCurrentTenant("default")

        return response