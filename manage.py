import os
import sys

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
        import django
        django.setup()  # ✅ Inicializa el sistema de apps

        # ✅ Ahora es seguro importar y usar modelos
        from tenant.utils.dynamic_databases_util import loadDynamicDatabases
        loadDynamicDatabases()

    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django or project modules. "
            "Did you forget to activate your virtual environment?"
        ) from exc

    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()