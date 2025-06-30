# python .\scripts\reset_and_migrate_tenant.py

import os
import sys
import shutil
import django
from django.conf import settings
from django.core.management import call_command
from django.db import connection, ProgrammingError

# Agregar ruta raíz al sys.path para encontrar 'config'
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Importar el router
from apps.tenant.routers.db_router import APPS_ON_DEFAULT # ajustá el path si es distinto

def delete_migrations_folder(app_name):
    migrations_folder = os.path.join("apps", app_name, "migrations")
    if os.path.isdir(migrations_folder):
        shutil.rmtree(migrations_folder)
        print(f"🗑️ Carpeta de migraciones eliminada: {migrations_folder}")
    else:
        print(f"⚠️ No existe carpeta de migraciones para: {app_name}")

def delete_migration_records(app_name):
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT COUNT(*) FROM information_schema.tables WHERE table_name = 'django_migrations'"
            )
            if cursor.fetchone()[0] == 1:
                cursor.execute("DELETE FROM django_migrations WHERE app = %s", [app_name])
                print(f"🗑️ Registros de migraciones eliminados de la base 'default' para app '{app_name}'")
            else:
                print("⚠️ Tabla 'django_migrations' no existe aún. Se omite limpieza.")
    except ProgrammingError as e:
        print(f"⚠️ Error verificando existencia de tabla: {e}")

def make_migrations(app_name):
    print(f"🏗️ Generando migraciones para la app '{app_name}'...")
    try:
        call_command("makemigrations", app_name)
        print(f"✅ Migraciones creadas para '{app_name}'.")
    except Exception as e:
        print(f"❌ Error generando migraciones para '{app_name}': {e}")

def migrate_app(app_name):
    print(f"📥 Aplicando migraciones para '{app_name}' en base 'default'...")
    try:
        call_command("migrate", app_name, database="default")
        print(f"✅ Migraciones aplicadas para '{app_name}' en base 'default'")
    except Exception as e:
        print(f"❌ Error aplicando migraciones para '{app_name}' en base 'default': {e}")

if __name__ == "__main__":
    print("🚀 Iniciando migraciones dinámicas solo para apps de base 'default'")

    for app in APPS_ON_DEFAULT:
        delete_migrations_folder(app)
        delete_migration_records(app)
        make_migrations(app)
        migrate_app(app)

    print("🎉 ¡Migraciones completadas para base 'default'!")