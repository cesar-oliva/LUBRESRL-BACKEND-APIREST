import sys
import os
import django
from django.contrib.auth import get_user_model

# Configurar entorno Django
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Importar función que carga las bases de datos de los tenants
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from django.conf import settings

# Cargar dinámicamente las bases de datos de los tenants
loadDynamicDatabases()

# Parámetros del superusuario
USERNAME = "admin"
EMAIL = "admin@admin.com"
PASSWORD = os.getenv('TENANT_PASSWORD')

def create_superuser_for_tenant(db_alias):
    User = get_user_model()
    if User.objects.using(db_alias).filter(username=USERNAME).exists():
        print(f"⚠️ El superusuario '{USERNAME}' ya existe en '{db_alias}'.")
    else:
        print(f"🛠️ Creando superusuario en base '{db_alias}'...")
        User.objects.db_manager(db_alias).create_superuser(
            username=USERNAME,
            email=EMAIL,
            password=PASSWORD
        )
        print(f"✅ Superusuario creado exitosamente en '{db_alias}'.")

def create_superusers_for_all_tenants():
    for db_alias in settings.DATABASES.keys():
        if db_alias != 'default':  # Opcional: evitar crear de nuevo en default
            try:
                create_superuser_for_tenant(db_alias)
            except Exception as e:
                print(f"❌ Error en '{db_alias}': {e}")

if __name__ == "__main__":
    create_superusers_for_all_tenants()