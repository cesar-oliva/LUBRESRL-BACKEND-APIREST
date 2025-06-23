from threading import local

_thread_locals = local()

def get_current_db():
    return getattr(_thread_locals, 'tenant_db', None)

class DatabaseSelectorMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path_parts = request.path.strip('/').split('/')
        tenant_db = path_parts[0] if path_parts else 'default'

        # Asigna al hilo
        _thread_locals.tenant_db = tenant_db
        # También al request (IMPORTANTE)
        request.tenant_db = tenant_db

        print(f"[TENANT] Tenant activo: {tenant_db} (URL: {request.path})")

        response = self.get_response(request)

        # Limpieza
        _thread_locals.tenant_db = None
        return response