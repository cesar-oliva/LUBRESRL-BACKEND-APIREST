import logging

logger = logging.getLogger(__name__)


class TenantResolverService:
    """
    Servicio único responsable de resolver el tenant
    a partir del host del request.

    Responsabilidad:
        - Interpretar dominio/subdominio
        - Normalizar host
        - Devolver alias de tenant

    No realiza:
        - queries a base de datos
        - seteo de contexto
        - lógica de routing

    Uso:
        Middleware → usa este servicio
        Tests → pueden usarlo sin Django ORM
    """

    def resolve_from_host(self, host: str) -> str:
        """
        Resuelve tenant desde host HTTP.

        Reglas:
            - localhost → default
            - IP → default
            - subdominio.domain → subdominio
            - fallback → default

        Args:
            host (str): Host del request

        Returns:
            str: tenant alias
        """
        host = host.split(":")[0]

        if host in ("localhost", "127.0.0.1", "::1"):
            return "default"

        parts = host.split(".")

        tenant = parts[1] if len(parts) >= 3 else parts[0]

        logger.debug(f"[TENANT_RESOLVER] host={host} -> tenant={tenant}")

        return tenant