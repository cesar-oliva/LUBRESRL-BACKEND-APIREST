import os
import sys
import subprocess
import django
from django.conf import settings
import logging

# -------------------- SETUP DJANGO --------------------
logger = logging.getLogger(__name__)

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
os.environ["PYTHONPATH"] = project_root
sys.path.insert(0, project_root)

django.setup()

# -------------------- CARGAR TENANTS --------------------
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from apps.tenant.utils.tenant_context_util import setCurrentTenant

print("⚙️ Cargando conexiones dinámicas...")
loadDynamicDatabases(force_reload=True)

allowed_tenants = ['intrasrl', 'lubresrl']

print("🗄️ Validando conexiones permitidas...")
for tenant in allowed_tenants:
    if tenant not in settings.DATABASES:
        raise Exception(f"❌ La conexión '{tenant}' NO está en settings.DATABASES")

print(f"✅ Conexiones disponibles: {list(settings.DATABASES.keys())}")
setCurrentTenant('lubresrl')

# -------------------- BUSCAR APPS CON TESTS UNITARIOS --------------------
def find_apps_with_unit_tests(apps_root):
    apps = []
    for entry in os.listdir(apps_root):
        app_path = os.path.join(apps_root, entry)
        unit_tests_path = os.path.join(app_path, "tests", "unit")
        if os.path.isdir(unit_tests_path):
            apps.append((entry, unit_tests_path))
    return apps

# -------------------- MAIN --------------------
def main():
    apps_root = os.path.join(project_root, "apps")

    apps_to_run = find_apps_with_unit_tests(apps_root)
    if not apps_to_run:
        print("⚠️ No se encontraron apps con tests unitarios.")
        sys.exit(0)

    for app_name, unit_path in apps_to_run:
        print(f"🧪 Ejecutando tests para la app '{app_name}' en {unit_path}")
        result = subprocess.run(["pytest", unit_path])

        if result.returncode != 0:
            print(f"❌ Tests fallaron en la app '{app_name}'")
            sys.exit(result.returncode)

    print("✅ Todos los tests unitarios pasaron correctamente.")

if __name__ == "__main__":
    main()