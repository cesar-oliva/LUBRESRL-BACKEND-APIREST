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

# Solo tenants permitidos
allowed_tenants = os.getenv("ALLOWED_TENANTS", "")
allowed_tenants = [t.strip() for t in allowed_tenants.split(",") if t.strip()]

print("🗄️ Validando conexiones permitidas...")
for tenant in allowed_tenants:
    if tenant not in settings.DATABASES:
        raise Exception(
            f"❌ La conexión '{tenant}' NO está en settings.DATABASES"
        )

print(f"✅ Conexiones disponibles: {list(settings.DATABASES.keys())}")
# setCurrentTenant("lubresrl")  # Tenant inicial por defecto


# -------------------- BUSCAR APPS CON FEATURES --------------------
def find_apps_with_features(apps_root):
    apps = []
    for entry in os.listdir(apps_root):
        app_path = os.path.join(apps_root, entry)
        features_path = os.path.join(
            app_path, "tests", "acceptance", "features"
        )
        if os.path.isdir(features_path):
            apps.append(entry)
    return apps


# -------------------- MAIN SCRIPT --------------------
def main():
    apps_root = os.path.join(project_root, "apps")
    available_apps = find_apps_with_features(apps_root)

    app_name = sys.argv[1] if len(sys.argv) == 2 else "all"
    if app_name != "all" and app_name not in available_apps:
        print(
            f"❌ La app '{app_name}' no tiene tests de aceptación o no existe."
        )
        sys.exit(1)

    apps_to_run = available_apps if app_name == "all" else [app_name]

    if not apps_to_run:
        print("⚠️ No se encontraron apps con tests de aceptación.")
        sys.exit(0)

    any_test_run = False
    any_error = False  # para trackear si alguna prueba falló

    for tenant in allowed_tenants:
        print(f"🌐 Cambiando a tenant '{tenant}'...")
        loadDynamicDatabases(force_reload=True)
        setCurrentTenant(tenant)

        for app in apps_to_run:
            features_path = os.path.join(
                apps_root, app, "tests", "acceptance", "features"
            )

            if not os.path.isdir(features_path):
                print(
                    f"⚠️ No existe la carpeta features para la app '{app}', saltando..."
                )
                continue

            feature_files = [
                f for f in os.listdir(features_path) if f.endswith(".feature")
            ]
            if not feature_files:
                print(
                    f"⚠️ No se encontraron features para la app '{app}', saltando..."
                )
                continue

            print(
                f"🔎 Ejecutando pruebas de aceptación para la app '{app}'..."
            )

            cmd = [
                "behave",
                "-f",
                "pretty",
                "-v",
                "--no-capture",
                features_path,
            ]

            result = subprocess.run(cmd, capture_output=True, text=True)
            print(result.stdout)
            print(result.stderr)
            if result.returncode != 0:
                print(f"❌ Error ejecutando behave para la app '{app}'")
                print("Detalles del error:")
                print(result.stderr)
                any_error = True
            any_test_run = True

    if not any_test_run:
        print("⚠️ No se ejecutaron tests para ninguna app.")
        sys.exit(0)

    if any_error:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
