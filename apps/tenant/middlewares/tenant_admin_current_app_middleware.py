
from apps.tenant.utils.tenant_context_util import getCurrentTenant
import logging 

logger = logging.getLogger(__name__)

class TenantAdminCurrentAppMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        request.current_app = None

        path = request.path_info
        tenant_db = getattr(request, 'tenant_db', None)

        if tenant_db and '/admin/' in path:
            logger.debug(f"[TENANT-ADMIN] Setting current_app to 'tenant_admin' for path {path}")
            request.current_app = 'tenant_admin'
        else:
            logger.debug(f"[TENANT-ADMIN] current_app left as None for path {path}")

        response = self.get_response(request)
        return response
