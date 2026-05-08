import os
from django.db import connections


class DatabaseRegistry:
    """
    Encargado de registrar conexiones dinámicas en Django.

    Responsabilidad:
        - Registrar conexiones en `connections.databases`
        - No contiene lógica de negocio
    """

    def register_mysql_db(self, alias, tenant):
        """
        Registra una base de datos MySQL en Django.

        Args:
            alias (str): nombre del tenant
            tenant (Tenant): objeto tenant
        """
        connections.databases[alias] = {
            "ENGINE": "django.db.backends.mysql",
            "NAME": tenant.db_name,
            "USER": tenant.db_user,
            "PASSWORD": tenant.db_password,
            "HOST": tenant.db_host or os.getenv("MYSQL_HOST"),
            "PORT": tenant.db_port or os.getenv("MYSQL_PORT"),
            "CONN_HEALTH_CHECKS": True,
            "CONN_MAX_AGE": 0,
        }