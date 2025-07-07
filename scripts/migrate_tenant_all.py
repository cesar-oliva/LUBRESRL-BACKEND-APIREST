
#python .\scripts\migrate_tenant_all.py --fake
#python .\scripts\migrate_tenant_all.py sma --fake
#python .\scripts\migrate_tenant_all.py

import os
import sys
import django
import argparse

# Configuración base
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from django.conf import settings
from django.core.management import call_command

def migrate_all_tenants(app_label=None, fake=False):
    print("✅ Django setup completado")

    # Carga dinámica de bases multitenant
    loadDynamicDatabases(force_reload=True)
    dbs = list(settings.DATABASES.keys())
    print(f"🔌 Bases cargadas: {dbs}")

    # Si no se pasa app, sacar todas las apps instaladas propias (LOCAL_APPS)
    if not app_label:
        from config.settings import LOCAL_APPS
        apps_to_migrate = [app.split('.')[-1] for app in LOCAL_APPS]  # sacar solo nombre corto
        print(f"🚀 Migrando todas las apps: {apps_to_migrate}")
    else:
        apps_to_migrate = [app_label]
        print(f"🚀 Migrando solo la app: {app_label}")

    for db_alias in dbs:
        print(f"=== Migrando base: {db_alias} ===")
        for app in apps_to_migrate:
            print(f"→ Migrando app '{app}' en base '{db_alias}'{' con --fake' if fake else ''}...")
            try:
                call_command("migrate", app, database=db_alias, verbosity=2, stdout=sys.stdout, fake=fake)
                print(f"✔️ Migración completada para app '{app}' en base '{db_alias}'")
            except Exception as e:
                print(f"❌ Error migrando app '{app}' en base '{db_alias}': {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Migrar apps en todas las bases de datos.")
    parser.add_argument("app", nargs="?", help="Nombre de la app a migrar (opcional). Si no se pasa, migrará todas las apps propias.")
    parser.add_argument("--fake", action="store_true", help="Ejecutar migraciones en modo fake (no aplicar cambios reales en la base)")
    args = parser.parse_args()

    migrate_all_tenants(args.app, fake=args.fake)