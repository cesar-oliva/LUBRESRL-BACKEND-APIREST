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

# Solo tenants permitidos
allowed_tenants = ['intrasrl', 'lubresrl']

print("🗄️ Validando conexiones permitidas...")
for tenant in allowed_tenants:
    if tenant not in settings.DATABASES:
        raise Exception(f"❌ La conexión '{tenant}' NO está en settings.DATABASES")

print(f"✅ Conexiones disponibles: {list(settings.DATABASES.keys())}")
setCurrentTenant('lubresrl')  # Tenant inicial por defecto

# -------------------- BUSCAR APPS CON FEATURES --------------------
def find_apps_with_features(apps_root):
    apps = []
    for entry in os.listdir(apps_root):
        app_path = os.path.join(apps_root, entry)
        features_path = os.path.join(app_path, "tests", "acceptance", "features")
        if os.path.isdir(features_path):
            apps.append(entry)
    return apps

# -------------------- MAIN SCRIPT --------------------
def main():
    apps_root = os.path.join(project_root, "apps")
    available_apps = find_apps_with_features(apps_root)

    app_name = sys.argv[1] if len(sys.argv) == 2 else "all"
    if app_name != "all" and app_name not in available_apps:
        print(f"❌ La app '{app_name}' no tiene tests de aceptación o no existe.")
        sys.exit(1)

    apps_to_run = available_apps if app_name == "all" else [app_name]

    if not apps_to_run:
        print("⚠️ No se encontraron apps con tests de aceptación.")
        sys.exit(0)

    any_test_run = False

    for app in apps_to_run:
        features_path = os.path.join(apps_root, app, "tests", "acceptance", "features")

        if not os.path.isdir(features_path):
            print(f"⚠️ No existe la carpeta features para la app '{app}', saltando...")
            continue

        feature_files = [f for f in os.listdir(features_path) if f.endswith(".feature")]
        if not feature_files:
            print(f"⚠️ No se encontraron features para la app '{app}', saltando...")
            continue

        print(f"🔎 Ejecutando pruebas de aceptación para la app '{app}'...")

        cmd = [
            "behave",
            "-f", "allure_behave.formatter:AllureFormatter",
            "-o", "allure-results",
            features_path,
        ]

        result = subprocess.run(cmd).returncode
        any_test_run = True

        if result != 0:
            print(f"❌ Error ejecutando behave para la app '{app}'")

    if not any_test_run:
        print("⚠️ No se ejecutaron tests para ninguna app.")
        sys.exit(0)

    # -------------------- ALLURE REPORT --------------------
    try:
        subprocess.run(
            ["allure", "--version"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Error: Allure no está instalado o no está en el PATH.")
        print("   Podés instalarlo desde: https://docs.qameta.io/allure/")
        sys.exit(1)

    print("📊 Generando y abriendo el reporte Allure...")
    subprocess.run(["allure", "serve", "allure-results"])

if __name__ == "__main__":
    main()
