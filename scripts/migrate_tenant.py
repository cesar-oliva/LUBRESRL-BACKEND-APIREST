# python migrate.py
# python migrate.py sma
# python migrate.py --database lubresrl
# python migrate.py sma --database lubresrl
# python migrate.py sma --fake
# python migrate.py --fake
# migrate.py
import os
import sys
import django
import argparse
import traceback
from django.core.management import call_command
from django.conf import settings

# Configuración base
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()


def migrate(app_label=None, db_aliases=None, fake=False):
    print("✅ Django setup completado")

    from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases

    # Cargar bases dinámicas (multitenant)
    loadDynamicDatabases(force_reload=True)
    all_dbs = list(settings.DATABASES.keys())

    # Si no se especifican bases, usar todas
    dbs_to_use = db_aliases if db_aliases else all_dbs
    print(f"🔌 Bases a migrar: {dbs_to_use}")

    # Si no se especifica app, usar todas las apps: Django, terceros y propias
    if not app_label:
        from config.settings import DJANGO_APPS, THIRD_PARTY_APPS, LOCAL_APPS

        all_apps = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS
        apps_to_migrate = [app.split(".")[-1] for app in all_apps]
        print(f"🚀 Migrando todas las apps: {apps_to_migrate}")
    else:
        apps_to_migrate = [app_label]
        print(f"🚀 Migrando solo la app: {app_label}")

    # Lista para acumular errores reales
    errors = []

    for db in dbs_to_use:
        print(f"\n=== Migrando base: '{db}' ===")
        for app in apps_to_migrate:
            print(
                f"→ Migrando app '{app}' en base '{db}'{' con --fake' if fake else ''}..."
            )
            try:
                call_command(
                    "migrate",
                    app,
                    database=db,
                    verbosity=2,
                    stdout=sys.stdout,
                    fake=fake,
                )
                print(f"✔️ Migración completada para app '{app}' en base '{db}'")
            except Exception as e:
                msg = str(e)
                # Ignorar apps que no tienen migraciones o no están instaladas
                if (
                    "does not have migrations" in msg
                    or "No installed app with label" in msg
                ):
                    print(f"ℹ️ App '{app}' en base '{db}' no tiene migraciones, se omite.")
                    continue

                # Guardar errores reales
                errors.append({
                    "db": db,
                    "app": app,
                    "error": traceback.format_exc()
                })
                print(f"❌ Error migrando app '{app}' en base '{db}': {msg}")

    # Mostrar resumen final de errores
    if errors:
        print("\n\n=== RESUMEN DE ERRORES REALES ===")
        for err in errors:
            print(f"\n[Base: {err['db']}] App: {err['app']}")
            print(err["error"])
    else:
        print("\n🎉 Todas las migraciones aplicadas correctamente.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Migrar apps en una o varias bases de datos."
    )

    parser.add_argument(
        "app",
        nargs="?",
        help="Nombre de la app a migrar. Si no se pasa, se migran todas las apps.",
    )
    parser.add_argument(
        "--database",
        help="Alias de la base de datos a usar. Si no se pasa, se migran todas las bases.",
    )
    parser.add_argument(
        "--fake",
        action="store_true",
        help="Ejecutar migración en modo fake (no aplicar cambios reales)",
    )

    args = parser.parse_args()

    # Pasamos una lista con la base si se especificó
    dbs = [args.database] if args.database else None

    migrate(app_label=args.app, db_aliases=dbs, fake=args.fake)

