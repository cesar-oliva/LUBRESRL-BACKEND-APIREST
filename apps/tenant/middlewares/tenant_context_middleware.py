""" from apps.tenant.models.tenant_model import Tenant
from apps.tenant.utils.tenant_context_util import setCurrentTenant
import logging

logger = logging.getLogger(__name__)

class TenantContextMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path_parts = request.path.strip('/').split('/')
        if not path_parts or path_parts[0] in ['admin', 'favicon.ico', 'api', 'media']:
            tenant_alias = 'default'
        else:
            tenant_alias = path_parts[0]

        try:
            tenant_obj = Tenant.objects.get(db_alias=tenant_alias)
            db_alias = tenant_obj.db_alias
            logger.debug(f"[TENANT] Tenant encontrado: {tenant_obj.db_name} (DB: {db_alias})")
        except Tenant.DoesNotExist:
            db_alias = 'default'
            logger.warning(f"[TENANT] No se encontró tenant para alias: {tenant_alias}, usando 'default'")

        request.tenant_db = db_alias
        setCurrentTenant(db_alias)

        logger.debug(f"[TENANT] Tenant activo: {tenant_alias} (DB: {db_alias}) (URL: {request.path})")

        response = self.get_response(request)
        # Limpieza: opcional, para evitar fuga del contexto entre requests
        setCurrentTenant('default')
        return response
     """

from apps.tenant.models.tenant_model import Tenant
from apps.tenant.utils.tenant_context_util import setCurrentTenant
import logging

logger = logging.getLogger(__name__)

class TenantContextMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(':')[0]  # sin puerto
        parts = host.split('.')

        # Detectar si es IP o localhost (sin subdominio)
        is_localhost = host in ('localhost', '127.0.0.1', '::1')

        if is_localhost:
            tenant_alias = 'default'
        else:
            # Aceptar dominios como 'lubresrl.localhost'
            tenant_alias = parts[0] if len(parts) >= 2 else 'default'

        try:
            tenant_obj = Tenant.objects.get(db_alias=tenant_alias)
            db_alias = tenant_obj.db_alias
            logger.debug(f"[TENANT] Tenant encontrado: {tenant_obj.db_name} (DB: {db_alias})")
        except Tenant.DoesNotExist:
            db_alias = 'default'
            logger.warning(f"[TENANT] No se encontró tenant para alias: {tenant_alias}, usando 'default'")

        request.tenant_db = db_alias
        setCurrentTenant(db_alias)

        logger.debug(f"[TENANT] Tenant activo: {tenant_alias} (DB: {db_alias}) (URL: {request.path})")

        response = self.get_response(request)

        setCurrentTenant('default')  # limpieza
        return response