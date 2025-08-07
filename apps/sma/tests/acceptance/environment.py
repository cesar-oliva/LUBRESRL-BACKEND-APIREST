import os
import django

# Setear entorno si no está seteado (solo útil cuando behave se ejecuta directamente)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# Importante: inicializar Django antes de importar modelos
django.setup()

from django.conf import settings
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from apps.tenant.utils.tenant_context_util import setCurrentTenant

def before_all(context):
    print("⚙️ Ejecutando loadDynamicDatabases...")
    loadDynamicDatabases(force_reload=True)
    
    print("�️ Seteando conexiones de base de datos...")
    context.databases = ['default', 'intrasrl', 'lubresrl']

    if 'lubresrl' not in settings.DATABASES:
        raise Exception("La conexión 'lubresrl' NO está registrada en settings.DATABASES")

    print(f"✅ Conexiones de DB cargadas: {list(settings.DATABASES.keys())}")
    setCurrentTenant('lubresrl')