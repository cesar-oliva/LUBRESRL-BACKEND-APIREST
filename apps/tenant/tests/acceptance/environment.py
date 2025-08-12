import os
import sys
import django

# 📍 Añadir el path del proyecto a PYTHONPATH
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../.."))
sys.path.insert(0, project_root)

# ⚙️ Configurar settings de Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# ✅ Inicializar Django
django.setup()

# 📦 Ahora puedes importar modelos y servicios
from apps.tenant.utils.tenant_context_util import setCurrentTenant
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from django.conf import settings

def before_all(context):
    print("⚙️ Ejecutando loadDynamicDatabases...")
    loadDynamicDatabases(force_reload=True)

    print("�️ Seteando conexiones de base de datos...")
    context.databases = ["default", "intrasrl", "lubresrl"]

    if "lubresrl" not in settings.DATABASES:
        raise Exception(
            "❌ La conexión 'lubresrl' NO está registrada en settings.DATABASES"
        )

    print(f"✅ Conexiones de DB cargadas: {list(settings.DATABASES.keys())}")
    setCurrentTenant("lubresrl")