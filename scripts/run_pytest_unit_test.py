import os
import sys

# -------------------- SETUP DJANGO (ANTES DE LOS IMPORTS DEL PROYECTO) --------------------
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
os.environ["PYTHONPATH"] = project_root
sys.path.insert(0, project_root)

# Importar Django y configurar antes de cargar modelos
import django

django.setup()

# Ahora que el path está configurado, ya puedes importar módulos del proyecto y Django
import subprocess
from django.conf import settings
import logging
from apps.tenant.utils.tenant_context_util import setCurrentTenant
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases

# -------------------- LOGGING --------------------
logger = logging.getLogger(__name__)


# -------------------- CARGAR TENANTS --------------------
print("⚙️ Cargando conexiones dinámicas...")
loadDynamicDatabases(force_reload=True)

allowed_tenants = os.getenv("ALLOWED_TENANTS", "")
allowed_tenants = [t.strip() for t in allowed_tenants.split(",") if t.strip()]

print("🗄️ Validando conexiones permitidas...")
for tenant in allowed_tenants:
    if tenant not in settings.DATABASES:
        raise Exception(
            f"❌ La conexión '{tenant}' NO está en settings.DATABASES"
        )

print(f"✅ Conexiones disponibles: {list(settings.DATABASES.keys())}")
setCurrentTenant("lubresrl")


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

    # Leer argumentos (puede venir -v y/o nombre de app)
    args = sys.argv[1:]
    verbose = "-v" in args
    app_filter = None
    for arg in args:
        if arg != "-v":
            app_filter = arg  # nombre de la app

    if app_filter:
        apps_to_run = [app for app in apps_to_run if app[0] == app_filter]
        if not apps_to_run:
            print(
                f"⚠️ No se encontró la app '{app_filter}' con tests unitarios."
            )
            sys.exit(1)

    for tenant in allowed_tenants:
        print(f"🌐 Cambiando a tenant '{tenant}'...")
        setCurrentTenant(tenant)
        loadDynamicDatabases(force_reload=True)

        for app_name, unit_path in apps_to_run:
            print(
                f"🧪 Ejecutando tests para la app '{app_name}' en {unit_path}"
            )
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
