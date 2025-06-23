
from tenant.routers.db_router import set_current_tenant  # ajustá si el path es otro

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated and hasattr(request.user, 'tenant'):
            set_current_tenant(request.user.tenant.database_name)
        else:
            set_current_tenant('default')
        response = self.get_response(request)
        return response