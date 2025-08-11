from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from django.conf import settings
import os
import sys
import django

# Agregar ruta raíz al sys.path para encontrar 'config'
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()


print("Antes de cargar bases dinámicas:", settings.DATABASES.keys())

loadDynamicDatabases(force_reload=True)

print("Después de cargar bases dinámicas:", settings.DATABASES.keys())
