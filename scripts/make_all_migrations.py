import os
import django

# ⚠️ CAMBIÁ esto por el nombre correcto de tu settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')  # <-- Ajustá este valor
django.setup()

# 👇 Solo ahora es seguro importar tus apps/proyecto
from django.core.management import call_command
#from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases

def make_all_migrations():
    print("🚀 Cargando bases de datos dinámicas...")
    #loadDynamicDatabases()

    # Iterar por todas las subcarpetas dentro de 'apps/'
    base_dir = os.path.dirname(os.path.abspath(__file__))
    apps_dir = os.path.join(base_dir, 'apps')
    apps = [
        name for name in os.listdir(apps_dir)
        if os.path.isdir(os.path.join(apps_dir, name)) and not name.startswith('__')
    ]

    print(f"📦 Generando migraciones para apps: {apps}")

    for app in apps:
        print(f"🔧 Ejecutando makemigrations para '{app}'...")
        try:
            call_command('makemigrations', app)
            print(f"✅ Migraciones creadas para '{app}'")
        except Exception as e:
            print(f"❌ Error en '{app}': {e}")

if __name__ == '__main__':
    make_all_migrations()