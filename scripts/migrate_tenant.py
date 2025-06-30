import os
import sys
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

print("✅ Django setup completado")

from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from django.conf import settings

loadDynamicDatabases(force_reload=True)
print(f"🔌 Bases cargadas: {list(settings.DATABASES.keys())}")

from django.core.management import call_command

print("→ Ejecutando migración...")
call_command('migrate', 'enterprise', database='lubresrl', verbosity=2, stdout=sys.stdout)
print("✔️ Migración finalizada")