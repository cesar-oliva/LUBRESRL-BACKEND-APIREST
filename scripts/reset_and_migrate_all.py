# python .\scripts\reset_and_migrate_tenants.py


import os
import sys
import shutil
import django
from django.core.management import call_command
from django.db import connections, OperationalError
from django.conf import settings


APPS_GROUPS = [
    ['auth', 'contenttypes', 'sessions', 'admin', 'common'],  
    ['rrhh', 'enterprise'],  
    ['sma', 'training', 'easyaudit'],  
]

# Agregar el directorio base al sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

APPS_DIR = os.path.join(BASE_DIR, 'apps')


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Imports absolutos (correctos para scripts ejecutados directamente)
from apps.tenant.models.tenant_model import Tenant
from apps.tenant.routers.db_router import APPS_ON_TENANTS
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from apps.tenant.routers.db_router import APPS_ON_TENANTS

# Cargar bases dinámicas
loadDynamicDatabases(force_reload=True)

def delete_migration_folders(apps_dir):
    total_deleted = 0
    for app_name in os.listdir(apps_dir):
        if app_name == "tenant":
            continue  # ❌ No borrar migraciones de la app tenant

        app_path = os.path.join(apps_dir, app_name)
        mig_path = os.path.join(app_path, 'migrations')

        if os.path.isdir(mig_path):
            try:
                shutil.rmtree(mig_path)
                total_deleted += 1
                print(f"🧹 Eliminada carpeta 'migrations' en: {app_name}")
            except Exception as e:
                print(f"⚠️ Error eliminando carpeta de {app_name}: {e}")
    print(f"\n✔️ Total de carpetas 'migrations' eliminadas: {total_deleted}")

def make_migrations():
    print("🏗 Haciendo makemigrations solo para apps de tenants...")
    for app_name in APPS_ON_TENANTS:
        try:
            call_command("makemigrations", app_name)
            print(f"✅ Makemigrations completado para '{app_name}'")
        except Exception as e:
            if "No changes detected" in str(e):
                print(f"⚠️ No hay cambios en '{app_name}', se omite.")
            else:
                print(f"❌ Error en makemigrations para '{app_name}': {e}")

def migrate_tenant_database(db_alias):
    print(f"\n📦 Migrando en base de datos: {db_alias}")
    print("Después de cargar bases dinámicas:", settings.DATABASES.keys())
    for group in APPS_GROUPS:
        print(f"👉 Migrando grupo: {group}")
        for app in group:
            try:
                call_command("migrate", app, database=db_alias, interactive=False, verbosity=1)
                print(f"   ✅ {app} migrado en {db_alias}")
            except Exception as e:
                print(f"   ❌ Error migrando {app} en {db_alias}: {e}")
                # Podrías decidir aquí si continuar o romper la migración para este tenant

def run():
    print("🧹 Limpiando carpetas de migraciones...")
    delete_migration_folders(APPS_DIR)

    print("\n🏗 Generando migraciones...")
    make_migrations()

    tenants = Tenant.objects.using("default").all()
    tenant_aliases = [t.db_alias for t in tenants if t.db_alias]

    for alias in tenant_aliases:
        if alias not in connections:
            print(f"⚠️ Alias '{alias}' no está en connections. Se omite.")
            continue
        
        print(f"\n🚀 Iniciando migraciones para tenant: {alias}")

        for group in APPS_GROUPS:
            print(f"🔄 Migrando grupo: {group} en {alias}")
            for app in group:
                try:
                    call_command("migrate", app, database=alias, interactive=False, verbosity=1)
                    print(f"   ✅ {app} migrado en {alias}")
                except Exception as e:
                    print(f"   ❌ Error migrando {app} en {alias}: {e}")
            print(f"✔️ Grupo migrado: {group} en {alias}")

    print("\n🎉 Migraciones completadas en todas las bases de tenants.")

if __name__ == "__main__":
    run()