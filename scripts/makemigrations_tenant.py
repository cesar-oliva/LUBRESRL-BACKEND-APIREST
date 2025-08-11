# python scripts/migrations_tenant.py
# python scripts/migrations_tenant.py sma rrhh
# python scripts/migrations_tenant.py reset
# python scripts/migrations_tenant.py reset sma
# python scripts/migrations_tenant.py --verbosity 3


import os
import sys
import shutil
import django
import traceback
from django.core.management import call_command
from django.apps import apps

# Configuración base
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPS_DIR = os.path.join(BASE_DIR, "apps")
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()


def delete_migrations(app_names=None):
    total_deleted = 0
    for app_name in os.listdir(APPS_DIR):
        app_path = os.path.join(APPS_DIR, app_name)
        mig_path = os.path.join(app_path, "migrations")

        if not os.path.isdir(app_path):
            continue

        if app_names and app_name not in app_names:
            continue

        if os.path.isdir(mig_path):
            shutil.rmtree(mig_path)
            total_deleted += 1
            print(f"🧹 Carpeta 'migrations' eliminada en: {app_name}")

    if total_deleted == 0:
        print("ℹ️ No se encontraron carpetas 'migrations' para eliminar.")
    else:
        print(
            f"\n✔️ Total de carpetas 'migrations' eliminadas: {total_deleted}"
        )


def make_migrations(app_labels=None, verbosity=1):
    print("🚀 Iniciando generación de migraciones...")

    if app_labels:
        selected_labels = app_labels
    else:
        selected_labels = [
            app_config.label
            for app_config in apps.get_app_configs()
            if app_config.name.startswith("apps.")
        ]

    print(f"📦 Generando migraciones para apps: {selected_labels}")

    for label in selected_labels:
        print(f"🔧 Ejecutando makemigrations para '{label}'...")
        try:
            call_command("makemigrations", label, verbosity=verbosity)
            print(f"✅ Migraciones creadas para '{label}'")
        except Exception as e:
            print(f"❌ Error en '{label}': {type(e).__name__}: {e}")
            traceback.print_exc()


if __name__ == "__main__":
    args = sys.argv[1:]

    verbosity = 1  # valor por defecto
    if "--verbosity" in args:
        v_index = args.index("--verbosity")
        try:
            verbosity = int(args[v_index + 1])
            # eliminamos los args para que no interfieran con app_labels
            args.pop(v_index + 1)
            args.pop(v_index)
        except (IndexError, ValueError):
            print(
                "⚠️ Uso incorrecto de --verbosity. Debe seguirle un número entre 0 y 3."
            )
            sys.exit(1)

    if not args:
        make_migrations(verbosity=verbosity)
    elif args[0] == "reset":
        if len(args) > 1:
            delete_migrations(app_names=args[1:])
        else:
            delete_migrations()
    else:
        make_migrations(app_labels=args, verbosity=verbosity)
