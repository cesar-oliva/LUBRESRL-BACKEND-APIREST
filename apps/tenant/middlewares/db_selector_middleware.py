""" from threading import local

_thread_locals = local()

def get_current_db():
    return getattr(_thread_locals, 'tenant_db', None)

class DatabaseSelectorMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        tenant_db = getattr(request, 'tenant_db', 'default')
        _thread_locals.tenant_db = tenant_db
        print(f"[DBSELECTOR] Tenant activo: {tenant_db} (URL: {request.path})")

        response = self.get_response(request)
        print(f"[DBSELECTOR] Respuesta enviada {_thread_locals.tenant_db}")

        # Limpieza
        _thread_locals.tenant_db = None
        return response """