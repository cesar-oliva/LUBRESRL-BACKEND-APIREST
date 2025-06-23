import threading

_thread_locals = threading.local()

def set_current_tenant(db_alias):
    _thread_locals.tenant_db = db_alias

def get_current_tenant():
    return getattr(_thread_locals, 'tenant_db', 'default')