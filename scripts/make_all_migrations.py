import os
import sys
import django
from django.core.management import call_command
from django.apps import apps

# Añadir la raíz del proyecto al path para que Python encuentre 'config'
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # scripts/.. => raíz
sys.path.append(base_dir)

# Configurar el settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')  # Ajusta si es necesario
django.setup()

def make_all_migrations():
    print("🚀 Cargando bases de datos dinámicas...")

    # Obtener solo las apps propias cuyo módulo empieza con 'apps.'
    app_labels = [
        app_config.label
        for app_config in apps.get_app_configs()
        if app_config.name.startswith('apps.')
    ]

    print(f"📦 Generando migraciones para apps: {app_labels}")

    for label in app_labels:
        print(f"🔧 Ejecutando makemigrations para '{label}'...")
        try:
            call_command('makemigrations', label)
            print(f"✅ Migraciones creadas para '{label}'")
        except Exception as e:
            print(f"❌ Error en '{label}': {e}")

if __name__ == '__main__':
    make_all_migrations()