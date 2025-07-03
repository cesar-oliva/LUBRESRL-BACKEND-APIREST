
#python .\scripts\migrate_tenant.py sma --database lubresrl
#python .\scripts\migrate_tenant.py sma --database intrasrl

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

# Parser de argumentos
parser = argparse.ArgumentParser(description="Run migration on specific app and database.")
parser.add_argument("app", help="App name to migrate (e.g., 'sma')")
parser.add_argument("--database", default="default", help="Database alias to apply migrations (default: 'default')")

args = parser.parse_args()
app_label = args.app
db_alias = args.database

print("✅ Django setup completado")

# Carga dinámica de bases multitenant
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from django.conf import settings

loadDynamicDatabases(force_reload=True)
print(f"🔌 Bases cargadas: {list(settings.DATABASES.keys())}")

# Ejecutar migración
from django.core.management import call_command

print(f"→ Ejecutando migración para app: `{app_label}` en base: `{db_alias}`")
call_command("migrate", app_label, database=db_alias, verbosity=2, stdout=sys.stdout)
print("✔️ Migración finalizada")