import os
import sys
import subprocess
import logging

# -------------------- SETUP DJANGO --------------------
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
os.environ["PYTHONPATH"] = project_root
sys.path.insert(0, project_root)

import django
django.setup()

from django.conf import settings
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from apps.tenant.utils.tenant_context_util import setCurrentTenant

# -------------------- CONFIGURACIÓN --------------------
TENANT_NAME = "tenant"
TENANT_DB_ALIAS = "tenant"

logger = logging.getLogger(__name__)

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
    print(f"⚙️ Cargando bases de datos dinámicas...")
    loadDynamicDatabases(force_reload=True)

    print("🔍 Bases dinámicas disponibles:", list(settings.DATABASES.keys()))

    if TENANT_DB_ALIAS not in settings.DATABASES:
        raise Exception(f"❌ La base '{TENANT_DB_ALIAS}' no está en settings.DATABASES")

    print(f"✅ Conexión a '{TENANT_DB_ALIAS}' cargada correctamente.")

    print(f"🌐 Estableciendo contexto de tenant: '{TENANT_NAME}'")
    setCurrentTenant(TENANT_NAME)

    print(f"📦 Aplicando migraciones en base '{TENANT_DB_ALIAS}'...")
    # subprocess.run([
    #     "python", "manage.py", "migrate", "--database", TENANT_DB_ALIAS, "--noinput"
    # ], check=True)

    apps_root = os.path.join(project_root, "apps")
    apps_to_run = find_apps_with_unit_tests(apps_root)

    if not apps_to_run:
        print("⚠️ No se encontraron apps con tests unitarios.")
        sys.exit(0)

    # Leer argumentos: -v y/o nombre de app
    args = sys.argv[1:]
    verbose = "-v" in args
    app_filter = next((arg for arg in args if arg != "-v"), None)

    if app_filter:
        apps_to_run = [app for app in apps_to_run if app[0] == app_filter]
        if not apps_to_run:
            print(f"⚠️ No se encontró la app '{app_filter}' con tests unitarios.")
            sys.exit(1)

    for app_name, unit_path in apps_to_run:
        os.environ["DJANGO_DB_ALIAS"] = TENANT_DB_ALIAS
        print(f"🧪 Ejecutando tests para la app '{app_name}' en {unit_path}")
        cmd = ["pytest"]
        if verbose:
            cmd.append("-v")
        cmd.append(unit_path)

        result = subprocess.run(cmd)

        if result.returncode != 0:
            print(f"❌ Tests fallaron en la app '{app_name}'")
            sys.exit(result.returncode)

    print("✅ Todos los tests unitarios pasaron correctamente.")


if __name__ == "__main__":
    main()
