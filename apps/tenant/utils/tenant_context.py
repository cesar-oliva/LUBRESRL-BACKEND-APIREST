from threading import local

_thread_locals = local()
 

def set_current_tenant(db_alias):
    print(f"[CONTEXT] Setting current tenant DB alias: {db_alias}")
    _thread_locals.tenant_db = db_alias

def get_current_tenant():
    print(f"[CONTEXT] Getting current tenant DB alias: {_thread_locals.tenant_db if hasattr(_thread_locals, 'tenant_db') else 'default'}")
    return getattr(_thread_locals, 'tenant_db', 'default')