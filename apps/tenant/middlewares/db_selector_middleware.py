from threading import local

_thread_locals = local()

def get_current_db():
    return getattr(_thread_locals, 'tenant_db', None)

class DatabaseSelectorMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path_parts = request.path.strip('/').split('/')
        if path_parts and path_parts[0] not in ['admin', 'api', 'media']:
            _thread_locals.tenant_db = path_parts[0]
        else:
            _thread_locals.tenant_db = None
        response = self.get_response(request)
        _thread_locals.tenant_db = None
        return response